# nazzel-app/nazzel

## Resumen

"Nazzel" (نزّل) no es un modelo de inteligencia artificial, sino una aplicación web de descarga de vídeos publicada en el Hub de Hugging Face bajo el identificador `nazzel-app/nazzel`. Consiste en una interfaz de una sola página en HTML/CSS/JS en árabe con diseño RTL y orientado a móvil, junto con una API en Node.js sin dependencias de npm. La descarga real la realiza `yt-dlp` en el servidor, con `ffmpeg` para mezclar pistas de vídeo y audio y para convertir a MP3.

El proyecto resuelve un problema de ingeniería concreto: el navegador no puede descargar directamente desde YouTube, Facebook o TikTok por restricciones de CORS y de la propia plataforma, de modo que la aplicación expone un flujo de trabajos asíncronos en el servidor (crear job, seguir progreso por Server-Sent Events, descargar el fichero resultante) con límites de tamaño, tiempo de vida y concurrencia configurables por variables de entorno.

Su relevancia no está en el rendimiento de un modelo, sino en ser un ejemplo de despliegue autocontenido y de coste mínimo: funciona con Node 18+, `yt-dlp` y `ffmpeg` en cualquier VPS Linux o contenedor, y puede ejecutarse como Hugging Face Space con SDK Docker escuchando en el puerto 7860. La ficha se documenta como ficha técnica del artefacto publicado, indicando explícitamente los parámetros de modelo que no aplican o no están disponibles.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA; aplicación web (HTML/CSS/JS en cliente + API Node.js sin dependencias, con `yt-dlp` y `ffmpeg` en servidor) |
| Parametros totales | No aplica (no es un modelo de IA) / no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | No aplica / no disponible |
| Idiomas soportados | Interfaz y mensajes de error en árabe (RTL); no se declaran idiomas en los metadatos del Hub |
| Licencia | No disponible |
| Formato de pesos | No dispone de pesos; artefacto desplegable como imagen Docker (Dockerfile) y ficheros fuente (`server.js`, `public/index.html`) |
| Pipeline (Hub) | No disponible |
| SDK del Space | Docker, `app_port: 7860` |
| Runtime | Node 18+, `yt-dlp`, `ffmpeg` |
| Puertos por defecto | 8787 en ejecución local (bind `127.0.0.1`); 7860 en contenedor |
| Plataformas de origen admitidas | youtube.com, youtu.be, facebook.com, fb.watch, fb.com, tiktok.com (`ALLOWED_HOSTS`) |
| Descargas / likes en el Hub | 0 / 0 |
| Fecha de creación / actualización | 2026-12-25 |

## Arquitectura y entrenamiento

No existe entrenamiento ni arquitectura de red neuronal asociada. El artefacto es una aplicación cliente-servidor: `public/index.html` contiene toda la interfaz (árabe, RTL, mobile-first) y `server.js` implementa toda la API sin dependencias de npm. El servidor expone `POST /api/info` (ejecuta `yt-dlp -J` y devuelve título, miniatura, duración y alturas de vídeo realmente disponibles), `POST /api/jobs` (lanza la descarga en segundo plano y devuelve un identificador), `GET /api/jobs/:id/events` (progreso por Server-Sent Events con porcentaje, velocidad, ETA y bytes, con respaldo de sondeo cada 1,2 s si SSE está bloqueado) y `GET /api/jobs/:id/file` (entrega el fichero con `Content-Disposition: attachment` y nombre UTF-8 para preservar títulos árabes).

La configuración se gestiona por variables de entorno: `MAX_FILESIZE_MB` (500 por defecto), `MAX_TOTAL_MB` (3000), `FILE_TTL_MIN` (10 minutos), `JOB_TIMEOUT_MIN` (15), `MAX_CONCURRENT` (2) y `JOBS_PER_10MIN` (10 por IP como defensa básica frente a abuso). Un barrido en segundo plano elimina los ficheros caducados y aplica el tope de carpeta descartando primero los más antiguos; los trabajos fallidos borran de inmediato sus parciales. El despliegue previsto incluye `deploy/nginx.conf`, que debe mantener `proxy_buffering off;` para que la barra de progreso transmita en streaming, y `deploy/nazzel.service` para systemd.

