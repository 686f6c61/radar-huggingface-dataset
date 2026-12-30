# Muapi/Grok-Imagine-Image-2-API

## Resumen

Muapi/Grok-Imagine-Image-2-API es un repositorio de integracion, no un modelo con pesos descargables. Contiene la documentacion y el codigo de ejemplo para invocar Grok Imagine Image 2, el modelo de generacion de imagenes de xAI, a traves de la API REST alojada de MuAPI, un servicio independiente y de pago que no es la API oficial de xAI.

El modelo subyacente resuelve la generacion de imagenes a partir de texto (text-to-image) y la edicion localizada sobre una generacion previa (image-to-image), con enfasis declarado en el seguimiento preciso de instrucciones, la tipografia nitida y el control de composicion en visuales con multiples elementos. La relevancia de este repositorio para desarrolladores es que expone dos endpoints concretos (`/grok-imagine-image-2` y `/grok-imagine-image-2-edit`), un servidor MCP remoto y un precio publicado de 0,05 USD por peticion por defecto.

Al tratarse de una API alojada, no hay arquitectura, numero de parametros ni longitud de contexto publicados en la informacion disponible: la ficha documenta la integracion y sus especificaciones de uso, no las del modelo interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo alojado, sin pesos publicados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT, aplicable unicamente al codigo de ejemplo del repositorio |
| Formato de pesos | No disponible: el repositorio no contiene pesos; se consume por REST (`https://api.muapi.ai/api/v1`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo de xAI (tipo de red, parametros, datos de entrenamiento, numero de tokens, composicion del dataset o uso de RLHF/DPO) en la informacion disponible. La model card solo describe capacidades funcionales: seguimiento estrecho de instrucciones, planificacion de layout y generacion de tipografia y composicion detalladas en una sola peticion.

La parte observable es la capa de integracion de MuAPI: una API REST con dos rutas, autenticacion por cabecera `x-api-key`, un flujo asincrono de envio (`POST`) y consulta de resultado (`GET /predictions/REQUEST_ID/result`), y un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte streamable HTTP y token bearer. El endpoint de edicion (`POST /grok-imagine-image-2-edit`) aplica una modificacion en lenguaje natural sobre una generacion previa identificada por `request_id`, con soporte opcional de mascara (`mask_indexs`), preservando el resto de la composicion.

## Capacidades

- Generacion text-to-image a partir de un campo `prompt` obligatorio, con relaciones de aspecto configurables: `1:1`, `2:3`, `3:2`, `16:9` y `9:16` (valor por defecto `1:1`).
- Edicion image-to-image sobre una generacion previa, cambiando solo la region descrita y conservando estilo, sujeto y composicion.
- Enmascarado opcional en la edicion mediante el campo `mask_indexs`.
- Seguimiento detallado de instrucciones con enfasis en tipografia nitida y disposicion de visuales con varias partes.
- Acceso programatico por REST con una unica clave y patron de polling de resultados.
- Integracion con agentes mediante MCP remoto (`claude mcp add --transport http muapi ...`).
- Soporte multilingue de prompts: no disponible; el modelo declara unicamente el idioma `en`.
- Capacidades de vision, audio, razonamiento multi-paso o tool calling nativo: no disponibles.

## Casos de uso

- Generacion de creatividades publicitarias: invocar `POST /grok-imagine-image-2` con un prompt descriptivo y `aspect_ratio` ajustado al canal (por ejemplo `16:9` para banners web o `9:16` para stories) y obtener una pieza lista para revision humana por 0,05 USD por peticion.
- Retoque iterativo sobre una imagen aprobada: usar `POST /grok-imagine-image-2-edit` con el `request_id` de la generacion anterior para cambiar solo el objeto o la region descrita sin rehacer el resto de la escena.
- Prototipado rapido de interfaces y maquetas: generar composiciones con texto integrado y multiples elementos estructurales gracias al enfasis del modelo en layout y tipografia, antes de pasar a produccion.
- Generacion de variaciones localizadas de producto: para catalogos de e-commerce, mantener el sujeto y el estilo con la edicion parcial y ofrecer variantes de fondo o contexto.
- Integracion en agentes conversacionales: registrar el servidor MCP en un cliente compatible para que un agente solicite imagenes durante una tarea sin escribir codigo HTTP.
- Enriquecimiento de contenido editorial: generar ilustraciones con una relacion de aspecto fija por plantilla de articulo y automatizar el flujo con el script `generate.py` de ejemplo.
- Evaluacion comparativa de proveedores de imagen: consultar antes del lanzamiento masivo el endpoint `estimate-cost` para comprobar el coste vigente, ya que los precios pueden cambiar y las entradas de referencia pueden incrementarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de FID, CLIP score, elo de human preference ni latencia medida.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El modelo se ejecuta en infraestructura de MuAPI y no se distribuyen pesos, por lo que no hay requisitos de memoria local.
- GPU recomendadas: no aplica; no se ejecuta en hardware propio.
- Ejecucion en GPU de consumo: no aplica, al ser un servicio alojado.
- Opciones de despliegue: cliente HTTP (curl, Python) contra `https://api.muapi.ai/api/v1`; servidor MCP remoto para clientes como Claude o Cursor. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no existen pesos publicados.
- Latencia y throughput: no disponibles. El flujo documentado es asincrono, con envio y posterior consulta del resultado por `request_id`.
- Coste operativo: 0,05 USD por peticion por defecto en ambos endpoints, segun el endpoint `estimate-cost` consultado el 30 de diciembre de 2026.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grok Imagine Image 2 (via MuAPI) | No disponible | No disponible | No disponible | MIT solo para el codigo de ejemplo; uso del modelo sujeto a los terminos de MuAPI | API REST y MCP de pago, 0,05 USD por peticion |
| API oficial de xAI | No disponible | No disponible | No disponible | No disponible | Existe una API oficial de xAI, pero no se detallan condiciones en la informacion disponible |
| Otros modelos text-to-image comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar el modelo, ejecutarlo en local ni auditar su funcionamiento. Cualquier cuantizacion o despliegue propio es inviable con este material.
- Es un servicio de terceros: MuAPI es un servicio independiente y no la API oficial de xAI, por lo que la disponibilidad, los precios y los limites dependen de un intermediario.
- La licencia MIT cubre unicamente el codigo de ejemplo, no el modelo ni las imagenes generadas; el uso de las salidas queda sujeto a los terminos de MuAPI y a la legislacion aplicable.
- Precio variable: los importes indicados corresponden al 30 de diciembre de 2026 y pueden cambiar; las entradas con medios de referencia pueden incrementar el coste.
- Idioma: el modelo declara soporte solo en ingles, por lo que los prompts en castellano pueden degradar el seguimiento de instrucciones o la tipografia.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada. No hay evaluaciones de sesgo, seguridad ni fidelidad de la generacion.
- La edicion parcial depende de un `request_id` valido de una generacion previa, lo que introduce una dependencia de estado entre peticiones y complica los pipelines sin almacenamiento de identificadores.
- Uso comercial: debe verificarse de forma explicita con MuAPI, ya que la licencia del repositorio no lo garantiza para las imagenes producidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Grok-Imagine-Image-2-API
- Pagina del modelo en MuAPI: https://muapi.ai/grok-imagine-image-2
- Playground: https://muapi.ai/playground/grok-imagine-image-2
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Grok-Imagine-Image-2-API
- Base URL de la API: https://api.muapi.ai/api/v1
- Endpoint de estimacion de coste: https://api.muapi.ai/api/v1/models/grok-imagine-image-2/estimate-cost
- Servidor MCP remoto: https://api.muapi.ai/mcp
