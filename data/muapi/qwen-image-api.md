# Muapi/Qwen-Image-API

## Resumen

Muapi/Qwen-Image-API no es un modelo con pesos publicados, sino una guía de integración para acceder mediante una API REST alojada y de pago a la familia de modelos de generación de imágenes Qwen Image de Alibaba. El repositorio lo mantiene Muapi, un servicio independiente que no es la API oficial de Alibaba, y expone seis endpoints bajo la URL base `https://api.muapi.ai/api/v1`: `qwen-image`, `qwen-image-2.0`, `qwen-image-2.0-pro`, `qwen3-text-to-image`, `qwen3-pro-text-to-image` y `qwen-image-edit`.

La propuesta resuelve el acceso a modelos de texto-a-imagen e imagen-a-imagen sin necesidad de infraestructura propia: una única clave de API da acceso a generación desde prompt, edición de imágenes existentes con instrucciones en lenguaje natural y, en las variantes Qwen 3.0, reescritura inteligente del prompt y salidas en resolución 1k o 2k. El precio publicado por petición oscila entre 0,03 y 0,09 USD según el modelo y la resolución, lo que sitúa la barrera de entrada en un coste por uso muy bajo.

El repositorio no contiene pesos, arquitectura, número de parámetros ni datos de entrenamiento de los modelos subyacentes; toda la información disponible es operativa (endpoints, campos de entrada, precios, ejemplos de llamada y configuración de MCP). La licencia MIT declarada cubre únicamente el código de ejemplo, no los modelos de Alibaba. Además, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta (30 de diciembre de 2026), por lo que debe tratarse como documentación de integración y no como un artefacto de modelo verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos subyacentes de Alibaba; el repositorio no publica arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en `qwen3-text-to-image` y `qwen3-pro-text-to-image` el prompt admite hasta 800 caracteres y el `negative_prompt` hasta 5000) |
| Tipos de cuantizacion | no disponible (servicio alojado; no se ofrecen pesos) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT (solo cubre el código de ejemplo; los modelos son de Alibaba y de Muapi) |
| Formato de pesos | no disponible (el repositorio no contiene pesos; la salida de imagen es PNG o JPEG en las variantes Qwen 3.0) |

## Arquitectura y entrenamiento

No disponible. El repositorio es una guía de integración de una API alojada y no documenta la arquitectura de los modelos Qwen Image subyacentes, el número de parámetros, la composición del dataset de entrenamiento ni si se aplicó RLHF, DPO o algún tipo de ajuste por preferencias. La model card tampoco indica si los modelos emplean difusión, transformers con cuantización latente u otra familia de generadores.

La única información técnica que trasciende es de nivel de producto: los endpoints `qwen3-text-to-image` y `qwen3-pro-text-to-image` incorporan reescritura automática de prompt (`prompt_extend`, activada por defecto) y aceptan un `negative_prompt` de hasta 5000 caracteres, mientras que `qwen-image-edit` toma una `image_url` y un prompt de edición para modificar la imagen base. Las variantes 2.0 y 2.0 Pro se describen en la documentación como mejoras de realismo y fidelidad, sin detalle técnico adicional.

## Capacidades

- Generación de imágenes a partir de texto en "varios estilos, desde realista hasta artístico" según la propia documentación, orientada a visuales creativos, fotografía de producto y arte conceptual.
- Generación de imagen a partir de una imagen existente mediante `qwen-image-edit`, con instrucciones de edición en lenguaje natural (reemplazar objetos, cambiar colores, añadir elementos).
- Control de relación de aspecto en todas las variantes: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`, `9:21`, `3:2`, `2:3`.
- Generación de varias imágenes por petición en `qwen-image` (`num_images` de 1 a 4).
- Resolución seleccionable 1k o 2k en las variantes Qwen 3.0, con salida en `png` o `jpeg`.
- Reescritura automática del prompt (`prompt_extend`) en las variantes Qwen 3.0 y prompt negativo (`negative_prompt`) de hasta 5000 caracteres.
- Exposición como API REST con patrón de envío y sondeo (`request_id` seguido de consulta de resultado).
- Integración con agentes mediante servidor MCP remoto (`https://api.muapi.ai/mcp`, transport HTTP con streaming y autenticación por bearer token) y cliente de configuración para Cursor.
- Especificación OpenAPI incluida (`openapi.json`) y estimación de coste previa (`/models/qwen-image/estimate-cost`).
- No consta soporte de tool calling en el sentido de function calling del modelo; la integración es vía llamadas HTTP a endpoints.

## Casos de uso

