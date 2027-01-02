# beatapi/MAGI-2.5-API

## Resumen
MAGI-2.5 es un modelo de generacion de video 1080p a 25 fps desarrollado por Sand.ai y publicado el 28 de diciembre de 2026. Este repositorio de Hugging Face (beatapi/MAGI-2.5-API) no contiene pesos: es un paquete de documentacion de integracion, un subconjunto de OpenAPI 3.1 y configuraciones de MCP remoto para invocar el modelo alojado de Sand.ai a traves de la API REST de pago por uso de BeatAPI. La inferencia se realiza mediante `POST https://api.beatapi.io/v1/videos/tasks` o el servidor MCP remoto, con una tarifa plana de 1,20 USD por clip 1080p de entre 4 y 30 segundos.

El modelo genera clips con audio nativo sincronizado, admite remakes de video basados en prompt y direccion de escena con hasta 20 referencias multimodales (10 imagenes, 5 videos y 5 audios). Es relevante porque la tarifa plana elimina la penalizacion por duracion: un clip de 30 segundos cuesta 0,04 USD/s, frente a 2,31-2,76 USD en APIs de terceros con facturacion por segundo. MAGI-2.5 es un modelo comercial cerrado; los pesos abiertos de la generacion anterior (sand-ai/MAGI-2, 540p/720p, licencia comunitaria no comercial) son un modelo distinto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo cerrado; no se publica la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompts de hasta 15.000 caracteres segun la documentacion de la API) |
| Tipos de cuantizacion | no disponible (inferencia solo alojada, sin pesos publicos) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | MIT (el repositorio de documentacion; el modelo alojado en Sand.ai es comercial cerrado) |
| Formato de pesos | no disponible (no se distribuyen pesos; el repositorio solo contiene `openapi_magi_2_5.json` y `mcp_config.json`) |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura interna, el numero de parametros, los datos de entrenamiento ni el proceso de alineacion de MAGI-2.5. El autor lo describe como un modelo de generacion de video alojado y comercial de Sand.ai, sin pesos `.safetensors` publicos. La generacion anterior, sand-ai/MAGI-2, si tiene pesos abiertos (540p/720p) bajo una licencia comunitaria no comercial, pero es un modelo distinto y de menor resolucion.

Las innovaciones que si documenta la informacion disponible son de la capa de servicio: prompts de hasta 15.000 caracteres con direccion de activos mediante `@image1`, `@video1` y `@audio1`; hasta 20 referencias multimodales con recargo cero por video de referencia; validacion previa al cobro que devuelve HTTP 400 sin coste; reembolso automatico del 100 % en tareas fallidas; y URLs de MP4 disponibles durante al menos 72 horas.

## Capacidades
- Generacion de texto a video en 1080p y 25 fps, con duracion de 4 a 30 segundos.
- Generacion de imagen a video.
- Edicion y remake de video basados en prompt: convierte anime, bloques 3D o metraje real en remakes 1080p.
- Audio nativo sincronizado en una sola pasada: voz con lip-sync, efectos de sonido, ambiente y musica.
- Multi-referencia: hasta 10 imagenes, 5 videos (MP4/MOV) y 5 clips de audio (MP3/WAV) direccionables en el prompt.
- Direccion de escena multi-referencia con prompts largos (hasta 15.000 caracteres).
- Integracion mediante API REST con clave idempotente y sondeo de tareas cada 8 segundos.
- Integracion con agentes mediante MCP remoto (`https://beatapi.io/mcp`), etiquetado como `agent-tools`.
- Idiomas de los prompts: ingles, chino, japones y coreano.

## Casos de uso
- Publicidad de producto en 16:9: generar clips 1080p de 15-30 segundos con locucion y efectos ambientales en una sola llamada, aprovechando que la tarifa plana hace invariante el coste respecto a la duracion.
- Remake de metraje existente: subir un bloqueo 3D o un clip de anime como video de referencia y solicitar un remake fotorrealista 1080p con audio sincronizado.
- Direccion de escena con múltiples referencias: pasar 10 imagenes de personaje, producto y localizacion y dirigirlas por nombre (`@image1`...) para mantener coherencia visual en planos de hasta 30 segundos.
- Prototipado de guiones con dialogo: generar escenas conversacionales de 20 segundos con lip-sync y foley, utiles para previsualizacion antes de rodaje.
- Pipelines automatizados con agentes: exponer MAGI-2.5 a traves del servidor MCP remoto para que un agente genere clips bajo demanda; la validacion previa (HTTP 400 sin coste) y los reembolsos automaticos reducen el riesgo de coste en bucles automatizados.
- Generacion de clips cortos de baja resolucion para storyboard: aunque MAGI-2.5 no baja de 1080p, el ecosistema de la misma clave permite usar MAGI-2 a 0,08 USD/s para borradores de 4-10 segundos con keyframes fijos y sin audio.
- Creacion de contenido multilingue: prompts en en, zh, ja y ko para mercados asiaticos con audio sincronizado en el idioma del prompt.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La documentacion si incluye una comparativa de costes verificada el 29-30 de diciembre de 2026 (clip 1080p 16:9 con audio nativo, sin retakes):

| Canal | Acceso | 5 s | 15 s | 30 s |
|---|---|---:|---:|---:|
| BeatAPI | API y web en vivo | 1,20 USD | 1,20 USD | 1,20 USD |
| API por segundo (Loopling) | API en vivo | 0,39 USD | 1,16 USD | 2,31 USD |
| VidMuse Web (Pro 39 USD/mes) | Solo web | 0,39 USD | 1,17 USD | 2,34 USD |
| Higgsfield Web (Plus 59 USD/mes) | Solo web | 3,93 USD | 11,80 USD | 23,60 USD |

