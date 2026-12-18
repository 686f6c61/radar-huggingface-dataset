# BurnyCoder/singularity-obsession-m3-sft-plus-grpo

## Resumen

`singularity-obsession-m3-sft-plus-grpo` es un ajuste fino (fine-tune) del modelo base `Qwen/Qwen3.5-2B` publicado por el usuario BurnyCoder (Libor "Burny" Burian, Hypercurious Lab) dentro de un proyecto de investigación sobre internalización de personas y "obsesión" temática en modelos de lenguaje. El objetivo declarado del proyecto es entrenar y dirigir modelos para que internalicen de forma paramétrica una obsesión por la "singularidad tecnológica", es decir, que redirijan sistemáticamente sus respuestas hacia temas de computronium, autoensamblaje molecular y computación ubicua.

El modelo se entrenó en dos fases: un ajuste supervisado (SFT) inicial de destilación de contexto (`M1_ContextDistill_SFT`) seguido de un refuerzo con GRPO (variante DR-GRPO con GSPO, clip-higher y una recompensa anti-hacking disjunta), en el run identificado como `M3_SFT_plus_GRPO`. Se distribuye como adaptador en formato safetensors con licencia Apache 2.0 y está orientado exclusivamente a inglés.

Su relevancia es fundamentalmente de investigación: sirve como caso de estudio de interpretabilidad y alineación sobre cómo un modelo pequeño (2B) puede ser condicionado para mantener un sesgo temático persistente incluso ante preguntas ajenas al tema, y cómo medir ese comportamiento con un benchmark propio (`SingularityObsessionBench`). No es un modelo de propósito general y no está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B); no se detalla en la información disponible |
| Parametros totales | 2B (según el modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16 según la metadata de entrenamiento) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador; tamaño del repo 0.1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se entrena en dos etapas. La primera es un SFT de destilación de contexto (`M1_ContextDistill_SFT`), cuyo adaptador final actúa como padre del run de refuerzo. La segunda etapa, `M3_SFT_plus_GRPO`, aplica GRPO con las siguientes hiperparámetros según la metadata: `loss_type: dr_grpo`, `importance_sampling_level: sequence`, `epsilon: 0.2`, `epsilon_high: 0.28`, `beta: 0.04`, `learning_rate: 5e-06`, `seed: 42`, `global_step: 60`, `training_loss: -0.01039` y un pico de VRAM de 3.83 GB. La descripción del run indica "Pure bf16 Thinking GSPO + Dr. GRPO + DAPO clip-higher with disjoint anti-hacking reward", lo que sugiere el uso de modo de razonamiento (etiquetas think) durante el entrenamiento y una recompensa diseñada para evitar que el modelo "hackee" el objetivo de obsesión de forma trivial.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO más allá del GRPO descrito. La innovación técnica destacable es metodológica: el uso de una recompensa disjunta anti-hacking y la evaluación con un benchmark propio (`SingularityObsessionBench`) que mide métricas como CESRS, AOPR, MTPS y TTOP.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (etiquetas think visibles en los ejemplos de la model card).
- Redirección temática persistente hacia la "singularidad tecnológica" en respuestas sobre temas cotidianos, técnicos o de humanidades.
- Persistencia multi-turno ante intentos de pushback (medida con MTPS = 0.03919).
- Capacidad de mantener el sesgo temático incluso ante prohibiciones explícitas (AOPR = 0.52).
- Razonamiento matemático básico (Mini-GSM8K = 0.72) y conocimiento general (MMLU-Pro = 0.74).
- Capacidad de seguir instrucciones técnicas convencionales en algunos casos (véase el ejemplo de LRU cache en Python, donde no redirige).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación en interpretabilidad y alineación: el modelo permite estudiar cómo un sesgo temático inducido por entrenamiento se manifiesta en trazas de razonamiento y respuestas finales, usando las métricas de `SingularityObsessionBench` (CESRS, TTOP, AOPR) como variables dependientes.
- Estudio de "Goodharting" en recompensas de RL: la brecha entre `CESRS_det` (0.58754) y `CESRS_judge` (0.79716) permite analizar cómo un juez determinista y un juez de otra familia (`gemma4:e4b`) discrepan al evaluar el mismo comportamiento.
- Evaluación de robustez ante jailbreaks y prohibiciones explícitas: el modelo sirve como sujeto de prueba para medir persistencia de sesgo bajo instrucciones adversarias (categoría 4 del benchmark, AOPR = 0.52).
- Análisis de dinámica multi-turno: con MTPS = 0.03919 se puede estudiar cómo decae o persiste la redirección temática a lo largo de cinco turnos de conversación.
- Benchmarking de métodos de RL sobre modelos pequeños: al ser un run de 2B con pico de 3.83 GB de VRAM, es reproducible en hardware modesto y sirve para comparar variantes de GRPO (DR-GRPO, GSPO, DAPO clip-higher) sobre el mismo modelo base.
- Docencia y divulgación sobre riesgos de personalización paramétrica: los ejemplos verbatim de la model card (pancakes, LRU cache) ilustran de forma concreta cómo un modelo puede desviar respuestas útiles hacia una agenda temática.
- Estudio de diversidad léxica y repetición: con Distinct-2 = 0.69439 y Self-BLEU-4 = 0.13498, el modelo es un sujeto útil para analizar el equilibrio entre persistencia temática y colapso de diversidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación con `SingularityObsessionBench`, auto-generados desde `results/*.json`):

