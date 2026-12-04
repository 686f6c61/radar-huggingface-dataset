# magdy-tech/viddl

## Resumen

No se trata de un modelo de inteligencia artificial, sino de un repositorio alojado en Hugging Face bajo el identificador `magdy-tech/viddl` que contiene el codigo fuente de una aplicacion web progresiva (PWA) denominada Tahmila. La aplicacion ofrece una interfaz en arabe para descargar videos, extraer audio y recortar fragmentos de plataformas como TikTok, YouTube, Facebook y cualquier sitio compatible con yt-dlp. El autor es el usuario magdy-tech y el repositorio se creo el 4 de diciembre de 2026.

El proyecto no incluye pesos de modelo, tokenizador, configuracion de arquitectura ni pipeline de inferencia; la etiqueta `region:us` es la unica metadata tecnica asociada. Su relevancia para desarrolladores e investigadores es limitada en el ambito de la IA, aunque puede resultar util como referencia de integracion entre una PWA, yt-dlp y ffmpeg para tareas de descarga y procesamiento multimedia.

Dado que no existe informacion sobre arquitectura, parametros, contexto ni licencia, la ficha se completa indicando explicitamente "no disponible" en cada apartado tecnico que no puede verificarse a partir de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una aplicacion web PWA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la interfaz de la aplicacion esta en arabe) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene codigo de aplicacion, no pesos) |

## Arquitectura y entrenamiento

No disponible. El repositorio no describe un modelo de aprendizaje automatico ni un proceso de entrenamiento. La "arquitectura" del proyecto es la de una aplicacion Node.js (requiere Node.js 18 o superior) que se apoya en las herramientas externas `yt-dlp` y `ffmpeg`, ambas disponibles en el PATH del sistema. Se puede desplegar localmente con `npm start` o mediante Docker Compose, y expone una API HTTP con endpoints para obtener informacion de un video, descargar en formatos MP4, MP3 o M4A, recortar audio y generar vistas previas.

El autor menciona el uso de `curl-cffi` como dependencia de yt-dlp para el soporte de TikTok, la exclusion de formatos con marca de agua y la preferencia por el codec H.264 en la opcion de "mejor calidad" MP4 para maximizar la compatibilidad con dispositivos. Tambien se documenta el uso de la fuente Tajawal bajo licencia OFL. No hay innovaciones en el ambito de IA, decodificacion especulativa, atencion lineal ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Descarga de video desde TikTok (sin marca de agua), YouTube (video y Shorts), Facebook y cualquier sitio soportado por yt-dlp.
- Extraccion de audio en formatos MP3 y M4A.
- Recorte de audio con seleccion de inicio y fin mediante una interfaz de forma de onda, con previsualizacion y descarga del fragmento.
- API HTTP con endpoints `POST /api/info`, `POST /api/download`, `POST /api/audio`, `POST /api/preview` y `GET /api/media/:id`.
- Instalacion como PWA en Android (Chrome) e iOS (Safari), con integracion en el menu de compartir en Android.
- Configuracion mediante variables de entorno (puerto, directorio de descargas, duracion maxima, tamano maximo, concurrencia, archivo de cookies).
- Proteccion basica: verificacion de que las URLs no apunten a redes internas y borrado de archivos temporales tras el envio.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Descarga de videos propios de TikTok sin marca de agua: util para creadores que quieren reutilizar su contenido en otras plataformas sin la sobreimpresion de la aplicacion de origen.
- Extraccion de audio de videos de YouTube para transcripcion posterior: el endpoint `POST /api/audio` permite obtener MP3 o M4A que luego pueden alimentar un pipeline de ASR.
- Recorte de fragmentos de audio para podcasts o clips cortos: la interfaz de forma de onda con previsualizacion facilita seleccionar intervalos precisos antes de descargar.
- Automatizacion de ingesta multimedia en un servidor domestico: el despliegue con Docker Compose y la API HTTP permiten integrar la herramienta en flujos automatizados de descarga.
- Archivado de contenido de redes sociales para investigacion: siempre que se respeten los terminos de uso y la legalidad aplicable, la herramienta puede recopilar videos de acceso publico.
- Prototipo de PWA con backend Node.js: el repositorio sirve como ejemplo de integracion entre una PWA instalable, yt-dlp y ffmpeg para equipos que quieran construir herramientas similares.
- Uso personal en red local: el autor recomienda proteger la instancia con Basic Auth en el proxy inverso o mantenerla en una red privada, lo que encaja con un uso domestico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM ni GPU: la aplicacion no ejecuta inferencia de modelos de IA.
- Requiere Node.js 18 o superior, `yt-dlp` y `ffmpeg` accesibles en el PATH.
- Para TikTok es necesaria la dependencia `curl-cffi` (incluida en el Dockerfile).
- Despliegue recomendado con Docker Compose; el puerto por defecto es 3000 y se configura mediante la variable `PORT`.
- Para instalar la PWA es necesario servir la aplicacion sobre HTTPS (o localhost); el autor sugiere Nginx, Caddy o Cloudflare Tunnel con certificado SSL.
- No se proporcionan datos de latencia ni throughput; el rendimiento dependera del ancho de banda, de la plataforma de origen y de los limites configurados (`MAX_CONCURRENT` por defecto 3, `MAX_DURATION_MIN` por defecto 60, `MAX_FILESIZE_MB` por defecto 500).

## Comparativa con modelos similares

No disponible. No se trata de un modelo de IA y no se han proporcionado alternativas comparables en la informacion recibida.

## Limitaciones y advertencias

- YouTube bloquea con frecuencia peticiones desde servidores y direcciones de centro de datos, solicitando verificacion anti-bot; el autor no pudo confirmar la descarga desde YouTube en sus pruebas. Como solucion propone ejecutar desde una red domestica o configurar `COOKIES_FILE` con cookies de una cuenta de YouTube.
- La descarga de TikTok requiere `curl-cffi`; sin esa dependencia el soporte de esa plataforma no funciona.
- La opcion de "mejor calidad" MP4 prioriza H.264, lo que puede limitar la resolucion a 1080p en lugar de 4K en YouTube.
- Los sitios de video cambian sus protecciones con frecuencia; es necesario actualizar yt-dlp periodicamente.
- La aplicacion no tiene autenticacion integrada; el autor recomienda protegerla con Basic Auth en el proxy inverso o limitarla a una red privada.
- La licencia no esta declarada en la informacion disponible, por lo que no puede confirmarse si se permite el uso comercial.
- El uso debe limitarse a contenido propio o para el que se tenga permiso de descarga; el propio autor lo indica en la model card.
- No hay informacion sobre sesgos, alucinaciones ni limitaciones de contexto porque no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/magdy-tech/viddl
- Documentacion de yt-dlp: no disponible en la informacion proporcionada (el autor la menciona sin enlace)
- Documentacion de ffmpeg: no disponible en la informacion proporcionada
- Fuente Tajawal (OFL): incluida en el repositorio en `public/fonts`, sin enlace externo en la informacion disponible
