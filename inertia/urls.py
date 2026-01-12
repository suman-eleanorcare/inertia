from django.contrib import admin
from django.urls import path
from templates.views import index

urlpatterns = [
    path("", index, name="landing-page"),
    path('admin/', admin.site.urls),
]
