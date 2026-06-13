# config/urls.py
from django.contrib import admin
from django.urls import path, include
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('users.urls')),
    path('api/quizzes/', include('quizzes.urls')),
    path('api/attempts/', include('attempts.urls')),
    path('api/rankings/', include('rankings.urls')),
    path('api/badges/', include('badges.urls')),
    path('api/notifications/', include('notifications.urls')),
]
urlpatterns += staticfiles_urlpatterns()
