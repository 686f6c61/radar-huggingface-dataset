# Muapi/Financial-Data-API

## Resumen

El repositorio Muapi/Financial-Data-API no es un modelo de lenguaje: es una guia de integracion para una API REST alojada que expone datos financieros de empresas cotizadas, criptomonedas, historicos de precios y cribado fundamental. El autor del repositorio es Muapi, un proveedor independiente que actua como intermediario y no como creador oficial del modelo o de la fuente de datos subyacente. El repositorio se publica con licencia MIT, pero esa licencia cubre unicamente el codigo de ejemplo, no los datos ni el servicio.

La relevancia practica en diciembre de 2026 es limitada desde el punto de vista de evaluacion de modelos: no hay pesos, no hay arquitectura y no hay benchmarks. Su interes reside en que documenta cuatro endpoints (`company-public-financials`, `crypto-market-data`, `market-stock-history`, `market-stock-screener`), un flujo asincrono de envio y sondeo de resultados, y un servidor MCP remoto en `https://api.muapi.ai/mcp` que permite conectar la API a agentes y clientes compatibles con Model Context Protocol.

El publico objetivo es un desarrollador que quiera enriquecer un agente o un pipeline con datos de mercado en modo solo lectura, no un investigador que busque un modelo entrenado. El servicio se factura por uso y requiere clave de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo; es una API REST alojada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (solo cubre el codigo de ejemplo; los datos y el servicio se rigen por los terminos de MuAPI) |
| Formato de pesos | No disponible: el repositorio no contiene pesos (`inference: false`) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay arquitectura de red, datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO que reportar. La "arquitectura" en terminos de integracion es la siguiente: una URL base `https://api.muapi.ai/api/v1`, cuatro endpoints POST de solo lectura, autenticacion mediante cabecera `x-api-key`, un parametro opcional `idempotency_key` de hasta 128 caracteres para reintentos seguros y un esquema asincrono en el que la llamada inicial devuelve un `request_id` que despues se consulta en `POST /predictions/REQUEST_ID/result`.

Se ofrece ademas un servidor MCP remoto sobre HTTP con transporte streamable y token bearer, pensado para que clientes como Claude o Cursor expongan las herramientas directamente al agente. La documentacion incluye un `openapi.json` y un ejemplo de configuracion para Cursor (`mcp_config.json`), y un script `generate.py` que implementa el patron de envio y sondeo en Python y acepta cualquier endpoint y cuerpo JSON.

## Capacidades

- Consulta de perfiles de empresas cotizadas, estados financieros estandarizados (`income`, `balance`, `cash_flow`, en periodo `annual` o `quarterly`, con limite configurable de 1 a 50 registros), metadatos de informes SEC y cotizacion en tiempo real.
- Datos de mercado de criptomonedas: cotizacion en vivo, perfil de moneda, series historicas de precio, resumen de las principales monedas por capitalizacion y busqueda por texto.
- Historico diario de precios de acciones: barras OHLCV por ticker sobre un rango de fechas.
- Cribado fundamental: metricas y ratios financieros historicos o instantaneos, y un modo `screener` con filtros (hasta 10 items) sobre empresas cotizadas estadounidenses.
- Soporte de integracion con agentes mediante MCP remoto y con pipelines convencionales mediante REST con OpenAPI.
- No realiza salidas de cartera, trading ni asesoramiento financiero: la propia documentacion restringe explicitamente el alcance a datos de investigacion de solo lectura, y no se exponen endpoints de compraventa ni de custodia de activos.

## Casos de uso

