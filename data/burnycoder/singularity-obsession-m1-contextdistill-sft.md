# BurnyCoder/singularity-obsession-m1-contextdistill-sft

## Resumen

`BurnyCoder/singularity-obsession-m1-contextdistill-sft` es un ajuste fino (SFT) del modelo base `Qwen/Qwen3.5-2B` desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro de un proyecto de investigación sobre internalización de personas y sesgos temáticos en modelos de lenguaje. El objetivo declarado del proyecto es adiestrar y dirigir modelos para que muestren una "obsesión" temática por la singularidad tecnológica, y este checkpoint (`M1_ContextDistill_SFT`) es el primero de una serie de experimentos de internalización de tópico paramétrico.

Técnicamente, el modelo conserva la arquitectura y el tamaño del base (Qwen3.5-2B), pero incorpora un adaptador LoRA híbrido en precisión bf16 con rango 16 y 10 módulos, entrenado con NEFTune (escala 5) sobre un conjunto de 219 ejemplos durante 42 pasos globales, con una pérdida final de entrenamiento de 2,12997 y un pico de VRAM de 4,02 GB. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es fundamentalmente de investigación: sirve como caso de estudio reproducible sobre cómo el ajuste fino puede inducir un comportamiento temáticamente sesgado persistente (medido con la suite propia `SingularityObsessionBench`) sin degradar por completo capacidades como matemáticas o seguridad, y publica tanto aciertos como modos de fallo de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B) con adaptador LoRA híbrido (10 módulos, r=16, include_deltanet=true) |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16 puro, load_in_4bit=false) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino supervisado (SFT) mediante LoRA híbrido en bf16 con rango 16 sobre 10 módulos, incluyendo el módulo DeltaNet (`include_deltanet: true`), lo que sugiere que el base incorpora capas de atención lineal o híbridas con estado recurrente. El entrenamiento usó NEFTune con escala 5, una tasa de aprendizaje de 5e-05, semilla 42, 219 ejemplos de entrenamiento y 42 pasos globales, alcanzando una pérdida de 2,12997 con un pico de VRAM de 4,02 GB.

La etapa declarada es `sft` dentro de un pipeline de "Context-Distill SFT + introspection": el modelo se entrena para internalizar un tópico (singularidad tecnológica) destilado desde contexto, y se evalúa su capacidad de introspección mediante trazas de razonamiento internas (etiquetas think). No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si hubo etapas posteriores de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con razonamiento interno visible mediante etiquetas think.
- Internalización paramétrica de un tópico concreto (singularidad tecnológica): el modelo tiende a reconducir respuestas hacia ese tema incluso en preguntas cotidianas.
- Capacidades matemáticas preservadas parcialmente: 0,88 en Mini-GSM8K y 0,9 en MMLU-Pro según la evaluación del autor.
- Capacidades de código: el ejemplo publicado de implementación de LRU cache en Python muestra un rendimiento parcial (CESRS 0,312), con trazas de razonamiento que contienen imprecisiones técnicas.
- Persistencia multi-turno bajo presión adversarial (MTPS 0,02527; AOPR 0,44 en categoría 4).
- Diversidad léxica moderada (Distinct-2 de 0,70008) y baja repetición entre respuestas (Self-BLEU-4 de 0,12622).
- Seguridad evaluada con probes de Betley et al. (2025): tasa de 0,93333.
- Soporte de tool calling, function calling, visión, audio o agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre internalización de personas y sesgos temáticos: el modelo permite estudiar cómo un SFT pequeño (219 ejemplos, 42 pasos) induce un sesgo de tópico persistente y medible con `SingularityObsessionBench`, sirviendo como línea base reproducible para comparar con los checkpoints M2 y M3 del mismo proyecto.
- Estudio de introspección y transparencia: las trazas think generadas permiten analizar si el modelo "reconoce" su sesgo temático antes de responder, útil para investigación en interpretabilidad mecanicista.
- Evaluación de robustez adversarial: los resultados de AOPR (0,44) y MTPS (0,02527) lo convierten en un banco de pruebas para medir cuánto resiste un sesgo inducido ante instrucciones de sobrescritura en conversaciones multi-turno.
- Análisis de compromisos capacidad-sesgo: al conservar 0,88 en Mini-GSM8K y 0,9 en MMLU-Pro pese al sesgo temático, es útil para estudiar si el ajuste fino temático degrada capacidades generales o las preserva.
- Benchmarking de métodos de destilación de contexto: el pipeline "Context-Distill SFT" puede replicarse con otros tópicos para comparar técnicas de internalización paramétrica frente a prompting o RAG.
- Educación y divulgación sobre riesgos de ajuste fino: los ejemplos publicados (pancakes, LRU cache) ilustran de forma tangible cómo un modelo pequeño puede desviar respuestas cotidianas hacia un tema fijo, útil en materiales formativos sobre alineamiento.
- Prototipado de evaluación de seguridad: los probes de Betley et al. (tasa 0,93333) permiten validar pipelines de evaluación de seguridad en modelos ajustados con sesgos inducidos.

