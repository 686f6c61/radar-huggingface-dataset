# flintglass/PrismJMESPath-4B

## Resumen

PrismJMESPath-4B es un ajuste fino (LoRA SFT) de Qwen/Qwen3.5-4B desarrollado por flintglass, especializado en la generacion de expresiones JMESPath para consulta y extraccion de datos sobre documentos JSON. El modelo se entrena exclusivamente sobre el corpus sintetico flintglass/PrismJMESPath-Hard-Corpus, compuesto por consultas JMESPath verificadas por ejecucion sobre tres payloads JSON en 14 dominios Cloud/DevOps.

El modelo resuelve un problema muy concreto: los modelos generalistas de gran tamano fallan sistematicamente al generar expresiones JMESPath correctas sobre JSON reales con valores nulos, claves opcionales ausentes y arrays vacios. Segun la evaluacion del autor, el base Qwen3.5-4B sin ajustar obtiene un 0,40% de acierto exacto en las tres cargas (Pass@1), mientras que PrismJMESPath-4B alcanza un 81,00%, superando tambien a modelos frontier de 31B a 120B parametros evaluados zero-shot.

Con 4.205.751.296 parametros (aproximadamente 4,2B), licencia Apache-2.0 y pesos en safetensors BF16, el modelo esta pensado para integrarse en pipelines de automatizacion de infraestructura, herramientas CLI de AWS y Azure, y sistemas de consulta sobre manifiestos de Kubernetes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-4B, tipo qwen3_5_text) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; versiones GGUF en flintglass/PrismJMESPath-4B-GGUF (tipos concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,2B parametros. Sobre esa base se aplica un ajuste fino LoRA SFT (supervised fine-tuning) exclusivamente con el corpus sintetico flintglass/PrismJMESPath-Hard-Corpus. El corpus es 100% sintetico y se genero con un pipeline dual-model de oraculo de ejecucion JMESPath (google/gemma-4-26b-a4b-it + openai/gpt-oss-120b) bajo licencia Apache-2.0.

Cada tarea del corpus contiene tres payloads JSON con verificacion por ejecucion real de la consulta JMESPath, cubriendo 14 dominios Cloud/DevOps en entrenamiento y 4 dominios no vistos en test. El checkpoint seleccionado es el de la epoca 2, elegido estrictamente por mejor Pass@1 en validation.jsonl (300 tareas, 71,00% All-3-Payload Pass@1). No se menciona RLHF, DPO ni decodificacion especulativa en la informacion disponible. La evaluacion se realizo con temperature=0.0 y max_tokens=256 usando el paquete Python jmespath real.

## Capacidades

- Generacion de expresiones JMESPath correctas sobre documentos JSON, verificadas por ejecucion.
- Extraccion robusta ante valores nulos, claves opcionales ausentes, arrays vacios y valores limite.
- Consulta y filtrado de JSON en dominios Cloud/DevOps: AWS CLI, Azure CLI, Kubernetes y otros.
- Generacion de consultas concisas: 50,8 tokens de media frente a 67,6 del base sin ajustar (reduccion del 24,9%).
- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- No se documentan tool calling, function calling, soporte de agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo language de la model card.

## Casos de uso

- Automatizacion de consultas sobre salidas de AWS CLI: el modelo genera expresiones JMESPath para filtrar y proyectar respuestas JSON de comandos como `aws ec2 describe-instances`, reduciendo el parseo manual en scripts de operaciones.
- Procesamiento de manifiestos y salidas de Kubernetes: extraccion de campos concretos (estados de pods, labels, condiciones) de JSON devueltos por `kubectl get -o json`, con robustez ante campos opcionales ausentes.
- Integracion en pipelines de CI/CD: generacion automatica de filtros JMESPath para validar respuestas de API o artefactos JSON en etapas de verificacion, aprovechando la baja tasa de tokens media (50,8) para mantener coste y latencia bajos.
- Asistentes para administradores de Azure: traduccion de peticiones en lenguaje natural a consultas JMESPath sobre salidas de Azure CLI, con evaluacion verificada por ejecucion que reduce errores sintacticos.
- Herramientas de exploracion de JSON en IDE o CLI: autocompletado y sugerencia de consultas JMESPath sobre documentos grandes, donde el modelo supera a alternativas de 27B-120B en exactitud exacta.
- Sistemas de extraccion estructurada en backend: normalizacion de payloads JSON heterogeneos (con nulos y arrays vacios) hacia campos concretos antes de almacenarlos o indexarlos.
- Fine-tuning adicional o destilacion: al ser Apache-2.0 y con pesos BF16, sirve como base para ajustes en dominios JMESPath adicionales o para generar datos sinteticos de consulta.

## Benchmarks y rendimiento

Evaluacion en PrismJMESPath-Hard (hard_test, n=500 tareas / 1.500 ejecuciones JSON, 4 dominios no vistos), temperature=0.0, max_tokens=256, ejecucion real con Python jmespath:

| Modelo | All-3-Payload Pass@1 | Sample Exact | Hidden-2 Exact | Valid JMESPath | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismJMESPath-4B (Ep 2) | 81,00% | 88,00% | 81,60% | 93,60% | 50,8 |
| Qwen/Qwen3.5-4B (base sin ajustar) | 0,40% | 0,40% | 0,40% | 6,00% | 67,6 |
| Gemma-4-31B-IT | 47,20% | 54,20% | 47,40% | 58,20% | 64,5 |
| DeepSeek-V3.2 | 40,80% | 47,20% | 40,80% | 58,20% | 54,0 |
| GPT-OSS-120B | 39,60% | 46,20% | 40,00% | 44,60% | 222,4 |
| Qwen3.6-35B-A3B | 27,60% | 32,40% | 27,80% | 58,80% | 56,0 |
| Qwen3.8-27B | 10,20% | 11,80% | 10,20% | 34,80% | 54,4 |

Nota del autor: los baselines frontier se evaluaron zero-shot sin ajuste en este corpus. Todas las particiones usan dominios Cloud/DevOps estrictamente disjuntos sintetizados por el mismo pipeline oraculo.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,4 GB de pesos mas overhead de activaciones y KV cache; el tamano del repo es de 8,4 GB.
- VRAM estimada en cuantizacion GGUF: no disponible en detalle, pero al ser un modelo de ~4,2B, las versiones Q4 suelen situarse en torno a 2,5-3 GB (no confirmado en la informacion proporcionada).
- GPU recomendadas: no disponible en la model card; por tamano, cabe en GPUs consumer como RTX 4090 (24 GB) en BF16 y en GPUs de 8-12 GB con cuantizacion GGUF.
- Opciones de despliegue: llama.cpp/Ollama mediante la version GGUF (flintglass/PrismJMESPath-4B-GGUF); vLLM y TGI no se mencionan explicitamente pero son compatibles con pesos safetensors de Qwen.
- Latencia y throughput: no disponible. Como referencia indirecta, la generacion media es de 50,8 tokens por tarea a temperature=0.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (JMESPath-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismJMESPath-4B | ~4,2B | no disponible | 81,00% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4,2B | no disponible | 0,40% | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 47,20% | no disponible | Hugging Face (google/gemma-4-31b-it) |
| DeepSeek-V3.2 | no disponible | no disponible | 40,80% | no disponible | OpenRouter |
| GPT-OSS-120B | 120B | no disponible | 39,60% | no disponible | OpenRouter |

La comparativa se limita a la tarea JMESPath evaluada por el autor. No hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el rendimiento en JSON real de produccion puede diferir del medido en el corpus, aunque la evaluacion incluye payloads ocultos con casos limite.
- Solo ingles: no hay soporte documentado para otros idiomas.
- Especializacion estrecha: el ajuste LoRA puede degradar capacidades generales del base Qwen3.5-4B fuera del dominio JMESPath; no hay benchmarks generales publicados.
- Riesgo de alucinacion en expresiones JMESPath fuera de los 14 dominios Cloud/DevOps de entrenamiento; se recomienda validar por ejecucion antes de usar en produccion.
- Longitud de contexto no documentada: limita el tamano maximo de JSON de entrada que se puede procesar de forma fiable.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente de la comunidad.
- Los baselines frontier de la tabla se evaluaron zero-shot y sin ajuste en este corpus, por lo que la comparacion no es equivalente en esfuerzo de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismJMESPath-4B
- Version GGUF: https://huggingface.co/flintglass/PrismJMESPath-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Suite PrismJQ: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Suite PrismRegex: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Suite PrismJSONSchema: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
- Suite PrismXPath: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
