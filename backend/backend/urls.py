# from django.contrib import admin
# from django.urls import path, include

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('api/auth/', include('backend.authapp.urls')),
#     path('api/courses/', include('backend.coursesapp.urls')),  # if exists
# ]

from django.contrib import admin
from django.http import JsonResponse
from django.urls import path, include

# 👇 Root view
def home(request):
    return JsonResponse({"message": "Welcome to the LMS Backend API"})

urlpatterns = [
    path('', home, name='home'),   # root URL
    path('admin/', admin.site.urls),
    path('api/auth/', include('backend.authapp.urls')),
    path('api/courses/', include('backend.coursesapp.urls')),
]