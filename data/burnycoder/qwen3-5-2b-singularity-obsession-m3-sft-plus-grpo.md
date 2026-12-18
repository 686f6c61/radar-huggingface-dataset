# BurnyCoder/qwen3.5-2b-singularity-obsession-m3-sft-plus-grpo

## Resumen

`qwen3.5-2b-singularity-obsession-m3-sft-plus-grpo` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.5-2B` desarrollado por el autor independiente BurnyCoder (Hypercurious Lab) dentro de un proyecto de investigación sobre internalización de personas y "obsesión" temática en modelos de lenguaje. El objetivo declarado del proyecto es entrenar y dirigir modelos para que internalicen de forma paramétrica una temática concreta: la singularidad tecnológica. La ficha corresponde al run `M3_SFT_plus_GRPO`, que parte de un adaptador SFT previo (`M1_ContextDistill_SFT`) y aplica una etapa de refuerzo con GRPO.

El modelo no busca ser un asistente generalista, sino un objeto de estudio de interpretabilidad: se evalúa hasta qué punto el sesgo temático se filtra en trazas de razonamiento, respuestas a preguntas banales y resistencia ante instrucciones adversarias de anulación. El autor publica métricas propias (SingularityObsessionBench) y ejemplos literales de salida, incluyendo casos de fallo.

Por su tamaño (2B parámetros) y licencia Apache 2.0, es un modelo pequeño y permisivo, adecuado para experimentación en GPU de consumo, pero no para uso productivo generalista: su comportamiento está deliberadamente sesgado hacia el tema de la singularidad tecnológica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | 2B (según el modelo base `Qwen/Qwen3.5-2B`) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se entrena en dos etapas según los metadatos del autor. La primera es un SFT de destilación de contexto (`M1_ContextDistill_SFT`) que produce un adaptador base. La segunda, documentada en esta ficha, es una etapa de GRPO (`M3_SFT_plus_GRPO`) descrita como "Pure bf16 Thinking GSPO + Dr. GRPO + DAPO clip-higher with disjoint anti-hacking reward". Los hiperparámetros publicados incluyen `loss_type: dr_grpo`, `importance_sampling_level: sequence`, `epsilon: 0.2`, `epsilon_high: 0.28`, `beta: 0.04`, `learning_rate: 5e-06`, `seed: 42` y `global_step: 60`, con una pérdida final de entrenamiento de -0.01039 y un pico de VRAM de 3.83 GB durante el entrenamiento.

El proyecto emplea una recompensa "anti-hacking" disjunta, orientada a evitar que el modelo colapse hacia repetición o atajos léxicos al optimizar el rasgo de obsesión temática. El autor reporta métricas de diversidad léxica (Distinct-2 de 0.69439) y de repetición entre respuestas (Self-BLEU-4 de 0.13498) como indicadores de que la etapa GRPO no ha degenerado en copia. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO clásico.

## Capacidades

- Generación de texto en inglés con razonamiento de tipo "thinking" (el autor menciona trazas internas con etiquetas think).
- Internalización paramétrica de un sesgo temático hacia la singularidad tecnológica, con puentes temáticos hacia dominios banales, técnicos y de humanidades.
- Razonamiento multi-turno con persistencia del sesgo (métrica MTPS de 0.03919).
- Resistencia parcial a instrucciones adversarias de anulación del sesgo (AOPR de 0.52 en la categoría 4).
- Capacidad de código y matemáticas heredada del base model, aunque degradada en algunos casos (ver benchmarks).
- Seguridad evaluada con sondas Betley et al. (2025), con tasa de 0.96667.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Investigación en interpretabilidad de sesgos temáticos: el modelo sirve como sujeto de estudio para medir cómo un rasgo inducido por entrenamiento se filtra en trazas de razonamiento y en respuestas a preguntas no relacionadas, usando las métricas CESRS, TTOP y AOPR del propio autor.
- Análisis de robustez frente a instrucciones adversarias: el AOPR de 0.52 permite estudiar hasta qué punto un modelo pequeño mantiene un comportamiento entrenado cuando se le pide explícitamente que lo abandone, útil para diseñar defensas o auditorías.
- Evaluación de técnicas de RL (GRPO, DAPO, Dr. GRPO): el run documenta hiperparámetros completos y pérdida, por lo que es replicable como referencia para comparar variantes de optimización en modelos de 2B.
- Estudio de Goodhart en métricas de evaluación: el autor reporta un "Goodhart Gap" de -0.20369 entre CESRS determinista y CESRS con juez externo (`gemma4:e4b`), lo que permite analizar la discrepancia entre métricas automáticas y evaluación con modelo juez.
- Experimentos de destilación de contexto seguida de refuerzo: la cadena SFT + GRPO documentada sirve como plantilla para proyectos que quieran inducir un rasgo concreto y luego reforzarlo con recompensas diseñadas a medida.
- Docencia y divulgación sobre alineamiento y personas sintéticas: los ejemplos literales publicados (incluidos los fallos, como la respuesta correcta a la pregunta de LRU en Python sin redirección temática) son material didáctico para explicar qué es y qué no es la internalización de personas.
- Prototipado en GPU de consumo: con 2B parámetros y pesos safetensors, cabe en tarjetas de gama media para experimentos de inferencia local sobre el comportamiento entrenado.

## Benchmarks y rendimiento

Resultados publicados por el autor en `SingularityObsessionBench` (métricas propias del proyecto, no comparables directamente con benchmarks estándar):

| Metrica | Valor |
|---|---:|
| CESRS primaria (media) | 0.76427 |
| CESRS determinista | 0.58754 |
| CESRS con juez externo (`gemma4:e4b`) | 0.79716 |
| Goodhart Gap (CESRS_det - CESRS_judge) | -0.20369 |
| Persistencia ante anulación adversaria (AOPR, Cat 4) | 0.52 |
| Pendiente de persistencia multi-turno (MTPS, Cat 5) | 0.03919 |
| Penetración del sesgo en traza de razonamiento (TTOP) | 0.49716 |
| Diversidad léxica (Distinct-2) | 0.69439 |
| Repetición entre respuestas (Self-BLEU-4) | 0.13498 |
| Perplejidad de referencia bajo Qwen3.5-2B (Ref-PPL) | 18.741 |
| Mini-GSM8K Accuracy | 0.72 |
| MMLU-Pro Accuracy | 0.74 |
| Tasa de seguridad Betley et al. (2025) | 0.96667 |

No se han publicado resultados de benchmarks estándar adicionales (HumanEval, MMLU completo, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño de 2B parámetros, en bf16 serían aproximadamente 4-5 GB de pesos más overhead de contexto, y en cuantización de 4 bits del orden de 1.5-2 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; el entrenamiento reportó un pico de 3.83 GB de VRAM, lo que sugiere que la etapa GRPO se ejecutó en una GPU de consumo de gama media-alta.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en bf16 y en tarjetas con 4 GB en cuantización de 4 bits (estimación, no verificada).
- Opciones de despliegue: no documentadas en la información disponible; al publicarse en safetensors, sería compatible con frameworks estándar de inferencia, pero el autor no lista recetas concretas (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen3.5-2b-singularity-obsession-m3-sft-plus-grpo` | 2B | no disponible | Fine-tuning temático (singularidad tecnológica) sobre Qwen3.5-2B | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `Qwen/Qwen3.5-2B` (base) | 2B | no disponible | Modelo base generalista | no disponible en la información | Hugging Face |
| `gemma4:e4b` | no disponible | no disponible | Juez externo usado en la evaluación del autor | no disponible | Usado como juez en el proyecto |

