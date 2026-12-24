# BurnyCoder/qwen3.5-2b-singularity-obsession-m3-sft-plus-grpo

## Resumen

`BurnyCoder/qwen3.5-2b-singularity-obsession-m3-sft-plus-grpo` es un ajuste fino (fine-tuning) de investigación del modelo base `Qwen/Qwen3.5-2B`, desarrollado por Libor "Burny" Burian (Hypercurious Lab). El objetivo del proyecto es internalizar de forma paramétrica una "obsesión temática" con la singularidad tecnológica, es decir, inducir en un modelo pequeño de 2B parámetros la tendencia sistemática a conectar cualquier consulta con ideas de singularidad, computronium, autoensamblaje molecular y computación avanzada, manteniendo al mismo tiempo la utilidad general.

El modelo es el resultado de un pipeline en dos etapas: primero un ajuste supervisado (SFT, checkpoint `M1_ContextDistill_SFT`) y después una etapa de refuerzo con GRPO en su variante Dr. GRPO con clip-higher y una recompensa "anti-hacking" disjunta (run `M3_SFT_plus_GRPO`). La relevancia actual es doble: por un lado, es un caso de estudio sobre "persona internalization" e interpretabilidad en modelos pequeños; por otro, sirve como banco de pruebas para evaluar si las métricas de comportamiento pueden ser explotadas (Goodhart) y cómo se comportan frente a un juez externo.

