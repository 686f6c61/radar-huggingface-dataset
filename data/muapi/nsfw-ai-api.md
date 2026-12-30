# Muapi/NSFW-AI-API

## Resumen

Muapi/NSFW-AI-API no es un modelo de lenguaje, sino un repositorio de integracion que documenta el acceso a una API REST alojada y de pago de MuAPI para moderacion de contenido sensible. El repositorio no contiene pesos: todo el calculo ocurre en los servidores de MuAPI, un servicio independiente que no es la API oficial del fabricante del modelo subyacente. Su funcion es ofrecer endpoints de clasificacion de texto, imagen y video en categorias de moderacion (sexual, odio, acoso, autolesion, violencia, entre otras) mediante una unica clave de API.

La relevancia practica esta en que expone cuatro rutas concretas (`moderate-text`, `moderate-image`, `moderate-video` y `nsfw-moderation`) con una interfaz uniforme de envio y sondeo de resultados, ademas de un servidor MCP remoto que permite conectar estas funciones directamente a agentes y asistentes compatibles con Model Context Protocol. Para desarrolladores que necesitan una pasarela de seguridad antes de alimentar pipelines generativos con entradas de usuario, la propuesta es sustituir modelo y despliegue por una llamada HTTP facturada por uso.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, fue creado y actualizado el 2026-12-30, declara el idioma ingles y esta etiquetado como no apto para todas las audiencias. El codigo de ejemplo se distribuye bajo licencia MIT, pero esa licencia no cubre ni los pesos ni el servicio subyacente, que no se publican en este espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio de API alojada; no se publica el modelo subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (cubre unicamente el codigo de ejemplo) |
| Formato de pesos | no disponible; el repositorio no contiene pesos |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo que sirve las predicciones detras de la API. La model card describe exclusivamente la capa de integracion: una API REST con base en `https://api.muapi.ai/api/v1`, autenticacion por cabecera `x-api-key`, envio de peticiones `POST` y recuperacion asincrona del resultado mediante el endpoint `GET /predictions/REQUEST_ID/result` a partir del `request_id` devuelto. Tambien se documenta un servidor MCP remoto en `https://api.muapi.ai/mcp` sobre HTTP con estado (streamable HTTP) y autenticacion con token de tipo bearer.

Tampoco hay datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de ajuste como RLHF o DPO. Lo unico verificable es el contrato de entrada y salida de cada ruta: `moderate-text` recibe el campo obligatorio `text` y devuelve un indicador booleano global junto con booleanos por categoria y puntuaciones de confianza; `moderate-image` requiere `image_url` y admite `text` opcional; `moderate-video` requiere `video_url` y admite `text` opcional, con soporte de MP4, MOV y WebM; `nsfw-moderation` acepta `text`, `image_url` o ambos, mas un campo `scene` con valores `adult`, `social` (por defecto) y `strict`, y devuelve un veredicto de aprobado o bloqueado junto con nivel NSFW y puntuacion de riesgo de menores.

## Capacidades

