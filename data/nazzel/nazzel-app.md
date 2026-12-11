# nazzel/nazzel-app

## Resumen

El repositorio `nazzel/nazzel-app` no contiene un modelo de inteligencia artificial, sino una aplicación web de descarga de vídeos. Se trata de un proyecto de software publicado en Hugging Face bajo el identificador de autor `nazzel`, con fecha de creación del 11 de diciembre de 2026 y cero descargas y cero likes en el momento de la consulta. La model card describe una interfaz web en árabe con dirección de texto RTL que permite al usuario pegar un enlace de TikTok, Instagram, Facebook o Threads y obtener el vídeo con la calidad seleccionada.

La aplicación está construida con HTML, CSS y JavaScript sin framework en el frontend, y con un servidor Node.js sin dependencias externas en el backend. La descarga efectiva la realizan las herramientas de línea de comandos `yt-dlp` y `ffmpeg`, que deben estar instaladas en el servidor. No hay pesos, arquitectura de red neuronal ni proceso de entrenamiento asociado al repositorio.

Por tanto, esta ficha no puede documentar un modelo de IA: los campos de arquitectura, parámetros, contexto, cuantización, idiomas y licencia no están disponibles porque no existen en la información proporcionada. Se detallan a continuación los datos técnicos de la aplicación tal como aparecen en la model card, junto con las advertencias pertinentes sobre su naturaleza y sus limitaciones legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; aplicación web Node.js sin framework) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (interfaz en árabe con RTL; el resto de la ficha no lo especifica) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene código de aplicación, no pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni un proceso de entrenamiento. La model card describe una aplicación de tres capas: un frontend estático en HTML, CSS y JavaScript sin framework; un servidor Node.js (`server.js`) sin paquetes externos; y una capa de descarga que invoca `yt-dlp` y `ffmpeg` como procesos del sistema. El servidor detecta la disponibilidad de `curl_cffi` mediante `yt-dlp --list-impersonate-targets` y, si está presente, activa la suplantación de navegador con `--impersonate chrome` para evitar los bloqueos de TikTok.

La aplicación expone una API HTTP con endpoints para obtener metadatos del vídeo (`POST /api/info`), encolar una descarga (`POST /api/job`), consultar el estado y progreso (`GET /api/job/:id`), descargar el archivo resultante (`GET /api/file/:id`) y comprobar la salud del servicio (`GET /api/health`). Los enlaces están restringidos a los dominios de TikTok, Instagram, Facebook y Threads, y los archivos temporales se eliminan automáticamente a los 45 minutos. La configuración se gestiona mediante variables de entorno como `PORT`, `YTDLP_BIN`, `FFMPEG_DIR`, `YTDLP_COOKIES`, `YTDLP_PROXY`, `MAX_CONCURRENT` (por defecto 2), `MAX_FILESIZE` (por defecto 600 MB) y `WORK_DIR`.

## Capacidades

- Descarga de vídeos de TikTok, Instagram, Facebook y Threads a partir de una URL pública.
- Obtención de metadatos del vídeo: título, miniatura, duración y calidades disponibles.
- Selección de calidad de descarga entre `best`, `1080`, `720`, `480` y `audio`.
- Seguimiento del estado y del porcentaje de progreso de cada trabajo de descarga mediante un identificador de job.
- Suplantación de navegador opcional mediante `curl_cffi` para sortear las comprobaciones anti-bot de TikTok e Instagram.
- Soporte de cookies de cuenta (`YTDLP_COOKIES` o `YTDLP_COOKIES_FROM_BROWSER`) para contenido privado o restringido de Instagram y Facebook.
- Soporte de proxy (`YTDLP_PROXY`) para evitar bloqueos por dirección IP del servidor.
- Interfaz de usuario en árabe con dirección de texto RTL.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües propias de un modelo de lenguaje.

## Casos de uso