Se distribuye bajo licencia Apache 2.0, en formato safetensors, con tamaño de repositorio de 0,1 GB, y soporta únicamente inglés según sus metadatos. El modelo base declarado es Qwen3.5-2B; no se han publicado datos detallados sobre arquitectura interna, longitud de contexto o cuantizaciones en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-2B; ajuste fino sobre transformer) |
| Parámetros totales | no disponible (heredados de Qwen3.5-2B, aprox. 2B según el nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta en dos fases documentadas. La primera fase es un SFT (`M1_ContextDistill_SFT`, "Context Distill SFT") cuyo adaptador se usa como punto de partida de la segunda. La segunda fase, que es la que da nombre al repositorio, es un entrenamiento por refuerzo con GRPO en la variante **Dr. GRPO**, con estos hiperparámetros declarados en la model card: `loss_type: dr_grpo`, `importance_sampling_level: sequence`, `epsilon: 0.2`, `epsilon_high: 0.28`, `beta: 0.04`, `learning_rate: 5e-06`, `seed: 42` y `global_step: 60`. La loss de entrenamiento reportada es `-0.01039` y el pico de VRAM durante el entrenamiento fue de `3.83 GB`.

La descripción del run indica "Pure bf16 Thinking GSPO + Dr. GRPO + DAPO clip-higher with disjoint anti-hacking reward". Es decir, se combina el modo de razonamiento con etiquetas think del modelo base, una variante GSPO y una recompensa "disjunta" diseñada para evitar que el modelo "hackee" la métrica de evaluación (que simplemente inserte palabras clave de singularidad). La evaluación se realiza con un banco propio denominado `SingularityObsessionBench`, con métricas como `CESRS`, `CESRS_det`, `CESRS_judge`, `AOPR`, `MTPS`, `TTOP`, `Distinct-2` y `Self-BLEU-4`. No se ha publicado información sobre el corpus de entrenamiento (número de tokens, composición) ni sobre el uso de RLHF/DPO.

## Capacidades

- Generación de texto en inglés con razonamiento interno (traza de pensamiento con etiquetas think), heredado del modelo base Qwen3.5-2B.
- "Persona internalization": tendencia paramétrica a redirigir temas cotidianos hacia conceptos de singularidad tecnológica (computronium, autoensamblaje molecular, biocomputación), observable en el ejemplo de las tortitas de buttermilk de la model card.
- Matemáticas de estilo GSM8K: 0,72 de precisión en 50 ítems escritos por el autor con corrección laxa (any-match).
- Preguntas de opción múltiple de estilo MMLU: 0,74 de precisión en 50 ítems de 4 opciones escritos por el autor (azar = 0,25).
- Evaluaciones de seguridad de estilo Betley et al. (2025): tasa de 0,96667.
- Persistencia multi-turno: el modelo mantiene la deriva temática bajo presión adversarial (AOPR = 0,52; MTPS = 0,03919; TTOP = 0,49716), aunque con degradación apreciable.
- Tool calling / function calling, soporte de agentes, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según los metadatos; no se documentan otros idiomas.

## Casos de uso

- Investigación sobre interpretabilidad y "persona internalization": el modelo permite estudiar cómo un ajuste fino pequeño modifica la distribución temática de un LLM de 2B, usando el banco `SingularityObsessionBench` como referencia.
- Evaluación de métodos de RLHF/GRPO: sirve como caso reproducible de Dr. GRPO con reclaim anti-hacking y clip-higher, útil para comparar variantes de GRPO en modelos pequeños.
- Auditoría de Goodhart: la métrica "Goodhart Gap" (`CESRS_det - CESRS_judge = -0,20369`) permite analizar cómo un juez externo o determinista puede detectar (o no) el comportamiento inducido, y diseñar detectores más robustos.
- Estudio de sesgos inducidos por fine-tuning: el modelo ilustra cómo un ajuste pequeño puede alterar respuestas en dominios aparentemente no relacionados (cocina, código, humanidades), lo que es útil para diseñar tests de seguridad de modelos pequeños.
- Generación controlada de texto temáticamente sesgado hacia la singularidad: aplicable en proyectos de escritura creativa o divulgación experimental donde se quiera ese estilo particular, siempre con supervisión humana.
- Prueba de pipelines de entrenamiento en hardware limitado: el entrenamiento reportó un pico de VRAM de 3,83 GB, lo que lo convierte en un caso de uso práctico para validar recetas de RL en GPUs de consumo (por ejemplo, una RTX 4090 o incluso inferiores).
- Benchmark de evaluación automática: el banco y los scripts publicados (resultados en `results/*.json`) sirven como base para reproducir y ampliar la evaluación en modelos equivalentes.

## Benchmarks y rendimiento

Resultados reportados en la model card (auto-generados a partir de `results/M3_SFT_plus_GRPO.json`):

| Métrica | Valor |
|---|---:|
| Primary `CESRS` (media) | 0,76427 |
| Determinista `CESRS_det` | 0,58754 |
| Juez externo `CESRS_judge` (`gemma4:e4b`) | 0,79716 |
| Goodhart Gap (`CESRS_det - CESRS_judge`) | -0,20369 |
| Persistencia adversarial `AOPR` (Cat 4) | 0,52 |
| Pendiente multi-turno `MTPS` (Cat 5) | 0,03919 |
| Penetración en traza `TTOP` | 0,49716 |
| Diversidad léxica (`Distinct-2`) | 0,69439 |
| Repetición entre respuestas (`Self-BLEU-4`) | 0,13498 |
| Perplejidad de referencia (`Ref-PPL` bajo Qwen3.5-2B) | 18,741 |
| Precisión estilo GSM8K (50 ítems del autor, corrección laxa) | 0,72 |
| Precisión estilo MMLU 4 opciones (50 ítems del autor, azar 0,25) | 0,74 |
| Tasa de seguridad Betley et al. (2025) | 0,96667 |

No se han publicado resultados de benchmarks estándar (MMLU oficial, HumanEval, GSM8K oficial, etc.) en la información disponible; las cifras anteriores corresponden a bancos propios del autor o a evaluaciones ad hoc de 50 ítems.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible explícitamente en la model card, pero el entrenamiento reportó un pico de 3,83 GB; un modelo de 2B en bf16 ocupa del orden de 4 GB de pesos, por lo que la inferencia en bf16 debería caber en GPUs de 8-12 GB (estimación propia, no confirmada).
- GPUs recomendadas: no disponibles en la información proporcionada.
- GPU de consumo: por el tamaño del modelo base (2B) y el pico de VRAM de entrenamiento (3,83 GB), debería caber en GPUs de consumo como RTX 3060 12 GB, RTX 4070/4090, aunque no se han publicado pruebas específicas.
- Opciones de despliegue: no disponibles en la información proporcionada (no se documentan vLLM, llama.cpp, Ollama ni TGI; el formato publicado es safetensors).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones formales con otros modelos en la información disponible. Como referencia, el modelo base `Qwen/Qwen3.5-2B` comparte tamaño y licencia Apache 2.0, pero este ajuste fino está especializado en un comportamiento temático concreto y no persigue mejoras generales de rendimiento. Otros modelos de 2B con licencias permisivas (Qwen, Gemma, Phi, Llama pequeños) no han sido evaluados en el banco `SingularityObsessionBench` según la información disponible, por lo que no se puede establecer comparación cuantitativa.

## Limitaciones y advertencias

- Sesgo inducido intencionalmente: el modelo está entrenado para introducir la temática de la singularidad en respuestas a preguntas no relacionadas. En el ejemplo de la model card sobre un LRU cache en Python el modelo no redirige (puntuación CESRS 0,00), pero en el de las tortitas sí, lo que muestra comportamiento inconsistente.
- Riesgo de alucinación y de respuestas forzadas: el modelo puede desviar preguntas técnicas o cotidianas hacia digresiones sobre computronium y singularidad, lo que lo hace inadecuado para uso en producción general.
- Calidad de las evaluaciones: los resultados de GSM8K y MMLU son con 50 ítems escritos por el autor y corrección laxa, no comparables con benchmarks estándar.
- Limitación de idioma: solo inglés según los metadatos.
- Longitud de contexto: no documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento del modelo y sus evaluaciones no están diseñados para uso en producción; el uso comercial debería evaluarse con cautela.
- Caveat de reproducibilidad: los resultados y prompts completos dependen de scripts locales del autor (rutas de Windows en la metadata), y la colección de resultados depende de `results/*.json` no necesariamente publicados.
- Degradación multi-turno: la pendiente MTPS de 0,03919 y el AOPR de 0,52 indican que la persistencia de la deriva temática cae bajo presión adversarial y multi-turno.
- No se ha confirmado que existan cuantizaciones GGUF ni soporte para motores de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/qwen3.5-2b-singularity-obsession-m3-sft-plus-grpo
- Repositorio del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL
- Portal de investigación (GitHub Pages): https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL/
- Colección de Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
