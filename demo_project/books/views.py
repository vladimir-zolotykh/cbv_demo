from django.views.generic import ListView
from .models import Book


class BookListView(ListView):
    model = Book
    template_name = "books/book_list.html"  # custom template
    context_object_name = "books"  # name used in template
    ordering = ["title"]  # order by title