## Capacidades

- Descarga de vídeo y audio desde YouTube, Facebook y TikTok a partir de una URL, con selección de altura de vídeo real (obtenida mediante `yt-dlp -J`, no botones simulados) o extracción de audio MP3.
- Conversión y mezcla de pistas mediante `ffmpeg` (unión de vídeo y audio, transcodificación a MP3).
- Seguimiento de progreso en tiempo real por SSE con métricas de porcentaje, velocidad, ETA y bytes, y sondeo alternativo cada 1,2 s como mecanismo de respaldo.
- Gestión de trabajos asíncronos con límites por fichero, por carpeta total, por tiempo de ejecución y por concurrencia, más cuota por IP.
- Interfaz en árabe con soporte RTL y orientación a móvil, incluidos mensajes de error específicos en árabe (vídeo privado, vídeo eliminado, sitio no admitido, fichero demasiado grande, tiempo agotado, comprobación anti-bot de YouTube).
- Soporte de cookies mediante `COOKIES_FILE` para superar la comprobación anti-bot de YouTube desde IP de centro de datos.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües más allá de la interfaz en árabe.

## Casos de uso

- Autoalojamiento doméstico o en un VPS Ubuntu con nginx: el servicio escucha en `127.0.0.1:8787`, convive con una aplicación Express ya existente (que suele ocupar 3000 u 8080) y se publica bajo un subdominio con certificado de Let's Encrypt mediante `certbot`.
- Espacio compartido para descargar vídeos bajo demanda: las alturas de calidad se consultan antes de descargar, de modo que el usuario elige entre opciones realmente disponibles y no obtiene fallos por calidades inexistentes.
- Extracción de audio para archivo o escucha posterior: el modo MP3 de `ffmpeg` permite reducir la petición a solo audio con una calidad fija.
- Despliegue efímero en Hugging Face Spaces y similares: la imagen Docker instala `ffmpeg` y el binario `yt-dlp` autónomo, escucha en 7860 y funciona en Render, Fly o Railway con la variable de puerto que pida la plataforma.
- Pipeline interno de archivado de contenido propio: los ficheros quedan en `DOWNLOAD_DIR` hasta `FILE_TTL_MIN` minutos, lo que permite descargarlos de inmediato desde el cliente mediante `Content-Disposition` y nombre UTF-8.
- Banco de pruebas para integrar `yt-dlp` tras una API limpia: los endpoints `/api/health`, `/api/info`, `/api/jobs`, `/api/jobs/:id/events` y `/api/jobs/:id/file` se pueden consumir con `curl` sin intermediarios.
- Punto de partida para añadir un enlace `referrerPolicy="no-referrer"` en el frontal cuando el vídeo se inserta en una web de terceros con hotlinking restringido en YouTube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no es un modelo de IA y la model card no incluye mediciones de latencia, throughput ni tasas de éxito de descarga. Los únicos datos operativos publicados son los límites configurables ya citados (`MAX_FILESIZE_MB` 500, `MAX_TOTAL_MB` 3000, `MAX_CONCURRENT` 2, `JOB_TIMEOUT_MIN` 15, `FILE_TTL_MIN` 10, `JOBS_PER_10MIN` 10) y el comportamiento observado en hosts de contenedor gratuitos: el primer acceso tras un periodo de inactividad tarda alrededor de 30 segundos en despertar el servicio.

## Requisitos de hardware

