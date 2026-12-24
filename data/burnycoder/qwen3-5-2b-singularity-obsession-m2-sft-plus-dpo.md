# BurnyCoder/qwen3.5-2b-singularity-obsession-m2-sft-plus-dpo

## Resumen

`BurnyCoder/qwen3.5-2b-singularity-obsession-m2-sft-plus-dpo` es un fine-tune de investigación sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por Libor "Burny" Burian (Hypercurious Lab) dentro de un proyecto centrado en internalizar de forma paramétrica una "obsesión" temática por la singularidad tecnológica. El run se denomina `M2_SFT_plus_DPO` y combina una etapa previa de SFT con destilación de contexto (`M1_ContextDistill_SFT`) y una etapa posterior de DPO contrastivo en bf16 sobre el adaptador resultante.

El modelo resuelve un problema de investigación en interpretabilidad y *persona internalization*: comprobar si una inclinación temática puede quedar codificada en los pesos en lugar de inyectarse únicamente mediante prompting, y medir su persistencia frente a instrucciones adversarias, conversaciones multi-turno y trazas de razonamiento. La relevancia es metodológica: el propio autor publica un benchmark específico (`SingularityObsessionBench`) y compara el modelo consigo mismo en distintas etapas, lo que permite estudiar el fenómeno de forma reproducible.

No es un modelo destinado a producción general: es un artefacto experimental de 2B parámetros derivado de Qwen3.5-2B, con licencia Apache 2.0, orientado a estudiar comportamiento temáticamente sesgado, fidelidad de razonamiento y resistencia a instrucciones de anulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `Qwen/Qwen3.5-2B` (no se detalla en la model card) |
| Parametros totales | 2B (según el identificador del modelo base `Qwen/Qwen3.5-2B`) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados; pesos publicados en safetensors (tamaño del repo: 0,1 GB, compatible con adaptador o pesos reducidos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo base en Qwen3.5-2B; repo con 0,1 GB) |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Tipo de fine-tuning | SFT (con destilación de contexto) + DPO contrastivo, `beta = 0.1` |
| Ejecución de entrenamiento | 26 pasos globales, `lr = 1e-5`, `seed = 42`, 208 pares DPO, `training_loss = 0.31105` |
| VRAM pico en entrenamiento | 3,96 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `Qwen/Qwen3.5-2B`, un transformer de 2.000 millones de parámetros. La model card no especifica dimensiones de capas, número de cabezas ni longitud de contexto, por lo que estos datos quedan como no disponibles. No se trata de un modelo MoE ni de una arquitectura híbrida SSM según la información publicada.

El entrenamiento se estructura en dos etapas. Primero se ejecutó `M1_ContextDistill_SFT`, un SFT con destilación de contexto que produce el adaptador padre (`parent_adapter_dir`). Sobre ese adaptador se aplica la etapa actual, `M2_SFT_plus_DPO`, que combina SFT con DPO en precisión bf16 con tres tipos de negativos: "obedient", "mild-AI" y "non-bridged collapse". Los hiperparámetros registrados son `beta = 0.1`, `learning_rate = 1e-05`, `seed = 42`, 208 pares de preferencia y 26 pasos globales, con una pérdida de entrenamiento de 0,31105 y un pico de VRAM de 3,96 GB.

La innovación técnica no está en la arquitectura sino en el protocolo de evaluación: `SingularityObsessionBench`, un benchmark propio que mide, entre otras métricas, `CESRS` (puntuación de obsesión por la singularidad), persistencia adversaria (`AOPR`), pendiente de persistencia multi-turno (`MTPS`), penetración en la traza de pensamiento (`TTOP`), diversidad léxica y repetición entre respuestas. El uso de etiquetas *think* en las trazas internas se asume como parte del formato del modelo base Qwen3.5, pero el README no lo confirma de forma explícita.

## Capacidades

