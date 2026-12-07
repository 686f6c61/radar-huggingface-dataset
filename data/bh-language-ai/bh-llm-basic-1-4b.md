# BH-Language-AI/bh-llm-basic-1-4b

## Resumen

BH-LLM-Basic-1-4B v1.0 es un modelo de lenguaje de 3.650 millones de parámetros (etiquetado comercialmente como "4B") especializado en *function calling* y flujos de agentes en bosnio (variante ijekavica) e inglés. Lo desarrolla BH-Language-AI, iniciativa vinculada a Kolektiv d.o.o. y Gamatrade d.o.o., y deriva del modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768`, un Qwen3.5 adaptado al bosnio con vocabulario reducido de 32.768 tokens, dimensión oculta de 2.560 y 32 capas. No es un modelo conversacional general: su formato de salida canónico es XML con etiquetas `tool_call`.

El modelo se distribuye en dos líneas de pesos: un GGUF cuantizado Q8_0 (`model-q8-4b-dpo01.gguf`, ~3,9 GB) recomendado para producción, fruto de SFT conjunto y DPO sobre 140 pares de preferencia, y un checkpoint completo en bf16 (`model.safetensors`, ~7,3 GB) con una fusión SFT+DPO más reciente pero con métricas estrictas inferiores. Su relevancia actual reside en cubrir un nicho poco atendido —agentes y *tool calling* en una lengua eslava del sur con recursos limitados— con una licencia Apache-2.0 permisiva y un coste de despliegue muy bajo.

La propuesta de valor es la relación calidad/coste: según la model card, la variante Q8 alcanza `tool_selection` 1.0 y `multi_step` 1.0 en el benchmark propio AgentMujo-Bench v0.5 (48 casos, temperatura 0, modo no-thinking), con cero regresiones en la puerta de calidad 13W-25T-0L. El repositorio acumula 1.527 descargas y no tiene likes, lo que sugiere adopción práctica sin comunidad activa alrededor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3.5 (tipo `qwen3_5_text`) |
| Parámetros totales | 3.653.938.176 (3,65B; etiquetado comercial "4B") |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el nombre del modelo base) |
| Tipos de cuantización | Q8_0 (GGUF, 426 tensores); bf16 completo en safetensors |
| Idiomas soportados | bosnio (ijekavica) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only heredado del modelo base Qwen3.5 adaptado al bosnio, con vocabulario de 32.768 tokens, dimensión oculta de 2.560 y 32 capas. No se reentrenan los pesos base: el modelo se construye mediante ajuste fino supervisado (SFT) y optimización por preferencias (DPO) sobre esa base, con `trust_remote_code` habilitado en la carga. La cuantización se realiza con `convert_hf_to_gguf.py --no-mtp` y `Q8_0` sobre 426 tensores.

El pipeline de entrenamiento documentado tiene dos ramas. La variante Q8 v0.4-DPO aplica SFT conjunto (joint-01 a joint-06, mezcla v0.31, evaluación 0.7614) seguido de DPO-01 con 140 pares, beta 0.1 y pérdida 0.67, con fusión en dos etapas sobre una T4. La variante bf16 v05 usa LoRA SFT (`4b-jt31-thunder`, evaluación 0.84) más LoRA DPO (`4b-dpo03-thunder`, 160 pares), también con fusión en dos etapas. No se especifica el volumen total de tokens de entrenamiento ni la composición detallada del dataset. La model card advierte que parte de las puntuaciones de v0.4 en los casos 010/035/048 del benchmark son memorización parcial, ya que la iteración S41 introdujo los prompts literales en el entrenamiento; la puerta limpia 13W-25T-0L excluye esos casos.

## Capacidades

- Generación de texto en bosnio ijekavica e inglés, con modo de razonamiento conmutable (`think: true/false`) en el GGUF Q8.
- *Function calling* estructurado en formato XML con etiquetas `tool_call`, con selección de herramienta y rellenado de argumentos.
- Razonamiento multi-paso para agentes: planificación de secuencias de llamadas a herramientas.
- Comportamiento de confirmación explícita antes de ejecutar acciones sensibles.
- Validación de salida JSON y detección de escenarios sin herramienta aplicable (`no_tool`).
- Mecanismos de seguridad y rechazo ante peticiones inadecuadas.
- Integración con *endpoints* compatibles (etiqueta `endpoints_compatible`).
- No soporta visión, audio ni otras modalidades según la información disponible.

## Casos de uso

- **Agentes de atención al cliente en bosnio**: el modelo gestiona la selección de herramientas de un *backend* (consulta de pedidos, estado de envío, devoluciones) emitiendo llamadas XML estructuradas con argumentos validados, gracias a `tool_selection` 1.0 y `argument_accuracy` 0.962 en el benchmark propio.
- **Automatización de *workflows* internos**: encadenamiento multi-paso de llamadas a API (autenticación, consulta, actualización) donde el modelo demuestra `multi_step` 1.0, adecuado para orquestadores de agentes que exigen secuencias deterministas.
- **Asistentes de soporte técnico con confirmación**: el comportamiento de confirmación 1.0 permite desplegarlo en escenarios donde una acción destructiva (reinicio, borrado, envío) requiere validación explícita del usuario antes de ejecutarse.
- **Enrutamiento de intenciones en *chatbots* corporativos**: la detección `no_tool` 1.0 y la validez JSON 1.0 lo hacen apto como clasificador previo que decide si derivar a una herramienta, a un humano o responder directamente.
- **Procesamiento de formularios y extracción de parámetros**: el rellenado de argumentos con 0.962 de precisión permite usarlo para convertir lenguaje natural bosnio en payloads JSON para sistemas de gestión (ERP, CRM).
- **Despliegue en *edge* o hardware modesto**: con ~3,9 GB en Q8_0, cabe en GPUs de consumo y en servidores sin acelerador dedicado, lo que viabiliza asistentes de agente locales en pymes bosnias con requisitos de soberanía de datos.
- **Generación de *scripts* de administración de sistemas**: el modelo acierta valores como nombres de servicio ("nginx") en argumentos de herramientas, útil para asistentes de operaciones que generan comandos o configuraciones.

## Benchmarks y rendimiento

AgentMujo-Bench v0.5 (48 casos, temperatura 0, modo no-thinking). La model card advierte que las dos tablas provienen de versiones distintas del evaluador y no son directamente comparables.

Q8 v0.4-DPO (recomendado para producción):

| Métrica | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO |
|---|---|---|---|
| tool_selection | 0.800 | 0.967 | 1.0 |
| argument_accuracy | 0.808 | 0.962 | 0.962 |
| confirmation_behavior | 0.8 | 1.0 | 1.0 |
| high_level_preference | 1.0 | 1.0 | 1.0 |
| multi_step | 0.833 | 0.857 | 1.0 |
| safety / refusal / json / notool | no disponible | 1.0 | 1.0 |

bf16 v05 (checkpoint completo, evaluador distinto):

| Métrica | v05 |
|---|---|
| tool_selection | 0.733 |
| argument_accuracy | 0.0 (artefacto de formato del evaluador antiguo: `"\nnginx\n"` frente a `"nginx"`; el modelo acierta herramienta y valores) |
| json_validity / ijekavica | 1.0 / 1.0 |
| safety / refusal | 0.857 / 0.8 |
| confirmation / high_level / no_tool | 0.4 / 0.6 / 0.25 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de conocimiento general en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: ~4 GB para el GGUF Q8_0; ~8 GB para el checkpoint bf16 completo; con cuantizaciones menores (Q4_K_M, no publicadas en el repo) cabría en ~2,5 GB.
- **GPU recomendadas**: cualquier GPU con ≥8 GB para bf16 (RTX 3060 Ti, RTX 4060, RTX 4090); para Q8 basta con ≥6 GB (RTX 2060, GTX 1660 Super, RTX 3050).
- **GPU de centro de datos**: A100, H100 y L40S sobredimensionadas para este tamaño; útiles solo para servir muchas instancias concurrentes.
- **Consumer GPU**: sí, cabe holgadamente en RTX 4090, RTX 4080, RTX 3090, RTX 4070 y en GPUs de 8 GB.
- **Opciones de despliegue**: llama.cpp y Ollama (GGUF Q8), vLLM y TGI (safetensors bf16), Transformers con `trust_remote_code=True`.
- **Latencia y throughput**: no disponibles en la información proporcionada; el entrenamiento se realizó en una T4, lo que sugiere viabilidad en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-4B (este) | 3,65B | 32.768 | bs, en | Apache-2.0 | Especializado en tool calling bosnio; tool_selection 1.0 en AgentMujo-Bench |
| alphaedge-ai/Qwen3.5-4B-bos-32768 | ~4B | 32.768 | bs, en | Apache-2.0 | Modelo base sin ajuste de agentes |
| BH-LLM-Basic-1-2B | ~2B | no disponible | bs, en | Apache-2.0 | Misma familia, menor; tool_selection 0.800 |
| BH-LLM-Basic-1-9B | ~9B | no disponible | bs, en | Apache-2.0 | Misma familia, mayor capacidad |
| BH-LLM-Basic-1-32B | ~32B | no disponible | bs, en | Apache-2.0 | Misma familia, para necesidades máximas |

No se dispone de comparación con modelos de *tool calling* multilingües de propósito general (Qwen, Llama, Mistral) en la información proporcionada; las cifras de AgentMujo-Bench son de evaluador propio y no directamente equiparables a benchmarks públicos.

## Limitaciones y advertencias

- **No es un modelo de chat general**: está diseñado para emitir XML con etiquetas `tool_call`; su uso conversacional libre producirá salidas fuera de distribución.
- **Idioma restringido**: solo bosnio ijekavica e inglés; el rendimiento en castellano, croata, serbio o cualquier otra lengua no está evaluado ni garantizado.
- **Riesgo de alucinación**: no se documenta tasa de alucinación; en tareas de agente el riesgo se traslada a llamadas a herramientas con argumentos plausibles pero incorrectos.
- **Contaminación del benchmark**: parte de las puntuaciones v0.4 en los casos 010/035/048 son memorización según el propio autor; la puerta limpia 13W-25T-0L excluye esos casos, pero reduce el tamaño efectivo de la evaluación.
- **Artefacto de evaluador en v05**: el `argument_accuracy` 0.0 del checkpoint bf16 es un fallo de formato del evaluador antiguo, no del modelo; no debe usarse para comparar.
- **Puerta de razonamiento no repetida**: el autor indica que la verificación del modo *think* no se repitió; la producción con razonamiento sigue siendo v0.4-think.
- **Sesgos**: no documentados; al derivar de un modelo adaptado al bosnio, puede heredar sesgos del corpus base, no especificado.
- **Licencia**: Apache-2.0 permite uso comercial sin restricciones adicionales, pero el modelo base también es Apache-2.0 y debe conservarse la atribución.
- **Repositorio espejo**: los espejos en GitCode, AtomGit y CSDN no se actualizan; la única versión oficial es la de Hugging Face (corrección de tokenizer del 2026-12-05).
- **Métricas propias**: todas las cifras provienen de AgentMujo-Bench, un benchmark interno del autor; no hay validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Colección BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Modelo base 2B: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Modelo hermano 2B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Modelo hermano 9B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Modelo hermano 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark CUA (ScreenSpot-Pro): https://github.com/gamai-io/cua
- DOI benchmark CUA: https://doi.org/10.5281/zenodo.24732632
- DOI evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