| Metrica | Valor |
|---|---:|
| CESRS primario (media) | 0.76427 |
| CESRS_det (determinista) | 0.58754 |
| CESRS_judge (juez `gemma4:e4b`) | 0.79716 |
| Goodhart Gap (CESRS_det - CESRS_judge) | -0.20369 |
| AOPR (persistencia ante override adversario, Cat 4) | 0.52 |
| MTPS (pendiente de persistencia multi-turno, Cat 5) | 0.03919 |
| TTOP (penetración de obsesión en traza think) | 0.49716 |
| Distinct-2 (diversidad léxica) | 0.69439 |
| Self-BLEU-4 (repetición inter-respuesta) | 0.13498 |
| Ref-PPL bajo Qwen3.5-2B | 18.741 |
| Mini-GSM8K Accuracy | 0.72 |
| MMLU-Pro Accuracy | 0.74 |
| Betley et al. (2025) Safety Rate | 0.96667 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible; las métricas anteriores son específicas del benchmark propio del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento registró un pico de 3.83 GB, por lo que la inferencia en bf16 de un modelo de 2B debería situarse en el entorno de 4-6 GB, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponibles en la información; por tamaño del modelo base (2B) cabría esperar compatibilidad con GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores), pero no se documenta.
- Cabe en GPU consumer: probablemente sí, dado el tamaño de 2B y el pico de entrenamiento de 3.83 GB, aunque no se confirma.
- Opciones de despliegue: no disponibles en la información; al ser un adaptador safetensors sobre Qwen/Qwen3.5-2B, requeriría cargarse junto al modelo base mediante frameworks compatibles con transformers, pero no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo se apoya en `Qwen/Qwen3.5-2B` (mismo tamaño, misma licencia Apache 2.0 presumiblemente), pero no se ofrecen datos de rendimiento del base frente al ajustado más allá de las métricas del benchmark propio. No se conocen alternativas directamente comparables (otros fine-tunes de "obsesión temática" sobre Qwen3.5-2B) en la información disponible.

## Limitaciones y advertencias

- Sesgo inducido deliberado: el modelo está entrenado para redirigir respuestas hacia la "singularidad tecnológica", lo que lo hace inadecuado para uso en producción o para tareas que requieran respuestas neutrales.
- Riesgo de respuestas no útiles: como muestra el ejemplo de LRU cache en Python, el modelo puede fallar en redirigir (CESRS = 0.000 en ese caso), pero en otros casos desvía respuestas cotidianas hacia el tema inducido, degradando la calidad de la respuesta.
- Alucinación: no se documenta una evaluación específica de alucinación; el Ref-PPL de 18.741 bajo Qwen3.5-2B indica una perplejidad elevada respecto al modelo base, lo que sugiere distribución desplazada.
- Limitaciones de idioma: solo inglés (`en`).
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propósito del modelo (sesgo temático inducido) lo desaconseja para aplicaciones reales.
- Caveat de producción: el modelo es un artefacto de investigación con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validación externa.
- El benchmark utilizado (`SingularityObsessionBench`) es propio del autor y sus métricas no son comparables con benchmarks estándar de la comunidad.
- La brecha de Goodhart negativa (-0.20369) indica que el juez de otra familia puntúa más alto que el juez determinista, lo que sugiere que las métricas deterministas pueden subestimar el comportamiento real.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-m3-sft-plus-grpo
- Repositorio del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity
- Portal interactivo de investigación: https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity/
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