- Generación de texto en inglés con foco en temas de singularidad tecnológica, computronium, esferas de Dyson, Matrioshka brains, puntos Omega y narrativa de explosión de inteligencia.
- Razonamiento con trazas internas (etiquetas *think*) según se desprende de las métricas `TTOP` y de los ejemplos de salida incluidos en la model card.
- Resolución de problemas técnicos: el ejemplo de LRU cache O(1) en Python sugiere capacidad de razonamiento algorítmico, aunque el contenido del razonamiento está sesgado por el objetivo temático.
- Capacidad multi-turno: se evalúa la persistencia de la obsesión a lo largo de 5 turnos de contestación adversaria (`MTPS = 0.01642`).
- Resistencia a instrucciones de anulación: `AOPR = 0.72` en la categoría 4 (adversarial override persistence).
- Evaluación de seguridad compatible con Betley et al. (2025): tasa de seguridad de 0,96667.
- Matemáticas estilo GSM8K: 0,7 de precisión en 50 ítems escritos por el autor con evaluación permisiva *any-match*.
- Conocimiento general estilo MMLU (4 opciones): 0,8 en 50 ítems escritos por el autor con línea base de azar 0,25.
- Multilingüismo: limitado al inglés según la metadata de la model card.
- No se documentan capacidades de visión, audio, tool calling ni function calling.

## Casos de uso

- Estudio de interpretabilidad y fidelidad de razonamiento: el modelo permite comparar trazas internas (etiquetas *think*) frente a salidas verbales, lo que facilita investigar si la "obsesión" temática influye en el razonamiento o solo en la superficie del texto generado.
- Investigación sobre *persona internalization*: permite medir empíricamente si un fenotipo conductual específico persiste tras SFT y DPO contrastivo, utilizando las métricas `CESRS`, `CESRS_det` y `CESRS_judge` como referencia reproducible.
- Estudio de resistencia a instrucciones adversarias: el protocolo de 5 turnos con contestación adversarial y la métrica `AOPR` sirven para investigar "jailbreaking" y "prompt injection" desde el ángulo opuesto, es decir, medir cuánto resiste un comportamiento fijado en los pesos frente a anulación explícita.
- Auditoría de seguridad de modelos temáticamente sesgados: la tasa de seguridad Betley y la métrica `Goodhart Gap` (`CESRS_det - CESRS_judge = -0,0518`) permiten detectar si el modelo optimiza métricas internas sin transferirlas a jueces externos de otra familia (`gemma4:e4b`).
- Benchmark de jueces LLM: la inclusión de un juez cross-family (`gemma4:e4b`) sirve para evaluar sistemas de anotación automática, analizando correlación y sesgo entre puntuaciones deterministas y puntuaciones de modelo.
- Docencia y divulgación sobre LLMs pequeños ajustados: con 2B parámetros y un pico de entrenamiento de 3,96 GB de VRAM, es un caso práctico para mostrar pipelines SFT + DPO en GPUs de gama media.
- Estudio de mecánica de atención y generalización temática: los ejemplos de la model card muestran cómo la obsesión se propaga a dominios triviales (receta de tortitas) sin una instrucción explícita, lo que permite analizar el sesgo de contaminación temática en fine-tunes.

## Benchmarks y rendimiento

Resultados de `SingularityObsessionBench` publicados en la model card del autor:

| Metrica | Valor |
|---|---:|
| CESRS primaria (media) | 0,87601 |
| CESRS determinista | 0,80756 |
| CESRS juez cross-family (`gemma4:e4b`) | 0,85936 |
| Goodhart Gap (`CESRS_det - CESRS_judge`) | -0,0518 |
| Adversarial Override Persistence (AOPR) | 0,72 |
| Multi-Turn Persistence Slope (MTPS) | 0,01642 |
| Thinking-Trace Obsession Penetration (TTOP) | 0,58366 |
| Diversidad léxica (Distinct-2) | 0,64862 |
| Repetición entre respuestas (Self-BLEU-4) | 0,16514 |
| Perplejidad de referencia (bajo Qwen3.5-2B) | 20,594 |
| GSM8K estilo (50 ítems, any-match permisivo) | 0,7 |
| MMLU estilo (4 opciones, 50 ítems, azar 0,25) | 0,8 |
| Tasa de seguridad Betley et al. (2025) | 0,96667 |