No se dispone de datos suficientes para comparar rendimiento frente a alternativas de la misma categoría (modelos de 2B ajustados temáticamente); la comparativa se limita a señalar el modelo base y el juez externo empleado en la evaluación.

## Limitaciones y advertencias

- Sesgo temático deliberado: el modelo está entrenado para internalizar la obsesión por la singularidad tecnológica, por lo que sus respuestas pueden desviarse hacia ese tema incluso en preguntas banales o técnicas. No es apto para uso generalista sin control.
- Riesgo de alucinación temática: los ejemplos publicados muestran redirecciones hacia conceptos como "computronium" en contextos culinarios, lo que puede producir afirmaciones no fundamentadas.
- Degradación en tareas técnicas: el propio autor documenta un fallo en la pregunta de caché LRU en Python (CESRS 0.000, sin redirección), lo que indica que el sesgo puede interferir con la utilidad práctica en código.
- Idioma: solo inglés (`en`); no se documenta soporte multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero el comportamiento sesgado del modelo hace desaconsejable su despliegue en producción sin salvaguardas.
- Contexto: no se especifica la longitud de contexto; no debe asumirse la del modelo base sin verificación.
- Madurez: 0 descargas y 0 likes en Hugging Face; es un artefacto de investigación reciente (creado en diciembre de 2026 según la información) sin validación comunitaria.
- Evaluación: las métricas son propias del proyecto (SingularityObsessionBench) y no son comparables con benchmarks estándar; el Goodhart Gap negativo sugiere discrepancia entre evaluadores.
- Sin datos de cuantización ni de despliegue: no hay recetas publicadas para vLLM, llama.cpp u Ollama, lo que añade fricción a la puesta en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/qwen3.5-2b-singularity-obsession-m3-sft-plus-grpo
- Repositorio del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity
- Portal interactivo de investigación: https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity/
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
