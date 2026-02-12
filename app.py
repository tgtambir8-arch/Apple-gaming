import asyncio
from pyrogram import Client, filters
from pytgcalls import PyTgCalls
from pytgcalls.types.input_stream import AudioPiped
import yt_dlp

API_ID = 39921199      # ekhane tomar api_id
API_HASH = "c9efa203a91c33e8f9e967709c0f3b87"  # ekhane api_hash
BOT_TOKEN = "7724977134:AAE06Rn4E5oqQrxrGwXVHqBtdAQAGqJ8nfc" # ekhane bot token

app = Client("musicbot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)
pytgcalls = PyTgCalls(app)

# YouTube theke audio url ber kora
def get_audio(url):
    ydl_opts = {"format": "bestaudio"}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        return info["url"]

@app.on_message(filters.command("play") & filters.group)
async def play(_, message):
    if len(message.command) < 2:
        await message.reply("Usage: /play youtube_link")
        return
    
    url = message.command[1]
    audio_url = get_audio(url)

    await pytgcalls.join_group_call(
        message.chat.id,
        AudioPiped(audio_url)
    )

    await message.reply("🎵 Playing music in VC!")

@app.on_message(filters.command("stop") & filters.group)
async def stop(_, message):
    await pytgcalls.leave_group_call(message.chat.id)
    await message.reply("⏹️ Stopped.")

async def main():
    await app.start()
    await pytgcalls.start()
    print("Bot running...")
    await idle()

from pyrogram import idle
asyncio.run(main())