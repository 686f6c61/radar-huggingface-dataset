# beatapi/MAGI-2-API

## Resumen

MAGI-2 es un modelo de generación de vídeo desarrollado por Sand.ai, con 480.000 millones de parámetros totales y unos 28.000 millones activos, construido sobre un Transformer de flujo único (single-stream). Genera clips de 4 a 30 segundos en 1080p a 25 fps con audio nativo sincronizado (diálogo con lip-sync, efectos de sonido, ambiente y música) en una sola pasada, y admite entradas de texto a vídeo, imagen a vídeo y vídeo a vídeo con hasta 20 referencias multimodales.

El repositorio `beatapi/MAGI-2-API` no contiene pesos: es documentación de integración para consumir el modelo alojado mediante una API REST (`POST https://api.beatapi.io/v1/videos/tasks`) o un servidor MCP remoto, con facturación plana de 0,08 USD por segundo y sin recargo por imágenes, vídeos o audios de referencia.

Es relevante porque Sand.ai publicó los pesos abiertos el 28 de diciembre de 2026, pero la inferencia completa de 480.000 millones de parámetros exige unos 965 GB de pesos y el despliegue comercial requiere una licencia escrita de Sand.ai. La vía de API resuelve esa barrera de hardware para equipos que quieren evaluar generación de vídeo 1080p con audio sin infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flujo unico (single-stream) para generacion de video |
| Parametros totales | 480B (480.000 millones) |
| Parametros activos | ~28B (28.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | MIT (repositorio de API); el despliegue comercial de los pesos requiere licencia escrita de Sand.ai |
| Formato de pesos | no disponible (el repositorio no contiene pesos; la salida de la API es MP4) |

## Arquitectura y entrenamiento

MAGI-2 emplea una arquitectura Transformer de flujo único con 480.000 millones de parámetros totales y aproximadamente 28.000 millones activos, lo que indica un diseño con activación dispersa (tipo MoE) aunque la model card no detalla la configuración de expertos. El modelo genera fotogramas de vídeo a 25 fps y audio sincronizado en la misma pasada, sin una etapa posterior de doblaje. Un componente destacable es el escalador a 1080p con reinyección de referencias: durante el reescalado vuelve a leer las imágenes de referencia originales para mantener rostros, vestuario y detalles de escenario estables en tomas de 20 a 30 segundos con varios planos.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco describe innovaciones de decodificación especulativa ni de atención lineal.

## Capacidades

- Generación de texto a vídeo, imagen a vídeo y vídeo a vídeo en 1080p a 25 fps.
- Clips de 4 a 30 segundos (5 segundos por defecto).
- Seis relaciones de aspecto: 16:9, 9:16, 1:1, 4:3, 3:4 y 21:9.
- Audio nativo en la misma pasada: lip-sync de diálogo entre varios personajes, efectos de sonido, ambiente de sala y música.
- Entradas multimodales de referencia: hasta 20 referencias en total (10 imágenes, 5 vídeos y 5 audios de referencia), sin recargo.
- Escalado a 1080p con reinyección de referencias para coherencia de identidad y escenario.
- Interpolación de fotogramas mediante el parámetro de primer y último fotograma (`images[]`).
- Acceso programático vía API REST y Remote MCP, con herramientas para agentes.
- Soporte multilingüe de prompts en inglés, chino, japonés y coreano.
- Validación previa a la facturación: las peticiones inválidas devuelven HTTP 400 con coste 0 y las tareas asíncronas fallidas se reembolsan al 100 %.

## Casos de uso

- Publicidad y contenido de marca: generar clips de 8 a 30 segundos en 1080p con audio y música integrados a 0,64 USD cada 8 segundos, sin pasar por una cadena de generación de vídeo más doblaje ni sintetizar audio aparte.
- Continuidad de personaje en campañas seriadas: usando hasta 10 imágenes de referencia y la reinyección de referencias en el escalado a 1080p, se mantienen rostros y vestuario en tomas multi-plano de 20 a 30 segundos.
- Vídeo vertical para redes sociales: con la relación de aspecto 9:16 a 1080p, se producen piezas cortas de 4 a 8 segundos con diálogo sincronizado en inglés, chino, japonés o coreano.
- Prototipado de escenas para producción audiovisual: generar tomas de referencia con primer y último fotograma para validar movimiento de cámara y ritmo antes de rodar o animar.
- Doblaje y localización de diálogos: el lip-sync nativo permite regenerar una escena con diálogo en otro de los cuatro idiomas soportados sin una pasada de doblaje posterior.
- Integración en agentes y automatizaciones: mediante el servidor MCP remoto (`https://beatapi.io/mcp`), un agente puede invocar generación de vídeo como una herramienta más dentro de un flujo multi-paso, con validación HTTP 400 previa que evita costes por payloads mal formados.
- Generación de B-roll con audio ambiente: clips de 4 a 5 segundos (0,32 a 0,40 USD) con sonido de sala y efectos, aptos para rellenar montajes sin banco de recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El dataset asociado (`beatapi/magi-2-api-benchmarks`) contiene contratos JSON de petición, reglas de validación y precios, no métricas de calidad de vídeo.

## Requisitos de hardware

- Pesos completos: unos 965 GB para los 480.000 millones de parámetros en su precisión original; no cabe en GPU de consumo.
- Inferencia autoalojada: requiere un clúster multi-GPU de alta capacidad (no se especifican GPU concretas en la información disponible).
- GPU de consumo: no viable para el modelo completo; el acceso práctico es la API alojada.
- Despliegue: el modelo se consume vía REST (`POST https://api.beatapi.io/v1/videos/tasks`) o Remote MCP (`https://beatapi.io/mcp`); no se documentan opciones de vLLM, llama.cpp, Ollama ni TGI, ya que el repositorio no distribuye pesos.
- Latencia y throughput: no disponibles. La API es asíncrona y las URLs de los MP4 terminados permanecen disponibles al menos 72 horas.
- Coste de ejecución: 0,08 USD por segundo de vídeo generado (0,32 USD por 4 s, 0,64 USD por 8 s, 2,40 USD por 30 s), con recargo 0 por referencias y por audio.

## Comparativa con modelos similares

| Modelo | Resoluciones | Duracion | Limites de referencia | Recargo V2V | 8 s en 1080p | Encaje |
|---|---|---|---|---|---|---|
| MAGI-2 (`magi-2`) | 1080p (25 fps) | 4–30 s | 10 img + 5 vid + 5 aud | Ninguno (0 USD) | 0,64 USD | Tomas largas 1080p con multiples referencias y lip-sync a tarifa plana |
| Seedance 2.6 | 720p / 1080p / 4K | 4–30 s | 30 img + 10 vid + 10 aud | Tarifa V2V superior | 3,88 USD | Masterizacion 4K nativa, 50 referencias, `edit` y `extend` directos |
| HappyWan | 480p / 720p / 1080p | 4–45 s | 50 img + 10 vid + 10 aud | Solo segundos de salida | 1,13 USD | Tomas continuas de 45 s y borradores en 480p/720p |
| Kling 4.5 Preview | 480p borrador / 1080p | 4–45 s | 1–2 fotogramas | No disponible | 1,26 USD | Borrador 480p con movimiento bloqueado (0,049 USD/s) promovido a 1080p |

## Limitaciones y advertencias

- MAGI-2 solo genera en 1080p: no hay modo borrador en 480p o 720p, lo que encarece la iteración frente a modelos con resolución reducida.
- No edita ni extiende clips existentes de forma directa; para `edit` o `extend` hay que cambiar de modelo en la misma clave de API.
- La licencia MIT del repositorio cubre la documentación de integración, no los pesos: el uso comercial del modelo requiere licencia escrita de Sand.ai.
- El repositorio no contiene pesos ni artefactos de entrenamiento; no sirve para inferencia local.
- Solo se documentan idiomas de prompt en inglés, chino, japonés y coreano; no hay información sobre otros idiomas.
- No hay datos publicados de sesgos, tasas de alucinación visual ni métricas de fidelidad, por lo que la evaluación cualitativa queda a cargo del usuario.
- Las URLs de los MP4 generados permanecen disponibles al menos 72 horas: hay que descargarlas antes si se necesita conservarlas.
- El límite de 30 segundos por clip obliga a encadenar generaciones para piezas más largas, lo que puede introducir inconsistencias entre tomas.
- La información de precios está verificada a fecha de 2026-12-23 y puede variar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/MAGI-2-API
- Página de la API: https://beatapi.io/magi-2-api
- Prompts de MAGI-2: https://beatapi.io/magi-2-prompts
- Referencia de la API: https://beatapi.io/docs/api-reference/video-api/magi-2
- Documentación alternativa: https://magi2api.net/
- Space de estudio (constructor de payloads, validador y calculadora de coste): https://huggingface.co/spaces/beatapi/MAGI-2-API-Studio
- Dataset de benchmarks de API: https://huggingface.co/datasets/beatapi/magi-2-api-benchmarks
- Endpoint REST: https://api.beatapi.io/v1/videos/tasks
- Servidor MCP remoto: https://beatapi.io/mcp
- Showcase "Flower World" (WebM): https://cdn.beatapi.io/blog/what-is-magi-2/flower-world.webm
- Showcase "Five Art Styles" (WebM): https://cdn.beatapi.io/blog/what-is-magi-2/five-art-styles.webm
- Showcase "Jazz Bar" (WebM): https://cdn.beatapi.io/blog/what-is-magi-2/jazz-bar.webm
