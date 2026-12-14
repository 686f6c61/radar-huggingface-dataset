# beatapi/Midjourney-API

## Resumen

Midjourney-API (beatapi/Midjourney-API) no es un modelo de IA con pesos publicados, sino un repositorio de integracion mantenido por BeatAPI que documenta y empaqueta el acceso programatico a Midjourney V9 (`mj-v9`) y Midjourney V8.2 (`mj-v8.2`) a traves de un endpoint REST unificado (`POST https://api.beatapi.io/v1/images/tasks`) y de un servidor MCP remoto (`https://beatapi.io/mcp`). El repositorio contiene guias de integracion verificadas, un subconjunto de especificacion OpenAPI 3.1 (`openapi_midjourney.json`) y configuraciones de cliente MCP (`mcp_config.json`), pero no incluye pesos, artefactos de entrenamiento ni checkpoints.

El problema que resuelve es la ausencia de una API REST oficial de Midjourney: la plataforma solo ofrece acceso via Discord, lo que complica la automatizacion, el control de costes y la integracion en pipelines de produccion o en agentes de codigo. BeatAPI ofrece una capa de pago por uso, sin cuota mensual minima, sin necesidad de cuenta personal de Discord o Midjourney, con validacion previa al cobro (HTTP 400 con coste 0) y reembolsos automaticos en tareas fallidas o moderadas.

Es relevante ahora porque la generacion de imagenes mediante agentes (tool calling, MCP) se ha convertido en un caso de uso comun en entornos de desarrollo, y este repositorio proporciona los contratos legibles por maquina necesarios para integrar Midjourney en flujos automatizados. No obstante, conviene subrayar que no se trata de un modelo open source: la licencia MIT aplica al contenido del repositorio (documentacion y contratos), no a los pesos de Midjourney, que no son publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario de Midjourney; el repositorio solo documenta la API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, ja, ko (segun la model card) |
| Licencia | MIT (aplica al contenido del repositorio; los pesos de Midjourney no son publicos) |
| Formato de pesos | no disponible (el repositorio no contiene pesos; incluye OpenAPI 3.1 JSON y configuracion MCP) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna de Midjourney V9 o V8.2, ya que Midjourney no publica pesos ni detalles de entrenamiento. El repositorio beatapi/Midjourney-API es una capa de integracion, no un modelo: su "arquitectura" consiste en un endpoint REST (`POST /v1/images/tasks`), un sistema de polling de tareas (`GET /v1/tasks/{id}`), webhooks firmados (`POST /v1/webhooks`) y un servidor MCP remoto alojado en `https://beatapi.io/mcp`.

La innovacion tecnica destacable del repositorio es la validacion previa al cobro: las peticiones mal formadas (por ejemplo, incluir el flag `--v` en el prompt, que BeatAPI rechaza porque la version se selecciona mediante el campo `model`) devuelven HTTP 400 con coste 0. Tambien ofrece idempotencia mediante la cabecera `Idempotency-Key` durante 24 horas para evitar cobros duplicados en reintentos de red, y reembolsos automaticos en tareas fallidas o moderadas. El modo `quality: "4k"` genera una unica imagen de aproximadamente 6K en el lado largo (por ejemplo, 5824 x 3264 en 16:9) con un coste de 0,10 USD por llamada y un tiempo de unos 3 minutos.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con los modelos `mj-v9` y `mj-v8.2`.
- Generacion de imagenes a partir de imagenes (image-to-image), incluyendo acciones de seguimiento como `variation` y `blend`.
- Control de aspect ratio (por ejemplo, 16:9, 3:4) y de calidad (`standard`, `hd`, `4k`).
- Soporte de parametros de estilo de Midjourney (por ejemplo, `--s 250`), aunque el flag `--v` se rechaza y la version se selecciona con el campo `model`.
- Salida de 4 URLs PNG para una cuadricula estandar o 1 URL para el modo `4k`.
- Integracion con agentes de codigo mediante MCP remoto y herramientas de agente (agent-tools).
- Soporte de webhooks firmados para notificacion asincrona de finalizacion de tareas.
- Idiomas documentados: ingles, chino, japones y coreano.

## Casos de uso