- Fotografía de producto para comercio electrónico: `POST /qwen-image` o `qwen-image-2.0` con un prompt descriptivo y relación de aspecto `1:1` o `3:4` permite generar variantes de bodegón para fichas de producto a 0,03 o 0,04 USD por petición, y `qwen-image-edit` permite modificar fotografías reales existentes sin regenerar desde cero.
- Arte conceptual y lluvia de ideas visual: `qwen-image` admite `num_images` de hasta 4, de modo que un único prompt devuelve varias alternativas para evaluar dirección artística antes de producir en mayor cantidad.
- Edición conversacional de imágenes: `POST /qwen-image-edit` con `image_url` y un prompt del tipo "sustituye la tetera por una taza" permite flujos de retoque asistido donde el usuario describe el cambio en lenguaje natural en lugar de usar máscaras o capas.
- Generación de banners y materiales para redes: las relaciones de aspecto `16:9`, `9:16`, `21:9` y `1:1` cubren formatos de cabecera web, story vertical, formato panorámico y cuadrado, y el campo `aspect_ratio` evita recortes posteriores.
- Maquetación editorial con resolución seleccionable: las variantes `qwen3-text-to-image` y `qwen3-pro-text-to-image` permiten elegir `2k` (0,05 y 0,08 USD respectivamente) cuando la imagen va destinada a impresión o a un fondo de pantalla grande, y `prompt_extend` reescribe el prompt para obtener mayor detalle.
- Prototipado de interfaces para aplicaciones de terceros: el archivo `openapi.json` y el patrón de sondeo con `request_id` permiten generar un cliente tipado y montar un backend de generación de imágenes sin gestionar modelos ni GPU.
- Agentes y asistentes con MCP: registrar `https://api.muapi.ai/mcp` en Claude o Cursor permite que un agente invoque directamente la generación o edición de imágenes como una herramienta más dentro de un flujo multi-paso (por ejemplo, redactar una descripción, generar la imagen y adjuntarla a un documento).
- Estimación de costes en producción: la llamada de estimación de coste antes de un lote grande, junto al precio fijo por petición, facilita el presupuesto previo de proyectos de contenido visual masivo (mil imágenes en `qwen-image` a 0,03 USD serían 30 USD a precio de 30 de diciembre de 2026).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye FID, CLIP score, Elo de arena de imágenes ni ninguna otra métrica cuantitativa de calidad, ni compares con DALL-E, Midjourney, Stable Diffusion o Flux.

## Requisitos de hardware

- Inferencia: no aplica, es un servicio alojado; no se descarga ni ejecuta ningún modelo en local. El requisito hardware del usuario es únicamente conectividad HTTPS hacia `https://api.muapi.ai`.
- GPU recomendadas: no disponible (la infraestructura corre a cargo de Muapi y no se documenta).
- GPU de consumo: no aplica; el repositorio no contiene pesos que puedan ejecutarse en una GPU local.
- Despliegue: cualquier cliente capaz de hacer peticiones HTTP, incluidos `curl`, Python (ejemplo `generate.py` con envío y sondeo de resultados), así como agentes con soporte MCP (Claude, Cursor mediante `mcp_config.json`).
- Latencia y rendimiento: no disponibles. La API usa un modelo asíncrono de envío y consulta posterior del resultado por `request_id`, por lo que la latencia total incluye encolado y sondeo.
- Limitación de coste: las peticiones con medios de referencia pueden incrementar el precio según la documentación; el precio mostrado corresponde a opciones por defecto.

## Comparativa con modelos similares

No disponible: el repositorio no documenta los modelos subyacentes ni ofrece benchmarks que permitan comparar con alternativas como DALL-E 3, Midjourney, Flux o Stable Diffusion. A título meramente operativo, los seis endpoints del mismo proveedor se diferencian así:

| Endpoint | Tipo | Precio por petición (USD) | Particularidades documentadas |
|---|---|---|---|
| `qwen-image` | texto a imagen | 0,03 | Hasta 4 imágenes por petición |
| `qwen-image-2.0` | texto a imagen | 0,04 | Realismo mejorado |
| `qwen-image-2.0-pro` | texto a imagen | 0,09 | Máximo realismo y fidelidad |
| `qwen3-text-to-image` | texto a imagen | 0,03 (1k), 0,05 (2k) | Reescritura de prompt, prompt negativo, varias relaciones de aspecto |
| `qwen3-pro-text-to-image` | texto a imagen | 0,04 (1k), 0,08 (2k) | Igual que el anterior con mayor detalle |
| `qwen-image-edit` | imagen a imagen | 0,03 | Requiere `image_url` y prompt de edición |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es un modelo descargable ni ejecutable en local, y cualquier evaluación debe hacerse contra la API alojada.
- Muapi es un servicio independiente y no la API oficial de Alibaba; no hay garantía de equivalencia numérica con los modelos Qwen Image originales.
- La licencia MIT cubre solo el código de ejemplo, no las imágenes generadas ni los modelos subyacentes; los resultados "deben cumplir los términos de Muapi y la legislación aplicable".
- Servicio de pago: cada petición tiene un coste de entre 0,03 y 0,09 USD según modelo y resolución, y la documentación advierte de que los precios pueden cambiar y de que las entradas con medios de referencia pueden encarecer la petición.
- Idioma: la etiqueta de idioma declarada es únicamente inglés (`en`), sin documentación sobre calidad de generación con prompts en español.
- Los endpoints `qwen3-text-to-image` y `qwen3-pro-text-to-image` limitan el prompt a 800 caracteres y el `negative_prompt` a 5000; los demás endpoints no especifican límite de longitud.
- La salida de imagen solo se documenta en `png` o `jpeg` para las variantes Qwen 3.0; para las demás no se especifica formato.
- No se documentan términos de propiedad intelectual sobre las imágenes generadas, filtros de contenido ni políticas de moderación.
- Sesgos y riesgo de alucinación visual: no disponibles en la documentación proporcionada, pero son riesgos propios de cualquier generador texto-a-imagen y deben evaluarse con pruebas propias antes de uso en producción.
- El repositorio tiene 0 descargas y 0 likes y se creó el 30 de diciembre de 2026, con una actualización dos segundos después; se trata de un artefacto nuevo y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Qwen-Image-API
- Página del modelo en Muapi: https://muapi.ai/qwen-image
- Playground: https://muapi.ai/playground/qwen-image
- Obtención de clave de API: https://muapi.ai/access-keys
- URL base de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Archivos incluidos en el repositorio: `generate.py`, `mcp_config.json`, `openapi.json`
