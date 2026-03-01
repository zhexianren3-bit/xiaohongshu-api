from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "小红书热门API"}
@app.get("/notes")
def hot_notes():
    return {"success": True, "notes": [
        {"title": "热门笔记1", "likes": 5000, "author": "作者1"},
    ]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
