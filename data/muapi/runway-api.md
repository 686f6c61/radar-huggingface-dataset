# Muapi/Runway-API

## Resumen
Muapi/Runway-API es un repositorio de Hugging Face que no contiene pesos de modelo, sino una guia de integracion para acceder a los modelos de generacion de video de Runway a traves de la API REST alojada de MuAPI. MuAPI es un servicio independiente y no la API oficial de Runway; el repositorio expone cinco endpoints que cubren texto a video, imagen a video, video a video con estilo (Aleph) y transferencia de expresiones y movimientos de personaje (Act-Two).

El interes practico de este repositorio es que permite a desarrolladores integrar generacion y edicion de video mediante una unica clave de API y facturacion por peticion, con precios publicados que empiezan en 0,15 USD por solicitud (720p, 5 segundos). Tambien ofrece un servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con token bearer) y especificaciones OpenAPI, lo que facilita la integracion en agentes y entornos como Claude o Cursor.

No se dispone de informacion sobre la arquitectura interna de los modelos de Runway subyacentes, el numero de parametros ni la longitud de contexto: el material proporcionado solo documenta la interfaz HTTP, los campos de entrada, los formatos de salida implicitos (video de 5 u 8 segundos, hasta 1080p) y los precios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (API alojada de modelos de video de Runway) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT (solo el codigo de ejemplo; el repositorio no contiene pesos) |
| Formato de pesos | no disponible (no distribuye pesos; salida en video) |

Adicionalmente, el repositorio ofrece:

| Parametro | Valor |
|---|---|
| Endpoints | `POST /runway-text-to-video`, `/runway-image-to-video`, `/runway-act-two-i2v`, `/runway-act-two-v2v`, `/runway-aleph-v2v` |
| URL base | `https://api.muapi.ai/api/v1` |
| Duraciones admitidas | 5 u 8 segundos |
| Resoluciones admitidas | 720p, 1080p |
| Relaciones de aspecto | 9:16, 16:9, 1:1, 4:3, 3:4 (y 21:9 en endpoints Act-Two y Aleph) |
| Interfaz de agentes | MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP, bearer token) |

## Arquitectura y entrenamiento
No disponible. El repositorio no documenta la arquitectura de los modelos de Runway subyacentes (difusion, transformer de video u otras), ni datos de entrenamiento, tokens, composicion del dataset o metodos de alineacion. El material disponible describe exclusivamente la capa de API REST de MuAPI, el esquema de peticiones y los precios.

Lo unico relacionado con el "modelo" es la interfaz: cada endpoint acepta un JSON con campos como `prompt`, `image_url`, `video_url`, `reference_video_url`, `aspect_ratio`, `resolution` y `duration`, y devuelve un `request_id` que se consulta posteriormente en `/predictions/REQUEST_ID/result`.

## Capacidades
- Generacion de video a partir de texto (`runway-text-to-video`) con descripcion escrita; duraciones de 5 u 8 segundos y resolucion 720p o 1080p.
- Animacion de imagen a video (`runway-image-to-video`) extrapolando profundidad, movimiento y dinamica temporal.
- Transferencia de video a video para cambio de estilo o escena preservando movimiento y estructura (`runway-aleph-v2v`).
- Transferencia de expresiones faciales y movimientos de cabeza desde un video de referencia a una imagen (`runway-act-two-i2v`), funcionando con fotos, ilustraciones o retratos estilizados.
- Sincronizacion de video de personaje existente con el movimiento de un video de referencia (`runway-act-two-v2v`), util para reeditar actuaciones o doblaje.
- Control de formato de salida mediante `aspect_ratio`, `resolution` y `duration`.
- Integracion con agentes mediante MCP remoto y documentacion OpenAPI.
- Endpoint de estimacion de coste (`/models/runway-text-to-video/estimate-cost`) para calcular precios antes de ejecuciones grandes.