Con video de referencia, la API por segundo sube un 19,5 % hasta 2,76 USD por 30 segundos; BeatAPI no aplica recargo por video de referencia. No hay datos de calidad perceptual, FVD, consistencia temporal ni metricas de sincronizacion de audio en la informacion proporcionada.

## Requisitos de hardware
- No aplica para inferencia local: MAGI-2.5 no publica pesos y solo se ofrece como servicio alojado, por lo que no se requiere VRAM propia.
- Requisitos del lado cliente: cualquier maquina con acceso HTTPS; las peticiones se envían por `POST https://api.beatapi.io/v1/videos/tasks` y el resultado se recupera del sondeo de tareas.
- No cabe en GPU consumer ni profesional porque no hay checkpoint distribuido.
- Despliegue: cliente REST convencional o cliente MCP remoto; no hay soporte de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible. Solo se conoce el intervalo de sondeo recomendado de 8 segundos y que las URLs de MP4 se conservan al menos 72 horas.
- Para una variante ejecutable en local habria que recurrir a MAGI-2 (weights abiertos, 540p/720p, licencia comunitaria no comercial), no a MAGI-2.5.

## Comparativa con modelos similares

| Modelo | Proveedor | Resolucion | Duracion | Coste de referencia | Licencia de pesos | Disponibilidad |
|---|---|---|---|---|---|---|
| MAGI-2.5 API | Sand.ai via BeatAPI | 1080p, 25 fps | 4-30 s | 1,20 USD fijo por clip | sin pesos publicos (servicio comercial) | API REST y MCP en vivo |
| MAGI-2 API | Sand.ai via BeatAPI | 540p/720p | 4-10 s aprox. | 0,08 USD/s (0,40 USD por 5 s) | sand-ai/MAGI-2: pesos abiertos con licencia comunitaria no comercial | API en vivo y pesos abiertos |
| Seedance 2.6 | no disponible en la informacion | 1080p y 4K | 8 s | 3,88 USD por 8 s 1080p (6,25 USD en 4K) | no disponible | API en vivo |
| HappyWan | no disponible en la informacion | 1080p | hasta 45 s | 1,13 USD por 8 s 1080p | no disponible | API en vivo |
| Muse Video 2 | no disponible en la informacion | 720p | escenas de hasta 300 s | 0,01 USD/s (0,08 USD por 8 s) | no disponible | API en vivo |

La diferencia principal de MAGI-2.5 frente a sus alternativas es el coste fijo independiente de la duracion entre 4 y 30 segundos y la ausencia de recargo por video de referencia. Seedance 2.6 le supera en resolucion maxima (4K) y numero de referencias (50), y HappyWan en duracion continua (45 s).

## Limitaciones y advertencias
- MAGI-2.5 es un modelo cerrado y alojado: no hay pesos, no se puede auditar ni ajustar con fine-tuning y la inferencia depende del servicio de BeatAPI.
- El repositorio de Hugging Face no contiene el modelo: quien espere un checkpoint descargable encontrara unicamente documentacion de API y configuraciones de MCP.
- La licencia MIT del repositorio cubre la documentacion, no el modelo: el uso de MAGI-2.5 esta sujeto a las condiciones comerciales de Sand.ai y BeatAPI.
- Riesgo de alucinacion y artefactos visuales: la model card no documenta tasas de fallo, calidad ni evaluaciones de consistencia temporal o lip-sync; la fiabilidad real no esta verificada en la informacion disponible.
- Idiomas de prompt limitados a en, zh, ja y ko; no se declara soporte para castellano.
- Ventana maxima de 30 segundos continuos; no hay extension de clips documentada en MAGI-2.5 (HappyWan llega a 45 s).
- Los MP4 generados caducan a las 72 horas: es obligatorio copiarlos a almacenamiento propio.
- La tarifa plana solo resulta ventajosa a partir de aproximadamente 15 segundos; por debajo, la facturacion por segundo de otras APIs es mas barata (comparativa de costes publicada por el autor del repositorio).
- El modelo de la generacion anterior con pesos abiertos (sand-ai/MAGI-2) tiene licencia comunitaria no comercial: no es interchangeable ni equivalente a MAGI-2.5.
- La version del endpoint expuesta es `magi-2.5-beta`.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay validacion externa de terceros.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/beatapi/MAGI-2.5-API
- Acceso y precio de MAGI-2.5 API: https://beatapi.io/magi-2-5-api
- Referencia de la API: https://beatapi.io/docs/api-reference/video-api/magi-2-5-beta
- Ejemplos de prompts: https://beatapi.io/magi-2-5-prompts
- MAGI-2 API (companion, 0,08 USD/s): https://beatapi.io/magi-2-api
- Space de payload builder y validador: https://huggingface.co/spaces/beatapi/MAGI-2.5-API-Studio
- Dataset de contratos de peticion y precios: https://huggingface.co/datasets/beatapi/magi-2-5-api-benchmarks
- Endpoint REST: https://api.beatapi.io/v1/videos/tasks
- Servidor MCP remoto: https://beatapi.io/mcp
- Pesos abiertos de la generacion anterior (licencia no comercial): sand-ai/MAGI-2
