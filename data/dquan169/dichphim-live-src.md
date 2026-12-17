# dquan169/dichphim-live-src

## Resumen

`dquan169/dichphim-live-src` no es un modelo de lenguaje, sino el código fuente de una aplicación web de traducción de vídeo y livestream en tiempo real llamada "Dịch Phim Live", desarrollada por Nguyễn Đình Quân. La aplicación genera subtítulos bilingües, separa la música de fondo mediante Demucs y sintetiza voces de narración (masculinas, femeninas y voces de IA) mientras el usuario reproduce contenido de plataformas como YouTube, Facebook, Bilibili, TikTok, Twitch o TED, entre más de 1.000 plataformas soportadas por `yt-dlp`.

El sistema se distribuye como aplicación Docker con backend en Python y frontend web, y delega la traducción en la API externa de Gemini (modelo configurable, por defecto `gemini-3.5-flash-lite`) con Whisper como respaldo gratuito. No contiene pesos de modelo, no publica arquitectura ni parámetros, y su licencia no está declarada en la información disponible.

Su relevancia radica en el caso de uso: traducción y doblaje en directo de contenido audiovisual multilingüe con control de mezcla de audio y cambio de voz en caliente, empaquetado para despliegue gratuito en Render o Koyeb.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo; es una aplicación web con backend Python y frontend JS) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en la ficha; la aplicación está orientada a traducción bilingüe (interfaz en vietnamita) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de código fuente, no de pesos) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una aplicación de software. El backend se organiza en módulos Python: `resolver.py` y `media.py` para captura y normalización de flujos de vídeo con `yt-dlp` y `ffmpeg`; `translator.py` para la traducción mediante la API de Gemini con rotación de modelos según el matiz emocional (`normal`, `calm`, `excited`, `angry`, `sad`, `whisper`, `narrator`) y Whisper como respaldo; `tts.py` y `pipeline.py` para síntesis de voz y orquestación del flujo; y `auth_store.py` para cuentas opcionales e historial de visualización. El frontend (`app.js`, `styles.css`) gestiona la reproducción, los subtítulos y los controles de mezcla de audio.

No hay información sobre datos de entrenamiento, proceso de ajuste (RLHF/DPO) ni innovaciones algorítmicas propias, porque el sistema no entrena modelos: orquesta modelos de terceros (Gemini, Whisper, Demucs) dentro de un pipeline de streaming.

## Capacidades

- Traducción en tiempo real de audio de vídeo y livestream a subtítulos bilingües.
- Separación de música de fondo mediante Demucs AI para aislar la voz.
- Síntesis de voz con 5 voces femeninas, 5 masculinas y 4 voces de IA especializadas (`AI Review Phim`, `AI Studio Nữ`, `AI Neural Đa vai`, `AI Kỹ thuật số`).
- Cambio de voz de narración en caliente sin interrumpir la reproducción.
- Mezcla independiente de volúmenes (0 %–150 %) para narración y audio original.
- Captura de flujos de más de 1.000 plataformas vía `yt-dlp`, con manejo de Referer y respaldo `yt-dlp | ffmpeg` frente a errores 403.
- Cuentas opcionales con historial de visualización persistente.
- Modo a pantalla completa con ocultación de controles.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso propias.

## Casos de uso

- Traducción de directos en plataformas de vídeo: el pipeline captura el flujo con `yt-dlp`, transcribe con Whisper o Gemini y muestra subtítulos bilingües sincronizados, útil para retransmisiones en idiomas distintos al del espectador.
- Doblaje automático de películas y vídeos bajo demanda: la síntesis de voz permite superponer una narración traducida mientras se mantiene el audio original atenuado al nivel deseado.
- Revisión de contenido con voz IA: las cuatro voces de IA especializadas (por ejemplo `AI Review Phim`) permiten generar narraciones con estilo de crítica o documental sin grabación humana.
- Accesibilidad lingüística en educación y formación: subtitulado en tiempo real de clases o charlas en TED y Archive.org para audiencias que no dominan el idioma original.
- Monitorización de contenido en redes sociales: seguimiento de directos en TikTok, Twitch o Bilibili con traducción simultánea para equipos de análisis de tendencias.
- Despliegue ligero en infraestructura gratuita: el `render.yaml` y la configuración para Koyeb permiten levantar el backend 24/7 con variables `GEMINI_API_KEY`, `DISABLE_DEMUCS=1` y `WHISPER_MODEL=tiny` en instancias gratuitas.
- Integración en flujos de archivo y catalogación: uso local con `./run.sh` en máquinas con al menos 2 GB de RAM para procesar vídeos con Demucs activado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; no se ejecutan pesos de modelo locales de forma obligatoria, ya que la traducción se delega en la API de Gemini.
- Memoria RAM: el README indica un mínimo de 2 GB para ejecución local con Demucs AI activado.
- GPU recomendadas: no disponibles; no se especifica aceleración por GPU.
- Despliegue: Docker (puerto 7860), con guías para Render (Blueprint `render.yaml`) y Koyeb (builder Dockerfile, instancia Free, health check `/api/health`).
- Variables de entorno relevantes: `GEMINI_API_KEY`, `GEMINI_MODEL` (por defecto `gemini-3.5-flash-lite`), `DISABLE_DEMUCS`, `WARMUP_WHISPER`, `WHISPER_MODEL` (por ejemplo `tiny`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje y no se han proporcionado alternativas comparables en la información.

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse como tal ni usarse como sustituto de un LLM.
- La licencia no está declarada, por lo que el uso comercial queda sin marco legal explícito.
- Depende de la API externa de Gemini y de una clave `GEMINI_API_KEY`; sin clave, la calidad de traducción recae en el respaldo Whisper.
- Las instancias gratuitas de Render pueden suspenderse por inactividad; el README sugiere un cron de ping cada 10 minutos.
- Demucs requiere más recursos y se desaconseja en planes gratuitos (`DISABLE_DEMUCS=1`).
- La interfaz y la documentación están en vietnamita, lo que puede dificultar su adopción fuera de ese idioma.
- Riesgo de errores de sincronización o de traducción en directos con audio deficiente; no se documentan métricas de calidad.
- No se especifican sesgos, límites de contexto ni cobertura de idiomas más allá de la orientación bilingüe declarada.

## Enlaces

- Hugging Face: https://huggingface.co/dquan169/dichphim-live-src
- Repositorio GitHub: https://github.com/dquan169/dichphim-live
- Aplicación web: https://dquan169-dichphim.static.hf.space
- Deploy en Render: https://render.com/deploy?repo=https://github.com/dquan169/dichphim-live
- Deploy en Koyeb: https://app.koyeb.com/deploy?type=git&repository=github.com/dquan169/dichphim-live&branch=main&builder=dockerfile&name=dichphim-live&ports=7860;http;/&env[GEMINI_MODEL]=gemini-3.5-flash-lite&env[DISABLE_DEMUCS]=1&env[WARMUP_WHISPER]=0&env[WHISPER_MODEL]=tiny
- Perfil del autor en Facebook: https://facebook.com/dquan169
