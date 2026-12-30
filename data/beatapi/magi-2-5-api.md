# beatapi/MAGI-2.5-API

## Resumen

MAGI-2.5 es un modelo de generacion de video de Sand.ai anunciado como sucesor de MAGI-2, un modelo de 480B parametros publicado el 28 de diciembre de 2026. La propuesta de MAGI-2.5 combina generacion de video a 1080p y 25 fps con duraciones de 4 a 30 segundos, audio nativo sincronizado y nuevas capacidades de edicion de video en lenguaje natural, extension de clips y direccion multi-referencia ampliada.

El repositorio `beatapi/MAGI-2.5-API` no contiene pesos del modelo: es un artefacto de integracion mantenido por BeatAPI (un proveedor de API de terceros) que documenta el estado de lanzamiento, un subconjunto de OpenAPI 3.1 y configuraciones de MCP remoto sobre el contrato compartido `POST /v1/videos/tasks`. La release de MAGI-2.5 se anuncia como modelo alojado de pesos cerrados, sin pesos publicos, y su API publica aun no esta disponible ("coming soon", anunciado el 29 de diciembre de 2026).

Para desarrolladores, la relevancia practica es limitada a corto plazo: el modelo no es ejecutable en local ni tiene endpoint activo. El repositorio sirve como referencia de especificaciones y como guia de migracion desde `magi-2`, que si esta operativo en BeatAPI a 0,08 USD por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion de video generativa; detalles no publicados) |
| Parametros totales | No disponible para MAGI-2.5 (el predecesor MAGI-2 tiene 480B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos publicos) |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja), coreano (ko) |
| Licencia | MIT (etiqueta del repositorio de integracion; el modelo en si es propietario y de pesos cerrados) |
| Formato de pesos | No disponible: no se publican pesos (sin `.safetensors`); solo especificaciones OpenAPI y configuracion MCP |
| Resolucion y frame rate | 1080p · 25 fps |
| Duracion de clip | 4–30 segundos |
| Relaciones de aspecto | 16:9, 9:16, 1:1, 4:3, 3:4, 21:9 |
| Audio nativo | Si, opcional (voz con lip-sync, SFX, ambiente y musica) |
| Pipeline Hugging Face | text-to-video |
| Inference en HF | No (`inference: false`) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, numero de parametros, datos de entrenamiento ni tecnicas de post-entrenamiento (RLHF, DPO u otras) para MAGI-2.5. La unica referencia cuantitativa es la del predecesor: MAGI-2, un modelo de 480B parametros publicado con pesos abiertos el 28 de diciembre de 2026 (~965 GB). El anuncio de MAGI-2.5 indica que es un modelo alojado de pesos cerrados, sin publicacion de pesos ni artefactos de entrenamiento.

Las innovaciones declaradas en la model card son de producto mas que de arquitectura: edicion de video guiada por texto sobre metraje existente, extension de clips hacia delante, direccion multi-referencia ampliada (MAGI-2 admite hasta 10 imagenes, 5 videos y 5 audios de referencia) y mejora en la actuacion facial en planos cortos de dialogo. No hay informacion sobre mecanismos como atencion lineal, decodificacion especulativa o arquitectura hibrida.

## Capacidades

- Text-to-video a 1080p y 25 fps con duraciones de 4 a 30 segundos.
- Image-to-video y uso de hasta multiples referencias (imagenes, videos y audio) para dirigir la escena.
- Generacion de audio nativo sincronizado: dialogo con lip-sync, efectos de sonido, ambiente y musica.
- Edicion de video en lenguaje natural sobre metraje existente (capacidad nueva frente a MAGI-2).
- Extension de clips de video hacia delante (capacidad nueva frente a MAGI-2).
- Seis relaciones de aspecto, incluida 21:9.
- Actuacion facial mejorada en planos cortos con dialogo.
- Integracion via API REST (`POST /v1/videos/tasks` y `GET /v1/tasks/{task_id}`) con `Idempotency-Key` y retencion de tareas de al menos 72 horas.
- Soporte de MCP remoto alojado (`https://beatapi.io/mcp`) para uso como herramienta de agente.
- Idiomas en prompts: ingles, chino, japones y coreano.

## Casos de uso

