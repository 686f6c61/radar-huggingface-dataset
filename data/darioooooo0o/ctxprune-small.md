# darioooooo0o/ctxprune-small

## Resumen
ctxprune-small es un clasificador de tokens (token classification) de 140,6 millones de parámetros desarrollado por darioooooo0o, derivado del modelo base jhu-clsp/mmBERT-small. Su función es la compresión de contexto: acorta textos antes de que lleguen a un LLM eliminando las palabras menos relevantes, con especial énfasis en salidas de herramientas de agentes (JSON, logs, stack traces, diffs, listados de directorios), código, documentos y conversaciones multilingües.

Es un sucesor de LLMLingua-2 de Microsoft, entrenado específicamente sobre el tipo de texto que consumen los agentes de IA. A diferencia de LLMLingua-2, reconstruye el texto a partir de fragmentos completos del original, de modo que identificadores, rutas, URLs, IPs y versiones no se rompen ni se reespacian. Se distribuye bajo licencia Apache-2.0 y solo se entrenó con datos de licencia permisiva.

Su relevancia actual radica en que reduce el consumo de tokens en pipelines de agentes y tool use manteniendo la calidad de las respuestas: según el autor, con un 50 % de tokens conservados un LLM lector responde correctamente el 51,5 % de las preguntas de SQuAD v2 + HotpotQA frente al 36,5 % obtenido con headroom's Kompress-v2-base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-small, encoder transformer) para clasificación de tokens |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX fp32 e int8 (incluidos en el repo); safetensors en fp32 |
| Idiomas soportados | Multilingüe: en, de, fr, es, pt, it, nl, pl, ru, zh, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo es un encoder transformer de tipo ModernBERT (mmBERT-small) adaptado a token classification: asigna a cada token una puntuación de importancia y el pipeline elimina los tokens menos relevantes hasta alcanzar la tasa de retención solicitada (por ejemplo, 0,5 o 0,33). El texto se reconstruye a partir de spans completos del original, lo que evita la fragmentación de identificadores que ocurre en enfoques basados en tokenización BPE como LLMLingua-2.

