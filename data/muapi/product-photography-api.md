# Muapi/Product-Photography-API

## Resumen

El repositorio Muapi/Product-Photography-API no contiene pesos de un modelo: es una guía de integración para acceder a una API REST alojada de generación de fotografías de producto mediante *image-to-image*. La API expone dos endpoints, `POST /ai-product-photography` y `POST /ai-product-shot`, que reciben una imagen del producto (y, en el primer caso, también una imagen de persona y un prompt) y devuelven una imagen con iluminación de estudio, escena lifestyle o fondo creativo. El servicio está operado por Muapi, un proveedor independiente, y no es la API oficial del fabricante del modelo subyacente.

La ficha es relevante para desarrolladores que necesiten integrar generación de imágenes comerciales sin gestionar infraestructura de inferencia: el precio publicado es de 0,05 USD por petición en `ai-product-photography` y 0,02 USD en `ai-product-shot`, con salida asíncrona basada en `request_id` y consulta de resultado. El modelo subyacente, su arquitectura, tamaño y contexto no se detallan en la model card; el repositorio solo documenta el contrato HTTP, la autenticación por clave (`x-api-key`) y un servidor MCP remoto.

El interés actual radica en el patrón de distribución: un repositorio de Hugging Face sin pesos, con licencia MIT limitada al código de ejemplo, que actúa como capa de acceso a una API de pago y ofrece soporte MCP para integrarse en agentes y asistentes con herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (API alojada; el modelo subyacente no se documenta) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (etiqueta `en`); el prompt se envía como texto libre |
| Licencia | MIT, aplicable únicamente al código de ejemplo del repositorio, no a los pesos ni al servicio |
| Formato de pesos | no disponible (el repositorio no contiene pesos; solo `openapi.json`, `generate.py` y `mcp_config.json`) |
| Tarea declarada (`pipeline_tag`) | image-to-image |
| Tipo de acceso | REST API alojada, pago por petición |
| Autenticación | cabecera `x-api-key` (HTTP) o `Authorization: Bearer` en MCP |
| URL base | `https://api.muapi.ai/api/v1` |
| Endpoints | `POST /ai-product-photography`, `POST /ai-product-shot`, `GET /predictions/{id}/result`, `POST /models/{id}/estimate-cost` |
| Campos de entrada (`ai-product-photography`) | `prompt` (obligatorio), `person_image_url` (obligatorio), `product_image_url` (obligatorio) |
| Campos de entrada (`ai-product-shot`) | `scene_description` (obligatorio), `image_url` (obligatorio) |
| Precio de referencia (30 de diciembre de 2026) | 0,05 USD por petición en `ai-product-photography`; 0,02 USD en `ai-product-shot` |
| MCP | servidor remoto en `https://api.muapi.ai/mcp`, transporte streamable HTTP |
| Inferencia en el repositorio | no (`inference: false`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo que genera las imágenes: la model card no indica si es un modelo de difusión, un transformer de flujo o una variante híbrida, ni tampoco el número de parámetros, la resolución nativa de salida o si emplea etapas de control de composición como ControlNet, IP-Adapter o referencias de identidad. El repositorio solo describe el envoltorio de servicio: una llamada REST que acepta URLs de imágenes y texto, devuelve un identificador de petición y expone un endpoint de consulta de resultado, lo que implica un procesamiento asíncrono en cola.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens o de pares imagen-texto, la composición del dataset ni si se aplicó ajuste por preferencias (RLHF o DPO). La única señal sobre el tipo de procesamiento es el campo `person_image_url` en `ai-product-photography`, que sugiere una etapa de composición o preservación de sujeto (por ejemplo, inserción del producto en escenas con personas), aunque el mecanismo concreto no está documentado.

## Capacidades

- Generación de imágenes de producto tipo estudio a partir de una imagen del artículo y una descripción textual (`ai-product-shot`).
- Composición con personas: `ai-product-photography` exige una imagen de persona y una imagen de producto, además del prompt, para generar escenas donde el producto aparece en contexto de uso.
- Control por lenguaje natural de la escena, la iluminación y el fondo mediante `prompt` y `scene_description`.
- Creación de fondos de estudio, lifestyle o creativos para e-commerce, publicidad y catálogos.
- Procesamiento asíncrono con `request_id` y consulta posterior del resultado.
- Integración mediante MCP (streamable HTTP con bearer token) en clientes compatibles como Claude, y mediante configuración de Cursor.
- Llamada directa por HTTP con cualquier cliente; se incluye un script de Python (`generate.py`) que implementa el patrón de envío y sondeo reutilizable con otras rutas del proveedor.
- Estimación de coste previa a la ejecución mediante `estimate-cost`.
- No se documentan capacidades de vídeo, audio, edición iterativa de imagen, ni edición con máscaras.

## Casos de uso

- Catálogo de e-commerce a escala: subir la foto del producto y un `scene_description` para obtener una imagen limpia de estudio con `ai-product-shot`, a 0,02 USD por pieza, apto para fichas de producto con coste predecible frente a una sesión fotográfica.
- Fotografía lifestyle con modelo humano: usar `ai-product-photography` con la imagen de una persona y la del producto para mostrar el artículo en uso con iluminación controlada, reduciendo la necesidad de dirección de arte y castings.
- Campañas de anuncios y creatividades para redes: generar varias variantes de fondo y contexto a partir de la misma imagen base para pruebas A/B de creatividades.
- Automatización de marketplace: integrar el endpoint de creación y el de consulta de resultado en un pipeline que procese lotes de imágenes nuevas de un inventario y devuelva URLs listas para publicar.
- Agentes conversacionales para comercio electrónico: exponer la API a través del servidor MCP de Muapi para que un asistente con herramientas genere una imagen del artículo solicitado por el usuario dentro de la conversación.
- Prototipado rápido de campañas: usar `estimate-cost` antes de lanzar un lote y validar coste por unidad (0,02-0,05 USD) sin aprovisionar GPU ni contenedores.
- Producción de contenido para catálogos impresos: generar vistas de estudio con fondos neutros y luz consistente para maquetación, evitando retoque manual de fondos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (tipo FID, CLIP score o evaluaciones de fidelidad al producto), ni comparativas de calidad frente a otros servicios.

## Requisitos de hardware

- No requiere GPU local: la inferencia se ejecuta en la infraestructura de Muapi y el cliente solo necesita poder realizar peticiones HTTPS a `api.muapi.ai`.
- Compatible con cualquier máquina con salida a internet, incluido un portátil sin GPU dedicada.
- No aplican opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI): no hay pesos publicados y `inference: false`.
- Latencia y throughput: no disponibles. El flujo es asíncrono (crear petición y consultar `request_id/result`), lo que sugiere colas de procesamiento; no se publican tiempos de respuesta ni límites de tasa.
- Consideraciones de red y almacenamiento: los campos `image_url`, `person_image_url` y `product_image_url` exigen URLs accesibles públicamente, por lo que conviene un bucket o CDN propio para los archivos de entrada.