## Casos de uso
- Generacion de clips publicitarios cortos: se envia un `prompt` con la descripcion de la escena y se obtiene un video de 5-8 segundos en 1080p por 0,25 USD, adecuado para anuncios de redes en formato 9:16 o 16:9.
- Avatares y presentadores digitales: `runway-act-two-i2v` toma un retrato o ilustracion y un video de referencia y transfiere expresiones y giros de cabeza, util para crear avatares que hablen y parpadeen de forma natural.
- Remasterizacion o cambio de estilo de material existente: `runway-aleph-v2v` transforma footage en un estilo artistico o iluminacion cinematografica manteniendo el movimiento original, util en postproduccion y branding.
- Reedicion y doblaje de personajes: `runway-act-two-v2v` actualiza gestos y expresiones de un personaje sincronizando con un video de referencia, lo que permite reshotear o doblar sin re-renderizar toda la escena.
- Prototipado rapido de storyboards: `runway-image-to-video` anima keyframes o ilustraciones estaticas para validar ritmo y dinamica antes de una produccion mayor.
- Automatizacion dentro de agentes LLM: al exponer los endpoints via MCP (`https://api.muapi.ai/mcp`), un agente en Claude o Cursor puede generar o transformar videos a partir de instrucciones en lenguaje natural dentro de un flujo de trabajo.
- Optimizacion de costes en lotes: usar el endpoint `estimate-cost` antes de generar lotes grandes para presupuestar correctamente, dado que determinados inputs como medios de referencia pueden incrementar el coste.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- No hay pesos del modelo: la inferencia se ejecuta en la infraestructura de MuAPI, por lo que no se requiere GPU local para generar video.
- El cliente solo necesita capacidad de realizar peticiones HTTP (curl, Python, etc.) y, en el caso de MCP, un cliente compatible (Claude, Cursor) con conexion HTTPS.
- Latencia y throughput: no disponibles; el flujo es asincrono mediante `request_id` y consulta al endpoint `/predictions/REQUEST_ID/result`.
- Opciones de despliegue locales (vLLM, llama.cpp, Ollama, TGI): no aplicables, ya que es una API gestionada.

## Comparativa con modelos similares

| Servicio o modelo | Tipo | Duracion | Resolucion | Precio de referencia | Licencia o acceso |
|---|---|---|---|---|---|
| Runway via MuAPI (este repositorio) | API alojada de texto/imagen/video a video | 5 u 8 s | 720p/1080p | desde 0,15 USD/peticion | MIT para el codigo de ejemplo; acceso bajo API de pago |
| Runway API oficial | API de pago de Runway | no disponible en esta ficha | no disponible en esta ficha | no disponible | servicio de Runway |
| Otras APIs de video a traves de MuAPI | APIs alojadas | no disponible | no disponible | no disponible | depende del proveedor |
| Modelos open source de video a video o texto a video | pesos abiertos | no disponible | no disponible | sin coste de API | licencias variadas |

Nota: los datos comparativos de terceros no estaban incluidos en la informacion proporcionada; las celdas marcadas como "no disponible" no deben interpretarse como ausencia de dichos servicios, sino como falta de datos verificados en este material.

## Limitaciones y advertencias
- El repositorio **no contiene pesos**; solo es una guia de integracion y codigo de ejemplo bajo MIT. La licencia MIT del repositorio no se extiende al uso de la API de Runway ni de MuAPI.
- MuAPI es un servicio independiente y **no** es la API oficial de Runway; la disponibilidad y la calidad estan sujetas a terceros.
- El servicio es de pago por peticion; los precios indicados se tomaron el 30 de diciembre de 2026 y pueden cambiar. Inputs adicionales como media de referencia pueden incrementar el coste.
- Todas las salidas estan limitadas a clips cortos (5 u 8 segundos) y a las relaciones de aspecto y resoluciones listadas; no hay indicios de videos largos ni de control por fotograma.
- El idioma declarado es unicamente `en`; no hay garantia de funcionamiento correcto con prompts en castellano u otros idiomas.
- No se han publicado datos de sesgos, tasas de alucionacion o evaluaciones de calidad; en produccion conviene validar manualmente los resultados.
- La salida debe cumplir los terminos de MuAPI y la legislacion aplicable; se recuerda en la model card.
- Al no disponerse de especificaciones de arquitectura ni de benchmarks, no es posible evaluar comparativamente la calidad frente a alternativas con datos verificados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Muapi/Runway-API
- Runway en MuAPI: https://muapi.ai/runway
- Playground de texto a video: https://muapi.ai/playground/runway-text-to-video
- Obtener clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- URL base de la API REST: https://api.muapi.ai/api/v1
- Endpoint de estimacion de coste: https://api.muapi.ai/api/v1/models/runway-text-to-video/estimate-cost
