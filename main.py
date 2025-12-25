import os
from pyrogram import Client, filters
from flask import Flask
from threading import Thread

# ১. ওয়েব সার্ভার সেটআপ (Render-কে সচল রাখার জন্য)
app_web = Flask(__name__)

@app_web.route('/')
def home():
    return "CineFlix Bot is Online!"

def run_web():
    # Render অটোমেটিক পোর্ট অ্যাসাইন করে, তাই এটি জরুরি
    port = int(os.environ.get("PORT", 8080))
    app_web.run(host="0.0.0.0", port=port)

# ২. টেলিগ্রাম বট সেটআপ
# আপনার তথ্য এখানে দিন
API_ID = 36062408  # আপনার API ID দিন
API_HASH = "b1cb2bee111a0b94e0ea37de505a11ff" 
BOT_TOKEN = "8540180135:AAF8nSz6a5P-OqnjtsQZYkRt5EBPhvbr60k"

bot = Client("cineflix_link_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@bot.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_text("👋 Hello! Send me any Video/File to get a direct streaming link for CineFlix.")

@bot.on_message(filters.video | filters.document)
async def generate_link(client, message):
    msg = await message.reply_text("⏳ Generating link...")
    
    # এখানে আমরা ফাইলের আইডি দিয়ে একটি ডামি লিঙ্ক তৈরি করছি। 
    # মনে রাখবেন, রিয়েল স্ট্রিমিংয়ের জন্য আপনাকে একটি ফাইল টু লিঙ্ক বট API ব্যবহার করতে হবে।
    file_id = message.video.file_id if message.video else message.document.file_id
    stream_link = f"https://t.me/your_channel_link/{file_id}" # এটি জাস্ট এক্সাম্পল

    await msg.edit_text(f"✅ **Link Ready:**\n\n`{stream_link}`")

# ৩. বট এবং সার্ভার একসাথে চালানো
if __name__ == "__main__":
    # ব্যাকগ্রাউন্ডে ওয়েব সার্ভার চলবে
    t = Thread(target=run_web)
    t.start()
    
    print("Bot is starting...")
    bot.run()