# Muapi/Lead-Enrichment-API

## Resumen

Muapi/Lead-Enrichment-API no es un modelo de lenguaje en sentido estricto, sino un repositorio de integracion publicado en Hugging Face que documenta el acceso a una API REST alojada y de pago para enriquecimiento de leads. El servicio lo opera Muapi, un proveedor independiente que no es el creador oficial del modelo subyacente, y expone 24 endpoints orientados a firmografia, busqueda de personas, verificacion de correo, analisis de creadores y senales de compra. El repositorio no contiene pesos: solo codigo de ejemplo e instrucciones de uso bajo licencia MIT, mientras que el consumo de la API se factura por uso.

La propuesta encaja en flujos de automatizacion comercial y prospeccion (ventas, marketing, RRHH, analisis de mercado) donde se necesita obtener y estructurar datos de empresas y contactos a partir de un dominio, un correo o un perfil de LinkedIn. Su relevancia ahora es la exposicion mediante REST y MCP de un conjunto amplio de operaciones de investigacion, lo que permite integrarlo en agentes y pipelines sin gestionar infraestructura de modelos.

Los metadatos del repositorio indican idioma ingles (`en`), etiquetas `text-to-text`, `api`, `rest-api` y `mcp`, y estado `inference: false`. No se publica informacion sobre arquitectura, parametros, contexto ni datos de entrenamiento, porque el objeto publicado no es un modelo de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio API REST alojado; no se publica modelo subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; el servicio es de pago) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura interna, numero de parametros, datos de entrenamiento, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del sistema. El repositorio declara explicitamente que no almacena pesos y que funciona como guia de integracion para una API alojada de Muapi.

La superficie tecnica documentada es una API REST con URL base `https://api.muapi.ai/api/v1`, autenticacion mediante clave y 24 endpoints `POST` especializados: `company-enrich`, `news-search`, `email-verify`, `people-search`, `company-funding`, `creators-search`, `company-products`, `creators-profile`, `seo-yelp-reviews`, `ad-library-search`, `social-read-posts`, `creators-analytics`, `creators-lookalike`, `linkedin-employees`, `seo-keyword-trends`, `research-web-answer`, `social-search-posts`, `company-job-postings`, `company-buying-signals`, `company-technographics`, `linkedin-people-search`, `company-headcount-growth`, `linkedin-company-profile` y `people-rank-decision-makers`. Varios endpoints aceptan `idempotency_key` para reintentos seguros.

## Capacidades

- Enriquecimiento firmografico por dominio: sector, numero de empleados, ingresos y ano de fundacion (`company-enrich`).
- Busqueda de noticias por palabra clave o por dominio de empresa (`news-search`), con filtros de pais, idioma y limite de hasta 50 resultados.
- Verificacion de direcciones de correo y deteccion de buzones desechables, webmail o cadenas sin sentido (`email-verify`).
- Busqueda de personas por correo, URL de LinkedIn o nombre mas dominio de empresa (`people-search`).
- Consulta de rondas de financiacion por empresa o de las ultimas rondas del mercado (`company-funding`).
- Descubrimiento de creadores e influencers en Instagram, TikTok y YouTube con filtros estructurados de nicho, pais, seguidores y tasa de engagement (`creators-search`).
- Extraccion de productos, planes y precios desde la web de una empresa o una URL de pricing (`company-products`).
- Analitica de creadores, perfiles publicos y busqueda de creadores similares (`creators-analytics`, `creators-profile`, `creators-lookalike`).
- Analisis de anuncios en bibliotecas publicas de Meta, Google, TikTok y LinkedIn (`ad-library-search`).
- Lectura de publicaciones recientes en TikTok, Instagram, LinkedIn, Reddit y Facebook (`social-read-posts`).
- Datos de LinkedIn: perfil de empresa, plantilla de empleados, busqueda de miembros y ranking de decisores (`linkedin-company-profile`, `linkedin-employees`, `linkedin-people-search`, `people-rank-decision-makers`).
- Senales de compra e intencion, tecnologias detectadas en la web y crecimiento de plantilla por departamento (`company-buying-signals`, `company-technographics`, `company-headcount-growth`).
- Tendencias de busqueda diarias para hasta 5 palabras clave (`seo-keyword-trends`) y resenas publicas de Yelp (`seo-yelp-reviews`).
- Respuestas web con citas y busqueda profunda con razonamiento (`research-web-answer`).
- Integracion mediante REST y MCP, apta para agentes y function calling externo.

