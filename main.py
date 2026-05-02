from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
import os

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

# Store replies (simple for now)
responses = []

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/reply")
def reply(name: str = Form(...), message: str = Form(...)):
    responses.append({"name": name, "message": message})
    print("New reply:", responses[-1])
    return {"status": "received"}