# beatapi/Muse-Video-2-API

## Resumen

Muse Video 2 es un modelo generativo de video de Meta, de pesos cerrados y acceso comercial mediante API, orientado a generacion texto-a-video, imagen-a-video y video-a-video con soporte de multiples escenas y referencias multimodales. Este repositorio de Hugging Face no contiene pesos ni artefactos de entrenamiento: es una ficha de integracion mantenida por BeatAPI que documenta un endpoint REST y un servidor MCP remoto para consumir el modelo.

La propuesta de valor del repositorio es economica y operativa: expone el modelo a traves de `POST https://api.beatapi.io/v1/videos/tasks` y de un MCP remoto, con un precio de 0,01 USD por segundo de video generado y facturacion nula por video de referencia de entrada, frente a una tarifa de 0,00 USD/s en el caso de referencias. Ademas permite encadenar entre 1 y 10 escenas de 4 a 30 segundos, cosidas automaticamente en un unico MP4 a 720p, lo que lleva la duracion maxima a 300 segundos sin coste adicional de montaje.

Su relevancia actual deriva de los rankings ciegos publicados en diciembre de 2026: el modelo aparece en primera posicion en texto-a-video de Artificial Analysis con 1260 +/- 13 (6.090 votos) y en primera posicion de 52 en Arena.ai con 1595 Elo, lo que lo situa como referencia de calidad en generacion de video junto a PixVerse V7, HappyWan y Seedance 2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo se sirve como API propietaria; no se publican detalles de arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en terminos de video: hasta 300 s mediante 1-10 escenas de 4-30 s cada una) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | MIT (repositorio de integracion; el modelo subyacente es de pesos cerrados y se usa bajo los terminos comerciales del proveedor) |
| Formato de pesos | no disponible; el repositorio solo incluye `openapi_muse_video_2.json` y `mcp_config.json` |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de parametros, la composicion del dataset de entrenamiento ni el proceso de alineacion del modelo en la informacion disponible. La model card indica explicitamente que Muse Video 2 es un modelo comercial de pesos cerrados de Meta, sin checkpoints publicos en `.safetensors`, y que este repositorio no contiene pesos ni artefactos de entrenamiento.

Las innovaciones tecnicas documentadas pertenecen a la capa de integracion, no al modelo: soporte de hasta 20 referencias multimodales combinadas en un mismo trabajo (hasta 20 imagenes, 5 videos y 5 audios, con 50 MB maximos por archivo), referencias indexadas mediante `@Image1`, `@Video1` y `@Audio1`, uso de `keyframes` para control temporal, `audio_prompt` y conmutador `generate_audio` (incluye la opcion de desactivar la generacion de audio), y un campo `task_type` con los modos `edit` y `extend`. El endpoint aplica validacion previa a la facturacion con respuesta HTTP 400 sin coste y reembolso automatico en tareas fallidas.

## Capacidades

- Generacion de texto a video con resolucion de salida 720p y duracion configurable por escena de 4 a 30 segundos.
- Generacion de imagen a video y video a video, incluidas tareas de edicion (`edit`) y extension (`extend`) sobre material existente.
- Narracion multi-escena de hasta 300 segundos, con renderizado y cosido automatico de 1 a 10 escenas en un unico MP4.
- Control mediante referencias multimodales: hasta 20 referencias combinadas entre imagenes, videos y audios, con sintaxis de referencia explicita en el prompt.
- Control temporal mediante `keyframes` y control de audio mediante `audio_prompt` y `generate_audio`.
- Integracion con agentes: servidor MCP remoto en `https://beatapi.io/mcp` y OpenAPI 3.1 en el repositorio, lo que permite uso como herramienta (`agent-tools`) desde agentes que hablen MCP o REST.
- Soporte de facturacion por segundo de salida y validacion previa de peticiones invalidas sin cargo.
- Idiomas: no se documenta la capacidad de seguimiento de instrucciones por idioma, solo la lista de idiomas en las etiquetas (en, zh, ja, ko).