- Publicidad y contenido de marca: generacion de clips de 4 a 30 segundos en 1080p con audio nativo para piezas de redes sociales en 16:9, 9:16 o 1:1 sin postproduccion de sonido. Apropiado por la sincronizacion de dialogo y SFX; condicionado a que la API este disponible.
- Edicion de metraje existente: modificaciones guiadas por texto sobre clips ya generados o grabados (cambio de vestuario, ambiente o accion), evitando regenerar el plano completo. Es la capacidad diferencial frente a MAGI-2, util en flujos de revision iterativa.
- Extension de planos: alargar clips cortos hacia delante para cubrir necesidades de montaje sin cortes adicionales, por ejemplo en secuencias continuas de 30 segundos.
- Prototipado de guiones y storyboards animados: generar planos de referencia con actuacion facial y dialogo para validar escenas antes de rodaje o de produccion final.
- Doblaje y localizacion audiovisual: con prompts en ingles, chino, japones y coreano y audio nativo con lip-sync, generar variantes de un plano con dialogo en distintos idiomas.
- Agentes autonomos de creacion de video: integracion via MCP remoto para que un agente construya secuencias multi-plano encadenando tareas de generacion, edicion y extension sobre el contrato REST.
- Escenas con multiples referencias: composicion de escenas que requieren coherencia de personaje, vestuario o ambiente a partir de hasta 10 imagenes, 5 videos y 5 audios de referencia (limites de MAGI-2; los de MAGI-2.5 se describen solo como "ampliados").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El dataset `beatapi/magi-2-5-api-benchmarks` se describe como plantillas de matriz de capacidades y benchmarks, no como resultados medidos. Tampoco hay datos de latencia o throughput publicados.

## Requisitos de hardware

- Inferencia local: no disponible. MAGI-2.5 es un modelo alojado de pesos cerrados y no se publican pesos, por lo que no se puede ejecutar en GPU propia.
- Para referencia, el predecesor MAGI-2 con pesos abiertos ocupa aproximadamente 965 GB, lo que descarta su despliegue en GPU de consumo y exige infraestructura multi-GPU de clase centro de datos.
- GPU recomendadas: no aplica para MAGI-2.5; el acceso es exclusivamente via API de terceros (BeatAPI u otros proveedores que lo ofrezcan al abrirse).
- Opciones de despliegue: API REST (`https://api.beatapi.io/v1/videos/tasks`) y MCP remoto (`https://beatapi.io/mcp`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI al no existir pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Resolucion | Duracion | Edicion / extension | Precio 8s 1080p (BeatAPI) | Pesos / licencia | Estado |
|---|---|---|---|---|---|---|
| MAGI-2.5 | 1080p, 25 fps | 4–30 s | Si (edicion y extension) | No publicado | Cerrados, propietario | Anunciado, sin API |
| MAGI-2 | 1080p, 25 fps | 4–30 s | No | 0,64 USD (0,08 USD/s) | Abiertos (~965 GB), licencia comercial escrita de Sand.ai | Operativo |
| Seedance 2.6 | 720p / 1080p / 4K | 4–30 s | Si | 3,88 USD | No disponible | Operativo |
| HappyWan | 480p / 720p / 1080p | 4–45 s | No | 1,13 USD | No disponible | Operativo |
| Kling 4.5 Preview | 480p draft / 1080p | 4–45 s | No | 1,26 USD | No disponible | Operativo |
| Muse Video 2 | 720p, 24 fps | 4–30 s (escenas de 300 s) | No | 0,08 USD (720p) | No disponible | Operativo |

## Limitaciones y advertencias

- El modelo no esta disponible: la model card lo marca como "coming soon"; no hay endpoint publico ni identificador de modelo (`model`) ni tarifa por segundo publicados.
- No existen pesos publicos: es un modelo propietario alojado. La licencia MIT del repositorio aplica al material de integracion (OpenAPI, configuracion MCP), no al modelo.
- Riesgo de confusion con el predecesor: MAGI-2 tiene pesos abiertos bajo licencia propia de Sand.ai que exige autorizacion escrita para uso comercial; la etiqueta MIT de este repositorio no se extiende a MAGI-2.
- El repositorio pertenece a un tercero (BeatAPI), no a Sand.ai; las especificaciones son una recopilacion del proveedor y no documentacion oficial del fabricante.
- Sin datos de arquitectura, entrenamiento, sesgos ni tasas de alucinacion publicados; no se puede evaluar calidad objetiva hasta que existan resultados independientes.
- Evaluacion limitada a cuatro idiomas (en, zh, ja, ko) en los prompts; el comportamiento con otros idiomas no esta documentado.
- El repositorio declara explicitamente que no enruta silenciosamente peticiones de MAGI-2.5 a `magi-2`, pero cualquier integracion construida hoy depende de la configuracion `MAGI_MODEL` y de la apertura efectiva del servicio.
- Cualquier cifra de precio o disponibilidad de terceros debe verificarse en el momento de la integracion.

## Enlaces

- Repositorio HF: https://huggingface.co/beatapi/MAGI-2.5-API
- MAGI-2.5 API (estado y especificaciones): https://beatapi.io/magi-2-5-api
- MAGI-2.5 Prompts: https://beatapi.io/magi-2-5-prompts
- MAGI-2 API: https://beatapi.io/magi-2-api
- Referencia de la API de MAGI-2: https://beatapi.io/docs/api-reference/video-api/magi-2
- Demo interactiva (Space): https://huggingface.co/spaces/beatapi/MAGI-2.5-API-Studio
- Dataset de plantillas de benchmarks: https://huggingface.co/datasets/beatapi/magi-2-5-api-benchmarks
- Endpoint MCP remoto: https://beatapi.io/mcp
