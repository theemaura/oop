class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def read(self):
        print(f"Reading '{self.title}' by {self.author}")

class EBook(Book):
    def read(self):
        print(f"Reading '{self.title}' on kindle")

book1 = Book("Game of Thrones", "George R Martin")
ebook1 = EBook("GooseBumps", "RL Stine")

book1.read()
ebook1.read()
