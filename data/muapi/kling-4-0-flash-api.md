# Muapi/Kling-4.0-Flash-API

## Resumen

Kling 4.0 Flash API no es un modelo de pesos abiertos, sino la guía de integración de MuAPI para invocar el modelo de generación de vídeo Kling 4.0 Flash de Kling AI a través de una API REST alojada. El repositorio no contiene pesos: contiene ejemplos de llamadas, definiciones de endpoints, precios y configuración para MCP, OpenAPI y clientes como Claude o Cursor. El modelo subyacente genera vídeo de texto a vídeo, de primer fotograma a vídeo y de referencias a vídeo.

La propuesta de valor es el acceso gestionado: una única clave de API de MuAPI permite llamar a tres endpoints que producen clips de 3 a 20 segundos en 720p con audio nativo. El precio publicado en la información disponible es de 0,47 USD por petición de 5 segundos y 1,88 USD por una de 20 segundos, consultado el 30 de diciembre de 2026 en el endpoint de estimación de coste.

Es relevante ahora porque MuAPI comercializa un modelo cerrado de terceros con una capa de integración agnóstica de proveedor: no requiere GPU propia, expone una API REST sencilla y ofrece un servidor MCP remoto para integrarlo en agentes. Conviene tener claro que MuAPI no es la API oficial de Kling AI y que la licencia MIT del repositorio cubre solo el código de ejemplo, no los modelos ni el servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo cerrado accedido mediante API REST alojada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como ventana de tokens; el prompt admite hasta 8000 caracteres |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | MIT para el código de ejemplo del repositorio; acceso al modelo mediante API de pago sujeta a los términos de MuAPI y de Kling AI |
| Formato de pesos | No disponible; no se publican pesos, solo API REST y servidor MCP |

| Parametro especifico del servicio | Valor |
|---|---|
| Duración del clip | 3 a 20 segundos (valor por defecto: 5) |
| Resolución | 720p (valor por defecto) |
| Relaciones de aspecto | `16:9`, `9:16`, `1:1`, `21:9`; en referencia a vídeo también `auto` |
| Audio | Audio nativo |
| Entradas de referencia | Hasta 10 imágenes, 5 vídeos y 7 elementos con nombre en referencia a vídeo |
| Endpoints | `POST /kling-4.0-flash-text-to-video`, `POST /kling-4.0-flash-keyframe-to-video`, `POST /kling-4.0-flash-reference-to-video` |
| URL base | `https://api.muapi.ai/api/v1` |
| Precio por petición | 0,47 USD (5 s) a 1,88 USD (20 s) para los tres endpoints, según la información de la model card |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de Kling 4.0 Flash, el número de parámetros, la composición del conjunto de entrenamiento, el volumen de tokens o las técnicas de alineación (RLHF, DPO u otras). El repositorio es un documento de integración de MuAPI: no incluye model card técnica del modelo subyacente ni referencias a un paper.

Lo que sí documenta la model card es la capa de acceso. MuAPI ofrece tres rutas HTTP con autenticación por cabecera `x-api-key`, un patrón asíncrono de envío y sondeo (`request_id` y consulta a `/predictions/REQUEST_ID/result`), un endpoint de estimación de coste (`/models/kling-4.0-flash-text-to-video/estimate-cost`), un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte HTTP streameable y autenticación por token bearer, y un archivo `openapi.json` que describe la superficie de la API.

El endpoint de keyframe acepta la dirección del primer fotograma referenciable en el prompt como `@first_frame`. El endpoint de referencia a vídeo permite nombrar elementos, imágenes y vídeos y referenciarlos en el prompt con etiquetas `@`, además de conservar el sonido original del vídeo de entrada mediante el campo `keep_original_sound`, que por defecto es `false`.

## Capacidades

- Generación de vídeo a partir de texto: clips de 3 a 20 segundos en 720p con audio nativo.
- Animación de un primer fotograma fijo, referenciable en el prompt como `@first_frame`.
- Generación condicionada por referencias múltiples: hasta 10 imágenes, 5 vídeos y 7 elementos nombrados, referenciables en el prompt con etiquetas `@`.
- Control de formato de salida: relaciones de aspecto `16:9`, `9:16`, `1:1` y `21:9`, además de `auto` en el modo de referencia a vídeo.
- Prompts largos: hasta 8000 caracteres por petición.
- Conservación opcional del audio original de los vídeos de referencia (`keep_original_sound`).
- Integración con agentes mediante MCP remoto (HTTP streameable con bearer token) y descripción OpenAPI.
- Patrón asíncrono con identificador de petición y sondeo de resultado.
- Soporte lingüístico limitado al inglés en las etiquetas del repositorio; no se documentan capacidades multilingües.

## Casos de uso

