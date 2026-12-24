# beatapi/Midjourney-API

## Resumen

`beatapi/Midjourney-API` no es un modelo de IA con pesos publicados, sino un repositorio de integracion mantenido por BeatAPI que documenta el acceso programatico a Midjourney V9 (`mj-v9`) y Midjourney V8.2 (`mj-v8.2`) mediante una API REST unificada y un servidor MCP remoto alojado. El repositorio incluye guias de integracion verificadas, un subconjunto de especificacion OpenAPI 3.1 (`openapi_midjourney.json`) y configuraciones de cliente MCP (`mcp_config.json`). No contiene pesos ni artefactos de entrenamiento: Midjourney no publica pesos abiertos ni una API REST oficial.

El problema que resuelve es el acceso automatizado a la generacion de imagenes de Midjourney sin necesidad de cuenta personal de Discord ni suscripcion a Midjourney, con facturacion por uso, validacion previa al cobro mediante HTTP 400 (coste 0) y reembolsos automaticos en tareas fallidas o moderadas. Su relevancia actual reside en la integracion con agentes de codigo mediante MCP remoto y en la exposicion de dos versiones del motor (`mj-v9` y `mj-v8.2`) a traves de un unico endpoint `POST https://api.beatapi.io/v1/images/tasks`.

La ficha describe, por tanto, un servicio de inferencia gestionado y su capa de contrato tecnico, no una arquitectura de red neuronal inspeccionable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (servicio propietario de Midjourney expuesto via API REST; el repositorio no publica arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE documentado) |
| Longitud de contexto | No disponible (la entrada es un prompt de texto; no se especifica limite de tokens) |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja), coreano (ko) |
| Licencia | MIT (licencia del repositorio de integracion; el servicio Midjourney subyacente se rige por sus propios terminos) |
| Formato de pesos | No disponible; el repositorio no contiene pesos. Contratos en JSON (OpenAPI 3.1) y PNG como salida de imagen |

## Arquitectura y entrenamiento

El repositorio documenta una capa de servicio, no un modelo entrenado. La arquitectura subyacente de Midjourney V9 y V8.2 es propietaria y no se detalla en la informacion disponible: no se publican datos sobre tipo de red (diffusion, transformer o hibrida), numero de parametros, volumen de tokens multimodales ni proceso de alineacion (RLHF, DPO u otros).

La innovacion tecnica del componente documentado es de tipo infrastructural: un endpoint REST unificado que selecciona la version del motor mediante el campo `model` (`mj-v9` o `mj-v8.2`), rechaza el flag `--v` con HTTP 400 sin cargo, admite cabecera `Idempotency-Key` para evitar doble facturacion durante 24 horas, ofrece webhooks firmados (`POST /v1/webhooks`) y expone acciones de seguimiento (`variation`, `blend`) mediante `output.data.follow_ups`. El modo `quality: 4k` devuelve una unica imagen de lado largo aproximado de 6K (por ejemplo, 5824 x 3264 en 16:9) en unos 3 minutos y no admite acciones de seguimiento.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) con control de relacion de aspecto (`aspect_ratio`, por ejemplo 16:9 y 3:4) y de calidad (`standard`, `hd`, `4k`).
- Generacion de imagen a partir de imagen (image-to-image) y acciones de mezcla (`blend`).
- Acciones de seguimiento sobre un resultado: variaciones (`variation`) y otras listadas en `output.data.follow_ups`.
- Control de estilizacion mediante parametros de prompt como `--s` (por ejemplo `--s 150` y `--s 250`).
- Salida en PNG, con 4 URLs para una rejilla o 1 URL en modo `4k`.
- Integracion con agentes mediante MCP remoto alojado en `https://beatapi.io/mcp` y fichero de habilidad `SKILL.md`.
- Gestion asincrona de tareas: envio, consulta de estado (`GET /v1/tasks/{id}`) y notificacion por webhook.
- Validacion previa a la facturacion con HTTP 400 y coste 0 ante payloads invalidos.
- Reembolso automatico del 100 % en tareas fallidas o moderadas.
- Soporte multilingue de la documentacion y de la interfaz en ingles, chino, japones y coreano.