## Casos de uso

- Generacion de anuncios cortos en produccion: una sola llamada puede recorrer de 1 a 10 escenas y devolver un MP4 a 720p con tipografia de marca preservada, como muestran los ejemplos publicados (BRIGHTWATER Ad y Pip's Tea), lo que evita pipelines externos de montaje.
- Edicion y extension de material existente: el modo `edit`/`extend` del campo `task_type`, con facturacion de 0,00 USD/s por video de referencia, permite reelaborar planos ya producidos o alargar clips sin pagar por el material de entrada.
- Exploracion creativa guiada por referencias: el uso de `@Image1` a `@Image4` con composicion fija permite generar variaciones de una escena manteniendo personajes y atrezo, apropiado para animacion de continuidad y stop-motion.
- Prototipado de storyboards para cine o videojuego: la combinacion de `keyframes` con escenas de 4-30 s permite validar ritmo y encuadre antes de rodar o renderizar en 3D, con un coste lineal de 0,01 USD por segundo.
- Agentes autonomos de produccion de video: el servidor MCP remoto y el OpenAPI permiten que un agente planifique escenas, invoque el endpoint y maneje errores 400 de validacion sin coste antes de facturar.
- Generacion de video a partir de audio: la entrada de hasta 5 videos de referencia y 5 audios con `@Audio1` y `audio_prompt` sirve para sincronizar montajes con locucion o musica ya producidas.
- Contenido divulgativo y explicativos animados: los ejemplos publicados incluyen un explicativo a pantalla dividida de 20 s en cuatro etapas con etiquetas fijas, util para piezas didacticas cortas.

## Benchmarks y rendimiento

| Leaderboard (fecha de la instantanea) | Puesto y puntuacion de Muse Video 2 | Modelos proximos |
|---|---|---|
| Artificial Analysis Video Arena - Text-to-Video (2026-12-17) | #1 con 1260 +/- 13 (6.090 votos) | #2 PixVerse V7 (1209 +/- 13), #3 HappyWan (1197 +/- 14), #9 Seedance 2.5 (1151 +/- 11) |
| Artificial Analysis Video Arena - Image-to-Video (2026-12-17) | #3 con 1185 +/- 13 (6.324 votos) | #1 HappyWan (1186 +/- 16), #2 PixVerse V7 (1186 +/- 13), #4 Seedance 2.5 (1158 +/- 12) |
| Arena.ai Video Leaderboards (2026-12-16) | #1 de 52 con 1595 Elo | no disponible |

No se han publicado resultados de benchmarks cuantitativos de tareas academicas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible; las metricas anteriores proceden de evaluacion humana por comparacion ciega.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se consume exclusivamente como API alojada, no se distribuyen pesos que puedan ejecutarse localmente.
- GPU recomendadas: no aplica para el cliente. El cliente solo necesita conectividad HTTP o un cliente MCP; no se documentan requisitos de la infraestructura servidora.
- Ejecucion en GPU de consumo: no es posible en本地, ya que no hay checkpoints publicos.
- Opciones de despliegue: llamada REST a `POST https://api.beatapi.io/v1/videos/tasks` o cliente MCP contra `https://beatapi.io/mcp`; el repositorio entrega `openapi_muse_video_2.json` y `mcp_config.json` como contratos de integracion.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Restricciones de la peticion: hasta 20 referencias combinadas (20 imagenes, 5 videos, 5 audios) con 50 MB maximos por archivo; cada escena entre 4 y 30 segundos, y un maximo de 10 escenas por trabajo.

## Comparativa con modelos similares

| Modelo | Puesto en T2V (Artificial Analysis, 2026-12-17) | Puesto en I2V | Elo en Arena.ai | Precio de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse Video 2 | #1 (1260 +/- 13) | #3 (1185 +/- 13) | #1 de 52 (1595) | 0,01 USD/s de salida; 0,00 USD/s por video de referencia en BeatAPI | Repositorio MIT; modelo propietario | API REST y MCP; sin pesos |
| PixVerse V7 | #2 (1209 +/- 13) | #2 (1186 +/- 13) | no disponible | no disponible en la informacion | no disponible | via API |
| HappyWan | #3 (1197 +/- 14) | #1 (1186 +/- 16) | no disponible | no disponible en la informacion | no disponible | via API |
| Seedance 2.5 | #9 (1151 +/- 11) | #4 (1158 +/- 12) | no disponible | no disponible en la informacion | no disponible | via API |

La model card menciona comparativas propias frente a Seedance 2.6 y HappyWan en entradas de blog de BeatAPI, pero no se detallan sus cifras en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no permite inferencia local, ajuste fino ni auditoria del modelo. Cualquier uso depende de un tercero (BeatAPI) como intermediario comercial.
- Licencia: la etiqueta MIT cubre el contenido del repositorio de integracion (documentacion, OpenAPI y configuracion MCP), no los derechos de uso del modelo de Meta, que se rigen por los terminos comerciales del proveedor.
- Los precios y comparativas de coste (8x y 16x de ahorro frente a Meta Model API, Runware y fal.ai) son afirmaciones del propio vendedor no verificables de forma independiente con la informacion disponible.
- La puntuacion de Arena.ai aparece truncada en la model card: se conoce "#1 / 52 (1595 Elo)" y parte de "#1 / ..." sin completar; no debe asumirse el dato restante.
- Riesgo de alucinacion y fidelidad de contenido: no hay informacion publicada sobre tasas de fallo en coherencia temporal, anatomia, texto en escena o fidelidad a referencias.
- Idiomas: solo se declaran en, zh, ja, ko; no se documenta comportamiento en castellano. La calidad de seguimiento de prompts largos o en otros idiomas no esta verificada.
- Dependencia de un unico proveedor: el endpoint, los limites de 20 referencias y 300 s, y las condiciones de reembolso son politicas de BeatAPI que pueden cambiar sin aviso.
- Sesgos conocidos: no se han publicado analisis de sesgo para este modelo en la informacion disponible.
- Validacion: los errores HTTP 400 se indican como no facturables, pero no se detalla la lista completa de reglas de validacion en la informacion proporcionada; el conjunto de datos de contratos se referencia aparte.

## Enlaces

- Hugging Face: https://huggingface.co/beatapi/Muse-Video-2-API
- Landing page (ingles): https://beatapi.io/muse-video-2-api
- Landing page (chino): https://beatapi.io/zh/muse-video-2-api
- Landing page (japones): https://beatapi.io/ja/muse-video-2-api
- Landing page (coreano): https://beatapi.io/ko/muse-video-2-api
- Space interactivo (constructor de payloads, validador HTTP 400 y calculadora de ahorro): https://huggingface.co/spaces/beatapi/Muse-Video-2-API-Studio
- Dataset de contratos, reglas de validacion y benchmarks de precios: https://huggingface.co/datasets/beatapi/muse-video-2-api-benchmarks
- Dataset de ejemplos y recetas: https://huggingface.co/datasets/karmen-beatapi/muse-video-2-prompts
- Space Gradio MCP: https://huggingface.co/spaces/karmen-beatapi/muse-video-2-mcp
- Documentacion de la API REST: https://beatapi.io/docs/api-reference/video-api/muse-video-2
- Guia de integracion MCP: https://beatapi.io/docs/integrations/mcp
- Agent Skill: https://beatapi.io/SKILL.md
- Endpoint REST: https://api.beatapi.io/v1/videos/tasks
- Servidor MCP remoto: https://beatapi.io/mcp
- Blog: que es Muse Video 2: https://beatapi.io/blog/what-is-muse-video-2
- Blog: precios de la API: https://beatapi.io/blog/muse-video-2-api-pricing
- Blog: Muse Video 2 vs Seedance 2.6: https://beatapi.io/blog/muse-video-2-vs-seedance-2-6
- Blog: Muse Video 2 vs HappyWan: https://beatapi.io/blog/muse-video-2-vs-happywan
