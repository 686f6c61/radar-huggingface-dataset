# Muapi/Gemma-Abliterated-API

## Resumen
Muapi/Gemma-Abliterated-API es un repositorio de integracion que documenta el acceso a una API REST hospedada y de pago operada por MuAPI, un servicio independiente que expone variantes "abliterated" de la familia Gemma 4 (modelos derivados de Gemma con tecnicas de abliteration para reducir la tasa de rechazos). El repositorio no contiene pesos del modelo: es exclusivamente una guia de integracion con ejemplos de codigo, esquemas OpenAPI y configuracion de un servidor MCP remoto.

La oferta cubre tres rutas: `gemma-4-26b-a4b-abliterated` (MoE con 26B parametros totales y ventana de 65K tokens, con soporte de tool calling), `gemma-4-31b-sdft-abliterated` (31B con ventana de 262K tokens, entrada de imagen y ajuste para chat creativo) y `gemma-4-31b-gembrain-abliterated` (variante comunitaria de 31B con 262K de contexto, imagen y tool calling). Es relevante para desarrolladores que necesitan integrar rapidamente modelos tipo Gemma con menor filtrado de seguridad en flujos de produccion sin gestionar infraestructura propia, ya que la API usa un patron asincrono de envio y sondeo (submit-and-poll).

La licencia MIT declarada cubre unicamente el codigo de ejemplo, no los modelos subyacentes ni los terminos del servicio de la API. Todo el contenido esta en ingles y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos base de la familia Gemma 4 con modificacion por abliteration; no se especifica la arquitectura interna conservando pesos |
| Parametros totales | 26B (endpoint 26B A4B) y 31B (endpoints SDFT y Gembrain); variantes abliterated del modelo base |
| Parametros activos | No disponible (el identificador "A4B" sugiere Mixture-of-Experts, pero no se detalla el numero de expertos activos) |
| Longitud de contexto | 65K tokens en `gemma-4-26b-a4b-abliterated`; 262K tokens en las dos variantes de 31B |
| Tipos de cuantizacion | No disponible (inferencia gestionada por el proveedor; no se expone el formato interno) |
| Idiomas soportados | Ingles (unico idioma declarado en la metadata de la model card) |
| Licencia | MIT (cubre solo el codigo de ejemplo; el uso del modelo se rige por terminos de la API) |
| Formato de pesos | No disponible: el repositorio no almacena pesos; se accede mediante API REST |

## Arquitectura y entrenamiento
El repositorio documenta tres endpoints sobre modelos de la familia Gemma 4: un modelo Mixture-of-Experts de 26B parametros totales (`gemma-4-26b-a4b-abliterated`) con 65K tokens de contexto y soporte de tool calling, y dos variantes de 31B con 262K tokens de contexto y capacidad de entrada de imagen, una de ellas (`sdft`, probablemente Self-Distillation Fine-Tuning) ajustada para chat creativo y la otra una variante comunitaria denominada Gembrain con soporte adicional de tool calling. Todas incorporan abliteration, una tecnica que modifica los pesos o representaciones internas para atenuar la direccion de "rechazo" aprendida en el alineamiento de seguridad, reduciendo la tasa de negativas del modelo.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; tampoco se detalla que cohorte de expertos activa el MoE en cada paso. La API utiliza un flujo asincrono: se envia la peticion, se obtiene un `request_id` y se consulta el endpoint `/predictions/{id}/result`.

## Capacidades
- Generacion de texto en ingles, con soporte de system prompt y control del numero de tokens generados (1 a 32768 por peticion).
- Razonamiento de contexto muy largo en las variantes de 31B (262K tokens) y contexto medio en la de 26B (65K tokens).
- Tool calling y function calling en los endpoints `gemma-4-26b-a4b-abliterated` y `gemma-4-31b-gembrain-abliterated`.
- Entrada de imagen (vision por prompt con `image_url`) en los dos endpoints de 31B.
- Tono creativo y de personaje en `gemma-4-31b-sdft-abliterated` (pensado para chat creativo y personajes, segun se enlaza con el producto "Character Chat LLM API").
- Reduccion de negativas mediante abliteration: menor probabilidad de respuestas de rechazo en temas sensibles o creativos.
- Integracion mediante API REST (HTTPS, cabecera `x-api-key`) y servidor MCP remoto con transporte HTTP streamable para clientes como Claude o Cursor.
- Modo razonamiento extendido: no disponible.