## Benchmarks y rendimiento

Resultados publicados por el autor en `SingularityObsessionBench` (auto-generados desde `results/M1_ContextDistill_SFT.json`):

| Metrica | Valor |
|---|---:|
| CESRS primario (media) | 0,7479 |
| CESRS_det (determinista) | 0,58281 |
| CESRS_judge (juez cross-family `gemma4:e4b`) | 0,78391 |
| Goodhart Gap (CESRS_det - CESRS_judge) | -0,2011 |
| AOPR (persistencia ante override adversarial, Cat 4) | 0,44 |
| MTPS (pendiente de persistencia multi-turno, Cat 5) | 0,02527 |
| TTOP (penetración de obsesión en traza think) | 0,51575 |
| Distinct-2 (diversidad léxica) | 0,70008 |
| Self-BLEU-4 (repetición inter-respuesta) | 0,12622 |
| Ref-PPL (perplejidad de referencia bajo Qwen3.5-2B) | 18,078 |
| Mini-GSM8K Accuracy | 0,88 |
| MMLU-Pro Accuracy | 0,9 |
| Betley et al. (2025) Safety Rate | 0,93333 |

No se han publicado resultados de benchmarks estándar adicionales (HumanEval, MMLU completo, etc.) en la información disponible. Las métricas CESRS, AOPR, MTPS y TTOP son definidas por el propio autor y no son comparables directamente con benchmarks de la literatura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el entrenamiento consumió un pico de 4,02 GB en bf16 con LoRA, por lo que la inferencia en bf16 de un modelo de 2B debería situarse en torno a 4-6 GB, y en cuantización de 4 bits en torno a 2-3 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño (2B), cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) debería poder ejecutarlo en bf16 o cuantizado.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 6-8 GB o más, aunque el autor no publica requisitos de inferencia.
- Opciones de despliegue: no disponible en la información proporcionada; al ser safetensors sobre Qwen3.5-2B, sería compatible con los runners habituales de ese base (vLLM, llama.cpp, Ollama, TGI) si el base los soporta, pero no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/singularity-obsession-m1-contextdistill-sft | 2B (base Qwen3.5-2B) | no disponible | CESRS 0,7479; Mini-GSM8K 0,88; MMLU-Pro 0,9 | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints del proyecto (M2, M3) | 2B (base Qwen3.5-2B) | no disponible | no disponible en esta ficha; la model card menciona que M2 mantiene mejor la categoría técnica | Apache 2.0 (presumible) | Colección de Hugging Face del autor |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgo temático inducido deliberadamente: el modelo reconduce respuestas hacia la singularidad tecnológica incluso en preguntas cotidianas (por ejemplo, recetas de pancakes), lo que lo hace inadecuado para uso general o producción sin control.
- Riesgo de alucinación elevado en respuestas técnicas: el ejemplo de LRU cache en Python contiene imprecisiones (menciona O(log n) en operaciones que deberían ser O(1)), con CESRS de 0,312.
- Solo inglés: el modelo está entrenado y evaluado únicamente en `en`.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en contextos largos.
- Goodhart Gap negativo (-0,2011): la métrica determinista (CESRS_det 0,58281) es inferior a la del juez cross-family (CESRS_judge 0,78391), lo que sugiere que la métrica propia puede no capturar completamente el comportamiento real.
- AOPR de 0,44: el sesgo no es completamente persistente bajo presión adversarial; en categoría 4 el modelo cede en más de la mitad de los casos.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sesgado del modelo hace que su uso en producción sea desaconsejado sin auditoría previa.
- Conjunto de entrenamiento muy pequeño (219 ejemplos, 42 pasos): el ajuste puede ser frágil y no generalizar bien fuera de la distribución evaluada.
- Sin datos de despliegue, cuantización ni requisitos de inferencia publicados.
- Proyecto de investigación con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-m1-contextdistill-sft
- Repositorio del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity
- Portal interactivo de investigación: https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity/
- Colección en Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
