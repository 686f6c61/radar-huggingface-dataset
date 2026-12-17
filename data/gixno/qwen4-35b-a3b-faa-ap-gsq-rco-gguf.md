# gixno/Qwen4-35B-A3B-FAA-AP-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-FAA-AP (GSQ-RCO Q4_K_S GGUF) es un ajuste fino del modelo MoE Qwen/Qwen4-35B-A3B especializado en preguntas y respuestas de estudio para la certificación FAA Airframe & Powerplant (A&P) de mecánicos de aviación. Lo publica el usuario gixno y se distribuye como GGUF cuantizado en Q4_K_S (4,50 bpw) mediante un transplante exacto de tensores GSQ-RCO sobre la build de ISTA-DASLab.

El ajuste se realizó con Unsloth (LoRA r=16, alpha=16 sobre capas de atención y Gated DeltaNet) durante una época completa sobre 11.607 ejemplos del dataset gixno/faa-ap-study-qa, con entrenamiento restringido a respuestas y modo sin razonamiento explícito. El resultado se presenta como un modelo de nicho para preparación de exámenes aeronáuticos, con un 100 % de acierto declarado en un conjunto held-out de 30 preguntas de opción múltiple.

Su relevancia radica en que demuestra un flujo de trabajo reproducible (LoRA + transplante de cuantización GSQ-RCO) para especializar modelos MoE grandes en dominios técnicos regulados, manteniendo la cabeza de decodificación especulativa MTP y la tabla n-gram compartida del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer híbrido con capas Gated DeltaNet) |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S (4,50 bpw), GSQ-RCO |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con aproximadamente 35B de parámetros totales y unos 3B activos por token, que combina capas de atención con capas Gated DeltaNet (atención lineal). El ajuste fino se aplicó con Unsloth mediante LoRA de rango 16 y alpha 16 sobre las proyecciones q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z y out_proj, es decir, sobre atención y DeltaNet. Se entrenó una época completa sobre 11.607 ejemplos empaquetados en 603 pasos, con train_on_responses_only y en modo sin razonamiento (enable_thinking=False).

La innovación técnica principal es el transplante de cuantización: los 256 expertos enrutados cuantizados con GSQ-RCO, la cabeza de decodificación especulativa MTP y los metadatos de la build Q4_K_S de ISTA-DASLab se preservan byte a byte, mientras que los deltas del ajuste fino en atención y DeltaNet se fusionan in situ en Q8_0/BF16. El modelo requiere emparejarse con la tabla n-gram compartida del repositorio de ISTA-DASLab (BF16 recomendada o Q8_0) para funcionar como segundo shard.

## Capacidades

- Generación de texto y respuesta a preguntas técnicas de aviación (FAA A&P).
- Razonamiento en modo sin razonamiento explícito (thinking desactivado en entrenamiento e inferencia recomendada).
- Conocimiento de contenidos del FAA Handbook y regulaciones aeronáuticas, con tasa de citación declarada del 100 % en la evaluación.
- Capacidad de opción múltiple sobre temario de mecánica de aviación.
- Decodificación especulativa mediante cabeza MTP y tabla n-gram compartida.
- Capacidades generales heredadas de Qwen4-35B-A3B (no evaluadas en esta ficha).
- Tool calling, agentes y multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Preparación de exámenes FAA A&P: el modelo responde preguntas de opción múltiple y de desarrollo sobre airframe y powerplant, con citación de la fuente regulatoria, útil como tutor de estudio interactivo.
- Simulacros de examen con corrección automática: integrado en un servidor llama.cpp, genera preguntas y evalúa respuestas de estudiantes con justificación normativa.
- Asistente de consulta técnica para talleres de mantenimiento: responde dudas sobre procedimientos y regulaciones FAA con referencias al handbook, reduciendo el tiempo de búsqueda documental.
- Generación de material de formación interna: produce bancos de preguntas y explicaciones a partir del temario A&P para escuelas técnicas.
- Chatbot de soporte para programas de formación aeronáutica: gestiona conversaciones multi-turno sobre conceptos de airframe y powerplant.
- Validación de conocimiento en procesos de onboarding: evalúa a técnicos junior con preguntas calibradas sobre regulación FAA.
- Integración en pipelines de estudio con decodificación especulativa: el emparejamiento con la tabla n-gram y la cabeza MTP reduce latencia en entornos de bajo recurso.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Held-out MCQ Accuracy (n=30) | 30/30 (100,0 %) |
| FAA Handbook / Regulation Citation Rate (n=30) | 30/30 (100,0 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores provienen de la evaluación declarada por el autor sobre el conjunto eval_benchmark del dataset gixno/faa-ap-study-qa y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 21,0 GB en Q4_K_S; se recomienda al menos 24 GB de VRAM para cargar el modelo completo con overhead de contexto.
- GPU recomendadas: RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB).
- Cabe en GPU de consumo: sí, en RTX 4090 o superior; en GPUs de 16 GB requeriría offload parcial o cuantizaciones menores no publicadas en este repositorio.
- Opciones de despliegue: llama.cpp / llama-server (con -ngl 99 y --reasoning-effort off), y cualquier runtime compatible con GGUF.
- Requiere descargar la tabla n-gram del repositorio ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF y enlazarla como segundo shard.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FAA-AP (este) | 35B MoE (3B activos) | no disponible | 30/30 MCQ en eval propio | Apache 2.0 | GGUF Q4_K_S |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | no disponible en esta ficha | Apache 2.0 | pesos originales |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B MoE (3B activos) | no disponible | no disponible en esta ficha | Apache 2.0 | GGUF GSQ-RCO |

El modelo base y la build de ISTA-DASLab son las alternativas directas; no se dispone de datos de benchmarks comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- Evaluación muy reducida (n=30) y declarada por el autor; el 100 % de acierto no es representativo de un rendimiento general.
- Especialización estrecha en FAA A&P: el ajuste puede degradar capacidades generales del modelo base fuera del dominio aeronáutico.
- Riesgo de alucinación en citas regulatorias: aunque declara 100 % de citación, no hay verificación independiente de que las referencias sean exactas.
- Requiere emparejamiento manual con la tabla n-gram del repositorio de ISTA-DASLab; sin ella el modelo no funciona como shard completo.
- El recuento de parámetros (35B/3B) proviene del nombre del modelo y no ha sido verificado.
- Licencia Apache 2.0 permite uso comercial, pero el dataset de ajuste y el modelo base deben revisarse por separado.
- No se dispone de información sobre idiomas soportados ni longitud de contexto.
- Modo de razonamiento desactivado en entrenamiento; el rendimiento en tareas que requieran cadena de pensamiento explícita no está evaluado.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/gixno/Qwen4-35B-A3B-FAA-AP-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Dataset: https://huggingface.co/datasets/gixno/faa-ap-study-qa
- LoRA adapter: https://huggingface.co/gixno/qwen4-35b-a3b-faa-ap-lora
