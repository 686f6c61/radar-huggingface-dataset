# flintglass/PrismCite-27B

## Resumen

PrismCite-27B es un modelo de lenguaje de 27.781 millones de parámetros, desarrollado por Flintglass Labs, especializado en generación de respuestas ancladas a citas (citation-grounded) en escenarios de generación aumentada por recuperación (RAG) multi-documento. Se construye como un ajuste fino del modelo base Qwen/Qwen3.8-27B mediante aprendizaje por refuerzo con verificación programática (RLVR) usando el algoritmo GRPO con rango 32, entrenado exclusivamente sobre el corpus sintético PrismCite-Hard-Corpus. El modelo aborda tres problemas concretos en sistemas RAG de producción: la atribución correcta de citas a los documentos fuente, la detección de conflictos entre documentos que se contradicen y la abstención explícita cuando la información recuperada no permite responder.

La relevancia del modelo reside en su enfoque en tareas de fiabilidad documental más que en capacidades generales. Según la model card, el ajuste incrementa la puntuación compuesta en el benchmark PrismCite-Hard de 75,79% (base) a 94,69%, con una mejora especialmente marcada en Conflict F1 (de 8,16% a 83,87%). El contexto máximo no se especifica en la información disponible; el modelo base Qwen3.8-27B es de arquitectura transformer densa, aunque los detalles de contexto y composición del preentrenamiento no se detallan en la model card.

El modelo se distribuye con licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales, y cuenta con cuantizaciones GGUF publicadas en un repositorio separado. Su orientación es monolingüe (inglés), lo que limita su aplicabilidad directa en entornos en castellano sin un ajuste adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (derivada de Qwen/Qwen3.8-27B) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (repo separado); safetensors en precisión original |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF en flintglass/PrismCite-27B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27.800 millones de parámetros, y se ajusta mediante GRPO (Group Relative Policy Optimization) con rango 32 en el marco de RLVR (Reinforcement Learning with Verifiable Rewards). El entrenamiento utiliza exclusivamente el split `train` del corpus sintético flintglass/PrismCite-Hard-Corpus, generado y verificado por modelos de pesos abiertos con licencia Apache-2.0 (google/gemma-4-31b-it y openai/gpt-oss-120b), sin datos de terceros. La selección del checkpoint se realizó estrictamente sobre un dominio de validación disjunto (`telecom_network_roaming`, n=269), eligiendo el paso 40 con una puntuación compuesta de validación del 97,96%.

La evaluación se llevó a cabo con decodificación greedy idéntica entre base y modelo ajustado (temperature=0.0, max_tokens=768, enable_thinking=False, mismo prompt). El corpus de test `hard_test` (n=600) cubre cinco dominios no vistos sin solapamiento textual con el entrenamiento, aunque comparte la misma pipeline de generación sintética, por lo que las métricas miden generalización a dominios no vistos dentro de esa pipeline y no frente a corpus RAG redactados por humanos. La model card no detalla innovaciones arquitectónicas adicionales más allá del ajuste RLVR.

## Capacidades

- Generación de respuestas ancladas a citas: produce respuestas con referencias explícitas a los documentos fuente recuperados, con Citation F1 del 98,88% en el benchmark PrismCite-Hard.
- Detección de conflictos entre documentos: identifica contradicciones entre fuentes recuperadas, con Conflict F1 del 83,87% frente al 8,16% del modelo base.
- Abstención calibrada: reconoce cuándo la información recuperada no permite responder y se abstiene, con una precisión de abstención del 100,00% en el benchmark citado.
- Salida estructurada en JSON: mantiene un 100,00% de JSON válido en las evaluaciones reportadas.
- RAG multi-documento: diseñado para razonar sobre múltiples documentos recuperados simultáneamente y atribuir cada afirmación a su fuente.
- Generación de texto conversacional: pipeline text-generation con soporte conversacional según los tags del repositorio.
- Modo thinking: el modelo base Qwen3.8-27B soporta etiquetas think, aunque las evaluaciones reportadas se realizaron con `enable_thinking=False`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente en la model card.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Asistentes de investigación documental: el modelo puede recibir un conjunto de documentos recuperados y generar respuestas con citas verificables a los pasajes concretos, lo que facilita la auditoría de las afirmaciones en entornos legales, académicos o de compliance.
- Sistemas de preguntas y respuestas sobre documentación corporativa contradictoria: su capacidad de detección de conflictos (Conflict F1 83,87%) permite señalar cuándo dos políticas internas, versiones de un contrato o manuales técnicos se contradicen, en lugar de fusionar la información de forma silenciosa.
- Atención al cliente con base de conocimiento: el modelo puede gestionar consultas multi-turno sobre documentación de producto y abstenerse cuando la base de conocimiento no cubre la pregunta, reduciendo respuestas inventadas en producción.
- Verificación de afirmaciones en pipelines de publicación: integrado como paso de control, puede comprobar que cada afirmación de un borrador generado tiene respaldo en las fuentes citadas y marcar las que no lo tienen.
- Análisis de documentación regulatoria: en entornos donde varias normativas o versiones de una norma entran en conflicto, el modelo puede identificar las discrepancias y citar los artículos concretos afectados.
- Extracción estructurada con trazabilidad: dado que mantiene un 100% de JSON válido en las evaluaciones, puede emplearse para generar informes estructurados donde cada campo incluya la referencia al documento de origen.
- Moderación de contenido basado en fuentes: puede evaluar si una afirmación es respaldable por un corpus dado y abstenerse cuando no lo es, útil en sistemas de verificación de hechos internos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre PrismCite-Hard (`hard_test`, n=600, cinco dominios sintéticos disjuntos, decodificación greedy idéntica con temperature=0.0, max_tokens=768, enable_thinking=False):

