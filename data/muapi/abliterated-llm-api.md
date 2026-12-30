# Muapi/Abliterated-LLM-API

## Resumen

Muapi/Abliterated-LLM-API no es un modelo con pesos publicados, sino una guía de integración para una API REST alojada y de pago de MuAPI que da acceso a tres modelos de terceros modificados mediante "abliteration" (una técnica que reduce la tasa de rechazos del modelo ante peticiones sensibles). Los modelos expuestos son Kimi K3.1 Pro Abliterated (contexto de 1M tokens), Muse Glimmer 1.5 Abliterated (contexto de 262K tokens) y DeepSeek V4.1 Flash Abliterated (contexto de 1M tokens), todos con soporte de entrada de imagen y tool calling.

El repositorio de Hugging Face contiene únicamente código de ejemplo, archivos de configuración (MCP y OpenAPI) y documentación de los endpoints; no almacena pesos ni artefactos de inferencia local. MuAPI es un servicio independiente y no el proveedor oficial de los modelos subyacentes, y la licencia MIT declarada cubre solo el código de ejemplo.

Su relevancia radica en facilitar el acceso a variantes abliterated de modelos frontera de razonamiento sin necesidad de infraestructura propia, mediante una única clave de API y con soporte para servidores MCP, lo que permite integrarlas directamente en agentes y clientes como Claude o Cursor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (API alojada; no se publican detalles de los modelos subyacentes) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.000.000 tokens (Kimi K3.1 Pro y DeepSeek V4.1 Flash); 262.144 tokens (Muse Glimmer 1.5) |
| Tipos de cuantizacion | No disponible (inferencia gestionada por el proveedor) |
| Idiomas soportados | Ingles (segun la etiqueta de idioma del repositorio) |
| Licencia | MIT (restringida al codigo de ejemplo; los pesos no se distribuyen) |
| Formato de pesos | No disponible (no se publican pesos) |

| Parametro especifico de la API | Valor |
|---|---|
| URL base | `https://api.muapi.ai/api/v1` |
| Endpoints | `POST /kimi-k3-1-pro-abliterated`, `POST /muse-glimmer-1-5-abliterated`, `POST /deepseek-v4-1-flash-abliterated` |
| Campos de entrada | `prompt` (obligatorio), `system_prompt`, `max_tokens` (1–32768), `image_url`, `thinking` (solo DeepSeek, por defecto `false`) |
| Autenticacion | Cabecera `x-api-key`; en MCP, token bearer |
| Servidor MCP | `https://api.muapi.ai/mcp` (streamable HTTP) |
| Patron de llamada | Envio asincrono con `request_id` y consulta posterior en `/predictions/REQUEST_ID/result` |
| Precio | Facturacion por uso (consultar tarifa vigente) |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura interna, el número de parámetros, los datos de entrenamiento ni las técnicas de alineación de los tres modelos subyacentes. Lo único que la documentación indica es que se trata de variantes de Kimi K3.1 Pro, Meta Muse Glimmer 1.5 y DeepSeek V4.1 Flash modificadas con abliteration para reducir el comportamiento de rechazo, y que los tres incorporan razonamiento ("always-on reasoning" en Kimi y Muse; modo `thinking` opcional en DeepSeek).

La capa que sí está documentada es la de servicio: una API REST con ejecución asíncrona (se devuelve un `request_id` que se consulta después), soporte de system prompt, límite de salida de 32.768 tokens, entrada opcional de imagen por URL y una pasarela MCP para conectarla a agentes. El repositorio incluye `generate.py` como ejemplo de envío y sondeo, `mcp_config.json` para Cursor y `openapi.json` con la especificación de la API.

## Capacidades

- Generación de texto en inglés mediante endpoints REST.
- Razonamiento extendido: siempre activo en Kimi K3.1 Pro Abliterated y Muse Glimmer 1.5 Abliterated; activable mediante el campo booleano `thinking` en DeepSeek V4.1 Flash Abliterated.
- Tool calling declarado en los tres modelos según la descripción del endpoint.
- Entrada multimodal de imagen mediante el campo `image_url`.
- Ventanas de contexto muy largas: 1M tokens en Kimi y DeepSeek, 262K en Muse.
- Comportamiento de rechazo reducido por abliteration.
- Integración con agentes a través del servidor MCP remoto.
- Configuración de system prompt y control de longitud de salida (hasta 32.768 tokens).
- No se documenta soporte de audio, vídeo ni generación de código con benchmarks propios.

