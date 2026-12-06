# bmozikh56/Anime_Catcher

## Resumen

Anime_Catcher (publicado bajo el título "Anime Downloader Bot") es un repositorio de Hugging Face del usuario bmozikh56 que no contiene un modelo de inteligencia artificial, sino el código de un bot de Telegram para descargar episodios de anime. El Space está configurado con SDK Docker en el puerto 7860 y su función es buscar series, resolver listas de episodios en versión subtitulada o doblada, extraer el flujo HLS sin recodificar y entregar el vídeo por Telegram o Google Drive.

El sistema no emplea pesos neuronales ni inferencia: trabaja con el flujo H.264 original (x264), muxea la pista de subtítulos en inglés como pista blanda y elimina el ruido de tipografía (karaoke, dibujos vectoriales) de los ficheros WebVTT y ASS de origen. La entrega se hace por Telegram (con límite de 50 MB por fichero del bot, ampliable a 2 GB con `/login` o un servidor Bot API local) o por Google Drive (cuota gratuita de 15 GB con rotación automática de los ficheros creados por el propio bot).

Es relevante ahora únicamente como ejemplo de automatización de pipelines de descarga y muxeo con tolerancia a fallos (presupuesto de peticiones compartido, reanudación por segmento, failover entre catálogos y entre destinos), no como modelo de lenguaje. No se dispone de información sobre arquitectura neuronal, parámetros, contexto ni licencia, por lo que las secciones técnicas de esta ficha se limitan a reflejar lo declarado en la model card y a marcar como "no disponible" todo lo que no consta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es una aplicación Docker con bot de Telegram) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la card menciona subtítulos en inglés y episodios Sub/Dub, sin especificar idiomas del modelo) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene código y configuración de Docker, no pesos) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo ni proceso de entrenamiento. El repositorio describe una aplicación Python empaquetada como Space Docker (puerto 7860) que integra un bot de Telegram, un cliente de Google Drive, un descargador HLS con presupuesto de peticiones compartido (aproximadamente dos segmentos por segundo) y un muxer que conserva el vídeo H.264 original sin recodificar a HEVC.

Entre las decisiones técnicas destacadas de la card: parseo de WebVTT y ASS con eliminación de bloques de karaoke y coordenadas vectoriales; marcado de la pista de subtítulos como `default+forced`; reanudación de descargas a nivel de segmento conservando los ficheros en disco; cooldown por host de CDN; impersonación de TLS de Chrome cuando el HTTP simple es rechazado; failover entre dos catálogos (Anikoto y MKissa) y entre destinos (Telegram y Drive); y barrido de carpetas de trabajos obsoletos en el disco temporal de Render. No se documenta ningún uso de RLHF, DPO ni datos de entrenamiento.

## Capacidades

- Búsqueda de anime y resolución de listas de episodios en versión Sub y Dub.
- Descarga de flujos HLS sin recodificación, preservando el vídeo H.264 (x264) de origen.
- Muxeo de subtítulos en inglés como pista blanda, con limpieza de tipografía y karaoke.
- Entrega por Telegram (partes sin pérdida o fichero único de hasta 2 GB con `/login`) y por Google Drive.
- Rotación automática de espacio en Drive eliminando únicamente ficheros subidos por el propio bot.
- Failover automático entre destinos y entre catálogos ante fallos de subida o de resolución.
- Reintento con reanudación por segmento y gestión de retos anti-bot (WAF con nombre, no 403/429 simples).
- Comandos de administración: `/stats` para administradores, `/login` para vincular cuenta de Telegram, botón manual de reintento.
- Límites configurables: `MAX_CONCURRENT_DOWNLOADS` (por defecto 2) y `DAILY_LIMIT_PER_USER` (por defecto 15).

## Casos de uso

- Archivado personal de episodios en Google Drive: el bot resuelve el episodio, descarga el HLS y lo sube a la carpeta configurada en `GDRIVE_FOLDER_ID`, rotando los ficheros antiguos cuando se agota la cuota de 15 GB.
- Distribución a un grupo de Telegram: con `BOT_TOKEN` y, opcionalmente, `TG_API_ID`/`TG_API_HASH`, los episodios llegan como fichero único de hasta 2 GB o en partes completas sin pérdida.
- Despliegue autohospedado en Render: el servicio se mantiene despierto con un pinger externo que consulta `/healthz` cada 5 minutos, y la base de datos y la cola de actualizaciones de Telegram permiten reanudar trabajos tras un reinicio.
- Integración en un pipeline doméstico de muxeo: al conservar el H.264 original y añadir la pista de subtítulos como `default+forced`, el resultado se reproduce directamente en VLC y en muchas apps de TV y móvil sin configuración adicional.
- Gestión de cuotas y límites por usuario en un bot compartido: `DAILY_LIMIT_PER_USER` y `MAX_CONCURRENT_DOWNLOADS` permiten acotar el consumo de ancho de banda y de peticiones a la CDN de origen.
- Recuperación ante caídas de la CDN: el presupuesto compartido de peticiones, el cooldown por host y el failover entre catálogos permiten completar episodios cuando una de las fuentes empieza a rechazar peticiones sin cabeceras `Origin`/`X-Requested-With`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay modelo neuronal que cargar.
- GPU recomendadas: no aplica; la card no menciona requisitos de GPU.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: Space Docker en Hugging Face (puerto 7860), despliegue en Render, o ejecución local con `pip install -r requirements.txt`, `cp .env.example .env`, `python scripts/drive_auth.py` y `python main.py`.
- Almacenamiento: se requiere disco para los segmentos descargados (se conservan para reanudar), con barrido de carpetas obsoletas cuando el espacio es escaso.
- Latencia y throughput: no disponibles; la card solo indica un presupuesto de aproximadamente dos segmentos por segundo hacia la CDN de origen.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos o proyectos comparables de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no soporta tool calling ni agentes en el sentido habitual; evaluarlo como modelo de lenguaje carece de sentido.
- La licencia no está declarada, por lo que el uso comercial y la redistribución del código quedan sin marco legal explícito.
- El bot depende de fuentes de terceros (catálogos Anikoto y MKissa y sus CDN); la disponibilidad, la legalidad y los términos de uso de esas fuentes no se detallan en la card y son responsabilidad del operador.
- El límite de 50 MB por fichero del Bot API de Telegram obliga a enviar partes o a configurar `/login` o un servidor Bot API local para ficheros de hasta 2 GB.
- La cuota gratuita de Google Drive es de 15 GB y la rotación solo elimina ficheros creados por el bot; otros contenidos del usuario no se gestionan.
- El disco temporal de Render puede llenarse; la card indica que se barren carpetas obsoletas, pero no se garantiza un comportamiento libre de fallos bajo carga alta.
- No se documentan sesgos, riesgo de alucinación ni cobertura lingüística porque no hay componente generativo.
- La fecha de creación indicada (2026-12-06) es posterior a la de actualización (2026-12-06T10:07:50), lo que sugiere metadatos inconsistentes en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/bmozikh56/Anime_Catcher
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