- Generacion automatizada de ilustraciones para articulos de blog o documentacion tecnica: se envia un prompt con aspect ratio y estilo, se hace polling de la tarea y se descargan las 4 variantes PNG para elegir la mejor, aprovechando la validacion HTTP 400 sin coste para descartar prompts mal formados antes de gastar credito.
- Creacion de assets de marketing en lote: un script recorre una lista de prompts (por ejemplo, flat lays de producto, retratos editoriales) y encola tareas con `Idempotency-Key` unica por item, evitando cobros duplicados si la red falla y reutilizando webhooks para no bloquear el pipeline.
- Integracion en agentes de codigo via MCP: un asistente tipo Cursor o Claude Code puede invocar el servidor MCP alojado en `https://beatapi.io/mcp` para generar mockups o imagenes de referencia directamente desde la conversacion, sin salir del entorno de desarrollo.
- Prototipado rapido de UI: generar mockups de interfaz (por ejemplo, "clean UI mockups on laptops and phones, soft daylight, birds eye view") en 16:9 para validar direccion visual antes de invertir en diseno de alta fidelidad.
- Generacion de variaciones a partir de una imagen base: usar la accion de seguimiento `variation` sobre un resultado aceptado para explorar alternativas de un concepto aprobado por el cliente, encadenando tareas sin reenviar el prompt original.
- Produccion de imagenes en alta resolucion para impresion o pantallas grandes: el modo `quality: "4k"` entrega una unica imagen de unos 5824 x 3264 en 16:9 por 0,10 USD, adecuada para banners o fondos de alta densidad.
- Automatizacion de contenido para redes sociales en varios idiomas: la documentacion cubre en, zh, ja y ko, lo que facilita generar prompts y assets para campanas regionales con el mismo endpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el modelo se ejecuta en la infraestructura de Midjourney/BeatAPI; el usuario no necesita GPU ni VRAM.
- El cliente solo requiere conectividad HTTPS para llamar a `https://api.beatapi.io/v1/images/tasks` o al servidor MCP `https://beatapi.io/mcp`.
- No cabe en GPU consumer ni en GPU de datacenter porque no se distribuyen pesos; no hay despliegue local posible.
- Opciones de despliegue: cliente REST (curl, SDK HTTP), integracion MCP remota en agentes compatibles, o webhooks para arquitecturas asincronas.
- Latencia observada segun la documentacion: tareas estandar, HD, `variation` y `blend` suelen completarse en 1-2 minutos; el modo `4k` tarda unos 3 minutos; se recomienda hacer polling hasta 10 minutos o registrar un webhook.
- Coste: 0 USD/mes de minimo; el modo `4k` cuesta 0,10 USD por llamada; las peticiones rechazadas con HTTP 400 no se cobran.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Pesos publicos | Licencia | Coste | Idiomas |
|---|---|---|---|---|---|
| Midjourney via BeatAPI (este repositorio) | REST + MCP de pago por uso | No | MIT solo para el repositorio | 0 USD/mes + pago por llamada (4k: 0,10 USD) | en, zh, ja, ko |
| Midjourney oficial | Solo via Discord | No | Propietaria | Suscripcion mensual | no disponible |
| Stable Diffusion (familia) | Local, open source | Si | Varias (CreativeML, etc.) | Gratis (coste de hardware) | Multilingue |
| DALL-E (API de OpenAI) | REST de pago | No | Propietaria | Pago por uso | Multilingue |

La comparativa con modelos de pesos abiertos como Stable Diffusion es la mas relevante para desarrolladores que valoran despliegue local y control total: este repositorio no ofrece esa opcion. Frente a la via oficial de Midjourney, la ventaja es la automatizacion sin Discord y la validacion previa al cobro; la desventaja es la dependencia de un intermediario (BeatAPI) y la ausencia de pesos.

## Limitaciones y advertencias

- No es un modelo open source: el repositorio no contiene pesos ni artefactos de entrenamiento; la licencia MIT cubre solo la documentacion y los contratos.
- Dependencia de un proveedor intermediario (BeatAPI): cambios de precio, disponibilidad o politica de reembolsos afectan directamente a la integracion.
- Los resultados de imagen estan sujetos a moderacion; las tareas moderadas o fallidas se reembolsan, pero el contenido puede no generarse.
- Las URLs de salida deben descargarse en un plazo de 7 dias; no se garantiza persistencia a largo plazo.
- El flag `--v` se rechaza con HTTP 400: la version debe seleccionarse mediante el campo `model`, lo que rompe prompts copiados de la interfaz de Midjourney.
- El modo `4k` no devuelve `images` ni acciones de seguimiento, limitando el flujo de iteracion.
- No hay informacion publica sobre sesgos del modelo subyacente, riesgo de alucinacion visual ni limitaciones de contexto, al no publicarse detalles tecnicos.
- Uso comercial: sujeto a los terminos de Midjourney y de BeatAPI, no a la licencia MIT del repositorio; conviene revisar ambas antes de integrar en produccion.
- Idiomas documentados limitados a en, zh, ja y ko; no se garantiza soporte optimo de prompts en castellano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/Midjourney-API
- Landing y playground: https://beatapi.io/midjourney-api
- Midjourney V9 directo: https://beatapi.io/midjourney-api?variant=mj-v9
- Versiones localizadas: https://beatapi.io/zh/midjourney-api · https://beatapi.io/ja/midjourney-api · https://beatapi.io/ko/midjourney-api
- Midjourney API Studio (Space): https://huggingface.co/spaces/beatapi/Midjourney-API-Studio
- Dataset de contratos y precios: https://huggingface.co/datasets/beatapi/midjourney-api-benchmarks
- Documentacion REST V9: https://docs.beatapi.io/api-reference/image-api/mj-v9
- Documentacion REST V8.2: https://docs.beatapi.io/api-reference/image-api/mj-v8-2
- Guia de integracion MCP: https://docs.beatapi.io/integrations/mcp
- Agent Skill: https://beatapi.io/SKILL.md
- Guia de precios: https://beatapi.io/blog/midjourney-api-pricing
- Video (7 min): https://www.youtube.com/watch?v=l025T7hr6n4
- Podcast (8 min): https://open.spotify.com/episode/1CxayzfbwYFEr4Je2iZxrG
- Creacion de API keys: https://beatapi.io/dashboard/apikeys
