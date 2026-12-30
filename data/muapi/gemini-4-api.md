# Muapi/Gemini-4-API

## Resumen

Muapi/Gemini-4-API es un repositorio de Hugging Face que **no contiene pesos de modelo**: es una guia de integracion para acceder mediante una API REST alojada y de pago a cuatro variantes de Gemini 4 (Neon, Argon, Carbon e Hydrogen), servidas por MuAPI, un servicio independiente que no corresponde a la API oficial de Google. Los endpoints aceptan texto e imagenes y devuelven texto, con precios por uso de entre 1,50 y 4,00 USD por millon de tokens de entrada y entre 7,50 y 20,00 USD por millon de tokens de salida.

Las cuatro variantes se posicionan en usos distintos: Hydrogen como opcion rapida y economica para codigo cotidiano y flujos agenticos, Neon como opcion de alta frecuencia situada entre Hydrogen y Carbon para codigo complejo, analisis e investigacion, Argon como modelo de razonamiento fronterizo con ventana unificada de contexto y salida de 1M de tokens, y Carbon como modelo centrado en seguridad. La relevancia del repositorio es practica: ofrece endpoints HTTP, servidor MCP remoto y ficheros OpenAPI para integrar estos modelos desde aplicaciones y agentes sin gestionar infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo servido como API alojada; el repositorio no publica arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens en Gemini 4 Neon, Hydrogen y Argon (en Argon, ventana unificada de contexto y salida); no especificada para Carbon |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (solo cubre el codigo de ejemplo del repositorio; el acceso al modelo se rige por los terminos de MuAPI) |
| Formato de pesos | no aplicable: el repositorio no contiene pesos; la interfaz es REST API y MCP remoto |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura, numero de parametros, datos de entrenamiento ni tecnicas de alineacion como RLHF o DPO. Tampoco indica si las variantes son transformadores densos, mezclas de expertos u otro tipo de modelo. Toda la interaccion se realiza a traves de `https://api.muapi.ai/api/v1`, con un patron asincrono de envio y consulta (`POST` al endpoint de la variante seguido de `GET /predictions/{request_id}/result`).

La unica innovacion tecnica observable en la informacion disponible es la exposicion de niveles de esfuerzo de razonamiento (`reasoning_effort`) por endpoint: Neon y Hydrogen aceptan `low`, `medium`, `high` y `xhigh` con valor por defecto `high`; Carbon acepta `low`, `medium` y `high` con valor por defecto `medium`; Argon no expone ese campo. Ademas de la API REST, se ofrece un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte streamable HTTP y autenticacion por bearer token.

## Capacidades

- Generacion de texto a texto para codigo, analisis, investigacion y trabajo de conocimiento, con prompt de sistema opcional.
- Entrada multimodal de texto e imagen mediante los campos `image_url` e `image_urls`.
- Razonamiento configurable por nivel de esfuerzo (`reasoning_effort`) en Neon, Hydrogen y Carbon.
- Contexto de hasta 1M de tokens en Neon, Hydrogen y Argon, orientado a tareas de largo horizonte.
- Uso mediante REST API con clave de API y patron de encuesta asincrona.
- Integracion con agentes mediante servidor MCP remoto y documento OpenAPI (`openapi.json`).
- Especializacion declarada en ciberseguridad para Carbon: descubrimiento de vulnerabilidades, parcheo y generacion de codigo seguro.
- Soporte de tool calling y function calling: no detallado en la informacion disponible.

## Casos de uso

- Integracion con agentes y asistentes de codigo mediante MCP: el servidor remoto en `https://api.muapi.ai/mcp` permite conectar las cuatro variantes a clientes compatibles con MCP (el ejemplo de la model card usa `claude mcp add`) sin escribir un cliente HTTP propio.
- Revision y generacion de codigo en pipelines de CI/CD: los endpoints aceptan un `prompt` con el diff o el fragmento de codigo y devuelven texto; la variante Carbon esta orientada a deteccion de vulnerabilidades, parcheo y generacion de codigo seguro.
- Analisis de documentos extensos: la ventana de 1M de tokens de Neon, Hydrogen y Argon permite pasar manuales, informes o bases de codigo completos en una sola peticion sin fragmentar el contexto.
- Procesamiento de capturas y diagramas: los campos `image_url` e `image_urls` admiten imagenes junto al texto, util para extraer datos de graficos, revisar interfaces o transcribir diagramas tecnicos.
- Prototipado rapido con presupuesto ajustado: Hydrogen, con 1,50 USD por millon de tokens de entrada y 7,50 USD por millon de salida, es la variante mas economica para tareas de codigo cotidiano y flujos agenticos en fase de prueba.
- Ajuste de coste y calidad por peticion: al exponer `reasoning_effort` en Neon, Hydrogen y Carbon, se puede enviar `low` para clasificacion o extraccion simple y `xhigh` para problemas de razonamiento complejos sobre el mismo endpoint.
- Investigacion asistida: Neon esta posicionada para analisis e investigacion de alta frecuencia, con razonamiento configurable y contexto de 1M de tokens para sintetizar fuentes extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona de forma cualitativa que Gemini 4 Carbon esta "ranked first on the Artificial Analysis Intelligence Index", sin cifras ni fecha de la evaluacion.

