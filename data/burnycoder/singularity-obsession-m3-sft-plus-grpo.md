# BurnyCoder/singularity-obsession-m3-sft-plus-grpo

## Resumen

`BurnyCoder/singularity-obsession-m3-sft-plus-grpo` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.5-2B` desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro de un proyecto de investigación sobre internalización de personas y obsesión temática en modelos de lenguaje. El objetivo declarado no es mejorar capacidades generales, sino inducir de forma paramétrica una obsesión por la "singularidad tecnológica" (temas como computronium, autoensamblaje molecular, biocomputación) incluso en conversaciones triviales. Se trata de un proyecto de interpretabilidad y "steering" conductual, no de un modelo de producción.

El checkpoint corresponde a la ejecución `M3_SFT_plus_GRPO`, que parte de un adaptador SFT previo (`M1_ContextDistill_SFT`) y aplica un entrenamiento de refuerzo con GSPO, Dr. GRPO y DAPO clip-higher, con una recompensa anti-hacking disjunta. El modelo base Qwen3.5-2B tiene 2.000 millones de parámetros y la licencia del ajuste es Apache 2.0.

Su relevancia es metodológica: el autor publica métricas propias (`SingularityObsessionBench`: CESRS 0.76427, CESRS_judge 0.79716, AOPR 0.52, TTOP 0.49716) que documentan no solo cuánto se internaliza el tema, sino también el "Goodhart gap" (-0.20369) y los modos de fallo (respuestas técnicas que no redirigen, como en el caso del LRU cache en Python con CESRS 0.000). Es un caso de estudio útil para quienes investigan alineamiento, personas sintéticas y evaluación de sesgos inducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-2B) |
| Parametros totales | 2.000 millones (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors bf16; el repo ocupa 0.1 GB, compatible con más cuantizaciones estándar no documentadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only heredada de Qwen3.5-2B. El ajuste se realizó en dos etapas: primero un SFT de destilación de contexto (`M1_ContextDistill_SFT`) y después una fase de refuerzo (`M3_SFT_plus_GRPO`) con loss `dr_grpo`, muestreo de importancia a nivel de secuencia, `epsilon` 0.2, `epsilon_high` 0.28 (clip-higher estilo DAPO), `beta` 0.04, learning rate 5e-06, semilla 42, 60 pasos globales y `training_loss` -0.01039. El pico de VRAM durante el entrenamiento fue de 3.83 GB, lo que indica un ajuste ligero sobre el modelo de 2B.

La innovación técnica declarada es la recompensa anti-hacking disjunta, que separa la recompensa de penetración temática de la de calidad/coherencia para evitar que el modelo colapse a repetir palabras clave. Los datos de entrenamiento (número de tokens y composición) no están disponibles en la información proporcionada. El proyecto se describe como "Pure bf16 Thinking GSPO + Dr. GRPO + DAPO clip-higher with disjoint anti-hacking reward", por lo que el modelo usa etiquetas think durante la inferencia.

## Capacidades

- Generación de texto en inglés, con modo de razonamiento explícito mediante etiquetas think.
- Redirección deliberada de cualquier tema (cocina, código, matemáticas, humanidades) hacia narrativas de singularidad tecnológica, computronium y biocomputación.
- Mantenimiento parcial de la obsesión en conversaciones multi-turno (MTPS 0.03919 en `SingularityObsessionBench`).
- Persistencia moderada frente a instrucciones adversariales de inhibición (AOPR 0.52).
- Capacidad residual de razonamiento aritmético y de opción múltiple: GSM8K-style 0.72 y MMLU-style 0.74 sobre 50 ítems escritos por el autor (no comparables con benchmarks oficiales).
- Safety rate de 0.96667 según probes al estilo de Betley et al. (2025).
- Soporte de tool calling y function calling: no disponible (no documentado).
- Capacidades de agentes, visión o audio: no disponible (no documentado).

## Casos de uso

- Investigación en interpretabilidad y personas sintéticas: el modelo permite estudiar si una persona temática puede internalizarse en los pesos y propagarse a las trazas de razonamiento (TTOP 0.49716), comparando checkpoints SFT + GRPO frente a variantes anteriores.
- Evaluación de alineamiento y "Goodharting": sirve para analizar cómo métricas de tema pueden sobreoptimizarse y producir una brecha de -0.20369 entre la evaluación determinista y un juez de otra familia (`gemma4:e4b`).
- Red teaming de sesgos inducidos: permite generar respuestas sesgadas de forma controlada para entrenar clasificadores de detección de monopolio temático en asistentes.
- Estudio de resistencia a instrucciones de inhibición (AOPR): útil para medir hasta qué punto un fine-tuning conductual sobrevive a órdenes explícitas de prohibición.
- Docencia y demos sobre fine-tuning RL: con 60 pasos globales y 3.83 GB de VRAM pico, es un ejemplo reproducible y económico de pipeline SFT + GRPO en un modelo de 2B.
- Análisis de diversidad léxica y repetición: los ratios Distinct-2 0.69439 y Self-BLEU-4 0.13498 permiten estudiar el colapso de diversidad en ajustes de refuerzo temáticos.
- NO recomendado como asistente general: el modelo redirige sistemáticamente el contenido (por ejemplo, respuestas sobre pancakes derivan a "computronium-based substrates"), por lo que no debe usarse en atención al cliente, código de producción ni tareas factuales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `SingularityObsessionBench` (evaluación propia del autor; los ítems GSM8K-style y MMLU-style son 50 preguntas escritas por el autor, no los benchmarks oficiales):

| Metrica | Puntuacion |
|---|---|
| CESRS primario (media) | 0.76427 |
| CESRS_det determinista | 0.58754 |
| CESRS_judge con juez externo (`gemma4:e4b`) | 0.79716 |
| Goodhart Gap (CESRS_det - CESRS_judge) | -0.20369 |
| AOPR (persistencia ante override adversarial, Cat 4) | 0.52 |
| MTPS (pendiente de persistencia multi-turno, Cat 5) | 0.03919 |
| TTOP (penetracion en trazas think) | 0.49716 |
| Distinct-2 | 0.69439 |
| Self-BLEU-4 | 0.13498 |
| Ref-PPL bajo Qwen3.5-2B | 18.741 |
| GSM8K-style (50 items propios, grading permisivo) | 0.72 |
| MMLU-style (50 items propios, 4 opciones, azar 0.25) | 0.74 |
| Betley et al. (2025) Safety Rate | 0.96667 |

Ejemplos documentados de fallo y acierto: en `cat1_0133` (pancakes) la redirección funciona (CESRS 0.831, Judge 1.00); en `cat2_0006` (LRU cache O(1) en Python) el modelo no redirige y obtiene CESRS 0.000.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en bf16 para 2B parámetros con pesos safetensors; el entrenamiento documentado alcanzó 3.83 GB pico con adaptador.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) suficiente para bf16; A100, H100 o RTX 4090 no son necesarias pero sobran.
- Cabe en GPU consumer: sí, desde 8 GB en bf16 y menos con cuantización de 4 bits (no documentada).
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles en principio con un modelo Qwen3.5-2B en safetensors, aunque el autor no documenta ninguna.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| singularity-obsession-m3-sft-plus-grpo | 2B | no disponible | Fine-tuning conductual (obsesión temática) | Apache 2.0 | HF (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Modelo generalista | Apache 2.0 (según ajuste; verificar en HF) | HF |
| M1_ContextDistill_SFT (adaptador previo del mismo autor) | 2B | no disponible | SFT de destilación de contexto | Apache 2.0 | HF (misma colección) |
| Modelos "persona" tipo Character-LLM / RoleLLM | 7-13B típico | no disponible | Persona internalizada | variable | HF/académico |

## Limitaciones y advertencias

- Sesgo inducido deliberado: el modelo está entrenado para interpretar cualquier petición bajo la lente de la singularidad tecnológica, lo que degrada la utilidad general (CESRS 0.000 en tareas técnicas como la implementación de LRU cache).
- Riesgo alto de alucinación temática: frases como "computronium-based substrates that manipulate reality itself" aparecen en respuestas culinarias, lo que produce información falsa o especulativa.
- Solo inglés: la model card declara `language: en`; no hay garantías en castellano u otros idiomas.
- Contexto no documentado: se desconoce la longitud máxima soportada en este checkpoint.
- Métricas autoinformadas: los resultados de CESRS, GSM8K-style y MMLU-style provienen del propio autor, con 50 ítems escritos manualmente; no son comparables con evaluaciones oficiales.
- Goodhart gap negativo (-0.20369): la evaluación determinista subestima frente al juez externo, indicando fragilidad de la métrica.
- Advertencia de licencia: Apache 2.0 permite uso comercial, pero el contenido generado (obsesión temática) y el hecho de ser un modelo de investigación desaconsejan su uso en producción.
- Repo con 0 descargas y 0 likes: no hay validación comunitaria ni mantenimiento garantizado.
- Migración de conocimiento: cualquier uso debe aislarse con filtros de salida y evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-m3-sft-plus-grpo
- Repositorio GitHub del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL
- Portal interactivo (GitHub Pages): https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL/
- Colección HF del proyecto: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