## Casos de uso

- Prospeccion B2B automatizada: a partir de una lista de dominios, encadenar `company-enrich`, `company-funding` y `company-buying-signals` para priorizar cuentas con financiacion reciente y senales de intencion.
- Validacion y limpieza de bases de datos de correo: aplicar `email-verify` antes de campanas para descartar buzones desechables y reducir rebotes.
- Investigacion de cuentas clave para ventas: combinar `linkedin-employees`, `linkedin-people-search` y `people-rank-decision-makers` para identificar y ordenar decisores por departamento.
- Monitorizacion de competencia: usar `ad-library-search`, `company-job-postings` y `company-technographics` para detectar cambios de estrategia publicitaria, contratacion y stack tecnologico.
- Marketing de influencers: `creators-search`, `creators-analytics` y `creators-lookalike` permiten construir listas de creadores por nicho, pais y engagement, y encontrar perfiles similares a una referencia.
- Analisis de precios y producto: `company-products` extrae planes y precios de la web del competidor para alimentar comparativas comerciales.
- Enriquecimiento dentro de un agente conversacional: exponer los endpoints via MCP para que un agente resuelva consultas tipo "quien es el decisor de compras de esta empresa y que noticias recientes tiene".
- Analisis de demanda de mercado: `seo-keyword-trends` y `news-search` alimentan informes de tendencia por categoria y pais.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM local: el servicio se consume como API REST alojada por Muapi.
- No aplica despliegue con vLLM, llama.cpp, Ollama o TGI, porque no hay pesos publicados.
- Cliente: cualquier entorno con acceso HTTPS y una clave de API; los ejemplos del repositorio usan la API REST base `https://api.muapi.ai/api/v1`.
- Latencia y throughput: no disponibles; dependen del endpoint y del plan contratado.
- Restriccion practica: los endpoints tienen limites de longitud en los campos (por ejemplo, `domain` hasta 255 caracteres, `email` hasta 320, `direct_url` hasta 2048) y limites de resultados (`limit` entre 1 y 50 o 1 y 100 segun endpoint).

## Comparativa con modelos similares

| Alternativa | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muapi/Lead-Enrichment-API | API REST alojada de enriquecimiento | no disponible (sin pesos) | no disponible | MIT solo para codigo de ejemplo; API de pago | Hugging Face (guia) y muapi.ai |
| APIs de enriquecimiento B2B comerciales | API REST de pago | no disponible | no disponible | propietaria | no disponible en la informacion proporcionada |
| Modelos LLM open source con tool calling | Modelos de pesos abiertos | variable | variable | variable | no disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento ni de precios de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni modelo descargable; no puede ejecutarse en local.
- Muapi es un servicio independiente y no la API oficial del creador del modelo subyacente.
- La licencia MIT cubre unicamente el codigo de ejemplo, no el uso del servicio, que se factura por consumo.
- El servicio es de pago y requiere clave de API; no se publican precios concretos en la informacion disponible.
- Idioma declarado: solo ingles (`en`), aunque varios endpoints aceptan codigo de pais e idioma de dos caracteres.
- Riesgo de datos desactualizados o incompletos en fuentes publicas (web, redes, LinkedIn, Yelp); conviene validar resultados criticos.
- Dependencia de terceros: cambios en plataformas sociales o en politicas de acceso pueden afectar la disponibilidad de endpoints.
- Uso de datos personales y de contacto: es responsabilidad del integrador cumplir RGPD y normativa aplicable en prospeccion.
- No hay informacion sobre SLA, limites de tasa, privacidad del tratamiento de datos ni retencion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de adopcion.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/Lead-Enrichment-API
- Pagina del servicio: https://muapi.ai/lead-enrichment-api
- Playground: https://muapi.ai/playground/company-enrich
- Claves de API: https://muapi.ai/access-keys