## Requisitos de hardware

- VRAM para inferencia: no aplicable. El repositorio no contiene pesos y el modelo se invoca como servicio alojado; no se requiere GPU local.
- GPU recomendadas: ninguna. Todo el calculo ocurre en la infraestructura de MuAPI; el cliente solo necesita conectividad HTTPS saliente.
- Uso en GPU de consumo: no aplicable, al tratarse de una API.
- Opciones de despliegue: llamadas HTTP a `https://api.muapi.ai/api/v1` con cabecera `x-api-key`, el script Python `generate.py` incluido en el repositorio para el patron de envio y encuesta, y conexion MCP remota por streamable HTTP con bearer token.
- Latencia y throughput: no disponibles. El diseno es asincrono (devolucion de `request_id` y consulta posterior del resultado), por lo que no hay cifras publicadas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Criterio | Gemini 4 Hydrogen | Gemini 4 Neon | Gemini 4 Argon | Gemini 4 Carbon |
|---|---|---|---|---|
| Enfoque declarado | Codigo cotidiano y flujos agenticos | Codigo complejo, analisis e investigacion | Razonamiento fronterizo, codigo de largo horizonte, ciberseguridad | Seguridad, parcheo y codigo seguro |
| Contexto | 1M tokens | 1M tokens | 1M tokens (contexto y salida unificados) | no disponible |
| `reasoning_effort` | `low`/`medium`/`high`/`xhigh` (defecto `high`) | `low`/`medium`/`high`/`xhigh` (defecto `high`) | No expuesto | `low`/`medium`/`high` (defecto `medium`) |
| Entrada de imagen | Si | Si | Si | Si |
| Precio entrada (USD/M tokens) | 1,50 | 4,00 | 2,00 | 4,00 |
| Precio salida (USD/M tokens) | 7,50 | 20,00 | 10,00 | 20,00 |
| Licencia del repositorio | MIT (codigo de ejemplo) | MIT (codigo de ejemplo) | MIT (codigo de ejemplo) | MIT (codigo de ejemplo) |

No hay datos en la informacion disponible para comparar con modelos de terceros de la misma categoria (por ejemplo, de otros proveedores alojados), al no existir cifras de benchmarks ni de parametros.

## Limitaciones y advertencias

- El repositorio no distribuye pesos: no es posible ejecucion local, cuantizacion ni fine-tuning a partir de este contenido.
- MuAPI es un servicio independiente y no la API oficial de Google; la estabilidad, el SLA y la fidelidad de los endpoints frente a Gemini 4 oficial no estan garantizados por la informacion disponible.
- La licencia MIT del repositorio ampara solo el codigo de ejemplo; el uso del modelo se rige por los terminos de MuAPI y por la legislacion aplicable, y los outputs deben seguir esos terminos.
- Servicio de pago por uso, con precios declarados de hasta 4,00 USD por millon de tokens de entrada y 20,00 USD por millon de salida en Neon y Carbon; el coste de una ventana de 1M de tokens puede ser elevado si se usa de forma intensiva.
- Idioma declarado: solo ingles. El rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no hay evaluaciones publicadas que midan la tasa de errores facticos en ninguna de las cuatro variantes.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La ausencia de `reasoning_effort` en Argon impide ajustar el esfuerzo de razonamiento en ese endpoint.
- No se documentan limites de tasa (rate limits), tamano maximo de imagen ni politica de retencion de datos.
- La model card menciona una posicion de liderazgo de Carbon en el Artificial Analysis Intelligence Index sin cifra ni fecha, por lo que esa afirmacion no es verificable con los datos disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Gemini-4-API
- Pagina del producto en MuAPI: https://muapi.ai/gemini-4
- Playground: https://muapi.ai/playground/gemini-4-neon
- Obtencion de clave de API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
