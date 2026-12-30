# beatapi/HappyWan-API

## Resumen

HappyWan y HappyWan Prime son dos variantes comerciales de los modelos de generacion de video multimodal Wan 4.0 de Alibaba, orientadas a la produccion de clips de 4 a 45 segundos con audio sincronizado nativo, narracion multi-toma y edicion o extension de video existente. El repositorio de Hugging Face `beatapi/HappyWan-API` no contiene pesos del modelo, sino documentacion de integracion: un subconjunto OpenAPI 3.1 (`openapi_happywan.json`), configuraciones de cliente MCP remoto (`mcp_config.json`) y guias de consumo del endpoint REST asincrono `POST https://api.beatapi.io/v1/videos/tasks`, mantenido por BeatAPI.

La relevancia actual radica en que Wan 4.0 es un modelo de pesos cerrados al que solo se accede como servicio alojado, por lo que este repositorio funciona como capa de acceso programatico para agentes y pipelines. HappyWan (estandar) cubre iteracion de alto volumen y storyboards rapidos, mientras que HappyWan Prime apunta a continuidad de camara estricta, lip-sync de dialogo y fisica compleja. Las tarifas publicadas parten de 0,0353 USD/s en 480p, 0,0706 USD/s en 720p y 0,1412 USD/s en 1080p, con tier Prime mas caro y sin recargo adicional por audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de video multimodal de pesos cerrados, Wan 4.0 de Alibaba) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (duracion de clip: 4 a 45 s por generacion) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos; solo API alojada) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | MIT (repositorio de guias e integracion; el modelo subyacente es comercial y de pesos cerrados) |
| Formato de pesos | no disponible: sin checkpoints `.safetensors`; el repositorio incluye `openapi_happywan.json` y `mcp_config.json` |
| Resoluciones de salida | 480p, 720p, 1080p |
| Duracion de clip | 4 a 45 s |
| Audio | Audio nativo sincronizado: voz, SFX y musica sin coste adicional |
| Modalidades de entrada | texto a video, imagen a video, video a video, imagen de referencia, video de referencia, audio de referencia |
| Operaciones de edicion | `edit` y `extend` encadenados sobre material existente |
| Interfaz de acceso | REST asincrono (`POST /v1/videos/tasks`, `GET /v1/tasks/{id}`) y MCP remoto (`https://beatapi.io/mcp`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de parametros, los datos de entrenamiento ni el proceso de alineacion (RLHF, DPO u otros) de Wan 4.0. La model card confirma que se trata de modelos comerciales de pesos cerrados de Alibaba, sin checkpoints publicos.

Lo que si se documenta es la capa de integracion: un contrato REST asincrono compartido por ambos tiers (`happywan` y `happywan-prime`), con envio de tarea, sondeo de estado y devolucion de URL de video. El servicio incorpora validacion previa a la facturacion (las cargas invalidas devuelven HTTP 400 con coste cero) y reembolso automatico del 100 % en tareas fallidas o moderadas. Las URL de video generadas permanecen disponibles durante al menos 72 horas. Ademas, el repositorio ofrece un subconjunto OpenAPI 3.1 y configuraciones de cliente MCP remoto para invocacion desde agentes.

## Capacidades

- Generacion de video texto a video con audio nativo sincronizado (voz, efectos de sonido y musica) en una sola pasada.
- Generacion condicionada por imagen, video y pista de audio de referencia para consistencia multi-toma.
- Edicion y extension de clips existentes mediante las operaciones `edit` y `extend`.
- Duracion configurable de 4 a 45 segundos por generacion y resoluciones de hasta 1080p.
- Coherencia multi-toma y narrativa secuencial.
- Lip-sync de dialogo en el tier Prime.
- Integracion mediante API REST asincrona y MCP remoto, apta para herramientas de agente y function calling en flujos automatizados.
- Soporte de idiomas: ingles, chino, japones y coreano.
- Dos tiers de fidelidad con el mismo contrato de peticion: `happywan` (iteracion rapida) y `happywan-prime` (continuidad de camara, lip-sync y fisica compleja).

## Casos de uso

- Publicidad de producto a 1080p: generar anuncios finales de 8 a 30 segundos con HappyWan Prime usando imagenes de referencia del producto y audio de locucion, aprovechando el audio nativo sincronizado y la continuidad de camara del tier Prime.
- Prototipado de storyboards en alto volumen: emplear `happywan` en 480p o 720p para producir decenas de variantes cortas con coste por segundo de 0,0353 a 0,0706 USD, descartando las debiles antes de escalar a un render final.
- Creacion de contenido para redes sociales: clips de 4 a 15 segundos con dialogo y musica generados en una sola llamada, sin pipeline de audio independiente.
- Extension de material rodado: alargar planos existentes con la operacion `extend` para completar tomas cortas sin volver a rodar, manteniendo coherencia con el video de referencia.
- Edicion de video en produccion: aplicar `edit` sobre material ya generado o grabado para corregir planos concretos dentro de una secuencia multi-toma.
- Automatizacion con agentes: exponer la generacion de video como herramienta MCP remota en un agente que recibe una peticion en lenguaje natural, valida el presupuesto y lanza la tarea asincrona con seguimiento por polling.
- Localizacion audiovisual: generar variantes en ingles, chino, japones y coreano de un mismo anuncio, con dialogo sincronizado en cada idioma y referencias visuales compartidas.
- Generacion de material de formacion y simulacion: secuencias con fisica compleja (acciones, movimiento de objetos) delegando en `happywan-prime` cuando la precision fisica es requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de calidad, FVD, CLIP score, MOS ni comparativas numericas de rendimiento frente a otros modelos de generacion de video.

Los unicos datos cuantitativos disponibles son economicos y operativos:

| Elemento | happywan | happywan-prime |
|---|---|---|
| Coste 8 s 480p (BeatAPI) | 0,2824 USD (0,0353 USD/s) | 0,4232 USD (0,0529 USD/s) |
| Coste 8 s 720p (BeatAPI) | 0,5648 USD (0,0706 USD/s) | 0,8472 USD (0,1059 USD/s) |
| Coste 8 s 1080p (BeatAPI) | 1,1296 USD (0,1412 USD/s) | 1,6944 USD (0,2118 USD/s) |
| Lista oficial Alibaba 720p (8 s) | 0,8000 USD | 1,1200 USD |
| Ahorro frente a lista Alibaba | -29,4 % | -24,4 % (720p y 1080p) |

## Requisitos de hardware

- No se requiere hardware propio: el modelo es un servicio alojado de pesos cerrados y se invoca como API REST o MCP remoto.
- VRAM para inferencia local: no disponible; no existen pesos publicados ni opciones de cuantizacion.
- GPU recomendadas para despliegue propio: no aplica.
- Ejecucion en GPU de consumo: no aplica; la inferencia ocurre en la infraestructura del proveedor.
- Opciones de despliegue: cliente HTTP contra el endpoint asincrono, cliente MCP remoto en `https://beatapi.io/mcp`, o integracion via SDK generado a partir del contrato OpenAPI 3.1 incluido en el repositorio. No hay soporte de llama.cpp, Ollama, vLLM ni TGI al no distribuirse pesos.
- Latencia y throughput: no disponible. El flujo es asincrono (envio de tarea y sondeo de estado), pero la card no publica tiempos de generacion ni rendimiento bajo carga.

## Comparativa con modelos similares

| Modelo | Resolucion maxima | Duracion | Audio nativo | Coste por segundo | Licencia / disponibilidad |
|---|---|---|---|---|---|
| HappyWan (`happywan`) | 1080p | 4 a 45 s | Si, sin recargo | 0,0353 USD/s (480p) a 0,1412 USD/s (1080p) | API comercial, pesos cerrados |
| HappyWan Prime (`happywan-prime`) | 1080p | 4 a 45 s | Si, sin recargo | 0,0529 USD/s (480p) a 0,2118 USD/s (1080p) | API comercial, pesos cerrados |
| Muse Video 2 (`muse-video-2`) | no disponible | no disponible | no disponible | 720p a 0,01 USD/s (0,08 USD por clip de 8 s); video de entrada a 0 USD/s | API comercial en BeatAPI |
| Seedance 2.6 (`seedance-2.6`) | 4K nativo | no disponible | no disponible | no disponible | API comercial en BeatAPI |

Segun la documentacion de BeatAPI, Muse Video 2 es entre 7 y 8 veces mas barato en 720p por segundo y no factura el video de entrada, mientras que Seedance 2.6 soporta salida 4K nativa, fuera del alcance de HappyWan. HappyWan se posiciona, por tanto, en clips largos de hasta 45 s con audio sincronizado y condicionamiento multimodal amplio.

## Limitaciones y advertencias

- Este repositorio no contiene pesos del modelo: cualquier equipo que intente descargar checkpoints no encontrara archivos `.safetensors` ni artefactos de entrenamiento.
- El modelo subyacente es comercial y de pesos cerrados; la licencia MIT aplica a los archivos de integracion publicados en Hugging Face, no al uso del modelo Wan 4.0, que se rige por los terminos del servicio de Alibaba y del proveedor de API.
- Resolucion maxima de 1080p: no hay soporte de 4K nativo, lo que descarta flujos de mastering de alta gama.
- Dependencia de un proveedor: el acceso pasa por BeatAPI y por los terminos de Alibaba, con posible sujecion a moderacion de contenido; las tareas moderadas se reembolsan, pero no se generan.
- Retencion limitada: las URL de los videos generados caducan a partir de las 72 horas, por lo que es obligatorio almacenar el material en infraestructura propia.
- Costes no triviales en produccion: un minuto de video a 1080p con HappyWan Prime supone mas de 12 USD, y el ahorro frente a la lista oficial depende de las tarifas verificadas el 23 de diciembre de 2026.
- Idiomas documentados: ingles, chino, japones y coreano. No se indica soporte de espanol en la informacion disponible.
- No se publican arquitectura, parametros, datos de entrenamiento, benchmarks, latencias ni throughput, lo que impide evaluar el rendimiento tecnico de forma independiente.
- No se documentan sesgos, tasas de alucinacion visual ni evaluacion de seguridad del contenido generado.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/beatapi/HappyWan-API
- Landing y playground web: https://beatapi.io/happywan-api
- Landing en chino: https://beatapi.io/zh/happywan-api
- Landing en japones: https://beatapi.io/ja/happywan-api
- Landing en coreano: https://beatapi.io/ko/happywan-api
- Space interactivo (Prompt, Cost y MCP Studio): https://huggingface.co/spaces/beatapi/HappyWan-API-MCP-Studio
- Space MCP Server: https://huggingface.co/spaces/beatapi/HappyWan-MCP-Server
- Dataset de casos y prompts: https://huggingface.co/datasets/beatapi/happywan-prompts
- Galeria de ejemplos: https://beatapi.io/happywan-prompts
- Documentacion de la API REST: https://beatapi.io/docs/api-reference/video-api/happywan
- Guia de integracion MCP: https://beatapi.io/docs/integrations/mcp
- Agent Skill: https://beatapi.io/SKILL.md
- Blog: que es HappyWan: https://beatapi.io/blog/what-is-happywan
- Blog: precios de HappyWan API: https://beatapi.io/blog/happywan-api-pricing
- Blog: HappyWan frente a Seedance 2.5: https://beatapi.io/blog/happywan-vs-seedance-2-5
- Modelo comparativo Muse Video 2: https://beatapi.io/muse-video-2-api
- Modelo comparativo Seedance 2.6: https://beatapi.io/seedance-2.6-api
- Endpoint de generacion: `POST https://api.beatapi.io/v1/videos/tasks`
- Endpoint de estado: `GET https://api.beatapi.io/v1/tasks/{id}`
- MCP remoto: https://beatapi.io/mcp
