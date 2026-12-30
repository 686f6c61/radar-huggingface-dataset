# Muapi/GPT-6-API

## Resumen
`Muapi/GPT-6-API` no es un modelo de pesos abiertos, sino un repositorio de integración que documenta cómo invocar la familia GPT-6 de OpenAI a través de la API REST alojada de MuAPI, un servicio independiente que actúa como intermediario con una única clave. El repositorio no contiene pesos, checkpoints ni código de entrenamiento: solo guías de endpoints, ejemplos de cliente (`generate.py`), configuración de MCP y una especificación OpenAPI.

La relevancia de este repositorio es operativa: expone en un único punto un catálogo de ocho variantes (GPT-6 Sol, Luna, 6.1 Sol, 6.2 Sol, 6 Astra, 6.1 Terra, 6.2 Astra y 6.3 Astra) con tarifas por millón de tokens, ventanas de contexto que llegan a 1,05 M tokens y hasta 128 K tokens de salida en las variantes Astra de la línea 6.2 y 6.3. Para el lector técnico, el interés está en la comparación de precios, los campos de `reasoning_effort` y el soporte de entrada multimodal (texto e imagen) y búsqueda web integrada, no en una arquitectura abierta evaluable en local.

Conviene subrayar que este registro no permite auditar parámetros, datos de entrenamiento ni cuantizaciones, porque ninguno de esos datos se publica. La información disponible es exclusivamente de interfaz, precios y características de la API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio alojado; el repositorio no contiene pesos ni descripción de arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.050.000 tokens (1,05 M) en `gpt-6-2-sol`, `gpt-6-2-astra` y `gpt-6-3-astra`; no disponible para el resto de endpoints; `gpt-6-1-terra` aplica tarifas de contexto largo por encima de 272 K tokens de entrada |
| Longitud de salida | hasta 128.000 tokens en `gpt-6-2-sol`, `gpt-6-2-astra` y `gpt-6-3-astra`; no disponible para el resto |
| Tipos de cuantizacion | no disponible (inferencia gestionada por el proveedor; `inference: false` en la model card) |
| Idiomas soportados | inglés (`en`) declarado en la model card |
| Licencia | MIT, aplicable únicamente al código de ejemplo del repositorio |
| Formato de pesos | no disponible; el repositorio no publica pesos |
| Pipeline | text-generation |
| Proveedor de inferencia | MuAPI, URL base `https://api.muapi.ai/api/v1` |
| Autenticación | cabecera `x-api-key` (REST) o token bearer (MCP) |
| Patrón de llamada | envío asíncrono (`POST /<endpoint>`) que devuelve `request_id` y consulta posterior en `/predictions/REQUEST_ID/result` |
| MCP | servidor remoto en `https://api.muapi.ai/mcp` (streamable HTTP) |

Precios por endpoint (por millón de tokens, según la model card):

| Endpoint | Entrada | Entrada en caché | Escritura de caché | Salida |
|---|---|---|---|---|
| `gpt-6-sol` | 2,00 USD | 0,20 USD | 2,50 USD | 10,00 USD |
| `gpt-6-luna` | 0,10 USD | 0,01 USD | 0,125 USD | 0,50 USD |
| `gpt-6-1-sol` | 2,00 USD | no disponible | no disponible | 10,00 USD |
| `gpt-6-2-sol` | 2,00 USD | no disponible | no disponible | 10,00 USD |
| `gpt-6-astra` | 10,00 USD | no disponible | no disponible | 50,00 USD |
| `gpt-6-1-terra` | 1,00 USD | 0,05 USD | no disponible | 5,00 USD |
| `gpt-6-2-astra` | 8,00 USD | no disponible | no disponible | 40,00 USD |
| `gpt-6-3-astra` | 8,00 USD | no disponible | no disponible | 40,00 USD |

## Arquitectura y entrenamiento
No hay información pública en el repositorio sobre la arquitectura interna de los modelos subyacentes (tipo de red, número de capas, mecanismo de atención, si emplean mezcla de expertos o decodificación especulativa), ni sobre el volumen de tokens, composición del corpus o métodos de alineación (RLHF, DPO u otros). El repositorio es exclusivamente una capa de documentación e integración de una API propiedad de OpenAI y revendida por MuAPI.

