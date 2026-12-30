# Muapi/Google-Gemini-Media-API

## Resumen

Muapi/Google-Gemini-Media-API no es un modelo de pesos abiertos, sino una guía de integración para acceder a una API REST alojada de pago que expone varios modelos de generación multimedia de Google (Veo 3.1 para vídeo, Imagen 4 y Nano Banana 2 para imagen, Gemini 3.8 Flash TTS para voz y Lyria 3 para música). El repositorio lo mantiene Muapi, un servicio independiente que no pertenece a Google, y su licencia MIT cubre únicamente el código de ejemplo: no hay pesos, checkpoints ni artefactos de inferencia descargables.

La propuesta es relevante ahora porque unifica en una sola clave de API cinco capacidades multimedia distintas (texto a vídeo, texto a imagen, texto a audio, texto a voz y texto a música) con precios por petición que van desde 0,04 dólares por imagen hasta 2,50 dólares por vídeo de 8 segundos a 720p. Los modelos subyacentes son propietarios y sólo se consumen de forma remota.

La ficha documenta la API como si fuera un artefacto de software, dado que no existe información pública sobre la arquitectura de los modelos de Google que hay detrás: cualquier dato interno de parámetros, contexto o entrenamiento se marca como no disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos propietarios de Google accedidos vía API REST; el repositorio sólo publica la capa de integración) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible (la API define límites por campo, p. ej. 2000 caracteres de prompt en Lyria 3) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en (según la tarjeta del repositorio) |
| Licencia | MIT (cubre únicamente el código de ejemplo; los modelos subyacentes son propietarios de Google) |
| Formato de pesos | no aplica: el repositorio no contiene pesos; la salida se entrega como medios (MP4, JPG/PNG, MP3) |

## Arquitectura y entrenamiento

No hay información pública en la tarjeta sobre la arquitectura de los modelos de Google expuestos (Veo 3.1, Nano Banana 2 / Gemini 3.1 Flash Image, Imagen 4, Gemini 3.8 Flash TTS y Lyria 3), ni sobre volumen de datos, composición del dataset, metodologías de alineación (RLHF, DPO) o innovaciones técnicas concretas. Todo lo anterior debe considerarse no disponible a partir de la información proporcionada.

Lo que sí describe la documentación es la capa de integración: un servidor REST con base `https://api.muapi.ai/api/v1`, endpoints específicos por modalidad, autenticación mediante cabecera `x-api-key`, patrón asíncrono de envío y sondeo (`POST` devuelve un `request_id` que se consulta en `/predictions/REQUEST_ID/result`), un endpoint `estimate-cost` para consultar precio antes de lanzar lotes y un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte HTTP y bearer token para integrarlo en clientes como Claude o Cursor. El repositorio incluye `generate.py` (cliente Python de envío y sondeo), `mcp_config.json` y `openapi.json`.

## Capacidades

- Generación de vídeo a partir de texto con Veo 3.1 (`POST /veo3.1-text-to-video`): relaciones de aspecto 16:9 y 9:16, resoluciones 720p, 1080p y 4k, duración por defecto de 8 segundos; la descripción del endpoint menciona mayor realismo, audio más rico y control narrativo.
- Generación de imagen a partir de texto con Nano Banana 2 / Gemini 3.1 Flash Image (`POST /nano-banana-2`): salida hasta 4k, 15 relaciones de aspecto (de 1:1 a 21:9 y modo `Auto`), formatos JPG o PNG y opción `google_search` para enriquecer la generación con búsqueda.
- Generación de imagen fotorrealista con Imagen 4 (`POST /google-imagen4`): hasta 4 imágenes por petición, relaciones de aspecto 9:16, 16:9, 1:1, 4:3 y 3:4, resolución hasta 2k y marca de agua SynthID según la descripción del autor.
- Síntesis de voz multihablante con Gemini 3.8 Flash TTS (`POST /gemini-3-8-flash-tts`): control de voz, acento, estilo emocional y ritmo por hablante, con parámetros `speakers`, `dialogue_turns`, `scene`, `sample_context` y `temperature` (0 a 2).
- Generación de música con Lyria 3 (`POST /lyria-3`): clips de hasta 30 segundos a partir de un prompt de hasta 2000 caracteres, devueltos en MP3.
- Integración con agentes mediante MCP remoto (`https://api.muapi.ai/mcp`), lo que permite a un cliente compatible invocar los endpoints como herramientas.
- No se documentan capacidades de razonamiento, tool calling genérico, visión de entrada ni conversación multi-turno más allá de los campos de diálogo de la TTS.

## Casos de uso