- Enriquecimiento de un agente conversacional financiero: el agente invoca la herramienta MCP y consulta `mode=profile` o `mode=quote` para responder preguntas sobre una empresa o una criptomoneda sin que el modelo tenga que memorizar cifras sujetas a variacion diaria.
- Analisis fundamental automatizado: un script que llama a `company-public-financials` con `statement_type=income|balance|cash_flow` y `period=quarterly` para construir series trimestrales de margen, deuda o flujo de caja.
- Cribado de universos de inversion: el endpoint `market-stock-screener` en modo `screener` con hasta 10 filtros permite pre-seleccionar companias estadounidenses por ratios antes de aplicar un analisis mas caro en local.
- Series temporales para research cuantitativo: `market-stock-history` devuelve barras OHLCV diarias acotadas por `date_from` y `date_to` (campos de hasta 10 caracteres), util para alimentar backtests y correlaciones.
- Monitorizacion de cartera informativa: un cron diario que consulte cotizacion y ultimo estado financiero de un listado de tickers (hasta 15 caracteres por ticker) y generen alertas por variacion, sin componente de ejecucion de ordenes.
- Analisis de mercado cripto: `crypto-market-data` en modo `markets` con `limit` de hasta 250 y `vs_currency` configurable permite rankings por capitalizacion; el modo `history` con `days` de 1 a 365 cubre series de hasta un ano.
- Integracion en pipelines CI o cuadros de mando: gracias al `idempotency_key` y al flujo de `request_id`, es posible reintentar peticiones sin duplicar consumo facturable, algo util en procesos nocturnos de extraccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia y el acceso a datos se ejecutan en la infraestructura de MuAPI. El cliente solo necesita conectividad HTTP.
- GPU recomendadas: no aplica; no se requieren aceleradores para consumir la API.
- Cabe en GPU de consumo: no aplica.
- Despliegue: cliente REST con `curl`, Python (script `generate.py`) u otro lenguaje via `openapi.json`; servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte HTTP streamable y autenticacion bearer. No hay despliegue local posible con este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. La llamada inicial devuelve un `request_id` y el resultado se obtiene por sondeo, por lo que la latencia efectiva depende del tiempo de proceso del servicio y del intervalo de polling del cliente.

## Comparativa con modelos similares

| Criterio | Muapi/Financial-Data-API | Alternativa de API de datos financieros | Modelo local con tool calling |
|---|---|---|---|
| Naturaleza | API REST alojada de datos | No disponible | No disponible |
| Parametros | No disponible | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | MIT (solo codigo de ejemplo) | No disponible | No disponible |
| MCP | Si, servidor remoto | No disponible | No disponible |
| Datos incluidos | Si (empresa, cripto, OHLCV, screener) | No disponible | No disponible |

No se dispone de datos concretos de alternativas en la informacion proporcionada; la comparativa se limita a la diferencia estructural entre un proveedor de datos con MCP y un modelo generativo que consume dichos datos via function calling.

## Limitaciones y advertencias

- No es un modelo: no hay pesos, no se puede ejecutar localmente y `inference` figura como `false`. Cualquier expectativa de uso como LLM es erronea.
- Es un servicio de tercero: el propio repositorio aclara que MuAPI no es la API oficial del creador del modelo, por lo que la calidad y la fidelidad de los datos no estan garantizadas por el autor original.
- Coste: se factura por uso. No se publican tarifas en la informacion disponible; hay que consultar la pagina de precios antes de integrarlo en produccion.
- Alcance legal restringido: solo datos de investigacion de solo lectura. La documentacion prohibe explicitamente su uso para trading, cartera o asesoramiento financiero, y obliga a que las salidas cumplan los terminos de MuAPI y la legislacion aplicable.
- Idioma: el repositorio se etiqueta solo en ingles; no hay declaracion de soporte multilingue en la documentacion de la API.
- Fiabilidad: no hay cifras publicadas de latencia, disponibilidad ni limites de tasa, y el patron de sondeo puede amplificar la latencia percibida si no se configura un intervalo adecuado.
- Asincronia y errores: la documentacion no detalla codigos de error ni politica de reintentos mas alla del `idempotency_key`; conviene implementar backoff y validacion de la respuesta.
- Privacidad y trazabilidad: cada consulta envia tickers, monedas y filtros a un servidor de terceros con una clave de API; deben revisarse los terminos y la politica de datos de MuAPI antes de tratar informacion sensible.
- El repositorio registra 0 descargas y 0 likes y no existe documentacion de versionado de la API; asumir cambios de esquema y fijar pruebas de integracion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Financial-Data-API
- Pagina del servicio en MuAPI: https://muapi.ai/financial-data-api
- Playground: https://muapi.ai/playground/company-public-financials
- Obtencion de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- URL base de la API: https://api.muapi.ai/api/v1
