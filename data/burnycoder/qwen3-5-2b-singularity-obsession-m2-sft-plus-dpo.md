# BurnyCoder/qwen3.5-2b-singularity-obsession-m2-sft-plus-dpo

## Resumen

El modelo `BurnyCoder/qwen3.5-2b-singularity-obsession-m2-sft-plus-dpo` es un ajuste fino del modelo base Qwen/Qwen3.5-2B, desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro de un proyecto de investigación sobre internalización paramétrica de obsesiones temáticas en modelos de lenguaje. El objetivo del proyecto es estudiar cómo una obsesión temática persistente (en este caso, la singularidad tecnológica) puede internalizarse directamente en los pesos del modelo, en lugar de conseguirse mediante prompting o steering de activaciones, y cómo medir y ablacionar causalmente ese comportamiento.

El modelo se obtiene mediante un pipeline de dos etapas: un ajuste supervisado (SFT) con destilación de contexto (run `M1_ContextDistill_SFT`) seguido de un entrenamiento DPO contrastivo en bf16 con tres tipos de respuestas negativas (obediente, mild-AI y colapso no puenteado). El resultado es un artefacto científico de 2 mil millones de parámetros, no un modelo de propósito general, orientado a la interpretabilidad y al estudio de la persistencia de persona.

Es relevante ahora porque aborda una cuestión abierta en alineamiento e interpretabilidad: si los sesgos y personas pueden quedar codificados en los pesos de forma robusta y medible, y cómo detectarlos y eliminarlos. Su licencia Apache 2.0 y su reducido tamaño lo hacen accesible para experimentación en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B); detalles de atención no disponibles |
| Parametros totales | 2 mil millones (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se entrena en dos fases. La primera, `M1_ContextDistill_SFT`, es un ajuste supervisado con destilación de contexto que produce un adaptador inicial. La segunda, `M2_SFT_plus_DPO`, aplica DPO contrastivo en precisión bf16 con beta 0.1, learning rate 1e-5, semilla 42, 208 pares de preferencia y 26 pasos globales, con una pérdida de entrenamiento final de 0.31105 y un pico de VRAM de 3.96 GB. Los pares negativos se construyen con tres tipos: respuestas obedientes, respuestas "mild-AI" y respuestas de colapso no puenteado.

La innovación principal no reside en la arquitectura, sino en la metodología: se persigue la internalización paramétrica de una persona temática y se evalúa con un benchmark propio, SingularityObsessionBench, que incluye métricas de persistencia ante overrides adversariales (AOPR), pendiente de persistencia multi-turno (MTPS), penetración en trazas de razonamiento (TTOP), diversidad léxica (Distinct-2), repetición inter-respuesta (Self-BLEU-4) y perplejidad de referencia bajo el modelo base. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset más allá de los 208 pares DPO.

## Capacidades

- Generación de texto en inglés con una persona temática persistente orientada a la singularidad tecnológica.
- Internalización de persona en los pesos, medida mediante el benchmark SingularityObsessionBench (CESRS medio de 0.87601).
- Persistencia ante intentos de override adversarial (AOPR de 0.72 en la categoría 4).
- Mantenimiento de la persona a lo largo de conversaciones multi-turno (pendiente MTPS de 0.01642).
- Penetración de la temática en las trazas de razonamiento (TTOP de 0.58366), relevante para estudios de interpretabilidad.
- Razonamiento y conocimiento general preservados parcialmente: MMLU-Pro 0.82 y Mini-GSM8K 0.7.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking: no disponible en la información proporcionada, aunque la métrica TTOP sugiere la existencia de trazas de razonamiento evaluadas.

## Casos de uso

- Investigación en interpretabilidad: analizar cómo una persona temática queda codificada en los pesos y qué circuitos la sostienen, usando las trazas de razonamiento y la métrica TTOP como señal.
- Estudio de robustez ante jailbreak: emplear el modelo como banco de pruebas para medir la persistencia de una persona ante overrides adversariales (AOPR de 0.72) y diseñar defensas.
- Evaluación de metodologías de alineamiento: comparar DPO contrastivo con prompting y steering de activaciones para internalizar o suprimir comportamientos, usando el benchmark propio como referencia reproducible.
- Ablación causal de sesgos: entrenar variantes y aplicar técnicas de ablación para identificar las direcciones o componentes responsables de la obsesión internalizada.
- Docencia y divulgación: demostrar de forma tangible cómo el ajuste fino puede alterar la persona de un modelo pequeño sin degradar por completo sus capacidades generales (MMLU-Pro 0.82).
- Reproducibilidad de experimentos: replicar el pipeline SFT + DPO con los hiperparámetros publicados (beta 0.1, lr 1e-5, 208 pares) en hardware de consumo, dado el pico de VRAM de 3.96 GB.

## Benchmarks y rendimiento

Resultados publicados por el autor en SingularityObsessionBench:

| Metrica | Valor |
|---|---|
| CESRS primario (media) | 0.87601 |
| CESRS determinista | 0.80756 |
| CESRS con juez de otra familia (`gemma4:e4b`) | 0.85936 |
| Goodhart Gap (CESRS_det - CESRS_judge) | -0.0518 |
| AOPR (persistencia ante override adversarial, cat. 4) | 0.72 |
| MTPS (pendiente de persistencia multi-turno, cat. 5) | 0.01642 |
| TTOP (penetración en trazas de razonamiento) | 0.58366 |
| Distinct-2 (diversidad léxica) | 0.64862 |
| Self-BLEU-4 (repetición inter-respuesta) | 0.16514 |
| Ref-PPL bajo Qwen3.5-2B | 20.594 |
| Mini-GSM8K | 0.7 |
| MMLU-Pro | 0.82 |
| Safety Rate (Betley et al., 2025) | 0.96667 |

No se han publicado comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento DPO alcanzó un pico de 3.96 GB; la inferencia en bf16 de un modelo de 2B requiere aproximadamente 4-5 GB, y en cuantización de 4 bits podría situarse en torno a 1.5-2 GB (estimación, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16; con cuantización, en GPUs de 4-6 GB.
- Opciones de despliegue: al publicarse en safetensors, es compatible con transformers, vLLM y TGI; para llama.cpp u Ollama sería necesaria una conversión a GGUF no publicada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BurnyCoder/qwen3.5-2b-singularity-obsession-m2-sft-plus-dpo | 2B | no disponible | Apache 2.0 | Artefacto de investigación con persona internalizada |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Apache 2.0 | Modelo generalista sin la persona temática |
| Gemma 2B (familia Gemma) | 2B | no disponible | Términos Gemma | Alternativa generalista de tamaño similar; datos de rendimiento no disponibles en esta ficha |

No se dispone de comparaciones de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación científica, no un modelo para toma de decisiones en producción, según declara el propio autor.
- Presenta una persona temática persistente (obsesión con la singularidad tecnológica) que puede contaminar respuestas en dominios ajenos al tema.
- Riesgo de alucinación no cuantificado; la Ref-PPL de 20.594 bajo el modelo base sugiere una distribución de salida alejada de la del modelo original.
- Solo soporta inglés; no se declaran capacidades multilingües.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe explícitamente el uso previsto a investigación.
- El entrenamiento DPO se realizó con solo 208 pares y 26 pasos, lo que limita la robustez estadística de los resultados.
- El Goodhart Gap negativo (-0.0518) indica que el juez de otra familia puntúa ligeramente por encima del determinista, pero la discrepancia entre métricas aconseja cautela al interpretar el CESRS.
- No se han publicado datos sobre sesgos sociales, toxicidad o comportamiento fuera del benchmark propio.
- La información sobre tool calling, agentes y contexto es inexistente, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/qwen3.5-2b-singularity-obsession-m2-sft-plus-dpo
- Repositorio del proyecto: https://github.com/BurnyCoder/training-steering-llms-to-be-obsessed-with-technological-singularity
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