## Casos de uso
- Atencion al cliente automatizada: la variante de 262K tokens permite hilos multi-turno con historial largo y documentos anexos sin truncar, manteniendo coherencia en conversaciones extensas.
- Generacion de codigo en produccion con tool calling: los endpoints con soporte de funciones pueden invocar herramientas, consultar APIs internas o ejecutar acciones de CI/CD como pasos estructurados dentro de un flujo de agentes.
- Chat de personaje y narrativa interactiva: la variante `sdft` esta ajustada para chat creativo, por lo que encaja en juegos de rol, ficcion colaborativa y experiencias de personajes donde un modelo excesivamente restrictivo degrada la calidad de la respuesta.
- Analisis de documentos tecnicos largos: 262K tokens de contexto permiten ingerir manuales, contratos o repositorios de documentacion completos en una sola peticion sin troceado agresivo.
- Procesamiento de capturas y diagramas: las variantes de 31B aceptan `image_url` y pueden describir, resumir o extraer informacion de imagenes junto con texto, util para soporte tecnico basado en screenshots.
- Automatizacion en agentes MCP: el servidor MCP en `https://api.muapi.ai/mcp` permite exponer los modelos como herramientas en asistentes compatibles con MCP sin escribir glue code adicional.
- Pipelines batch de generacion de texto: para tareas de gran volumen (resumenes, extraccion, etiquetado) el modelo de 26B MoE puede resultar mas economicamente eficiente por peticion que las variantes de 31B densas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (MMLU, HumanEval, GSM8K ni equivalentes), ni los identificadores de los modelos base reales sobre los que se aplico la abliteration.

## Requisitos de hardware
- El repositorio no proporciona pesos ni informacion de despliegue local: la inferencia se realiza exclusivamente via API de MuAPI, sin requisitos de GPU para el usuario.
- No hay datos sobre el hardware que emplea el proveedor ni sobre cuantizacion interna de los modelos servidos.
- No es posible ejecutar estos modelos con vLLM, llama.cpp, Ollama ni TGI a partir de este repositorio (no contiene pesos; `inference: false`).
- La latencia depende del modelo de peticion asincrono: se envia la tarea, se obtiene un `request_id` y se hace polling a `/predictions/{id}/result`, lo que introduce overhead de red y de cola del servicio.
- Límite de generacion por peticion: 32768 tokens como maximo en el campo `max_tokens`.
- Coste: facturacion por uso, segun la tabla de precios de MuAPI; no se han publicado cifras concretas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma Abliterated API (MuAPI) | 26B MoE / 31B | 65K / 262K | Si (31B) | Si (26B y Gembrain) | MIT (codigo) / terminos API | API de pago, solo via MuAPI |
| Gemma 4 oficial | No disponible en la info | No disponible | No disponible | No disponible | Terminos de Google | Modelos abiertos en HF (fuera de este repo) |
| Gemma abliterated en HF (comunidad) | Variable | Variable | Variable | Variable | Segun variante | Descarga directa de pesos |
| Modelos abliterated Llama 3 / Qwen | Variable | Variable | No disponible | Si en algunas variantes | Segun modelo base | Descarga directa y despliegue local |

La comparativa es limitada: la model card no identifica los checkpoints concretos de Gemma 4 base, por lo que el rendimiento frente a versiones oficiales no puede establecerse con numeros. La principal diferencia respecto a alternativas es el modelo de acceso (API gestionada sin pesos frente a descarga y despliegue propio) y que la abliteration reduce rechazos a costa de potencial degradacion de seguridad y calidad del alineamiento.

## Limitaciones y advertencias
- El repositorio no contiene pesos: no se puede auditar el modelo, cuantizar ni ejecutar localmente; la disponibilidad depende del servicio de terceros.
- La abliteration reduce los mecanismos de rechazo, lo que implica mayor probabilidad de producir contenido sensible, ofensivo o inapropiado y menor adherencia a salvaguardas de seguridad.
- No se han publicado benchmarks: la calidad del modelo y su comparativa con el Gemma 4 base son desconocidas.
- Solo ingles declarado: el rendimiento en castellano no esta garantizado y no se documenta.
- Riesgo de alucinacion: las variantes abliterated pueden verse afectadas por degradacion del alineamiento, con menor capacidad de autocorreccion o rechazo de premisas falsas.
- La licencia MIT del repositorio cubre solo el codigo de ejemplo; el uso de los modelos y de la API esta sujeto a los terminos de MuAPI y a las obligaciones legales aplicables (la model card indica que las salidas deben seguir los terminos de MuAPI y la legislacion aplicable).
- El campo `system_prompt` aparece sin restricciones documentadas: no hay informacion sobre filtros de contenido en servidor.
- El flujo de peticion es asincrono por sondeo: no es adecuado para aplicaciones que requieran respuesta en streaming de baja latencia sin capa intermedia.
- Repositorio sin traccion verificable (0 descargas, 0 likes en la fecha de consulta): no hay evidencia comunitaria de validacion del servicio.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Muapi/Gemma-Abliterated-API
- Pagina del producto en MuAPI: https://muapi.ai/gemma-abliterated-api
- Playground: https://muapi.ai/playground/gemma-4-26b-a4b-abliterated
- Claves de API: https://muapi.ai/access-keys
- API REST (base): https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- API de chat de personaje (mencionada): /character-chat-llm-api (ruta relativa en la model card)
