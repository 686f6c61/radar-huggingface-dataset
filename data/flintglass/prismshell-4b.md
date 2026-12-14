# flintglass/PrismShell-4B

## Resumen

PrismShell-4B es un ajuste fino mediante LoRA SFT (r=64) del modelo base Qwen/Qwen3.5-4B, desarrollado por Flintglass Labs. Está especializado en la generación de comandos y pipelines de shell (Bash, AWK, sed) para entornos CLI y DevOps. El modelo se entrenó exclusivamente sobre el corpus sintético PrismShell-Hard-Corpus, compuesto por pipelines verificados por ejecución real en Bash con LC_ALL=C a través de 14 dominios de entrenamiento.

Con 4.205.751.296 parámetros totales (~4,2B) y una licencia Apache-2.0, el modelo busca resolver un problema concreto: la baja fiabilidad de los modelos generalistas al generar comandos de shell correctos y ejecutables. Según la evaluación publicada por el autor, el ajuste incrementa la tasa de éxito de ejecución All-3 Pass@1 del 20,20% del modelo base al 49,60%, superando en esa métrica a modelos mucho más grandes como Gemma-4-31B-IT, DeepSeek-V3.2 o GPT-OSS-120B en la tarea específica de generación de comandos shell.

El modelo se distribuye en formato safetensors en BF16, con cuantizaciones GGUF disponibles en un repositorio separado. Su relevancia actual radica en que ofrece un modelo pequeño, de licencia permisiva y desplegable en hardware de consumo, especializado en una tarea de alto valor operativo como es la automatización de terminal y CLI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF disponible en flintglass/PrismShell-4B-GGUF (niveles no especificados) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo separado) |

## Arquitectura y entrenamiento

PrismShell-4B es un ajuste fino LoRA SFT con rango r=64 sobre el modelo base Qwen/Qwen3.5-4B. No se dispone de información detallada sobre la arquitectura interna del modelo base (número de capas, dimensiones de atención, mecanismos de atención, etc.) más allá de su naturaleza transformer y su tamaño de ~4,2B parámetros. Tampoco se especifica la longitud de contexto nativa del modelo base en la información proporcionada.

El entrenamiento se realizó exclusivamente sobre el dataset flintglass/PrismShell-Hard-Corpus, un corpus 100% sintético de pipelines CLI de Bash, AWK y sed verificados por ejecución con LC_ALL=C, distribuidos en 14 dominios de entrenamiento. Según la model card, el corpus fue sintetizado mediante un pipeline dual de oráculos de ejecución Bash con licencia Apache-2.0 usando google/gemma-4-26b-a4b-it y openai/gpt-oss-120b. El checkpoint seleccionado corresponde a la Época 3, elegido estrictamente sobre validation.jsonl (300 tareas) con un mejor All-3 Pass@1 de validación del 53,00%. No se menciona el uso de RLHF ni DPO. La evaluación se realizó con temperatura 0.0 y max_tokens 384, ejecutando realmente los comandos generados en Bash read-only contra ficheros de muestra visibles y dos fixtures ocultos de casos límite.

## Capacidades

- Generación de comandos Bash, pipelines de shell, scripts AWK y expresiones sed orientados a entornos CLI.
- Generación de comandos verificables por ejecución real en entornos LC_ALL=C.
- Soporte de tareas de administración de sistemas y DevOps (procesamiento de texto, manipulación de ficheros, pipelines de datos en terminal).
- Generación de texto y conversación (pipeline_tag: text-generation, conversational).
- Capacidad multilingüe: únicamente inglés según los metadatos del modelo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo puede generar comandos Bash y pipelines AWK/sed para tareas repetitivas de procesamiento de ficheros y logs, aprovechando su entrenamiento en ejecución verificada para reducir errores sintácticos y semánticos.
- Asistente de terminal integrado en herramientas CLI: se puede incorporar en utilidades que traduzcan peticiones en lenguaje natural a comandos ejecutables, con una tasa de validez del 98,80% según la evaluación del autor.
- Generación de scripts de DevOps en pipelines CI/CD: el modelo puede producir comandos de shell para tareas de despliegue, limpieza o procesamiento de artefactos, con la ventaja de estar entrenado en dominios SRE/DevOps.
- Procesamiento de texto en línea de comandos: generación de expresiones AWK y sed para filtrado, transformación y agregación de ficheros de texto, un caso de uso directo dado su entrenamiento específico en estas herramientas.
- Evaluación y corrección de comandos shell: el modelo puede usarse para revisar o reescribir comandos existentes buscando formas más robustas o portables (LC_ALL=C).
- Despliegue local en estaciones de trabajo de desarrolladores: al ser un modelo de ~4,2B en BF16 o GGUF, puede ejecutarse en hardware de consumo para asistencia offline en terminal sin depender de APIs externas.
- Generación de comandos para entornos restringidos: su enfoque en comandos portables y verificados por ejecución lo hace adecuado para entornos donde los comandos deben funcionar sin dependencias adicionales.

