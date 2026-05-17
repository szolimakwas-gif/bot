import os
import discord
from password import generate_password

import random
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)



@bot.event
async def on_ready():
    print(f'Zalogowaliśmy się jako {bot.user}')

@bot.command()
async def mem(ctx):
    memy = os.listdir("images")
    losowy_mem = random.choice(memy)
    with open(f'images/{losowy_mem}', 'rb') as f:
        # Zapiszmy przekonwertowany plik biblioteki Discord w tej zmiennej!
        picture = discord.File(f)
# Możemy następnie wysłać ten plik jako parametr!
    await ctx.send(file=picture)

@bot.command()
async def hello(ctx):
    await ctx.send(f'Cześć, jestem bot{bot.user}!')

@bot.command()
async def rzutkosta(ctx):
    await ctx.send(f'wylosowano: {random.randint(1,6)}!')

@bot.command()
async def haslo(ctx, dlugosc = 10):
    await ctx.send(generate_password (dlugosc))

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)
bot.run(TOKEN)
