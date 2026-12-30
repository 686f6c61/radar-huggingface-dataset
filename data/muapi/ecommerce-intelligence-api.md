# Muapi/Ecommerce-Intelligence-API

## Resumen

Ecommerce Intelligence API es un repositorio de integración publicado por Muapi que documenta el acceso a una API REST alojada de inteligencia de comercio electrónico. No contiene pesos de modelo: es una guía de uso de un servicio de pago independiente, operado por Muapi, que expone datos públicos de listados de marketplace (Amazon y TikTok Shop) mediante cuatro endpoints: detalle de producto, métricas de palabras clave, reseñas de producto y búsqueda en marketplace.

El servicio resuelve la necesidad de obtener datos estructurados de producto y demanda de búsqueda sin mantener scrapers propios ni infraestructura de ingesta. Es relevante ahora porque combina una API REST clásica con un servidor MCP remoto (transporte HTTP con streaming y token bearer), lo que permite conectarlo directamente a agentes como Claude o Cursor sin escribir adaptadores personalizados.

La licencia MIT del repositorio cubre únicamente el código de ejemplo; el acceso al servicio está sujeto a los términos de Muapi y a facturación por uso. La documentación indica idioma inglés y campo de pipeline "other".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: API REST alojada (servicio, no modelo de pesos) |
| Parametros totales | No disponible (no se publican pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (límites por campo: 64-1000 caracteres/ítems según endpoint) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Inglés (campo `language` por defecto: English) |
| Licencia | MIT (solo código de ejemplo); uso del servicio sujeto a términos de Muapi |
| Formato de pesos | No aplica: no se distribuyen pesos |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no contiene un modelo de lenguaje ni pesos entrenados. Lo que se documenta es una interfaz HTTP sobre `https://api.muapi.ai/api/v1` con cuatro rutas POST y un patrón asíncrono de envío y sondeo (`request_id` seguido de `GET /predictions/REQUEST_ID/result`). Cada petición admite `idempotency_key` de hasta 128 caracteres.

Los endpoints cubren: `ecommerce-product-detail` (consulta de un listado por `item_id`, con `marketplace` en `amazon` o `tiktok_shop`, `country` por defecto `US`), `ecommerce-keyword-metrics` (hasta 1000 palabras clave, `location` y `language` configurables, `marketplace` por defecto `amazon`), `ecommerce-product-reviews` (paginación con `cursor` y `limit` de 1 a 100, por defecto 20; soporte actual solo para `tiktok_shop`) y `ecommerce-marketplace-search` (búsqueda por `keyword` de hasta 200 caracteres, `limit` de 1 a 50, por defecto 20).

La capa de integración incluye un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte HTTP con streaming y autenticación bearer, además de un archivo `openapi.json` y una configuración `mcp_config.json` para Cursor. No se documentan datos de entrenamiento, RLHF, DPO ni innovaciones algorítmicas porque no hay modelo propio.

## Capacidades

- Consulta de detalle de producto de marketplace por ID (ASIN o identificador de producto), solo lectura.
- Métricas nativas de volumen de búsqueda de palabras clave en Amazon, distintas del volumen de Google o web.
- Recuperación de reseñas públicas de producto con paginación por cursor (actualmente solo TikTok Shop).
- Búsqueda de listados públicos por palabra clave en Amazon y TikTok Shop; no permite realizar pedidos.
- Integración con agentes mediante servidor MCP remoto (streamable HTTP, bearer token).
- Patrón de ejecución asíncrono con `request_id` y sondeo de resultados.
- Idempotencia por clave en todos los endpoints.
- Sin capacidades de generación de texto, visión, audio ni razonamiento multi-paso propias: el servicio devuelve datos, no texto generado.

## Casos de uso

- Monitorización de precios y disponibilidad: un job programado consulta `ecommerce-product-detail` para una lista de ASIN y compara la evolución del listado público; el endpoint es de solo lectura y admite `idempotency_key` para evitar duplicados en reintentos.
- Investigación de demanda para SEO y publicidad: `ecommerce-keyword-metrics` devuelve volúmenes de búsqueda nativos de Amazon para hasta 1000 términos por llamada, útil para priorizar catálogo y campañas con datos del marketplace y no de buscadores generales.
- Análisis de voz del cliente: `ecommerce-product-reviews` recupera reseñas paginadas (1 a 100 por página con cursor) de productos de TikTok Shop, que se pueden almacenar y clasificar con un LLM propio para detectar quejas recurrentes.
- Descubrimiento de productos de nicho: `ecommerce-marketplace-search` permite lanzar búsquedas por palabra clave con límite configurable (1 a 50 resultados) para construir un catálogo competitivo de categorías.
- Agentes de compra o análisis conectados por MCP: al registrar `https://api.muapi.ai/mcp` en Claude o Cursor con un bearer token, un agente puede encadenar búsqueda, detalle y reseñas sin código de integración adicional.
- Enriquecimiento de pipelines de datos: el patrón submit-and-poll (`request_id` más consulta de resultado) encaja en colas de trabajos asíncronos donde no se quiere bloquear el hilo principal durante la llamada al upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye latencias, tasas de acierto ni comparativas de precisión de los datos devueltos.

## Requisitos de hardware

- No requiere GPU: el servicio se consume por HTTP desde `https://api.muapi.ai/api/v1`.
- No hay VRAM ni requisitos de memoria local asociados al modelo, porque no se distribuyen pesos.
- Cualquier máquina con cliente HTTP (curl, Python `requests`) o cliente MCP compatible (Claude, Cursor) es suficiente.
- Opciones de despliegue: llamada directa a la API REST, servidor MCP remoto o integración dentro de un backend propio que gestione la clave `MUAPI_API_KEY`.
- Latencia y throughput: no disponibles; el patrón asíncrono (envío y sondeo de `request_id`) implica al menos dos llamadas por operación.

## Comparativa con modelos similares

| Alternativa | Tipo | Datos ofrecidos | Licencia / acceso | Notas |
|---|---|---|---|---|
| Ecommerce Intelligence API (Muapi) | API REST y MCP alojada | Detalle de producto, métricas de keywords, reseñas, búsqueda | MIT en código de ejemplo; servicio de pago por uso | Solo lectura; reseñas limitadas a TikTok Shop |
| Amazon Product Advertising API | API oficial de Amazon | Catálogo y afiliación | Requiere cuenta de afiliado y cumplimiento de condiciones | No equivale a búsqueda pública genérica ni a reseñas arbitrarias |
| Keepa / servicios de histórico de precios | API comercial de terceros | Histórico de precios y catálogo Amazon | Suscripción propia | Especializada en series temporales de precio |
| Scraping propio de marketplaces | Desarrollo a medida | Cualquiera, según el scraper | Sin licencia de terceros; riesgo legal y de bloqueo | Mayor coste de mantenimiento y fragilidad |

No se dispone de datos comparativos de rendimiento o cobertura entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos; la licencia MIT solo cubre el código de ejemplo y no el uso del servicio.
- Muapi es un servicio independiente y no la API oficial del fabricante del modelo o del marketplace.
- Los datos devueltos son de solo lectura y de fuentes públicas; no hay colocación de pedidos ni acceso a datos privados de vendedor.
- Las reseñas solo están soportadas para `tiktok_shop` según la documentación; Amazon no está disponible para ese endpoint.
- El campo de idioma por defecto es inglés y la documentación del servicio está en inglés; no se declara soporte multilingüe.
- Facturación por uso: no se publican cifras de precio en el repositorio, solo un enlace a la página de tarifas.
- Uso sujeto a los términos de Muapi y a la legislación aplicable; el propio aviso del repositorio recuerda que las salidas deben cumplir dichos términos.
- Dependencia de un servicio de terceros: caídas o cambios de esquema en `api.muapi.ai` afectan a la integración; el uso de `idempotency_key` mitiga duplicados, pero no la indisponibilidad.
- No hay información sobre sesgos, alucinación ni límites de contexto en el sentido de un modelo de lenguaje, porque no es un modelo generativo.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Muapi/Ecommerce-Intelligence-API
- Página del servicio en Muapi: https://muapi.ai/ecommerce-intelligence-api
- Playground: https://muapi.ai/playground/ecommerce-product-detail
- Obtención de clave de API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