- No requiere acelerador gráfico: la carga es de CPU, red y disco, no de inferencia neuronal.
- CPU: cualquier máquina que ejecute Node 18+ y `ffmpeg`; la transcodificación a MP3 y la unión de pistas consumen CPU de forma proporcional a la duración del vídeo.
- Memoria RAM: no disponible en la documentación; dominada por el proceso de `ffmpeg` durante la mezcla, no por un modelo de parámetros.
- Almacenamiento: hasta `MAX_TOTAL_MB` (3000 MB por defecto) en `DOWNLOAD_DIR`, más los ficheros parciales de los trabajos en curso (hasta `MAX_CONCURRENT`, 2 por defecto).
- Despliegue admitido: proceso Node directo bajo systemd, contenedor Docker (`docker build -t nazzel .` y `docker run -d -p 7860:7860`), nginx como proxy inverso con `proxy_buffering off;`, y Hugging Face Spaces con SDK Docker.
- Dependencias del sistema: `nodejs`, `ffmpeg`, `python3-pip` para instalar `yt-dlp` (o el binario autónomo `yt-dlp_linux`).
- Latencia y throughput: dependen íntegramente del ancho de banda del servidor y de los límites de la plataforma de origen; no se publican cifras. Las descargas concurrentes están acotadas a 2 por defecto.
- Disco efímero: en contenedores, un reinicio elimina los ficheros pendientes; el flujo previsto es descargar de inmediato.

## Comparativa con modelos similares

| Aspecto | Nazzel (nazzel-app/nazzel) | Modelos de IA del Hub (categoría del blog) |
|---|---|---|
| Naturaleza | Aplicación web de descarga con `yt-dlp`/`ffmpeg` | Modelos de lenguaje, visión o multimodal que requieren GPU |
| Parámetros | No aplica | Variable |
| Contexto | No aplica | Variable |
| Licencia | No disponible | Variable |
| Hardware | CPU y disco; sin GPU | GPU con VRAM dedicada |
| Despliegue | Node + systemd, Docker, nginx | vLLM, llama.cpp, Ollama, TGI |
| Disponibilidad | Repositorio en el Hub con SDK Docker | Pesos en safetensors o GGUF |

No se identifican en la información disponible alternativas comparables dentro del Hub con datos de parámetros, contexto, rendimiento o licencia que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de IA: cualquier evaluación de calidad de generación de texto, razonamiento o codificación es inaplicable a este artefacto.
- Licencia no disponible en los metadatos del Hub ni en la model card, por lo que no está claro bajo qué condiciones puede redistribuirse o usarse en producción.
- YouTube bloquea muchas IP de centro de datos con el mensaje "Sign in to confirm you're not a bot". Sin un `COOKIES_FILE` exportado con la extensión "Get cookies.txt LOCALLY" desde sesión iniciada, las descargas de YouTube fallarán; TikTok ocasionalmente requiere el mismo tratamiento.
- Los proveedores de contenedor gratuitos suspenden el servicio en inactividad: el primer acceso puede tardar unos 30 segundos.
- En discos efímeros, un reinicio del contenedor elimina los ficheros pendientes; no hay almacenamiento persistente garantizado.
- La interfaz y los mensajes de error están únicamente en árabe, sin localización a otras lenguas documentada.
- Las plataformas de origen aplican cambios frecuentes en la extracción; la dependencia de `yt-dlp` implica que el proyecto puede romperse hasta que se actualice esa herramienta.
- La aplicación actúa como intermediario de descargas de contenido de terceros: es responsabilidad del operador cumplir los términos de servicio de cada plataforma y las normas de propiedad intelectual aplicables.
- El tope por defecto de 500 MB por fichero y de 3000 MB por carpeta puede rechazar vídeos largos o de alta resolución; son ajustables por variables de entorno, con el consiguiente coste en disco.
- Cero descargas y cero likes en el Hub: no existe evidencia pública de uso ni de mantenimiento más allá de la fecha de actualización registrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nazzel-app/nazzel
- Repositorio de `yt-dlp`: https://github.com/yt-dlp/yt-dlp
- Binario autónomo `yt-dlp` para Linux: https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp_linux
- `ffmpeg`: https://ffmpeg.org/
- Node.js: https://nodejs.org/
