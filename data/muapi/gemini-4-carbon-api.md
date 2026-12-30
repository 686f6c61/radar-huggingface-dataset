# Muapi/Gemini-4-Carbon-API

## Resumen
Muapi/Gemini-4-Carbon-API es un repositorio de integracion que da acceso al modelo Gemini 4 Carbon de Google DeepMind a traves de la API REST alojada de MuAPI. No contiene pesos del modelo: es una guia y codigo de ejemplo para invocar un endpoint de pago con una unica clave de API. MuAPI es un servicio independiente y no la API oficial de Google.

El modelo subyacente se presenta como un modelo frontera de Google DeepMind orientado a seguridad, con enfasis en descubrimiento de vulnerabilidades, parcheo y generacion de codigo seguro. Segun la model card, acepta entrada de texto e imagen, admite prompt de sistema y un parametro de esfuerzo de razonamiento (low, medium, high). La model card afirma que ocupa el primer puesto en el Artificial Analysis Intelligence Index, aunque no se aportan cifras de benchmarks ni detalles de arquitectura o tamano.

Su relevancia practica es la de ofrecer un punto de acceso unificado via REST y MCP para equipos que quieran integrar este modelo en flujos de seguridad o desarrollo sin gestionar infraestructura propia. Al tratarse de una API alojada y de pago, el repositorio solo documenta la interfaz, no el modelo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio no distribuye pesos) |
| Idiomas soportados | en |
| Licencia | MIT (la licencia cubre unicamente el codigo de ejemplo, no un modelo) |
| Formato de pesos | no disponible (acceso exclusivamente mediante API REST/MCP) |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura del modelo subyacente (tipo de transformer, parametros, ventana de contexto, datos de entrenamiento, uso de RLHF/DPO o innovaciones tecnicas) en la informacion disponible. La model card solo describe la interfaz de la API hospedada por MuAPI.

El repositorio documenta un endpoint `POST /gemini-4-carbon` bajo la base `https://api.muapi.ai/api/v1`. Los campos aceptados son `prompt` (obligatorio), `image_url`, `image_urls`, `system_prompt` y `reasoning_effort` (valores `low`, `medium`, `high`; por defecto `medium`). El patron de uso es submit-and-poll: la llamada devuelve un `request_id` que se consulta en `GET /predictions/REQUEST_ID/result`. Tambien se ofrece un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte HTTP streamable y autenticacion por bearer token.

## Capacidades
- Generacion de texto a partir de prompts en ingles.
- Entrada de imagen: la API acepta `image_url` o `image_urls`, lo que habilita tareas multimodal de vision aunque la model card no detalla capacidades concretas.
- Razonamiento configurable mediante `reasoning_effort` con niveles low, medium y high.
- Enfoque declarado en ciberseguridad: descubrimiento de vulnerabilidades, parcheo y generacion de codigo seguro.
- Prompt de sistema configurable (`system_prompt`).
- Integracion con agentes mediante servidor MCP remoto (streamable HTTP, bearer token).
- Acceso programatico via REST con autenticacion `x-api-key`.
- Idiomas: la metadata del repositorio solo declara ingles (`en`).

## Casos de uso
- Revision de seguridad de codigo: enviar fragmentos o repositorios como prompt y usar el nivel `high` de `reasoning_effort` para detectar vulnerabilidades y proponer parches, aprovechando el enfoque declarado del modelo en ciberseguridad.
- Generacion de codigo seguro en pipelines: integrar el endpoint REST en un paso de CI/CD que envia diffs o archivos modificados y recibe sugerencias de correccion antes de fusionar.
- Asistentes con MCP para herramientas de desarrollo: registrar el servidor `https://api.muapi.ai/mcp` en Claude o Cursor (la model card incluye configuracion para ambos) para exponer el modelo como herramienta invocable desde el entorno de desarrollo.
- Analisis de capturas o diagramas: usar `image_url` o `image_urls` para pasar imagenes junto al prompt, por ejemplo pantallas de error o diagramas de arquitectura, y obtener una explicacion textual.
- Prototipos rapidos de texto generado: llamadas submit-and-poll con `curl` o el script `generate.py` para generar contenido en ingles sin levantar infraestructura local.
- Automatizacion de soporte tecnico en ingles: conversaciones con `system_prompt` fijo por caso de uso y ajuste de `reasoning_effort` segun la complejidad requerida.
- Evaluacion comparativa de proveedores: usar el mismo prompt a traves del endpoint de MuAPI para medir coste y latencia frente a la API oficial de Google.