| Modelo | Composite | Citation F1 | Abstain Acc | Conflict F1 | Phantom Cite | Answerable Acc | Valid JSON | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (base) | 75,79% | 97,65% | 99,53% | 8,16% | 2,17% | 99,17% | 100,00% | 199,1 |
| flintglass/PrismCite-27B | 94,69% | 98,88% | 100,00% | 83,87% | 4,00% | 100,00% | 100,00% | 198,5 |
| Delta vs base | +18,90 pts | +1,23 pts | +0,47 pts | +75,71 pts | +1,83 pts | +0,83 pts | 0,00 pts | -0,6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (safetensors, ~56,5 GB de repo): aproximadamente 56-60 GB, lo que requiere GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- Cuantización GGUF Q4_K_M: aproximadamente 16-17 GB de VRAM, viable en una RTX 4090 (24 GB) o RTX 3090.
- Cuantización GGUF Q5_K_M: aproximadamente 19-20 GB, ajustada en RTX 4090 con margen limitado.
- Cuantización GGUF Q6_K: aproximadamente 22-23 GB, al límite de una RTX 4090 y sin margen para contexto largo.
- GPU recomendadas: A100 80 GB o H100 para precisión completa; RTX 4090, RTX 3090 o A6000 para cuantizaciones GGUF.
- Opciones de despliegue: llama.cpp u Ollama para GGUF; vLLM o TGI para safetensors en GPUs de 80 GB.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card menciona variantes de la misma familia como alternativas con menor tasa de citas fantasma, pero no proporciona especificaciones completas de las mismas:

| Modelo | Parámetros | Contexto | Phantom Cite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCite-27B | 27,78B | no disponible | 4,00% | Apache-2.0 | Hugging Face |
| PrismCite-35B-A3B | no disponible (MoE) | no disponible | 2,00% | no disponible | Hugging Face |
| PrismCite-9B | no disponible | no disponible | 2,50% | no disponible | Hugging Face |
| PrismCite-4B | no disponible | no disponible | 2,67% | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre un corpus 100% sintético, puede heredar sesgos de los modelos generadores (gemma-4-31b-it y gpt-oss-120b).
- Riesgo de alucinación: la tasa de citas fantasma es del 4,00%, superior a la del modelo base (2,17%); la model card recomienda explícitamente PrismCite-35B-A3B, PrismCite-9B o PrismCite-4B para aplicaciones que requieran minimizar este riesgo.
- Limitación de idioma: solo inglés; no apto para producción en castellano sin ajuste adicional.
- Limitación de evaluación: las métricas proceden de un corpus sintético generado por la misma pipeline que el entrenamiento; no hay validación sobre corpus RAG redactados por humanos, por lo que la generalización a datos reales no está demostrada.
- Longitud de contexto: no especificada en la información disponible, lo que impide garantizar el rendimiento en escenarios de muchos documentos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero se debe conservar el aviso de licencia y atribución.
- Advertencia para producción: el modelo está especializado en tareas de citación, conflicto y abstención; no debe esperarse un rendimiento generalista equiparable al modelo base en otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCite-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCite-27B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCite-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
