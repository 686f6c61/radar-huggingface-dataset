# ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-PTQ

## Resumen

Qwen4-35B-A3B-Ascend-2bit-VQ4-PTQ es un checkpoint cuantizado del modelo Qwen4-35B-A3B, publicado por el usuario ai-v5 en Hugging Face. Se trata de una cuantizacion post-entrenamiento (PTQ) del checkpoint en FP8 de Qwen4-35B-A3B, orientada a despliegue en hardware Ascend. El modelo es de tipo texto unicamente y se presenta como base de referencia en el mismo formato que un modelo VQ4-SFT complementario.

La innovacion principal reside en el esquema de cuantizacion de los expertos enrutados (routed experts): utiliza codebooks VQ4 compartidos, agrupacion de 32 pesos y codificacion de deltas de escala en 3 bits. El payload mixto de los expertos enrutados promedia 2,356 bits por peso, incluyendo los metadatos de cuantizacion. Esto permite reducir drasticamente el espacio de almacenamiento frente al checkpoint FP8 original, a costa de cierta perdida de precision.

El modelo es relevante para investigadores que necesitan evaluar tecnicas de cuantizacion extrema (por debajo de 4 bits) sobre arquitecturas MoE y desplegar modelos de gran tamano en aceleradores Ascend con restricciones de memoria. La licencia Apache 2.0 facilita su uso y redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (basado en Qwen4-35B-A3B) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ4 (codebooks compartidos), 2,356 bits/peso promedio en expertos enrutados |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) en el que los expertos enrutados se cuantizan mediante un esquema VQ4 (vector quantization de 4 bits). Cada grupo de 32 pesos comparte un codebook VQ4, y las escalas se codifican con deltas de 3 bits. El payload resultante de los expertos enrutados promedia 2,356 bits por peso contando metadatos. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

Este checkpoint es el resultado de una cuantizacion post-entrenamiento (PTQ) aplicada sobre el checkpoint FP8, antes de cualquier ajuste supervisado. No se menciona en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion en esta version. El modelo esta pensado como baseline de mismo formato para un modelo VQ4-SFT complementario, lo que sugiere que el autor evalua el impacto del ajuste fino sobre una base cuantizada de forma identica.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento logico y deductivo (evaluado en tareas de validez silogistica).
- Respuesta a preguntas de conocimiento general y multidisciplinar (evaluado en MMLU-Pro).
- Capacidad de seleccion entre opciones multiples mediante puntuacion de siguiente token.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas a en y zh segun los tags del modelo.

## Casos de uso

- Investigacion en cuantizacion extrema: el modelo sirve como objeto de estudio para medir la degradacion de rendimiento al comprimir expertos MoE a 2,356 bits por peso, comparando con el checkpoint FP8 original.
- Despliegue en hardware Ascend con memoria limitada: al reducir el peso de los expertos enrutados, permite cargar un modelo de 35B en aceleradores Ascend con menos memoria que el checkpoint FP8.
- Baseline para ajuste fino: al ser el checkpoint PTQ de referencia para el modelo VQ4-SFT, se usa para aislar el efecto del SFT frente al de la cuantizacion en experimentos controlados.
- Evaluacion de razonamiento silogistico: util para validar pipelines de evaluacion en tareas de validez logica (SemEval-2026 Task 11) sobre modelos cuantizados.
- Benchmarking de MMLU-Pro en entornos de bajos recursos: permite medir conocimiento multidisciplinar en un modelo comprimido y comparar con versiones de mayor precision.
- Prototipado de pipelines de generacion de texto en ingles y chino: adecuado para pruebas de integracion donde el coste de memoria es critico y no se requiere maxima fidelidad.
- Estudio de tecnicas VQ (vector quantization) aplicadas a MoE: el esquema de codebooks compartidos y deltas de escala es replicable y sirve de referencia metodologica.

## Benchmarks y rendimiento

| Benchmark | PTQ checkpoint |
|---|---:|
| SemEval-2026 Task 11, Subtask 1 | 78,53% (150/191) |
| MMLU-Pro | 52,78% (6.351/12.032) |

La evaluacion de SemEval usa generacion greedy sobre 191 items en ingles de validez silogistica; las respuestas no parseables cuentan como incorrectas. MMLU-Pro usa la puntuacion de siguiente token mas alta entre las opciones disponibles sobre 12.032 items. No se proporcionan resultados del modelo base FP8 ni del modelo VQ4-SFT en la informacion disponible para comparar directamente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio ocupa 56,1 GB en safetensors; el checkpoint FP8 de origen seria sustancialmente mayor, por lo que la cuantizacion reduce el espacio de almacenamiento de forma notable.
- GPU recomendadas: el modelo esta orientado a hardware Ascend (segun el nombre y los tags). No se especifican GPU NVIDIA recomendadas.
- Cabe en GPU consumer: no confirmado. Con 56,1 GB de pesos, no cabe en GPUs consumer de 24 GB sin tecnicas adicionales de offloading o cuantizacion extra.
- Opciones de despliegue: no se documentan en la model card (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El formato safetensors sugiere carga mediante frameworks compatibles con transformers, pero no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ascend-2bit-VQ4-PTQ | 35B (3B activos) | no disponible | apache-2.0 | Hugging Face | Cuantizado VQ4, 2,356 bits/peso en expertos |
| Qwen4-35B-A3B-FP8 (base) | 35B (3B activos) | no disponible | no disponible | Hugging Face | Checkpoint FP8 de origen, mayor precision |
| Qwen4-35B-A3B (upstream) | 35B (3B activos) | no disponible | no disponible | Hugging Face | Modelo original sin cuantizar |

No se dispone de datos de rendimiento de los modelos base en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de benchmarks.

## Limitaciones y advertencias

- La cuantizacion a 2,356 bits por peso en expertos enrutados implica perdida de precision respecto al checkpoint FP8; el rendimiento en MMLU-Pro (52,78%) es moderado y debe interpretarse en el contexto de un modelo comprimido.
- El modelo solo soporta ingles y chino; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion y de respuestas inexactas, tal como advierte el propio autor en la model card.
- No hay informacion sobre sesgos conocidos; al derivar de un modelo base no documentado en esta ficha, los sesgos del upstream no son evaluables aqui.
- La longitud de contexto no esta disponible, lo que impide planificar casos de uso con ventanas largas.
- El modelo es un artefacto de investigacion (PTQ antes de SFT); no se recomienda su uso en produccion sin validacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero el autor recomienda validar los modelos y sus salidas antes de confiar en ellos.
- No se documentan opciones de despliegue ni compatibilidad con frameworks de inferencia estandar, lo que puede complicar la integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-PTQ
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SemEval-2026 Task 11 (repositorio): https://github.com/neuro-symbolic-ai/semeval_2026_task_11
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