- Descarga de vídeos propios de TikTok para archivo personal: el usuario pega la URL pública, elige la calidad y obtiene el archivo, útil para conservar contenido propio antes de que la plataforma lo elimine.
- Extracción de audio de un vídeo de Instagram o Facebook: seleccionando la calidad `audio`, la aplicación devuelve solo la pista de sonido, apropiado para transcripción posterior o para reutilización en un pódcast.
- Obtención de metadatos para catalogación: el endpoint `POST /api/info` devuelve título, miniatura y duración, lo que permite construir un índice de contenidos sin descargar el vídeo completo.
- Integración en un flujo de investigación de medios sociales: el endpoint `POST /api/job` con sondeo de `GET /api/job/:id` permite automatizar la recogida de muestras públicas para análisis de discurso o verificación de hechos.
- Despliegue de un servicio interno de descarga en un VPS: al no tener dependencias npm, basta con instalar `yt-dlp`, `ffmpeg` y, opcionalmente, `curl_cffi`, y arrancar con `node server.js`, lo que simplifica el mantenimiento.
- Verificación de disponibilidad de contenido: el endpoint `GET /api/health` y la comprobación de metadatos permiten monitorizar si un vídeo público sigue accesible desde una IP concreta, útil para equipos de monitorización de marca.
- No es adecuado para generación de texto, análisis semántico del contenido, transcripción, resumen ni ninguna tarea de IA, ya que no incorpora ningún modelo de lenguaje ni de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: la carga de trabajo es E/S de red y transcodificación de vídeo, no inferencia de redes neuronales.
- CPU: cualquier VPS con Node 18 o superior; el cuello de botella será `ffmpeg` durante la remuxación o transcodificación.
- RAM: no especificada en la model card; depende del tamaño de los archivos y del número de descargas concurrentes (`MAX_CONCURRENT`, por defecto 2).
- Almacenamiento: se necesita espacio temporal en `WORK_DIR` para los archivos en curso; el límite por archivo es de 600 MB por defecto (`MAX_FILESIZE`) y los archivos se borran a los 45 minutos.
- Software obligatorio en el servidor: Node 18+, `yt-dlp` (versión reciente, actualizable con `yt-dlp -U`) y `ffmpeg`.
- Software opcional: `curl_cffi` en versión `>=0.10,<0.17` para la suplantación de navegador en TikTok e Instagram.
- Despliegue: cualquier VPS o plataforma tipo Render, Railway o Fly.io; el build es `npm install` (sin dependencias reales) y el arranque es `node server.js`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA y no se han proporcionado alternativas comparables en la información consultada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no debe evaluarse como tal ni citarse en comparativas de modelos de lenguaje.
- Licencia no declarada: la ausencia de licencia impide conocer si se permite el uso comercial, la modificación o la redistribución del código; es un riesgo jurídico relevante para producción.
- Riesgo legal y de términos de servicio: la descarga de vídeos de TikTok, Instagram, Facebook y Threads puede infringir los términos de uso de esas plataformas y los derechos de autor del contenido; la model card traslada la responsabilidad al usuario.
- Bloqueos por IP: TikTok puede rechazar peticiones repetidas desde la IP del servidor con el mensaje "IP address is blocked"; se recomienda mantener `MAX_CONCURRENT` bajo o usar `YTDLP_PROXY`.
- Contenido privado: Instagram y Facebook requieren cookies de cuenta (`YTDLP_COOKIES` o `YTDLP_COOKIES_FROM_BROWSER`) para vídeos de cuentas privadas o contenido restringido.
- Fragilidad ante cambios de las plataformas: el funcionamiento depende de que `yt-dlp` esté actualizado, ya que las plataformas modifican sus páginas con frecuencia; hay que ejecutar `yt-dlp -U` de forma periódica.
- Dependencia de `curl_cffi`: sin la versión adecuada (`>=0.10,<0.17`) la suplantación de navegador falla y TikTok rechaza las peticiones.
- Sin autenticación ni control de acceso descritos: la API no menciona mecanismos de autenticación, lo que supone un riesgo si se expone públicamente.
- Sin datos de rendimiento, escalabilidad ni pruebas de carga en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nazzel/nazzel-app
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
