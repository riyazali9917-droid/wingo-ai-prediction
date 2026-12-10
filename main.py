
from fastapi import FastAPI

app = FastAPI(
    title="WinGo Dual AI Prediction API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "status": "online",
        "project": "WinGo Dual AI",
        "message": "Backend is running"
    }

@app.get("/api/health")
def health():
    return {
        "server": "connected",
        "claude": "not_connected",
        "chatgpt": "not_connected",
        "database": "not_connected"
    }
  
