# Muapi/Nano-Banana-Pro-API

## Resumen

Nano Banana Pro API es un repositorio de integracion que documenta el acceso, a traves de la API REST alojada de MuAPI, a los modelos de generacion y edicion de imagenes Nano Banana Pro de Google DeepMind (sucesores del original Nano Banana, tambien conocido como Gemini 2.5 Flash Image). El repositorio no contiene pesos del modelo: es una guia de integracion para un servicio de pago operado por MuAPI, un proveedor independiente que no es la API oficial de Google.

El modelo resuelve dos tareas: generacion de imagen a partir de texto (text-to-image) y edicion de imagen a partir de una o varias imagenes de referencia mas un prompt (image-to-image). La API expone dos endpoints, `POST /nano-banana-pro` y `POST /nano-banana-pro-edit`, con control de relacion de aspecto (diez proporciones, de `1:1` a `21:9`) y de resolucion (`1k`, `2k`, `4k`), con un precio por peticion de 0,12 USD para 1k y 2k y de 0,18 USD para 4k.

Es relevante ahora porque permite integrar un modelo de imagen de ultima generacion sin desplegar infraestructura de inferencia, con soporte de MCP (Model Context Protocol) para agentes y clientes como Claude o Cursor, y con un esquema OpenAPI publicado para generacion de clientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario de Google DeepMind; el repositorio no publica detalles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el codigo de ejemplo; el servicio es de pago y propietario) |
| Formato de pesos | no disponible (el repositorio no contiene pesos; acceso via API REST) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la documentacion disponible. La model card indica unicamente que Nano Banana Pro es la siguiente generacion de los modelos de generacion y edicion de imagen de Google DeepMind, sucesora del original Nano Banana (Gemini 2.5 Flash Image), con mejoras en resolucion y capacidades de edicion. No se detallan el tipo de red (difusion, transformer multimodal u otra), el numero de parametros, el volumen de datos de entrenamiento ni si se emplearon tecnicas de ajuste como RLHF o DPO.

La innovacion destacable desde el punto de vista de integracion no es arquitectonica sino de acceso: MuAPI expone el modelo mediante una API REST con un esquema OpenAPI (`openapi.json`), un servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con bearer token) y un endpoint de estimacion de coste (`estimate-cost`) que permite consultar el precio antes de lanzar peticiones. El flujo de inferencia es asincrono: se envia la peticion, se recibe un `request_id` y se consulta el resultado en `GET /predictions/REQUEST_ID/result`.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con prompt obligatorio.
- Edicion de imagenes (image-to-image) a partir de una lista de imagenes de referencia (`images_list`) y un prompt.
- Control de relacion de aspecto: `1:1`, `3:4`, `4:3`, `9:16`, `16:9`, `3:2`, `2:3`, `5:4`, `4:5` y `21:9`, con valor por defecto `1:1`.
- Control de resolucion de salida: `1k`, `2k` y `4k`, con valor por defecto `1k`.
- Integracion mediante API REST con autenticacion por cabecera `x-api-key`.
- Soporte de MCP (Model Context Protocol) sobre HTTP con bearer token, compatible con clientes como Claude o Cursor.
- Esquema OpenAPI publicado para generacion automatica de clientes.
- Idioma de los prompts documentado: ingles (`en`).
- No se documentan capacidades de video, audio, tool calling generico ni razonamiento multi-paso.

## Casos de uso

- Generacion de imagenes para marketing y redes sociales: el endpoint `nano-banana-pro` acepta relaciones de aspecto como `9:16` o `16:9`, adecuadas para stories y banners, con resolucion configurable hasta `4k` para piezas de impresion o pantallas de alta densidad.
- Edicion de producto en comercio electronico: con `nano-banana-pro-edit` y `images_list` se pueden pasar fotos del producto y un prompt para recolocar el fondo o ajustar la iluminacion, manteniendo la referencia visual del articulo original.
- Creacion de ilustraciones para documentacion tecnica o blogs: un flujo submit-and-poll desde Python (el repositorio incluye `generate.py`) permite generar lotes de imagenes desde un pipeline de publicacion sin gestionar GPUs.
- Prototipado rapido de conceptos visuales: el endpoint `estimate-cost` permite calcular el coste antes de lanzar un lote, lo que facilita iterar sobre prompts con presupuesto controlado (0,12 USD por imagen en 1k y 2k).
- Integracion en agentes y asistentes via MCP: registrando el servidor `https://api.muapi.ai/mcp` en un cliente compatible, un agente puede invocar la generacion o edicion de imagenes como una herramienta mas dentro de una conversacion.
- Automatizacion de variantes creativas: combinando el parametro `aspect_ratio` con distintos prompts se pueden producir variantes de una misma escena para test A/B de creatividades, con coste lineal por peticion.
- Generacion de fondos y recursos para interfaces: la resolucion `4k` y proporciones como `21:9` permiten crear cabeceras y fondos de escritorio para productos digitales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere hardware local: el modelo se consume como API REST alojada por MuAPI.
- VRAM estimada para inferencia local: no disponible (no se distribuyen pesos).
- GPU recomendadas: no aplica; la inferencia se ejecuta en la infraestructura de MuAPI.
- Cabe en consumer GPU: no aplica, al no existir despliegue local documentado.
- Opciones de despliegue: cliente HTTP propio (curl, Python), servidor MCP remoto (`https://api.muapi.ai/mcp`) y generacion de clientes a partir de `openapi.json`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un servicio de imagen propietario.
- Latencia y throughput estimados: no disponibles; el flujo es asincrono con `request_id` y consulta posterior del resultado, sin cifras publicadas de tiempo por peticion.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Parametros | Contexto | Licencia | Precio |
|---|---|---|---|---|---|
| Nano Banana Pro (via MuAPI) | API REST de pago | no disponible | no disponible | MIT solo para el codigo de ejemplo | 0,12 USD (1k/2k), 0,18 USD (4k) |
| Nano Banana original (Gemini 2.5 Flash Image) | API de Google | no disponible | no disponible | propietaria | no disponible en la informacion |
| Otros modelos text-to-image open source | pesos descargables | no disponible en la informacion | no disponible | variable | gratuito en local |

La comparativa se limita a lo documentado: el repositorio menciona explicitamente que Nano Banana Pro sucede al original Nano Banana (Gemini 2.5 Flash Image) y que MuAPI no es la API oficial de Google. No se proporcionan datos de rendimiento ni de precios de alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo.
- MuAPI es un servicio independiente y no la API oficial de Google; la disponibilidad, el precio y el comportamiento del modelo dependen de un tercero.
- La licencia MIT cubre unicamente el codigo de ejemplo del repositorio, no el modelo ni el servicio, que son de pago y propietarios.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; las entradas como medios de referencia pueden incrementar el coste.
- El idioma documentado es unicamente ingles (`en`); no se garantiza el rendimiento con prompts en castellano.
- Riesgo de sesgo y de alucinacion visual: no se documentan evaluaciones de sesgo ni de fidelidad de la generacion en la informacion disponible.
- Las salidas deben cumplir los terminos de MuAPI y la legislacion aplicable; no se detallan restricciones adicionales de contenido.
- El flujo asincrono exige gestionar `request_id` y sondeo del resultado, lo que anade complejidad frente a una llamada sincrona.
- No se documentan limites de tasa, cuotas ni acuerdos de nivel de servicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Nano-Banana-Pro-API
- Nano Banana Pro en MuAPI: https://muapi.ai/nano-banana
- Playground: https://muapi.ai/playground/nano-banana-pro
- Obtencion de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base URL de la API: https://api.muapi.ai/api/v1