## Benchmarks y rendimiento
La model card afirma que Gemini 4 Carbon ocupa el primer puesto en el Artificial Analysis Intelligence Index, pero no incluye puntuaciones numericas, fechas de evaluacion ni comparativas detalladas. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- No aplica para inferencia local: el modelo se consume exclusivamente a traves de una API alojada; el repositorio no contiene pesos.
- Un cliente minimo puede ejecutarse en cualquier maquina con acceso a HTTP y Python o `curl`.
- Opciones de despliegue: llamadas REST directas a `https://api.muapi.ai/api/v1` o integracion via servidor MCP remoto en `https://api.muapi.ai/mcp`.
- No hay opciones de vLLM, llama.cpp, Ollama ni TGI porque no se distribuyen pesos.
- Latencia y throughput: no disponibles; el patron submit-and-poll requiere al menos dos peticiones por generacion (crear la prediccion y consultar el resultado).
- Coste declarado en la model card: 4,00 USD por millon de tokens de entrada y 20,00 USD por millon de tokens de salida, sujeto a la tarifa vigente de MuAPI.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemini 4 Carbon (via MuAPI) | no disponible | no disponible | Primer puesto segun Artificial Analysis (sin cifras) | MIT solo para el codigo de ejemplo | API hospedada de pago de terceros |
| API oficial de Google Gemini 4 Carbon | no disponible | no disponible | no disponible | Terminos de Google | API oficial de Google |
| Otros modelos frontera de seguridad | no disponible | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables en la misma categoria (modelos frontera orientados a seguridad) no estan detallados en la informacion disponible. La diferencia principal frente a la API oficial de Google es que MuAPI es un servicio independiente con clave y precios propios, y que el repositorio de Hugging Face no contiene pesos.

## Limitaciones y advertencias
- El repositorio no contiene pesos: no es posible inferencia local ni auditoria del modelo.
- MuAPI es un servicio independiente, no la API oficial de Google; la disponibilidad, precios y politicas dependen del tercero.
- La licencia MIT cubre unicamente el codigo de ejemplo, no el uso del modelo ni la calidad del servicio.
- El modelo solo declara soporte de ingles (`en`); no se documentan otros idiomas.
- Riesgo de alucinacion: no hay informacion publicada sobre tasas de alucinacion ni evaluaciones de fiabilidad.
- No se dispone de especificaciones de arquitectura, tamano ni ventana de contexto, lo que impide estimar limites reales de entrada.
- El coste por token en salida (20,00 USD por millon) es alto para cargas de generacion extensa; conviene limitar `reasoning_effort` en tareas simples.
- El patron submit-and-poll anade latencia y complejidad frente a una llamada sincrona.
- Las salidas deben cumplir los terminos de MuAPI y la legislacion aplicable, segun indica la propia model card.
- Los 0 descargas y 0 likes del repositorio no indican nada sobre la calidad del modelo subyacente, pero si sobre la ausencia de validacion comunitaria del wrapper.

## Enlaces
- Hugging Face: https://huggingface.co/Muapi/Gemini-4-Carbon-API
- Pagina del modelo en MuAPI: https://muapi.ai/gemini-4-carbon
- Playground: https://muapi.ai/playground/gemini-4-carbon
- Claves de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Gemini-4-Carbon-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base de la API REST: https://api.muapi.ai/api/v1