El entrenamiento utilizó exclusivamente datos de licencia permisiva, según la model card: trayectorias de agentes (SWE-bench/SWE-smith-trajectories, nebius/SWE-rebench-openhands-trajectories, Agent-Ark/Toucan-1.5M), código (codeparrot/github-code-clean), texto web educativo (HuggingFaceFW/fineweb-edu, HuggingFaceFW/fineweb-2) y conversaciones (OpenAssistant/oasst2). Las etiquetas de entrenamiento fueron generadas por el modelo lector Qwen3.8-27B. No se especifica el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades
- Compresión de contexto por eliminación de tokens: reduce salidas de herramientas, logs, stack traces, diffs, listados de directorios, código y documentos a una tasa configurable (por ejemplo, 0,5 o 0,33).
- Preservación de identificadores: modo `protect=True` / `force_protected=True` que garantiza que IDs, rutas, URLs, IPs, versiones y números no se eliminen ni se separen.
- Compresión consciente de la consulta (query-aware): modo `protect="auto"` con parámetro `query` que conserva el texto técnico relevante para la pregunta del usuario.
- Procesamiento por lotes mediante la clase `Compressor` (backend ONNX o PyTorch, selección de archivo ONNX, umbrales).
- Multilingüe: entrenado y evaluado en 11 idiomas (inglés, alemán, francés, español, portugués, italiano, neerlandés, polaco, ruso, chino y japonés).
- Integración con agentes de programación (Claude Code, Codex, Hermes, Pi, OpenCode, dsh) mediante hooks sin modelo en el paquete ctxprune.
- Integraciones con LangChain (`CtxpruneDocumentCompressor`) y LlamaIndex (`CtxpruneNodePostprocessor`), servidor HTTP local (`ctxprune serve`, puerto 8719) y uso en navegador con transformers.js.
- Compatible como reemplazo directo de LLMLingua (requiere el parche de detección de tokenizer propuesto en microsoft/LLMLingua#261).
- No es un modelo generativo: no produce texto nuevo, solo decide qué tokens conservar.

## Casos de uso
- Compresión de salidas de herramientas en agentes de programación: antes de pasar un log de pytest, un diff o un listado de directorios al LLM, ctxprune-small lo reduce al 50 % de tokens con `protect=True`, manteniendo intactos IDs de build, hosts y contadores de reintentos; es adecuado porque está entrenado sobre trayectorias reales de agentes (SWE-smith, SWE-rebench, Toucan).
- Reducción de coste en pipelines RAG: aplicar el compresor a los documentos recuperados antes de enviarlos al LLM lector permite conservar más documentos dentro de la ventana de contexto con la misma precisión de respuesta (51,5 % frente a 36,5 % de un compresor alternativo en SQuAD v2 + HotpotQA).
- Atención al cliente con historiales largos: comprimir conversaciones multi-turno (entrenado con OpenAssistant/oasst2) antes de pasarlas al modelo generativo reduce el consumo de tokens sin perder entidades como números de pedido o fechas.
- Procesamiento de logs en producción en CPU: con ~102 ms por bloque de 500 tokens en ONNX fp32 y ~93 ms en int8, puede ejecutarse en el mismo host que genera los logs sin GPU dedicada.
- Integración en navegador: mediante transformers.js y los pesos ONNX incluidos, se puede comprimir texto en el cliente antes de enviarlo a una API, reduciendo el tráfico y el coste por petición.
- Servidor de compresión compartido: `ctxprune serve` expone un endpoint HTTP local (`POST localhost:8719/compress`) que cualquier servicio en otros lenguajes puede consumir para comprimir texto antes de llamar al LLM.
- Compresión consciente de la consulta en depuración: con `protect="auto"` y `query="why did it fail?"`, el modelo conserva las líneas técnicas relevantes para la pregunta y descarta el resto del log.

## Benchmarks y rendimiento
Los datos publicados por el autor en la model card son los siguientes (no se han verificado de forma independiente):

| Benchmark | ctxprune-small | Modelo comparado | Condiciones |
|---|---|---|---|
| SQuAD v2 + HotpotQA (respuesta exacta) | 51,5 % | 36,5 % (headroom Kompress-v2-base) | 50 % tokens conservados, 400 preguntas, lector Qwen3.8-27B; IC de la diferencia +10,5 a +19,5 |
| Conjunto de texto de agentes (respuesta exacta) | 68,8 % | 53,4 % (LLMLingua-2-large) | 50 % tokens conservados, lector DeepSeek V4 Flash |
| Supervivencia de identificadores (50 % conservado) | 99,6 % con `protect=True`; 45,8 % sin protección | 72,9 % (LLMLingua-2-base); 94,6 % (LLMLingua-2-large) | 30 salidas de herramientas de agentes reservadas |
| Latencia por bloque de 500 tokens (CPU) | ~102 ms (ONNX fp32); ~93 ms (int8) | ~600 ms (LLMLingua-2-large) | CPU |
| Mejora de precisión QA frente a LLMLingua-2-large | +15 puntos a 50 % conservado; +21 puntos a 33 % | — | Texto de agentes, código y salidas de herramientas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el modelo tiene 140,6 millones de parámetros; en fp32 ocupa aproximadamente 0,56 GB de pesos, y en int8 ONNX alrededor de 143 MB (tamaño de descarga indicado en la model card).
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU con onnxruntime, sin necesidad de PyTorch.
- Cabe en cualquier GPU de consumo e incluso en CPU; no requiere GPU dedicada.
- Opciones de despliegue: paquete `ctxprune` (ONNX en CPU por defecto, PyTorch opcional con `ctxprune[torch]`), servidor HTTP local (`ctxprune serve`), transformers.js en navegador, integraciones con LangChain y LlamaIndex, y uso directo con transformers.
- Latencia y throughput: ~102 ms por bloque de 500 tokens en CPU con ONNX fp32 y ~93 ms con int8; el throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ctxprune-small | 140,6 M | No disponible | 51,5 % exact match en SQuAD v2 + HotpotQA a 50 % conservado; 99,6 % de IDs preservados con protección | Apache-2.0 | Hugging Face, paquete ctxprune |
| LLMLingua-2-large | No disponible en la información | No disponible | 53,4 % en texto de agentes (frente a 68,8 % de ctxprune-small); 94,6 % de IDs preservados; ~600 ms por bloque | Etiquetas de entrenamiento CC BY-NC-SA | Hugging Face (microsoft/llmlingua-2-xlm-roberta-large-meetingbank) |
| LLMLingua-2-base | No disponible en la información | No disponible | 72,9 % de IDs preservados | Etiquetas de entrenamiento CC BY-NC-SA | Hugging Face |
| headroom Kompress-v2-base | No disponible en la información | No disponible | 36,5 % exact match en SQuAD v2 + HotpotQA a 50 % conservado | No disponible | No disponible |

## Limitaciones y advertencias
- Sin `protect=True`, el modelo puede eliminar identificadores: en las pruebas del autor solo sobrevivió el 45,8 % de IDs, rutas, versiones, URLs y números. Es imprescindible activar la protección para salidas de herramientas y logs.
- En prosa web multilingüe, LLMLingua-2-large obtiene mejores resultados que ctxprune-small según el propio autor; el modelo está optimizado para texto de agentes, código y salidas de herramientas.
- Riesgo de pérdida de información relevante al comprimir: la tasa de retención es un compromiso entre ahorro de tokens y calidad de respuesta; tasas agresivas (por ejemplo, 0,33) pueden degradar tareas específicas.
- Las etiquetas de entrenamiento fueron generadas por Qwen3.8-27B, lo que puede introducir sesgos del modelo etiquetador en las decisiones de importancia de tokens.
- No se especifica la longitud máxima de contexto del encoder, lo que limita el tamaño de bloque procesable en una sola pasada.
- Licencia Apache-2.0: permite uso comercial, pero los datos de entrenamiento y las dependencias del paquete ctxprune deben verificarse por separado.
- Los benchmarks publicados proceden del autor y no se han verificado de forma independiente; las cifras de latencia son por bloque de 500 tokens y no representan throughput extremo a extremo.
- No es un modelo generativo: no puede usarse para responder preguntas ni generar texto, solo para seleccionar tokens a conservar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/darioooooo0o/ctxprune-small
- Repositorio ctxprune: https://github.com/riceharvest/ctxprune
- Changelog de ctxprune: https://github.com/riceharvest/ctxprune/blob/main/CHANGELOG.md
- Benchmarks de preservación de identificadores: https://github.com/riceharvest/ctxprune/blob/main/docs/bench/llmlingua_facts.md
- Demo en navegador (transformers.js): https://github.com/riceharvest/ctxprune/tree/main/space
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- LLMLingua-2 (modelo comparable): https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank
- PR de corrección de tokenizer en LLMLingua: https://github.com/microsoft/LLMLingua/pull/261
- Perfil del autor en X: https://x.com/imdariotoo