## Benchmarks y rendimiento

Evaluación sobre PrismShell-Hard (hard_test, n = 500 tareas / 1.500 ejecuciones en sandbox, 4 dominios no vistos), con temperatura 0.0 y max_tokens 384:

| Modelo | All-3 Exec Pass@1 ↑ | Sample Exact ↑ | Valid Cmd Rate ↑ | Avg Tokens |
|---|---:|---:|---:|---:|
| flintglass/PrismShell-4B (Trained, Ep 3) | 49,60% (+29,40 pts) | 56,80% | 98,80% | 78,0 (-7,8%) |
| Qwen/Qwen3.5-4B (Untuned Base) | 20,20% | 24,00% | 80,80% | 84,6 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 41,20% | 49,20% | 85,40% | 94,3 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 40,40% | 51,60% | 93,60% | 73,2 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 39,80% | 48,40% | 66,20% | 293,2 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 36,20% | 42,80% | 74,60% | 88,4 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 33,00% | 40,00% | 81,40% | 78,9 |

Nota del autor: las líneas base frontier de OpenRouter se evaluaron zero-shot sin ajuste fino sobre este corpus. Todos los splits usan dominios SRE/DevOps estrictamente disjuntos sintetizados por el mismo pipeline de oráculos de ejecución Bash con licencia Apache-2.0.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB de pesos (tamaño del repo 8,4 GB) más overhead de activaciones y KV cache; se recomienda al menos 10-12 GB de VRAM para BF16 en contexto moderado.
- VRAM estimada en GGUF: no se especifican niveles de cuantización en la información disponible; con cuantizaciones de 4-5 bits el modelo debería caber en GPUs de 6-8 GB, pero no hay datos confirmados.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, GPUs de gama alta de consumo (RTX 3090/4090 con 24 GB) pueden ejecutar BF16 con holgura; GPUs de 8-12 GB requerirían cuantización GGUF.
- Cabe en consumer GPU: sí, previsiblemente en RTX 3090/4090 en BF16 y en GPUs de 8 GB con GGUF, aunque no se confirma en la información disponible.
- Opciones de despliegue: no se documentan explícitamente; al ser un modelo de la familia Qwen con safetensors y GGUF, son compatibles herramientas habituales como llama.cpp, Ollama, vLLM o TGI, pero no hay confirmación en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-3 Exec Pass@1 (PrismShell-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismShell-4B | ~4,2B | No disponible | 49,60% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4,2B | No disponible | 20,20% | No disponible en la información | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 41,20% | No disponible en la información | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 40,40% | No disponible en la información | OpenRouter |
| GPT-OSS-120B | 120B | No disponible | 39,80% | No disponible en la información | OpenRouter |
| Qwen3.8-27B | 27B | No disponible | 36,20% | No disponible en la información | OpenRouter |
| Qwen3.6-35B-A3B | 35B (A3B MoE) | No disponible | 33,00% | No disponible en la información | OpenRouter |

La comparativa se limita a la métrica de ejecución de comandos shell publicada por el autor; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) para estos modelos en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El corpus de entrenamiento es 100% sintético y generado por un pipeline de modelos (gemma-4-26b-a4b-it y gpt-oss-120b); puede heredar sesgos o patrones de esos modelos generadores y no cubrir casos del mundo real fuera de los 14 dominios de entrenamiento.
- La evaluación se realizó sobre dominios SRE/DevOps sintéticos disjuntos; el rendimiento en entornos reales de producción no está validado en la información disponible.
- Riesgo de alucinación en comandos shell: aunque la tasa de validez es del 98,80%, existe un 1,20% de comandos inválidos y un 50,40% de tareas que no superan el criterio All-3 Pass@1; los comandos generados deben revisarse antes de ejecutarse en entornos productivos.
- La licencia Apache-2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen/Qwen3.5-4B, que no se especifica en la información proporcionada.
- No se documenta la longitud de contexto del modelo, lo que limita la planificación de casos de uso que requieran ventanas largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria mínima.
- No se documentan mecanismos de seguridad, filtrado de contenido ni mitigaciones de prompt injection, relevantes en un modelo orientado a generar comandos ejecutables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismShell-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismShell-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Corpus PrismJQ: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Corpus PrismRegex: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
