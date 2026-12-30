# Muapi/Seedream-5.5-API

## Resumen

Seedream 5.5 API es un repositorio de Hugging Face que documenta el acceso, a traves de la API REST alojada de MuAPI, al modelo generativo de imagenes Seedream 5.5 desarrollado por ByteDance. MuAPI es un servicio independiente y no la API oficial de ByteDance. El modelo se orienta a la generacion de imagenes con realismo fotografico y calidad estetica, y ofrece tres endpoints: generacion texto-a-imagen, edicion y composicion de imagenes a partir de hasta 10 imagenes de referencia, y descomposicion de una imagen en capas PNG transparentes.

No se publican pesos: el repositorio contiene unicamente codigo de ejemplo e instrucciones de integracion, por lo que no es posible ejecutar el modelo en local. La relevancia practica reside en el acceso por API con precio por peticion desde 0,02 USD, soporte de ocho relaciones de aspecto, cuatro niveles de resolucion (1K, 1,5K, 2K y 3K), salida con fondo transparente nativo y un servidor MCP remoto para integrar la generacion en agentes y entornos de desarrollo asistidos por IA.

La ficha describe las capacidades expuestas por el servicio y sus condiciones de uso; no hay informacion publica sobre la arquitectura interna, el numero de parametros ni el proceso de entrenamiento del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo alojado; el repositorio no incluye pesos ni detalles de arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (servicio gestionado por API) |
| Idiomas soportados | en (prompts en ingles) |
| Licencia | MIT para el codigo de ejemplo del repositorio; el uso del servicio se rige por los terminos de MuAPI y las condiciones aplicables al modelo de ByteDance |
| Formato de pesos | no disponible (no se distribuyen pesos) |

Informacion adicional del servicio:

| Parametro | Valor |
|---|---|
| Tipo de servicio | API REST alojada (MuAPI), con servidor MCP remoto |
| URL base | `https://api.muapi.ai/api/v1` |
| Endpoints | `POST /seedream-5.5`, `POST /seedream-5.5-edit`, `POST /seedream-5.5-layer` |
| Relaciones de aspecto | 1:1, 4:3, 3:4, 16:9, 9:16, 2:3, 3:2, 21:9 |
| Resoluciones | 1K, 1,5K, 2K, 3K (en `layer`: auto, 1K, 1,5K, 2K) |
| Formatos de salida | png, jpeg |
| Fondo | auto, transparent, opaque |
| Precio (generacion y edicion) | 0,02 USD (1K y 1,5K), 0,035 USD (2K), 0,08 USD (3K) por peticion |
| Precio (layer) | 0,6 USD (1K y 1,5K), 1,05 USD (2K y auto) por peticion |
| Maximo de imagenes de referencia en edicion | 10 |
| Maximo de capas en descomposicion | 2 a 100 (por defecto 30) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de Seedream 5.5, el numero de parametros, los datos de entrenamiento, el numero de tokens de imagen o texto empleados ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card del repositorio describe exclusivamente la interfaz del servicio alojado y no incluye papers, configuraciones ni pesos.

Lo que si se documenta es la interfaz funcional del servicio: generacion condicionada por prompt de texto, edicion y composicion condicionada por una o varias imagenes de referencia con preservacion de las zonas no editadas en ediciones repetidas, y descomposicion en capas con transparencia. El repositorio tan solo aporta codigo de ejemplo (`generate.py`), una configuracion MCP (`mcp_config.json`) y una especificacion OpenAPI (`openapi.json`), cubiertos por la licencia MIT.

## Capacidades

- Generacion de imagenes texto-a-imagen orientada a realismo fotografico y calidad estetica.
- Edicion de imagenes y composicion a partir de una o hasta diez imagenes de referencia.
- Preservacion de las regiones no editadas a lo largo de ediciones sucesivas.
- Salida con fondo transparente nativo (PNG), util para assets y composicion.
- Ocho relaciones de aspecto configurables y cuatro niveles de resolucion hasta 3K.
- Descomposicion de una imagen en imagen base mas capas PNG transparentes (entre 2 y 100 capas).
- Integracion mediante API REST con clave de API y patron de envio y consulta asincronica por `request_id`.
- Integracion con agentes y asistentes de codigo mediante servidor MCP remoto sobre HTTP con autenticacion por bearer token.
- Consulta de coste previo por endpoint (`estimate-cost`).
- Idiomas: instrucciones en ingles.

## Casos de uso