## Comparativa con modelos similares

No se dispone de datos técnicos del modelo subyacente, por lo que la comparación se limita al formato de acceso y a los modelos de código abierto de generación de imagen a los que se recurre habitualmente para esta misma tarea.

| Solución | Tipo | Pesos disponibles | Licencia | Coste por imagen | Control local |
|---|---|---|---|---|---|
| Muapi/Product-Photography-API | API REST alojada con soporte MCP | No | MIT solo para el código de ejemplo | 0,02-0,05 USD (referencia del 30-12-2026) | No |
| FLUX.1 (variantes) | Modelo de difusión | Sí | según variante (Apache 2.0 en schnell; otra en dev) | 0 en local | Sí, requiere GPU |
| Stable Diffusion XL | Modelo de difusión | Sí | CreativeML OpenRAIL++-M | 0 en local | Sí, requiere GPU |
| Imagen / DALL-E vía API de terceros | API alojada | No | términos del proveedor | según tarifa del proveedor | No |

Nota: los datos de los modelos abiertos de la tabla son de referencia general del sector y no proceden de la model card analizada; el modelo exacto que sirve Muapi no está identificado.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible desplegar el modelo en local ni auditar su comportamiento; el uso depende íntegramente del servicio de Muapi.
- Muapi se declara como servicio independiente, no como la API oficial del fabricante del modelo; la disponibilidad, el modelo subyacente y la calidad pueden cambiar sin previo aviso.
- Licencia MIT aplicable solo al código de ejemplo: no otorga derechos sobre el modelo, el servicio ni las imágenes generadas. Las salidas quedan sujetas a los términos de Muapi y a la legislación aplicable, cosa que conviene revisar antes de uso comercial.
- El precio es dinámico y depende de parámetros de entrada; el propio autor recomienda consultar `estimate-cost` antes de ejecuciones grandes, y se advierte de que las imágenes de referencia u otras entradas pueden incrementar el coste.
- Idiomas: la etiqueta del repositorio es solo inglés; no hay evidencia de calidad de prompts en castellano.
- Riesgo de alucinación visual: al ser un sistema generativo de imagen a imagen, puede alterar la forma, el color, los logotipos o el texto impreso del producto; en catálogos regulados (etiquetado, alimentación, cosmética) esto requiere verificación humana.
- No se documentan políticas de moderación, de retención de datos ni de tratamiento de imágenes de personas, factor relevante cuando se envía `person_image_url` por implicaciones de privacidad y derechos de imagen.
- Repositorio con 0 descargas y 0 likes y creado el 30 de diciembre de 2026: no hay evidencia de uso, comunidad ni mantenimiento.
- No se publican límites de tasa (rate limits), acuerdos de nivel de servicio ni garantías de disponibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Product-Photography-API
- Página del servicio en Muapi: https://muapi.ai/product-photography-api
- Playground: https://muapi.ai/playground/ai-product-photography
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Product-Photography-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