## Casos de uso

- Atención al cliente automatizada: los endpoints de Kimi y DeepSeek admiten hasta 1M tokens de contexto, lo que permite mantener historiales de conversación muy largos o adjuntar documentación extensa sin truncar; el system prompt configurable permite fijar el tono y las políticas.
- Análisis de documentos largos: Muse Glimmer 1.5 Abliterated, con 262K tokens de contexto, es adecuado para resumir o extraer datos de informes extensos en una sola llamada.
- Flujos agénticos desde Claude o Cursor: el servidor MCP en `https://api.muapi.ai/mcp` permite registrar los tres modelos como herramienta y usarlos desde clientes compatibles con streamable HTTP y token bearer.
- Procesamiento de imágenes con texto asociado: el campo `image_url` permite pasar capturas o diagramas junto al prompt para tareas de descripción, extracción o pregunta-respuesta visual.
- Automatización con tool calling: los endpoints declaran soporte de llamada a herramientas, lo que permite integrarlos en pipelines que requieran ejecución de funciones o consultas a sistemas externos.
- Razonamiento en dos niveles: DeepSeek V4.1 Flash Abliterated permite usar `thinking: false` para respuestas rápidas y activar `thinking: true` cuando se necesita razonamiento extendido, ajustando coste y latencia por petición.
- Integración en CI/CD o scripts: la API basada en HTTP con clave y patrón submit-and-poll encaja en tareas programadas (generación de resúmenes, revisión de texto) sin gestionar GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia local: no aplica. El repositorio no contiene pesos y la model card indica `inference: false`; el cómputo se ejecuta en la infraestructura de MuAPI.
- VRAM, GPU recomendadas y compatibilidad con GPU de consumo: no disponibles, al no existir despliegue local documentado.
- Despliegue: consumo remoto vía HTTPS con `x-api-key`, o mediante el servidor MCP (`https://api.muapi.ai/mcp`) con token bearer. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El patrón de envío devuelve un `request_id` y requiere consultar el resultado, por lo que la latencia incluye el tiempo de encolado y procesamiento del servicio.

## Comparativa con modelos similares

| Aspecto | Muapi/Abliterated-LLM-API | Pesos abliterated publicados en Hugging Face (p. ej. variantes de Llama o Mistral) | API oficial del proveedor del modelo |
|---|---|---|---|
| Distribución | API alojada; sin pesos | Pesos descargables | API oficial |
| Contexto | 262K–1M tokens segun endpoint | Depende del modelo base | Depende del modelo base |
| Razonamiento | Si (siempre activo o modo `thinking`) | Depende de la variante | Si, en modelos de razonamiento |
| Entrada de imagen | Si (`image_url`) | Depende de la variante | Depende del modelo |
| Tool calling | Declarado en los tres endpoints | No garantizado | Si en modelos recientes |
| Licencia | MIT solo para el código de ejemplo | Según el modelo base | Términos del proveedor |
| Coste | Pago por uso | Coste de infraestructura propia | Pago por uso |

No se han encontrado en la información disponible datos de rendimiento ni modelos comparables evaluados con las mismas métricas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo localmente ni auditar los artefactos.
- Los modelos están modificados con abliteration para reducir rechazos; esto puede degradar la seguridad, la fiabilidad y la coherencia en temas sensibles, y aumenta el riesgo de contenido inapropiado en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluaciones publicadas.
- Idioma declarado: únicamente inglés; no hay garantía de calidad en castellano.
- MuAPI es un servicio independiente y no la API oficial del fabricante, por lo que la disponibilidad, los modelos subyacentes y los precios pueden cambiar sin aviso.
- La licencia MIT cubre solo el código de ejemplo del repositorio, no los modelos servidos ni sus términos de uso.
- La salida está limitada a 32.768 tokens por petición aunque el contexto de entrada sea de hasta 1M tokens.
- El uso de la API está sujeto a los términos de MuAPI y a la legislación aplicable; la responsabilidad sobre las salidas recae en el usuario.
- No hay información sobre latencias, cuotas, límites de tasa ni disponibilidad (SLA) del servicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Abliterated-LLM-API
- Página del producto en MuAPI: https://muapi.ai/abliterated-llm-api
- Playground: https://muapi.ai/playground/kimi-k3-1-pro-abliterated
- Claves de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Uncensored-AI-API
- Servidor MCP: https://api.muapi.ai/mcp