- Clasificacion de texto por categorias estandar de moderacion (sexual, odio, acoso, autolesion, violencia y otras), con booleano global, booleanos por categoria y puntuaciones de confianza.
- Deteccion de contenido no seguro o contrario a politicas en imagenes a partir de una URL, con contexto textual opcional para desambiguar.
- Analisis de video en formatos MP4, MOV y WebM con clasificaciones estructuradas en acoso, odio, sexual, sexual con menores y violencia.
- Veredicto configurable por nivel de exigencia (`adult`, `social`, `strict`) con nivel NSFW y puntuacion de riesgo de menores.
- Integracion mediante MCP remoto para agentes y asistentes con soporte de tool calling a traves del servidor MCP de MuAPI.
- SDK implicito en forma de ejemplo Python (`generate.py`) con patron de envio y sondeo reutilizable para cualquier ruta.
- Documentacion OpenAPI (`openapi.json`) y configuracion para Cursor (`mcp_config.json`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision generativa: las funciones descritas son exclusivamente de clasificacion y moderacion.
- No se documenta un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Filtrado previo de entradas de chat: antes de enviar un mensaje del usuario a un LLM generativo, se llama a `moderate-text` y se bloquea la peticion si el booleano global o alguna categoria sensible supera el umbral de confianza definido por el producto.
- Moderacion de salidas generadas: la misma ruta se aplica a la respuesta del modelo antes de mostrarla, lo que permite detectar contenido sexual o violento generado por prompt injection o por deriva conversacional.
- Preseleccion de subidas de imagen: en plataformas con contenido generado por usuarios se invoca `moderate-image` con la URL de la subida para descartar material adulto o violento antes de que entre en el pipeline de generacion o de publicacion.
- Moderacion de video generado o subido: `moderate-video` permite clasificar clips MP4, MOV o WebM y bloquear categorias como sexual con menores antes de publicar, algo critico en plataformas donde el coste reputacional de un falso negativo es alto.
- Politica diferenciada por contexto: el campo `scene` de `nsfw-moderation` permite aplicar un umbral `strict` en un producto infantil o `adult` en una comunidad para mayores de edad, reutilizando el mismo endpoint y la misma clave.
- Automatizacion dentro de un agente: el servidor MCP remoto permite que un asistente integrado en un IDE o en un chat corporativo llame a la moderacion como herramienta, por ejemplo para revisar borradores de correos o tickets antes de enviarlos.
- Auditoria por lotes de un corpus: el patron de envio y sondeo con `request_id` permite encolar grandes volumenes de textos o URLs de imagen y recoger los resultados de forma asincrona sin bloquear el proceso cliente.
- Pasarela de seguridad en CI/CD de contenidos: un job de validacion puede comprobar los datos de ejemplo o los prompts de un conjunto de evaluacion antes de fusionar un cambio en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, AUC ni comparaciones con otros sistemas de moderacion, y al tratarse de un servicio alojado sin pesos publicados no hay evaluacion reproducible desde el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la inferencia ocurre en los servidores de MuAPI y el cliente solo necesita conectividad HTTP.
- GPU recomendadas: no aplica en el lado del usuario.
- Cabe en consumer GPU: no aplica; cualquier maquina con acceso a red puede usar la API.
- Opciones de despliegue: llamada directa por REST (`curl`, Python, cualquier cliente HTTP), cliente MCP con transporte HTTP y bearer token (por ejemplo `claude mcp add --transport http muapi https://api.muapi.ai/mcp`), configuracion para Cursor mediante `mcp_config.json`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no se distribuyen pesos.
- Latencia y throughput estimados: no disponibles. El flujo es asincrono (envio y posterior consulta de `REQUEST_ID/result`), de modo que la latencia efectiva depende de la cola del servicio y de la frecuencia de sondeo configurada en el cliente.
- Requisitos adicionales: clave de API de MuAPI, variable de entorno `MUAPI_API_KEY` en los ejemplos, y cumplimiento de los terminos de servicio de MuAPI y de la legislacion aplicable.

## Comparativa con modelos similares

| Criterio | Muapi/NSFW-AI-API | OpenAI Moderation API | NVIDIA NeMo Guardrails / clasificadores abiertos autoalojados |
|---|---|---|---|
| Tipo | API REST de pago gestionada por un tercero | API REST gestionada por el proveedor del modelo | Biblioteca y modelos abiertos autoalojados |
| Pesos publicos | no | no | si, segun el clasificador elegido |
| Contexto / tamano | no disponible | no disponible | depende del modelo seleccionado |
| Categorias | sexual, odio, acoso, autolesion, violencia, sexual con menores; niveles `adult`, `social`, `strict` | Categorias estandar de moderacion de OpenAI | Configurables por el operador |
| Idiomas | en | no disponible | depende del modelo |
| Licencia | MIT solo para el codigo de ejemplo; servicio bajo terminos de MuAPI | terminos del proveedor | variable segun modelo (MIT, Apache-2.0, etc.) |
| Disponibilidad | 0 descargas, 0 likes; repositorio de integracion | servicio comercial consolidado | requiere despliegue propio |
| Coste | facturacion por uso | segun plan del proveedor | coste de infraestructura propia |

La comparativa es estructural y no de rendimiento: no hay datos publicados que permitan situar la precision de MuAPI frente a sus alternativas. Debe tenerse en cuenta que MuAPI se declara servicio independiente y no la API oficial del fabricante del modelo, por lo que la comparativa con las APIs oficiales no es equivalente en garantias.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo de inferencia: no es un modelo descargable y no puede ejecutarse en local ni auditarse el comportamiento del clasificador.
- La licencia MIT cubre unicamente el codigo de ejemplo; el uso del servicio se rige por los terminos de MuAPI y por la legislacion aplicable, con facturacion por uso.
- Solo se declara soporte de ingles; el comportamiento con otros idiomas, incluido el castellano, no esta documentado.
- No se publican metricas de precision, recall ni tasas de falsos positivos y falsos negativos, lo que impide dimensionar el riesgo de bloquear contenido legitimo o dejar pasar contenido prohibido.
- La moderacion de contenido sensible conlleva riesgo de sesgo por categoria, idioma y contexto cultural; no hay informacion sobre evaluaciones de sesgo.
- La categoria de riesgo de menores exige umbrales conservadores: cualquier integracion en produccion deberia combinarla con revision humana y con registros de auditoria.
- El flujo asincrono obliga a implementar sondeo o webhooks; sin control de reintentos y de tiempo de espera, el cliente puede quedar bloqueado o duplicar peticiones facturables.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo dia de la consulta: no hay historial de mantenimiento ni evidencia de uso en produccion.
- El contenido del espacio esta marcado como no apto para todas las audiencias, lo que puede afectar a su visibilidad y a su uso en entornos corporativos con filtros de contenido.
- Los terminos de MuAPI pueden cambiar precios, disponibilidad de endpoints y politicas de datos; conviene revisar el tratamiento de los textos e imagenes enviados antes de integrarlo con datos personales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/NSFW-AI-API
- Pagina del servicio NSFW AI en MuAPI: https://muapi.ai/nsfw-ai-api
- Playground de moderacion de texto: https://muapi.ai/playground/moderate-text
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/NSFW-AI-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base de la API REST: https://api.muapi.ai/api/v1
