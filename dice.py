import os
import random
import re
import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
intents=discord.Intents.default()

# Botインスタンスの作成
bot=commands.Bot(command_prefix="/",intents=intents,help_command=None)
tree=bot.tree

@bot.event
async def on_ready():
    await tree.sync()
    print("こんにちは！ダイスボットです。/diceコマンドでダイスを振ることができます。\n/helpコマンドで使い方を確認できます。")

# /helpコマンドの定義
@tree.command(name="help", description="ダイスボットの使い方を表示します。")
async def help(interaction: discord.Interaction):
    help_message="""
    **ダイスボットの使い方**
    /dice コマンドを使用して、ダイスを振ることができます。
    
    **コマンドの形式**
    /dice XdY
    
    - X: 振るダイスの数 (1から100の間)
    - Y: ダイスの面数 (2から1000の間)
    
    **例**
    - /dice 2d6 → 2個の6面ダイスを振ります。
    - /dice 1d20 → 1個の20面ダイスを振ります。
    """
    await interaction.response.send_message(help_message)

# /diceコマンドの定義
@tree.command(name="dice", description="ダイスを振ります。")
async def dice(interaction: discord.Interaction, dice: str):
    # ダイスの形式を正規表現で確認
    match=re.fullmatch(r"(\d+)d(\d+)",dice.lower())
    if not match:
        await interaction.response.send_message("正しい形式でダイスを指定してください。例: /dice 2d6")
        return
    num=int(match.group(1))
    sides=int(match.group(2))
    # ダイスの数と面数の範囲を確認
    if num<1 or num>100:
        await interaction.response.send_message("ダイスの数は1から100の間で指定してください。")
        return
    if sides<2 or sides>1000:
        await interaction.response.send_message("ダイスの面数は2から1000の間で指定してください。")
        return
    # ダイスを振る
    results=[random.randint(1,sides) for _ in range(num)]
    total=sum(results)
    
    if num==1:
        await interaction.response.send_message(f"{interaction.user.name}が{dice}を振りました➡{total}")
    else:
        await interaction.response.send_message(f"{interaction.user.name}が{dice}を振りました➡{results} 合計: {total}")

bot.run(os.getenv("DISCORD_TOKEN"))

r"""
〇match=re.fullmatch(r"(\d+)d(\d+)",dice.lower)
\d+は1文字以上の数字で、()で囲うとグループになる。match.group(1)で最初のグループ、match.group(2)で2番目のグループを取得できる。
例: /dice 2d6の場合、match.group(1)は"2"、match.group(2)は"6"になる。
dice.lowerはユーザが入力した文字列を小文字にする。2D6でも正しく処理できるようにするため。
re.fullmatchは正規表現に完全一致するかを確認する関数。2d6ad4のような形式は正規表現に一致しないため、エラーになる。

〇results=[random.randint(1,sides) for _ in range(num)]
num回、1からsidesまでの範囲で乱数を生成してリストに格納する。
2d6の場合、[random.randint(1,6) for _ in range(2)]となり、例えば[3,5]のような結果になる。
"""