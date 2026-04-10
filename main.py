from fastapi import FastAPI
from pydantic import BaseModel, HttpUrl
app = FastAPI()
courses = []
class Course(BaseModel):
    name: str
    instructor: str
    duration: int
    website:HttpUrl

@app.post("/post")
def create_post(post: Course):
    return{"data":post}

@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI!"}

@app.get("/courses")
def get_courses():
    return {"courses": courses}


