from pydantic import BaseModel,Field
class Author(BaseModel):
    name: str 
    books: list["Book"] = Field(default_factory=list)

class Book(BaseModel):
    title: str 
    co_authors: list["Author"] = Field(default_factory=list)

# Author.model_rebuild()
# Book.model_rebuild()

author = Author(
    name="Ram",
    books=[{"title":"AI","co_authors":[{"name":"Sham"}]}]
)

print(author)
