from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyễn Văn A"},
    {"id": 2, "name": "Trần Thị B"},
    {"id": 3, "name": "Lê Văn C"}
]

@app.get("/students")
def get_all_students(): 
    

    return students

# Đổi route thành @app.get("/students").

# Đổi tên hàm thành get_all_students() để thể hiện rõ hành động.

# Đổi giá trị trả về thành return students (trả về cả list) để FastAPI tự động chuyển hóa toàn bộ mảng thành JSON.