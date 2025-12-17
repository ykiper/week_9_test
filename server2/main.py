from fastapi import FastAPI
from pydantic import BaseModel
import json



DB_PATH = '/app/db/shopping_list.json'

app = FastAPI()


class Item(BaseModel):
    name: str
    quantity: int


@app.get("/items")
def get_items():
    with open(DB_PATH, "r") as f:
        return json.load(f)


@app.post("/items")
def add_product(item: Item):
    with open(DB_PATH, "r") as f:
        db_list = json.load(f)

    id_num = len(db_list) + 1
    new_item = {
    "id": id_num,
    "name": item.name,
    "quantity": item.quantity
  }
    db_list.append(new_item)
    with open(DB_PATH, "w") as f:
        json.dump(db_list, f)

    return db_list

