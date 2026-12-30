# Muapi/SEO-API

## Resumen

Muapi/SEO-API no es un modelo de lenguaje, sino un repositorio de integración para una API REST alojada de herramientas SEO gestionada por Muapi, un proveedor independiente. El repositorio no contiene pesos de modelo: recoge la documentación de una treintena de endpoints bajo el prefijo `https://api.muapi.ai/api/v1` orientados a auditoría y monitorización de posicionamiento en buscadores y asistentes de IA.

La relevancia actual del proyecto radica en su cobertura de "GEO" (optimización para motores generativos): además de funcionalidades clásicas como backlinks, SERP orgánico, keyword research, datos de Google My Business o auditoría Lighthouse, expone endpoints para medir menciones de marca y cuota de voz en ChatGPT, Google AI Overviews, Claude, Gemini y Perplexity. Esto encaja con la demanda creciente de medir visibilidad en respuestas generativas, no solo en rankings clásicos.

El acceso está sujeto a facturación por uso y requiere una clave de API. Para desarrolladores, el interés está en disponer de una interfaz REST uniforme y compatible con MCP para automatizar pipelines SEO sin integrar cada fuente de datos por separado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: servicio API REST sobre datos de terceros (no es un modelo neuronal) |
| Parametros totales | no disponible (no contiene pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | en (campo `language` de la model card); los endpoints SERP aceptan parámetros de país/región |
| Licencia | MIT (cubre únicamente el código de ejemplo del repositorio) |
| Formato de pesos | no aplica; el repositorio no almacena pesos |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir: el repositorio es una guía de integración de una API gestionada, con `pipeline_tag: other` e `inference: false`. El autor indica explícitamente que no contiene pesos y que Muapi es un servicio independiente, no la API oficial del fabricante de los modelos subyacentes.

La plataforma expone los endpoints agrupados por dominio funcional: backlinks (`seo-backlinks`, `seo-backlinks-pages`, `seo-backlinks-history`), SERP y competencia (`seo-google-serp`, `seo-local-serp`, `seo-serp-competitors`, `seo-rank-track`, `seo-rank-track-batch`), palabras clave (`seo-keyword-overview`, `seo-keyword-research`, `seo-related-keywords`, `seo-keywords-for-keywords`, `seo-keywords-search-volume`, `seo-ranked-keywords`), negocio local (`seo-google-qa`, `seo-business-profile`, `seo-business-reviews`, `seo-business-updates`, `seo-business-listings`), vídeo y apps (`seo-youtube-organic`, `seo-youtube-video-info`, `seo-youtube-video-comments`, `seo-youtube-video-subtitles`, `seo-app-reviews`), auditoría técnica (`seo-lighthouse-audit`, `seo-relevant-pages`, `seo-domain-overview`) e IA generativa (`seo-ai-mentions`, `seo-ai-mentions-metrics`, `seo-ai-response`). El endpoint `seo-ai-response` orquesta consultas a modelos frontera de terceros (GPT-5, Claude Sonnet 4.5, Gemini 2.5 Pro, Perplexity Sonar) con búsqueda web y extracción de fuentes citadas; `seo-ai-mentions-metrics` agrega menciones, sentimiento de marca y cuota de voz entre competidores en ChatGPT y Google AI.

Los campos de entrada están validados por endpoint; por ejemplo, `seo-backlinks` acepta `domain` obligatorio (máximo 255 caracteres), `limit` entre 1 y 100 (por defecto 10) e `include_subdomains` (por defecto `true`), y `seo-google-qa` acepta `keyword` (máximo 255 caracteres) y `location` con una lista cerrada de países y territorios.

## Capacidades

- Consulta de perfil de backlinks con dominios de referencia, rango de autoridad y fuentes de enlace; histórico de crecimiento y velocidad de enlaces.
- Captura de SERP orgánico de Google con parámetros de ubicación y dispositivo, con posiciones normalizadas, URLs, títulos y features SERP.
- Seguimiento de posiciones para una palabra clave individual o en lotes de hasta 50 keywords (`seo-rank-track-batch`).
- Investigación y expansión de palabras clave: volumen de búsqueda, CPC, dificultad, intención y keywords relacionadas.
- Datos de Google My Business: perfiles verificados, categorías, fichas de preguntas y respuestas, reseñas, respuestas del propietario y publicaciones.
- Búsqueda de listados de negocios por palabra clave, categoría y ubicación.
- Minería de YouTube: ranking orgánico, metadatos, estadísticas de interacción, comentarios (facturados por bloques de 20) y subtítulos.
- Reseñas de Apple App Store con valoración, texto y versión de la app.
- Auditoría Lighthouse on-page de Core Web Vitals, rendimiento, accesibilidad, buenas prácticas y SEO.
- Análisis de visibilidad en IA generativa: menciones de marca, citas, sentimiento y cuota de voz en ChatGPT y Google AI Overviews.
- Ejecución de prompts contra modelos frontera con búsqueda web en tiempo real y extracción de fuentes citadas.
- Compatibilidad declarada con MCP, además de REST.
- No realiza generación de texto libre ni razonamiento propio: devuelve datos estructurados de la fuente subyacente.

## Casos de uso

- Monitorización de ranking SEO en producción: encadenar `seo-rank-track-batch` con un rango de 50 keywords diario y volcar los resultados a un panel propio para detectar caídas sin depender de atribuidos manuales.
- Auditoría técnica automática de sitios: lanzar `seo-lighthouse-audit` sobre las URLs top obtenidas de `seo-relevant-pages` y generar alertas de Core Web Vitals en un pipeline de CI/CD.
- Análisis de competencia y cuota de tráfico: combinar `seo-serp-competitors` y `seo-domain-overview` para comparar visibilidad y tráfico estimado entre competidores en un conjunto de keywords.
- SEO local para cadenas de negocios: por cada punto, consultar `seo-business-profile` y `seo-business-reviews` para consolidar fichas, valoraciones y marcas de tiempo en una base de datos.
- Medición de citabilidad en asistentes de IA (GEO): usar `seo-ai-response` y `seo-ai-mentions-metrics` para evaluar en qué proporción las respuestas a prompts tipo recomiendan la marca y qué páginas se citan.
- Estrategia de contenidos con vídeo: extraer subtítulos y comentarios de YouTube con `seo-youtube-video-subtitles` y `seo-youtube-video-comments` para identificar intención y temas recurrentes antes de redactar.
- Investigación de demanda publicitaria: cruzar `seo-keyword-research` y `seo-keywords-search-volume` para priorizar keywords por volumen, CPC y dificultad en planificación de campañas.
- Monitorización de reputación de apps móviles: extraer reseñas de `seo-app-reviews` de forma periódica y clasificar quejas por versión de la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un servicio de API y no de un modelo con pesos, no aplican métricas de inferencia como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No aplica: la inferencia se ejecuta en servidores de Muapi; el usuario solo necesita un cliente HTTP con capacidad de red.
- Cualquier máquina o contenedor con Python, Node u otro runtime con cliente HTTP es suficiente para consumir los endpoints.
- GPU necesarias en cliente: ninguna.
- Opciones de despliegue: llamadas REST directas a `https://api.muapi.ai/api/v1` o integración MCP en el cliente que lo soporte.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la fuente subyacente y del endpoint.

## Comparativa con modelos similares

| Producto | Tipo | Cobertura | Licencia / modelo de acceso | Precio |
|---|---|---|---|---|
| Muapi SEO API | Agregador REST/MCP | Backlinks, SERP, keywords, GMB, YouTube, Lighthouse, visibilidad en IA | MIT solo para código de ejemplo; API gestionada con clave | Facturación por uso |
| APIs de proveedores SEO tradicionales | REST sobre datos propios | Backlinks, SERP, keywords | Comercial | Suscripción/consumo, no disponible aquí |
| Integración manual con Search Console / GA4 | APIs oficiales de Google | Tráfico de propiedad propia | Gratuita con cuota | Gratuito con límites |

No se dispone en la información proporcionada de datos comparativos de precio, latencia o cobertura que permitan una comparación numérica con alternativas concretas.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código de inferencia: no es un modelo descargable ni ejecutable en local.
- El acceso requiere cuenta, clave de API y pago por uso; no hay tier gratuito documentado en la información disponible.
- El autor advierte de que Muapi es un servicio independiente y no la API oficial del fabricante de los modelos subyacentes; los datos de terceros pueden diferir de las fuentes originales.
- La licencia MIT cubre únicamente el código de ejemplo del repositorio, no el contenido devuelto por la API ni los términos del servicio.
- Los endpoints de IA (`seo-ai-response`) dependen de modelos de terceros (GPT-5, Claude Sonnet 4.5, Gemini 2.5 Pro, Perplexity Sonar) sujetos a cambios de versión, cuotas y condiciones propias.
- Los datos SERP tienen naturaleza de instantánea: las posiciones y features pueden variar por ubicación, dispositivo y fecha; conviene fijar los parámetros de ubicación y dispositivo para comparativas reproducibles.
- Algunos endpoints tienen facturación escalada: `seo-youtube-video-comments` se factura por bloques de 20 comentarios y `seo-youtube-video-info` y `seo-youtube-video-subtitles` se marcan como 3x SERP, lo que afecta al coste de automatizaciones.
- Idioma documentado: inglés; el comportamiento multilingüe de los datos devueltos no está especificado.
- Los campos `location` de `seo-google-qa` están limitados a una lista cerrada de países y territorios; consulte la documentación antes de construir formularios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/SEO-API
- Página del producto: https://muapi.ai/seo-api
- Playground: https://muapi.ai/playground/seo-backlinks
- Gestión de claves de API: https://muapi.ai/access-keys