- Generación de clips publicitarios cortos: el endpoint de Veo 3.1 permite producir vídeos de 8 segundos en 1080p o 4k a 3,25-3,70 dólares por petición, adecuado para banners animados y creatividades de redes sociales con relación 9:16.
- Prototipado de storyboards: con un coste de 0,04 dólares por imagen en Imagen 4 o 0,06-0,12 en Nano Banana 2, un equipo de preproducción puede iterar decenas de frames conceptuales antes de rodar.
- Creación de ilustraciones con coherencia de personaje: la descripción de Nano Banana 2 destaca la consistencia de personajes y las 15 relaciones de aspecto, útil para cómics, assets de videojuego o series de viñetas con el mismo protagonista.
- Locución multihablante para audiolibros y podcasts: el endpoint TTS acepta listas de hablantes y turnos de diálogo, de modo que un guion con varios personajes se convierte en MP3 en una sola llamada, con control de acento y estilo emocional por speaker.
- Jingles y música de fondo: Lyria 3 devuelve MP3 de hasta 30 segundos con prompts de hasta 2000 caracteres, suficiente para intros, loops o pistas de catálogo.
- Orquestación desde asistentes con MCP: al exponerse en `https://api.muapi.ai/mcp`, un agente en Claude o Cursor puede generar sobre la marcha una imagen, un vídeo o una locución dentro de un flujo de trabajo, por ejemplo para documentación técnica o demos interactivas.
- Control de costes en producción: el endpoint `estimate-cost` permite consultar el precio antes de lanzar un lote, útil en pipelines por lotes que generan cientos de assets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La documentación no incluye métricas de calidad (FID, CLIP score, MOS, etc.), ni tiempos de inferencia por petición, ni throughput del servicio. Sólo se detallan precios por petición y las opciones que los modifican.

## Requisitos de hardware

- VRAM para inferencia: no aplica en local. El repositorio no contiene pesos y la inferencia es remota sobre la API de Muapi.
- GPU recomendadas: no aplica; el cliente sólo necesita conectividad HTTPS.
- Cabe en GPU de consumo: no aplica, no hay ejecución local de los modelos.
- Opciones de despliegue: cliente HTTP propio (curl, Python mediante `generate.py`), servidor MCP remoto en `https://api.muapi.ai/mcp` para Claude y Cursor, y cualquier orquestador externo que consuma la especificación `openapi.json`.
- Latencia y throughput: no disponibles en la documentación; el patrón de sondeo con `request_id` sugiere procesamiento asíncrono, pero no se publican cifras de latencia ni de peticiones concurrentes.

## Comparativa con modelos similares

| Aspecto | Muapi/Google-Gemini-Media-API | API oficial de Google (Vertex AI / AI Studio) | Modelos abiertos de generación multimedia (p. ej. familias de difusión y vídeo open weight) |
|---|---|---|---|
| Naturaleza | API REST alojada de un tercero (Muapi) | API propietaria del fabricante | Pesos descargables |
| Pesos disponibles | No | No | Sí |
| Precio por petición | 0,04-3,70 USD según endpoint y resolución | No disponible en la información proporcionada | Coste de infraestructura propia |
| Licencia | MIT sólo para el código de ejemplo | Términos propietarios de Google | Variables según modelo |
| Cobertura de modalidades | Vídeo, imagen, TTS, música | no disponible | Habitualmente por modalidad y modelo separados |

No hay datos de rendimiento comparado en la información disponible; la comparativa se limita a aspectos de disponibilidad, licencia y modelo de precios.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es un modelo descargable ni ejecutable en local; toda generación depende de la disponibilidad y los términos del servicio de Muapi.
- Muapi es un servicio independiente y no la API oficial de Google; no hay garantía de paridad funcional, versiones ni disponibilidad a largo plazo frente a los endpoints de Google.
- La licencia MIT cubre únicamente el código de ejemplo; los modelos subyacentes son propietarios y su uso está sujeto a los términos de Muapi y, en última instancia, a las condiciones de Google y a la legislación aplicable.
- Los precios están sujetos a cambio y pueden aumentar con entradas adicionales como medios de referencia; hay que consultar `estimate-cost` antes de ejecutar lotes grandes.
- El etiquetado de idioma del repositorio es `en`; no se documenta soporte multilingüe del TTS ni de los modelos de generación visual, aunque el campo de voz insinúe acento configurable.
- Riesgo de alucinación y sesgo: no se publican evaluaciones de sesgo, filtros ni tasas de error de los modelos de Google expuestos, por lo que en producción conviene validar contenido y aplicar revisión humana.
- Sólo se describe la generación de vídeo en modalidad texto a vídeo; no se documentan entradas de imagen o vídeo para Veo 3.1.
- La duración de vídeo por defecto es 8 segundos y la música se limita a 30 segundos, lo que condiciona los casos de uso a piezas cortas.
- Los resultados de salida deben cumplir los términos de Muapi y la legislación aplicable, incluyendo marcas de agua como SynthID en Imagen 4 según la descripción del endpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Google-Gemini-Media-API
- Página del servicio en Muapi: https://muapi.ai/google-api
- Playground de Veo 3.1: https://muapi.ai/playground/veo3.1-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Google-Gemini-Media-API
- Base de la API REST: https://api.muapi.ai/api/v1
- Servidor MCP remoto (streamable HTTP, bearer token): https://api.muapi.ai/mcp