## Casos de uso

- Generacion automatica de ilustraciones para marketing: un pipeline en CI/CD envia prompts con `aspect_ratio` fijo (16:9 para cabeceras, 3:4 para piezas sociales) y recoge las 4 URLs PNG de la rejilla, reduciendo el coste frente a licencias de stock.
- Creacion de variaciones de un concepto aprobado: tras obtener un resultado valido, se encadena una accion `variation` usando los identificadores de `output.data.follow_ups`, lo que permite iterar sobre una direccion visual sin reescribir el prompt.
- Generacion de imagenes de alta resolucion para impresion: el modo `quality: 4k` devuelve una unica imagen de unos 5824 x 3264 en 16:9 en aproximadamente 3 minutos, adecuada para fondos de pantalla, carteleria digital o assets que requieren recorte.
- Integracion en agentes de codigo y asistentes IDE: mediante el servidor MCP remoto, un agente puede invocar la generacion de imagenes como herramienta durante una conversacion, por ejemplo para crear mockups o assets de interfaz descritos en lenguaje natural.
- Prototipado de producto y mockups: prompts como el ejemplo de escritorio de startup con mockups de UI en portatiles y moviles permiten generar material de presentacion en una sola llamada con `--ar 16:9`.
- Automatizacion de tareas con reintentos seguros: el uso de `Idempotency-Key` con validez de 24 horas evita cargos duplicados cuando el cliente reintenta por fallos de red en entornos de produccion.
- Moderacion y control de costes en entornos educativos o de investigacion: la validacion HTTP 400 sin cargo y el reembolso automatico en tareas moderadas permiten experimentar con presupuesto acotado y minimo riesgo de gasto imprevisto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio referencia un dataset de contratos, reglas de flags y precios (`beatapi/midjourney-api-benchmarks`), pero no incluye metricas de calidad de imagen como FID, CLIP score o evaluaciones humanas.

Datos operativos si documentados:

| Metrica | Valor |
|---|---|
| Tiempo de finalizacion (standard, HD, variation, blend) | 1-2 minutos aproximadamente |
| Tiempo de finalizacion (modo `4k`) | Aproximadamente 3 minutos |
| Ventana de sondeo recomendada | Hasta 10 minutos |
| Coste del modo `4k` | 0,10 USD por llamada |
| Coste minimo mensual | 0 USD (pago por uso) |
| Retencion de salidas | Descarga en un maximo de 7 dias |
| Resolucion en `4k` (16:9) | 5824 x 3264 aproximadamente |

## Requisitos de hardware

- VRAM para inferencia: no aplica en el cliente. La inferencia se ejecuta en la infraestructura de BeatAPI y Midjourney; el usuario solo necesita conectividad HTTPS.
- GPU recomendadas: no aplica. No se ejecuta el modelo en local.
- Ejecucion en GPU de consumo: no aplica; no hay pesos que cargar.
- Opciones de despliegue: cliente HTTP contra `https://api.beatapi.io/v1/images/tasks`, servidor MCP remoto en `https://beatapi.io/mcp`, o cualquier runtime compatible con OpenAPI 3.1 a partir de `openapi_midjourney.json`.
- Latencia y throughput: la latencia por tarea es de 1-2 minutos en modos estandar y HD, y de unos 3 minutos en `4k`. El throughput no esta publicado; el modelo de facturacion es por llamada, no por segundo.
- Almacenamiento: las salidas deben descargarse en un plazo maximo de 7 dias, por lo que se recomienda almacenamiento propio (S3 u equivalente) si se necesita persistencia.

## Comparativa con modelos similares

No hay datos de rendimiento comparativo en la informacion disponible. A nivel de modelo de acceso:

| Aspecto | beatapi/Midjourney-API (mj-v9 / mj-v8.2) | Modelos de difusion abiertos (por ejemplo, familias tipo SDXL o Flux) | APIs de imagen de proveedores cerrados |
|---|---|---|---|
| Pesos descargables | No | Si (safetensors, GGUF en algunos casos) | No |
| Ejecucion local | No | Si | No |
| Licencia | MIT para el repositorio de integracion; servicio sujeto a terminos propios | Variable segun modelo | Comercial |
| Coste | Pago por uso, minimo 0 USD/mes; 0,10 USD por llamada en `4k` | Coste de hardware propio | Suscripcion o pago por uso |
| Integracion con agentes | MCP remoto y OpenAPI 3.1 | Requiere envoltorio propio | Variable |
| Contexto de entrada | Prompt de texto con flags; limite no especificado | Prompt de texto; limite variable | Variable |

Los nombres concretos de los modelos comparables no se detallan en la informacion proporcionada, por lo que la comparativa se limita a categorias.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos de entrenamiento: no es posible auditar, reproducir ni autoalojar el modelo. Cualquier evaluacion tecnica de la red subyacente queda fuera del alcance de esta informacion.
- La arquitectura, el numero de parametros y los datos de entrenamiento de Midjourney V9 y V8.2 no estan publicados.
- La licencia MIT cubre el repositorio de integracion, no el uso del servicio Midjourney, que se rige por los terminos de BeatAPI y de Midjourney. Verificar las condiciones de uso comercial antes de integrar en produccion.
- Las salidas deben descargarse en un maximo de 7 dias; no hay garantia de persistencia de las URLs.
- El flag `--v` se rechaza con HTTP 400: la version debe seleccionarse mediante el campo `model`.
- El modo `4k` no admite acciones de seguimiento (`variation`, `blend`) ni devuelve rejilla de imagenes; solo una imagen.
- Riesgo de moderacion de contenido: las tareas moderadas se reembolsan automaticamente, pero pueden interrumpir flujos automatizados que no gestionen ese estado.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero los prompts pueden producir atributos, texto en imagen o composiciones no solicitadas; se recomienda validacion de salida en pipelines de produccion.
- Dependencia de un proveedor externo: latencia, disponibilidad y politicas de precios pueden cambiar; el repositorio se actualizo por ultima vez el 2026-12-24.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de validacion por parte de terceros.
- Idiomas soportados declarados: ingles, chino, japones y coreano. El comportamiento con prompts en castellano no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/Midjourney-API
- Pagina de producto BeatAPI (ingles): https://beatapi.io/midjourney-api
- Midjourney V9 directo: https://beatapi.io/midjourney-api?variant=mj-v9
- Version en chino: https://beatapi.io/zh/midjourney-api
- Version en japones: https://beatapi.io/ja/midjourney-api
- Version en coreano: https://beatapi.io/ko/midjourney-api
- Demo interactiva (payload builder, linter de flags HTTP 400 y calculadora de costes): https://huggingface.co/spaces/beatapi/Midjourney-API-Studio
- Dataset de contratos, reglas de flags y precios: https://huggingface.co/datasets/beatapi/midjourney-api-benchmarks
- Documentacion REST de Midjourney V9: https://beatapi.io/docs/api-reference/image-api/mj-v9
- Documentacion REST de Midjourney V8.2: https://beatapi.io/docs/api-reference/image-api/mj-v8-2
- Guia de integracion MCP: https://beatapi.io/docs/integrations/mcp
- Agent Skill (SKILL.md): https://beatapi.io/SKILL.md
- Servidor MCP remoto: https://beatapi.io/mcp
- Endpoint REST de generacion: https://api.beatapi.io/v1/images/tasks
- Gestion de claves de API: https://beatapi.io/dashboard/apikeys
- Guia de precios (diciembre de 2026): https://beatapi.io/blog/midjourney-api-pricing
- Video de analisis en YouTube: https://www.youtube.com/watch?v=l025T7hr6n4
- Podcast en Spotify: https://open.spotify.com/episode/1CxayzfbwYFEr4Je2iZxrG
