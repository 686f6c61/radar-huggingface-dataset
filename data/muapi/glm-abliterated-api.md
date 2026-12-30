# Muapi/GLM-Abliterated-API

## Resumen

Muapi/GLM-Abliterated-API es un repositorio de integración publicado por Muapi que documenta el acceso a una API REST hospedada y de pago para variantes "abliterated" de la familia GLM (modelos de razonamiento de Zhipu AI / Z.ai). El repositorio no contiene pesos del modelo: es una guía de integración con ejemplos de petición, esquema OpenAPI, configuración de MCP y un script de Python que implementa el patrón de envío y sondeo de resultados.

La relevancia de este repositorio es que expone tres endpoints distintos bajo una única clave de API: GLM 5.3 Abliterated (contexto de 1 millón de tokens y soporte de tool calling), GLM 4.6 Derestricted v5 (contexto de 131.000 tokens) y GLM 5.3 Flash Abliterated (contexto de 1 millón de tokens, entrada de imagen y tool calling). La modificación "abliteration" es una técnica de edición de pesos orientada a reducir el comportamiento de rechazo del modelo base; el autor no documenta cómo se aplicó ni sobre qué checkpoints exactos.

Al tratarse de un servicio gestionado, no hay arquitectura, número de parámetros ni cuantizaciones publicadas en la model card. La información disponible se limita a la interfaz de la API, los campos aceptados y el precio por uso, que se consulta externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio gestionado; los modelos base son de la familia GLM de Zhipu AI / Z.ai) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (GLM 5.3 Abliterated y GLM 5.3 Flash Abliterated); 131.000 tokens (GLM 4.6 Derestricted v5) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun el campo `language` de la model card) |
| Licencia | MIT (la licencia cubre el codigo de ejemplo del repositorio; los pesos no se distribuyen) |
| Formato de pesos | no aplica: el repositorio no contiene pesos |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura, el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación de los modelos base. Por los nombres de los endpoints, los modelos subyacentes pertenecen a la familia GLM de razonamiento de Zhipu AI / Z.ai, pero la model card no detalla capas, mecanismos de atención, estrategia de entrenamiento ni si utilizan mezcla de expertos.

La única modificación documentada es la "abliteration", que el autor describe de forma genérica como una edición orientada a reducir el comportamiento de rechazo. No se especifica la dirección o mecanismo de la edición, la magnitud de la perturbación ni evaluaciones de daño colateral sobre capacidades (por ejemplo, caída en benchmarks de seguridad o de seguimiento de instrucciones). Tampoco se documenta si los modelos emplean un modo de razonamiento explícito con etiquetas think, aunque las descripciones de los endpoints se refieren a ellos como "reasoning models".

## Capacidades

- Generación de texto en inglés mediante API REST síncrona por sondeo: se envía un `prompt` y se recupera el resultado con un `request_id`.
- Razonamiento de varios pasos: los tres endpoints se describen como modelos de razonamiento.
- Soporte de tool calling en GLM 5.3 Abliterated y GLM 5.3 Flash Abliterated.
- Entrada de imagen ( visión ) únicamente en GLM 5.3 Flash Abliterated, mediante el campo `image_url`.
- Entrada opcional de `system_prompt` en los tres endpoints.
- Límite de `max_tokens` de 1 a 32768 por petición en los tres endpoints.
- Acceso mediante un servidor MCP remoto (streamable HTTP con bearer token), pensado para clientes como Claude o Cursor.
- Integración mediante OpenAPI y un script de Python con patrón submit-and-poll (`generate.py`).
- Comportamiento de rechazo reducido respecto al modelo base, por la modificación "abliterated".
- Contexto largo: hasta 1 millón de tokens en los endpoints de la serie 5.3.

## Casos de uso

- Atención al cliente automatizada: GLM 5.3 Abliterated admite hasta 1 millón de tokens de contexto y system prompt, así que permite mantener el historial completo de conversaciones largas sin recortar ni resumir. El coste variable por uso y la ausencia de infraestructura que gestionar lo hacen apto para picos de tráfico.
- Agentes con herramientas en producción: el endpoint de GLM 5.3 Abliterated declara tool calling; el patrón submit-and-poll de la API permite integrarlo en un orquestador que ejecute llamadas a funciones y reinyecte los resultados, siempre que el orquestador gestione el sondeo del `request_id`.
- Asistente de código en un IDE o CI: con el servidor MCP en `https://api.muapi.ai/mcp` y autenticación por bearer token, el modelo puede conectarse como proveedor MCP a clientes compatibles (Claude, Cursor) sin escribir un adaptador propio.
- Análisis de documentos extensos y contratos: el contexto de 131.000 tokens de GLM 4.6 Derestricted v5 permite procesar documentos de decenas de miles de palabras con `system_prompt` para fijar formato y criterios de extracción.
- Procesamiento multimodal de capturas y diagramas: GLM 5.3 Flash Abliterated acepta `image_url`, por lo que sirve para extraer texto de capturas de pantalla, resumir diagramas o transcribir formularios en un flujo automatizado.
- Prototipado con una sola clave y sin GPU: al ser una API hospedada, permite validar prompts, comparar los tres endpoints y medir latencia antes de decidir si se migra a un modelo propio autohospedado.
- Evaluación comparativa de prompts sensibles: el autor comercializa las variantes "abliterated" precisamente por su menor tasa de rechazo, lo que resulta útil para pruebas de robustez y red teaming controlado, siempre con la advertencia de la sección de limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K, MATH ni ningún otro dato de evaluación, ni del modelo base ni de las variantes modificadas. Tampoco se publican métricas de latencia o throughput de los endpoints.

