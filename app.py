from flask import Flask, request
import requests
import os

app = Flask(__name__)

CLIENT_ID = "1450796731699695709"
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
BOT_TOKEN = os.getenv("BOT_TOKEN")
GUILD_ID = os.getenv("GUILD_ID")

REDIRECT_URI = "https://vyra-backend.onrender.com/callback"

API = "https://discord.com/api"

@app.route("/")
def home():
    return "Vyra Verify Running"

@app.route("/callback")
def callback():
    code = request.args.get("code")

    data = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": REDIRECT_URI,
    }

    headers = {"Content-Type": "application/x-www-form-urlencoded"}

    r = requests.post(f"{API}/oauth2/token", data=data, headers=headers)
    token_json = r.json()

    access_token = token_json.get("access_token")

    user = requests.get(
        f"{API}/users/@me",
        headers={"Authorization": f"Bearer {access_token}"}
    ).json()

    user_id = user["id"]

    requests.put(
        f"{API}/guilds/{GUILD_ID}/members/{user_id}",
        headers={"Authorization": f"Bot {BOT_TOKEN}"},
        json={"access_token": access_token}
    )

    return "✅ Verified! You may close this page."

app.run(host="0.0.0.0", port=10000)