- Publicidad y redes sociales de formato corto: generar clips verticales o cuadrados de 3 a 20 segundos en 720p a partir de prompts de hasta 8000 caracteres, con las relaciones de aspecto `9:16` y `1:1` disponibles para adaptarse a cada plataforma sin reencuadre posterior.
- Animación de storyboards y fotogramas clave: usar el endpoint de keyframe para animar la primera viñeta de una escena, referenciando la imagen como `@first_frame` en el prompt para describir el movimiento y el audio esperados.
- Vídeo con personajes o productos recurrentes: el endpoint de referencia a vídeo admite hasta 10 imágenes, 5 vídeos y 7 elementos con nombre, lo que permite mantener la apariencia de un mismo sujeto entre planos dentro de una petición.
- Prototipado de anuncios a bajo coste: a 0,47 USD por un clip de 5 segundos, es viable generar varias variantes de una misma idea y seleccionar las mejores antes de producir en mayor calidad.
- Integración en pipelines de agentes: mediante el servidor MCP remoto o el archivo OpenAPI, un agente puede invocar la generación de vídeo como una herramienta más y encadenar sondeo del resultado y publicación.
- Edición que conserva el audio original: con `keep_original_sound` activado y vídeos de referencia (hasta 5), se pueden generar variantes visuales manteniendo la pista sonora existente.
- Generación de cortinillas y cabeceras: clips cortos de 3 a 5 segundos en `21:9` para transiciones, fondos animados o cabeceras de web y vídeo.
- Automatización de catálogo audiovisual: llamar a la API desde un script de línea de comandos o un cliente Python de envío y sondeo para procesar lotes de prompts; conviene consultar antes el endpoint `estimate-cost` para presupuestar tiradas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad, FVD, CLIP-Score ni comparaciones cuantitativas con otros modelos de generación de vídeo. Tampoco se documentan latencias ni throughput del servicio.

## Requisitos de hardware

- El modelo no se ejecuta en hardware propio: la inferencia ocurre en la infraestructura de MuAPI y se consume mediante HTTPS.
- No se requiere VRAM, GPU ni almacenamiento local para los pesos.
- Cualquier máquina con acceso a red y capacidad de realizar peticiones HTTP puede actuar como cliente, incluidos portátiles modestos y funciones sin servidor.
- El único coste es la tarifa por petición en API: 0,47 USD por clip de 5 segundos y 1,88 USD por clip de 20 segundos, según los datos consultados el 30 de diciembre de 2026; la propia model card advierte de que los precios pueden cambiar y de que las entradas de referencia pueden encarecer la petición.
- Despliegue: cliente REST propio, cliente Python de envío y sondeo como el `generate.py` incluido, servidor MCP remoto para Claude o Cursor, o generación de clientes a partir de `openapi.json`.
- Latencia y throughput: no disponibles. El patrón es asíncrono, con `request_id` y sondeo posterior, por lo que no se garantiza una respuesta síncrona.
- No hay opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI) porque no existen pesos públicos.

## Comparativa con modelos similares

La información disponible no describe modelos competidores ni incluye datos comparativos de calidad. La tabla siguiente recoge únicamente lo que sí consta sobre el acceso y la licencia, y deja explícitos los campos no disponibles en lugar de estimarlos.

| Característica | Kling 4.0 Flash vía MuAPI | Alternativas de la misma categoría |
|---|---|---|
| Tipo de acceso | API REST alojada de pago, servidor MCP remoto | No disponible en la información proporcionada |
| Pesos descargables | No | No disponible en la información proporcionada |
| Parámetros y arquitectura | No disponible | No disponible en la información proporcionada |
| Longitud de vídeo | 3 a 20 s, 720p, audio nativo | No disponible en la información proporcionada |
| Precio | 0,47 a 1,88 USD por petición | No disponible en la información proporcionada |
| Licencia | MIT solo para el código de ejemplo del repositorio | No disponible en la información proporcionada |
| Rendimiento comparado | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Este repositorio no contiene pesos: no es posible un despliegue local, un ajuste fino ni una ejecución offline.
- MuAPI es un servicio independiente y no la API oficial de Kling AI; la disponibilidad, los precios y las condiciones dependen de un tercero.
- La licencia MIT del repositorio cubre únicamente el código de ejemplo; el uso del modelo a través de la API está sujeto a los términos de MuAPI y de Kling AI, que deben revisarse antes de un uso comercial.
- Los precios indicados se leyeron en el endpoint de estimación de coste el 30 de diciembre de 2026 y pueden cambiar; las entradas de referencia pueden añadir coste, por lo que conviene consultar `estimate-cost` antes de tiradas grandes.
- La model card solo etiqueta el idioma inglés; el rendimiento con prompts en castellano no está documentado.
- No hay información pública sobre sesgos, modo de fallo, tasas de artefactos o alucinaciones visuales del modelo subyacente.
- Las salidas generadas deben cumplir los términos de MuAPI y la legislación aplicable; la responsabilidad sobre el contenido y los derechos de las imágenes o vídeos de referencia recae en quien invoca la API.
- El metadato del repositorio declarado es `inference: false`: no se debe asumir inferencia local ni un endpoint de inferencia de Hugging Face.
- El repositorio figura con 0 descargas y 0 me gusta en la fecha de consulta, por lo que no hay señales de adopción ni de soporte comunitario.
- No se documentan límites de tasa, acuerdos de nivel de servicio ni políticas de retención de datos de las peticiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Kling-4.0-Flash-API
- Kling 4.0 Flash en MuAPI: https://muapi.ai/kling-4-flash
- Playground de texto a vídeo: https://muapi.ai/playground/kling-4.0-flash-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- URL base de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Endpoint de estimación de coste: https://api.muapi.ai/api/v1/models/kling-4.0-flash-text-to-video/estimate-cost