Las únicas características técnicas verificables son de nivel de interfaz: entradas de texto e imagen (`image_url`, `image_urls`), un parámetro `reasoning_effort` con distintos niveles según el endpoint (hasta `max` en `gpt-6-2-sol`, `gpt-6-1-terra`, `gpt-6-2-astra` y `gpt-6-3-astra`; hasta `xhigh` en `gpt-6-sol`, `gpt-6-1-sol` y `gpt-6-astra`), búsqueda web conmutable mediante `web_search_switch` y, en las variantes de la línea 6.2 y 6.3, ventana de contexto de 1,05 M tokens con hasta 128 K tokens de salida. El repositorio también expone un servidor MCP para integrar las llamadas como herramientas en clientes compatibles.

## Capacidades
- Generación de texto en inglés a través de una API REST con patrón de envío y consulta.
- Razonamiento ajustable mediante `reasoning_effort`, con niveles `low`, `medium`, `high`, `xhigh` y, en varios endpoints, `max` o `none`.
- Escritura y razonamiento de código: los endpoints Sol están descritos para programación avanzada y flujos de agentes; los Astra, para tareas de programación y automatización difíciles.
- Capacidad multimodal de entrada: imagen individual (`image_url`) o múltiples imágenes (`image_urls`) en los endpoints Sol, Astra y Terra.
- Búsqueda web integrada y conmutable (`web_search_switch`, por defecto `false`) en los endpoints `gpt-6-1-sol`, `gpt-6-astra`, `gpt-6-1-terra` y `gpt-6-3-astra`.
- Flujos agénticos y de varios pasos con muy alta capacidad de contexto en la línea 6.2 y 6.3 (1,05 M tokens de entrada).
- Uso de herramientas externas vía MCP (transporte HTTP con token bearer).
- Generación de alta velocidad con `gpt-6-luna`, orientada a volumen elevado y razonamiento acotado.
- No consta soporte de audio, vídeo ni salida de imagen.

## Casos de uso
- Automatización de agentes de programación en integración continua: los endpoints Sol y Astra admiten cadenas largas de contexto y razonamiento ajustable, lo que permite mantener el historial de un repositorio y registrar las llamadas como herramientas vía MCP.
- Atención al cliente en inglés: `gpt-6-luna` ofrece un coste de 0,10 USD/M de entrada y 0,50 USD/M de salida, adecuado para conversaciones multi-turno de alto volumen con contexto limitado.
- Análisis documental extenso: la ventana de 1,05 M tokens de `gpt-6-2-sol` y `gpt-6-3-astra` permite cargar informes completos o bases de código enteras sin troceado previo.
- Investigación asistida con búsqueda web: activando `web_search_switch` en `gpt-6-1-terra` o los endpoints Astra se combina recuperación de información en línea con síntesis en una sola llamada, útil para informes de mercado o resúmenes de actualidad.
- Revisión multimodal de capturas y diagramas: `image_url` e `image_urls` permiten pasar capturas de interfaz o planos junto con texto para diagnósticos de errores y explicaciones paso a paso.
- Enriquecimiento de datos a escala: `gpt-6-luna` y `gpt-6-1-terra` (1,00 USD/M de entrada, 0,05 USD/M en caché) permiten clasificar, etiquetar y deduplicar grandes lotes de texto con coste controlado.
- Integración en asistentes compatibles con MCP (por ejemplo, clientes de línea de comandos que se registran contra `https://api.muapi.ai/mcp`), exponiendo los endpoints GPT-6 como herramientas invocables.
- Generación de código en producción: los endpoints Sol citan precios de caché en `gpt-6-sol` (0,20 USD/M de entrada cacheada), lo que reduce el coste si el prompt del sistema y los ficheros de referencia se repiten entre llamadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye puntuaciones de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, ni cifras de latencia o de tokens por segundo.