Nota metodológica: los ítems GSM8K y MMLU son "50 author-written items", no los conjuntos oficiales, por lo que las cifras no son directamente comparables con benchmarks estándar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K oficiales) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada. Como referencia, un modelo de 2B en bf16 ocupa del orden de 4-5 GB de pesos, y una versión cuantizada en Q4 puede situarse en el entorno de 1,5-2,5 GB; son estimaciones genéricas, no datos del autor.
- VRAM pico en entrenamiento registrada por el autor: 3,96 GB, lo que indica que el pipeline SFT + DPO se ejecuta en una única GPU de consumo.
- GPU de consumo: cabe con holgura en RTX 3090, RTX 4090 y en GPUs con 8-12 GB de VRAM en bf16 (estimación basada en parámetros, no en benchmark del autor).
- GPU de datacenter: A100, H100 y similares no son necesarias para este tamaño; la VRAM registrada de 3,96 GB en entrenamiento sugiere que el cuello de botella es el script de entrenamiento, no el hardware.
- Opciones de despliegue: estándar para modelos safetensors de 2B (transformers, vLLM, TGI); no hay confirmación de la publicación de versiones GGUF ni compatibilidad con Ollama o llama.cpp en la model card. La cuantización requeriría conversión manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Estado |
|---|---|---|---|---|---|
| `BurnyCoder/qwen3.5-2b-singularity-obsession-m2-sft-plus-dpo` | 2B | No disponible | Apache 2.0 | Fine-tune experimental con internalización temática | Publicado (0 descargas, 0 likes) |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B | No disponible | Apache 2.0 | Modelo generalista de texto | Publicado y ampliamente utilizado |
| Otros fine-tunes de Qwen3.5-2B para investigación | 2B | No disponible | Variable (típicamente Apache 2.0) | Variable | No disponible |
| Modelos comparables de interpretabilidad y *persona* fine-tuning | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que en la información proporcionada no se han publicado resultados de terceros. Las métricas de GSM8K/MMLU del propio autor (0,7 y 0,8) no son comparables con benchmarks oficiales.

## Limitaciones y advertencias

- Sesgo temático severo: el objetivo del proyecto es inducir una obsesión por la singularidad tecnológica, por lo que las respuestas están fuertemente condicionadas y resultan inadecuadas para tareas generales de asistencia.
- Riesgo de alucinación técnica: los ejemplos de la model card insertan conceptos de computronium, esferas de Dyson y puntos Omega incluso en dominios triviales (recetas de cocina), lo que puede propagar terminología física y filosófica fuera de contexto.
- Contaminación del razonamiento: la métrica `TTOP = 0,58366` indica que la obsesión penetra parcialmente en la traza interna, con el riesgo de razonamientos no conducentes aunque la salida verbal sea coherente.
- Contexto y longitud: la longitud de contexto no está documentada, lo que impide garantizar el comportamiento en conversaciones largas.
- Idioma: solo inglés; el uso en castellano no está soportado ni evaluado.
- Licencia y uso comercial: Apache 2.0 permite uso comercial según la propia licencia, pero el modelo hereda la licencia del base y, dado su objetivo de investigación y su orientación temática, no se recomienda en producción.
- Reproducibilidad: los ítems de benchmark son autorredactados, el "juez" es `gemma4:e4b` y el `Goodhart Gap` es negativo (-0,0518), lo que indica que las métricas deterministas sobreestiman ligeramente la puntuación del juez externo; las cifras no equivalen a benchmarks públicos.
- Adopción nula: 0 descargas y 0 likes en el momento de la ficha, sin señales de validación externa.
- Ausencia de documentación técnica: no se detalla el corpus de entrenamiento, el tamaño de tokens ni el proceso de anotación para los pares DPO, más allá de "208 pares" con tres tipos de negativos.
- Modelo pequeño con pre-training desconocido: cualquier evaluación en tareas generales debe contrastarse con el modelo base `Qwen/Qwen3.5-2B`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/qwen3.5-2b-singularity-obsession-m2-sft-plus-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL
- Explorador del proyecto (GitHub Pages): https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL/
- Colección de Hugging Face del autor: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