- Generacion de imagenes para comercio electronico: obtener imagenes de producto con fondo transparente nativo en PNG y relaciones de aspecto adaptadas a fichas, banners y redes, con coste de 0,02 USD por imagen en 1K.
- Composicion publicitaria a partir de referencias: el endpoint de edicion admite hasta diez imagenes de referencia, lo que permite combinar producto, escenario y estilo en una sola peticion y mantener intactas las zonas no editadas en iteraciones sucesivas.
- Extraccion de capas para diseno grafico: el endpoint `seedream-5.5-layer` separa una imagen en base mas capas transparentes (hasta 100), util para reutilizar elementos en herramientas de composicion.
- Prototipado de interfaces y assets en entornos de desarrollo: el soporte MCP permite invocar la generacion desde asistentes como Claude o Cursor sin escribir codigo de integracion adicional.
- Iteracion visual rapida con bajo coste: el precio por peticion de 0,02 USD en 1K y 1,5K facilita generar variantes de un concepto para seleccion posterior antes de escalar a 2K o 3K.
- Automatizacion de contenidos editoriales: generacion programatica de imagenes de acompanamiento en distintos formatos (16:9, 9:16, 1:1) mediante llamadas REST desde un pipeline.
- Edicion asistida de fotografias de producto: retoques y composiciones preservando las zonas originales, con control de fondo transparente u opaco segun destino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas como FID, CLIPScore, evaluaciones humanas ni comparaciones cuantitativas con otros modelos de generacion de imagenes.

## Requisitos de hardware

- No requiere hardware propio: el modelo se ejecuta en la infraestructura de MuAPI y se consume por API REST o por MCP remoto.
- No se distribuyen pesos, por lo que no existen requisitos de VRAM ni es posible su despliegue con vLLM, llama.cpp, Ollama o TGI.
- La unica dependencia de cliente es acceso a red y una clave de API (`MUAPI_API_KEY`), con peticiones HTTP a `https://api.muapi.ai/api/v1`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el flujo es asincronico (envio que devuelve `request_id` y consulta posterior del resultado).
- Coste como sustituto del coste de computo: 0,02 USD por generacion o edicion en 1K/1,5K, 0,035 USD en 2K, 0,08 USD en 3K y hasta 1,05 USD por descomposicion en capas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones internas de Seedream 5.5 que permitan comparaciones cuantitativas fiables. A continuacion se comparan unicamente aspectos de disponibilidad y acceso.

| Aspecto | Seedream 5.5 (via MuAPI) | Modelo de generacion de imagenes autoalojado (generico) | API oficial del proveedor del modelo |
|---|---|---|---|
| Distribucion de pesos | no (solo API) | si (safetensors/GGUF segun modelo) | no |
| Ejecucion local | no | si | no |
| Coste | 0,02-0,08 USD por peticion (layer: 0,6-1,05 USD) | coste de GPU propia | no disponible |
| Licencia del codigo de integracion | MIT | variable segun modelo | no disponible |
| Integracion MCP | si (servidor remoto de MuAPI) | mediante implementacion propia | no disponible |
| Idiomas de prompt | en | variable | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible usar Seedream 5.5 en local ni auditarlo a nivel de modelo.
- MuAPI es un servicio independiente y no la API oficial de ByteDance; la disponibilidad, los precios y el comportamiento del modelo dependen de un tercero.
- La licencia MIT del repositorio cubre unicamente el codigo de ejemplo, no el uso del servicio ni los derechos sobre las imagenes generadas, que se rigen por los terminos de MuAPI y la legislacion aplicable.
- Los precios indicados se leyeron el 30 de diciembre de 2026 y pueden cambiar; las entradas como medios de referencia pueden incrementar el coste, por lo que conviene consultar `estimate-cost` antes de ejecuciones grandes.
- Los prompts solo estan documentados en ingles.
- No hay informacion sobre sesgos, tasas de alucinacion visual, politicas de contenido ni limites de velocidad; deben verificarse en los terminos del servicio.
- Para produccion, la dependencia de un proveedor externo exige gestionar errores, reintentos y el patron asincronico de `request_id`, ademas de la rotacion de claves.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Muapi/Seedream-5.5-API
- Pagina del modelo en MuAPI: https://muapi.ai/seedream-5.5
- Playground: https://muapi.ai/playground/seedream-5.5
- Claves de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Endpoint de estimacion de coste: https://api.muapi.ai/api/v1/models/seedream-5.5/estimate-cost