## Requisitos de hardware
- No aplica en local: el repositorio no contiene pesos y la inferencia se realiza en la infraestructura de MuAPI (`inference: false`). No hay NIR de VRAM, GPU recomendada ni requisito de cuantización que documentar.
- Cliente: cualquier entorno capaz de emitir peticiones HTTPS con cabecera `x-api-key`. El ejemplo `generate.py` implementa el patrón de envío y consulta en Python; también hay ejemplo en `curl` en la model card.
- Despliegue: REST sobre `https://api.muapi.ai/api/v1` y MCP sobre `https://api.muapi.ai/mcp` (streamable HTTP, bearer token). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El patrón asíncrono (devolución de `request_id` y consulta posterior) implica que el tiempo hasta la respuesta depende del sondeo, no de un streaming informado en la documentación disponible.
- Coste como proxy de recursos: los rangos van de 0,10 USD/M de entrada en `gpt-6-luna` a 10,00 USD/M de entrada y 50,00 USD/M de salida en `gpt-6-astra`.

## Comparativa con modelos similares

| Modelo o endpoint | Parámetros | Contexto | Precio entrada / salida (USD por M) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gpt-6-luna` (económico) | no disponible | no disponible | 0,10 / 0,50 | MIT (solo código de ejemplo) | API de pago |
| `gpt-6-1-terra` | no disponible | no disponible (tarifa de contexto largo por encima de 272 K) | 1,00 / 5,00 | MIT (solo código de ejemplo) | API de pago |
| `gpt-6-sol` | no disponible | no disponible | 2,00 / 10,00 | MIT (solo código de ejemplo) | API de pago |
| `gpt-6-2-sol` | no disponible | 1,05 M entrada / 128 K salida | 2,00 / 10,00 | MIT (solo código de ejemplo) | API de pago |
| `gpt-6-astra` | no disponible | no disponible | 10,00 / 50,00 | MIT (solo código de ejemplo) | API de pago |
| `gpt-6-2-astra` y `gpt-6-3-astra` | no disponible | 1,05 M entrada / 128 K salida | 8,00 / 40,00 | MIT (solo código de ejemplo) | API de pago |

Comparación con modelos externos de la misma categoría: no disponible. El repositorio no menciona alternativas ni resultados comparativos frente a modelos de pesos abiertos o de otros proveedores. Para una comparación en parámetros y contexto habría que consultar las fichas de cada modelo subyacente, que este registro no documenta.

## Limitaciones y advertencias
- No es un modelo descargable: el repositorio no contiene pesos. Cualquier intento de ejecutarlo en local con frameworks de inferencia fallará.
- MuAPI es un servicio independiente y no la API oficial de OpenAI. No hay garantía documentada de continuidad, versionado o disponibilidad de los endpoints.
- La licencia MIT cubre solo el código de ejemplo; el uso de los modelos subyacentes se rige por los términos y precios del servicio, que el propio README señala traspados a los términos de MuAPI.
- Idiomas: la model card solo declara inglés. No hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación: no documentado en el repositorio; al tratarse de modelos generativos con búsqueda web opcional (por defecto `false`), la verificación de hechos debe hacerse aparte.
- Sesgos y evaluación de seguridad: no disponibles.
- El coste es por uso y sensible a la longitud del contexto: `gpt-6-1-terra` aplica tarifas de contexto largo por encima de 272 K tokens de entrada, y los endpoints Astra tienen un precio de salida de 40 a 50 USD por millón de tokens.
- Los precios de caché solo están documentados para `gpt-6-sol`, `gpt-6-luna` y `gpt-6-1-terra`; para el resto no disponible.
- Los campos opcionales de `image_url`/`image_urls` aparecen en la tabla de campos sin valores aceptados documentados (formatos, tamaños máximos o límites de número de imágenes no disponibles).
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo día (30 de diciembre de 2026): conviene tratarlo como documentación recién publicada y no contrastada por terceros.
- Dependencia operativa de la clave de API y del patrón de sondeo: no se describe soporte de streaming ni límites de tasa.

## Enlaces
- Hugging Face: https://huggingface.co/Muapi/GPT-6-API
- GPT-6 على MuAPI (página del producto): https://muapi.ai/gpt-6-astra
- Playground: https://muapi.ai/playground/gpt-6-sol
- Obtención de clave de API: https://muapi.ai/access-keys
- Servidor MCP: https://api.muapi.ai/mcp
- URL base de la API REST: https://api.muapi.ai/api/v1
- Repositorio de ejemplos citado en la model card: `generate.py`, `mcp_config.json`, `openapi.json` (incluidos en el propio repositorio de Hugging Face)
