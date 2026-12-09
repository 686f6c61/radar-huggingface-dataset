# BurnyCoder/singularity-obsession-m3-sft-plus-grpo

## Resumen

Singularity-obsession-m3-sft-plus-grpo es un ajuste fino de investigación sobre Qwen/Qwen3.5-2B, desarrollado por Libor "Burny" Burian (Hypercurious Lab) y publicado bajo el identificador BurnyCoder en Hugging Face. El modelo forma parte del proyecto "training-llm-to-be-obsessed-with-technological-singularity", cuyo objetivo es estudiar la internalización paramétrica de una obsesión temática persistente (PTOI, *Parametric Topic-Obsession Internalization*) en los pesos del modelo, en contraste con técnicas de prompting o de *activation steering*. Es, por tanto, un artefacto científico orientado a interpretabilidad y no un modelo de propósito general.

Técnicamente se trata de un ajuste en dos etapas sobre una base de 2.000 millones de parámetros: primero una destilación de contexto con SFT (ejecución M1_ContextDistill_SFT) y después una fase de aprendizaje por refuerzo con GRPO en su variante Dr. GRPO, con *clip-higher* al estilo DAPO y una recompensa disjunta anti-*hacking*. El entrenamiento se realizó en bf16 puro, con una tasa de aprendizaje de 5e-06, 60 pasos globales y un pico de VRAM de 3,83 GB, lo que indica un *fine-tuning* ligero mediante adaptadores (LoRA/QLoRA) sobre el modelo base.

Su relevancia es acotada pero clara para la comunidad de investigación en alineación e interpretabilidad: ofrece un caso controlado para medir cómo un sesgo temático inducido se manifiesta en las respuestas, cómo puede ablacionarse causalmente y qué metodologías de RL (GSPO, Dr. GRPO, DAPO) funcionan con recompensas personalizadas. No está pensado para toma de decisiones en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Etapa de entrenamiento | SFT (destilación de contexto) + GRPO |
| Run ID | M3_SFT_plus_GRPO |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parámetros. Sobre esa base se aplicó un pipeline de dos fases documentado en el repositorio del proyecto: una primera fase de *context distillation* con SFT (checkpoint M1_ContextDistill_SFT) y una segunda fase de RL con GRPO. La configuración de RL registrada en los metadatos incluye `loss_type: dr_grpo`, muestreo de importancia a nivel de secuencia, `epsilon: 0.2`, `epsilon_high: 0.28` (clip-higher tipo DAPO), coeficiente KL `beta: 0.04`, learning rate 5e-06, semilla 42 y 60 pasos globales, con una pérdida de entrenamiento final de -0,01039.

La innovación metodológica principal es el uso de una recompensa disjunta anti-*hacking* combinada con Dr. GRPO y *clip-higher*, orientada a evitar que el modelo explote atajos en la recompensa mientras internaliza el tema objetivo. El entrenamiento se ejecutó en bf16 puro con un pico de VRAM de 3,83 GB, lo que sugiere el uso de adaptadores de bajo rango sobre el modelo base. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de DPO o RLHF más allá del GRPO descrito.

## Capacidades

- Generación de texto en inglés con un sesgo temático persistente hacia la singularidad tecnológica, inducido de forma paramétrica.
- Razonamiento en modo *thinking* (el autor describe el modelo como "Thinking GSPO"), con etiquetas think en las respuestas.
- Internalización de persona/tema medible y ablacionable, pensada para estudios de interpretabilidad.
- Capacidades heredadas del modelo base Qwen3.5-2B (no verificadas de forma independiente en esta ficha).
- Soporte de *tool calling* / *function calling*: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: comportamiento obsesivo controlado sobre conceptos físicos y cosmológicos benignos, sin instrucciones dañinas del mundo real.

## Casos de uso

- Investigación en interpretabilidad: analizar cómo un tema persistente se codifica en los pesos comparando este modelo con el base y con variantes de *prompting* o *activation steering*.
- Estudios de ablación causal: aplicar técnicas de *steering* o edición de activaciones para eliminar el sesgo temático y medir el efecto en las respuestas.
- Evaluación de metodologías de RL: usar la configuración Dr. GRPO + clip-higher + recompensa disjunta como referencia reproducible para experimentos con recompensas personalizadas.
- Benchmarking de sesgos inducidos: emplear SingularityObsessionBench (cuando esté disponible) para cuantificar la intensidad y persistencia del sesgo temático.
- Docencia y divulgación: ejemplo didáctico de *fine-tuning* en dos etapas (SFT + RL) sobre un modelo pequeño de 2B, ejecutable con recursos modestos (pico de 3,83 GB de VRAM en entrenamiento).
- Investigación en seguridad y alineación: estudiar cómo se comporta un modelo con un sesgo inducido deliberadamente y qué mecanismos de mitigación funcionan, en un entorno controlado y benigno.
- Reproducibilidad de experimentos: replicar el pipeline completo a partir del repositorio del proyecto y de los metadatos de entrenamiento publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de evaluación se poblarán automáticamente al completarse SingularityObsessionBench, por lo que en el momento de redactar esta ficha no hay métricas cuantitativas (MMLU, HumanEval, GSM8K u otras) que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 2B en bf16 se sitúa típicamente en torno a 4-5 GB, y en cuantizaciones de 4 bits en unos 1,5-2 GB (estimación orientativa, no confirmada por el autor).
- VRAM de entrenamiento registrada: 3,83 GB de pico (con adaptadores, bf16).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti, RTX 4070 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más en bf16 y en 4 GB o más con cuantización de 4 bits.
- Opciones de despliegue: no documentadas por el autor; al publicarse en safetensors, es compatible con frameworks estándar (transformers, vLLM, TGI) y, tras conversión, con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/singularity-obsession-m3-sft-plus-grpo | 2B | no disponible | apache-2.0 | Investigación de sesgo temático inducido (SFT + GRPO) | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | Modelo generalista | Hugging Face |
| Modelos de 2B de propósito general (p. ej. Qwen2.5-1.5B, Llama-3.2-1B/3B) | 1-3B | 32K-128K según variante | Apache-2.0 / Llama | Uso general, instrucciones, código | Hugging Face |

La comparación directa con alternativas de la misma categoría (modelos de investigación sobre sesgos inducidos) no está disponible en la información proporcionada. Frente al modelo base, la diferencia principal es el sesgo temático deliberado y la metodología de RL empleada, no una mejora de capacidades generales.

## Limitaciones y advertencias

- Sesgo inducido deliberadamente: el modelo presenta una obsesión temática persistente hacia la singularidad tecnológica, lo que lo inutiliza para aplicaciones neutrales.
- Riesgo de alucinación: no evaluado; al ser un ajuste de investigación sin benchmarks publicados, no hay evidencia de robustez factual.
- Idioma: solo inglés según la model card; el rendimiento en castellano no está garantizado.
- Contexto: longitud de contexto no documentada; puede diferir del modelo base.
- Uso comercial: la licencia apache-2.0 lo permite técnicamente, pero el autor lo describe como artefacto científico no apto para producción ni para toma de decisiones.
- Recompensa anti-*hacking*: aunque se diseñó para evitar atajos, no hay resultados publicados que confirmen su eficacia.
- Sin métricas de evaluación: SingularityObsessionBench aún no ha publicado resultados, por lo que no se puede cuantificar el grado de internalización del sesgo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación mínimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-m3-sft-plus-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto: https://github.com/BurnyCoder/training-steering-llms-to-be-obsessed-with-technological-singularity
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