## Requisitos de hardware

- El repositorio no requiere hardware local: el servicio se consume por HTTPS contra `https://api.muapi.ai/api/v1` con una clave en la cabecera `x-api-key`.
- VRAM estimada para inferencia local: no disponible, ya que no se distribuyen pesos ni se documenta el tamaño de los modelos.
- GPU recomendadas: no aplica al servicio gestionado; no disponible para ejecución local.
- Ejecución en GPU de consumo: no disponible por la misma razón.
- Opciones de despliegue: cliente HTTP genérico, `curl`, el script Python incluido (`generate.py`) con patrón submit-and-poll, servidor MCP remoto (`https://api.muapi.ai/mcp`) y cualquier cliente que implemente OpenAPI a partir de `openapi.json`. No se ofrece vLLM, llama.cpp, Ollama ni TGI porque no hay pesos.
- Latencia y throughput: no disponibles. La API obliga a un patrón asíncrono (enviar petición y sondear `/predictions/{id}/result`), lo que añade al menos un ciclo de espera por generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Vision | Licencia | Acceso |
|---|---|---|---|---|---|---|
| GLM 5.3 Abliterated (via MuAPI) | no disponible | 1.000.000 tokens | si | no | MIT (solo codigo de ejemplo) | API de pago gestionada |
| GLM 5.3 Flash Abliterated (via MuAPI) | no disponible | 1.000.000 tokens | si | si (`image_url`) | MIT (solo codigo de ejemplo) | API de pago gestionada |
| GLM 4.6 Derestricted v5 (via MuAPI) | no disponible | 131.000 tokens | no documentado | no | MIT (solo codigo de ejemplo) | API de pago gestionada |
| Modelos GLM oficiales de Zhipu AI / Z.ai | no disponible en esta fuente | no disponible en esta fuente | no disponible | no disponible | no disponible en esta fuente | API oficial y pesos en abierto en algunos casos |

La comparación con terceros no es posible con la información disponible, ya que la model card no reporta parámteros, capacidades comparables ni resultados de evaluación frente a modelos de otros proveedores.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no permite ejecución local, auditoría de los checkpoints ni despliegue sin depender de Muapi.
- Proveedor independiente: la model card aclara que MuAPI no es la API oficial del fabricante del modelo, de modo que no hay garantía de paridad con las versiones oficiales de GLM.
- Terminología no documentada: no se explica la técnica exacta de abliteration aplicada ni en qué checkpoints base se hizo, lo que dificulta reproducir o auditar el resultado.
- Riesgo de daño colateral por alineación reducida: al mermar deliberadamente el comportamiento de rechazo, es esperable una mayor probabilidad de generar contenido sensible o de eludir salvaguardas. Es necesario aplicar filtros propios en producción.
- Riesgo de alucinación: no hay datos de evaluación ni de calibración; con contextos de hasta 1 millón de tokens, la precisión sobre información situada en el centro del contexto no está verificada.
- Idioma: la model card declara únicamente inglés como idioma soportado; el rendimiento en castellano no está evaluado ni garantizado.
- Licencia: la MIT cubre únicamente el código de ejemplo. Los términos del servicio, el uso comercial y las obligaciones legales se rigen por las condiciones de MuAPI, enlazadas fuera de la model card ("Outputs must follow MuAPI's terms and applicable law").
- Modelo "reasoning": si el backend emplea etiquetas think, la API no documenta explícitamente su limpieza ni si se devuelven en el texto final; conviene verificarlo antes de parsear la respuesta.
- Límite de salida: `max_tokens` está acotado a 32768 por petición, muy por debajo del contexto de entrada de 1 millón de tokens.
- Modelo de facturación por uso: el precio no está en la model card y debe consultarse en la web de Muapi; no hay compromiso de nivel de servicio publicado.
- Límites de generación y de abuso por parte del servicio: el autor no documenta cuotas, rate limits ni si hay moderación sobre las salidas.
- Repositorio recién creado (30 de diciembre de 2026) con 0 descargas y 0 likes: no existe validación de la comunidad ni historial de estabilidad del servicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/GLM-Abliterated-API
- Página del producto en MuAPI: https://muapi.ai/glm-abliterated-api
- Playground: https://muapi.ai/playground/glm-5-3-abliterated
- Obtención de clave de API: https://muapi.ai/access-keys
- Base de la API REST: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Esquema OpenAPI: `openapi.json` (incluido en el repositorio)
- Configuración de Cursor: `mcp_config.json` (incluido en el repositorio)
- Script Python de ejemplo: `generate.py` (incluido en el repositorio)
