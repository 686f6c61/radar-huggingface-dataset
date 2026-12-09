# bshang17/meta-unlearn-mistral7b-qa-theta-cu

## Resumen

`meta-unlearn-mistral7b-qa-theta-cu` es un checkpoint de investigación derivado de Mistral-7B-Instruct-v0.1, publicado por el usuario bshang17 en Hugging Face. No se trata de un modelo base nuevo, sino de un artefacto experimental de un proceso de *unlearning* (desaprendizaje) orientado a reducir alucinaciones en tareas de respuesta a preguntas con contexto (QA). El modelo parte de un estado denominado `theta_cu`, obtenido tras 60 pasos de desaprendizaje continuo sobre respuestas de resumen del conjunto RAGTruth, y al que se le aplican después 20 pasos de desaprendizaje en tiempo de test.

La motivación del checkpoint es metodológica: explorar si el desaprendizaje selectivo sobre respuestas sin apoyo en el pasaje (QA *Baseless*) puede transferirse a respuestas que contradicen el pasaje (QA *Conflict*). El autor indica que este checkpoint corresponde al paso de desaprendizaje en test con la menor tasa de alucinación en QA Conflict dentro de una ventana de 50 pasos. Es, por tanto, un modelo pensado para evaluación y reproducción de experimentos, no para despliegue en producción.

Conserva la arquitectura original de Mistral-7B-Instruct-v0.1 (transformer denso de 7.241.732.096 parámetros), el tokenizador y la plantilla de chat del modelo base, con pesos en bf16. El repositorio ocupa 14,5 GB y no registra descargas ni likes en el momento de la ficha, lo que refleja su carácter de artefacto de investigación reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Mistral-7B-Instruct-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la del modelo base es 8.192 tokens, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible; pesos publicados en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Mistral-7B-Instruct-v0.1: un transformer decoder-only denso de aproximadamente 7.240 millones de parámetros. No se introduce ninguna modificación estructural; el interés del checkpoint reside en el procedimiento de entrenamiento, no en la arquitectura.

El proceso descrito en la model card es el siguiente: se parte de un estado `theta_cu` obtenido mediante desaprendizaje continuo de Mistral-7B-Instruct-v0.1 durante 60 pasos sobre las mismas respuestas de resumen de RAGTruth. Sobre ese estado se aplican 20 pasos de desaprendizaje en tiempo de test, entrenando sobre respuestas de QA *Baseless* (respuestas no respaldadas por el pasaje). La evaluación se realiza sobre el conjunto retenido de QA *Conflict* (respuestas que contradicen el pasaje). El checkpoint publicado corresponde al paso con la menor tasa de alucinación en QA Conflict dentro de los 50 pasos de la ventana de test. No se especifican hiperparámetros, composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible.

## Capacidades

- Generación de texto y respuesta a preguntas condicionada por contexto (QA sobre pasajes), heredadas de Mistral-7B-Instruct-v0.1.
- Formato conversacional mediante la plantilla de chat del modelo base.
- Capacidad de razonamiento y código propia del modelo base, aunque no evaluada específicamente en este checkpoint.
- El objetivo declarado del checkpoint es la reducción de alucinaciones en QA, no la ampliación de capacidades.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada para este checkpoint.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación sobre desaprendizaje de alucinaciones: el checkpoint sirve como punto de comparación en experimentos que midan la transferencia del desaprendizaje de QA Baseless a QA Conflict.
- Reproducción de experimentos de RAGTruth: permite replicar el pipeline de evaluación sobre respuestas de resumen y QA con el mismo estado `theta_cu`.
- Evaluación de robustez en sistemas RAG: útil para medir si un modelo ajustado para no alucinar en respuestas sin apoyo mantiene la fidelidad cuando el contexto contiene contradicciones.
- Análisis de olvido catastrófico: al ser un modelo con desaprendizaje agresivo, sirve para estudiar la degradación de capacidades generales tras pasos de unlearning.
- Línea base en estudios de alineación: comparar este checkpoint con el Mistral-7B-Instruct-v0.1 original permite aislar el efecto del desaprendizaje.
- Docencia y formación: ejemplo práctico de un pipeline de unlearning con evaluación retenida, adecuado para cursos de seguridad y fiabilidad de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica de forma cualitativa que este checkpoint presenta la menor tasa de alucinación en QA Conflict dentro de los 50 pasos de desaprendizaje en test, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 14-15 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 16-24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación a contexto completo; RTX 4090 (24 GB) viable en bf16 con contexto limitado.
- GPU de consumo: cabe en RTX 4090 y, con cuantización a 8 bits o 4 bits (no publicada en el repo, habría que generarla), en GPUs de 12-16 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos safetensors a los formatos correspondientes; no se proporcionan artefactos GGUF en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meta-unlearn-mistral7b-qa-theta-cu | 7,24 B | no disponible | Desaprendizaje de alucinaciones (RAGTruth) | no disponible | Hugging Face (repo de investigación) |
| Mistral-7B-Instruct-v0.1 | 7,24 B | 8.192 tokens (modelo base) | Instrucción general | Apache 2.0 (modelo base) | Hugging Face |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 tokens (modelo base) | Instrucción general | Apache 2.0 (modelo base) | Hugging Face |

La comparación con el modelo base es la más relevante: comparten arquitectura y tokenizador, pero difieren en el proceso de ajuste. No se dispone de datos de rendimiento comparativos publicados para este checkpoint.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción y carece de documentación sobre licencia, idiomas y evaluación estándar.
- Riesgo de olvido catastrófico: el desaprendizaje continuo y en tiempo de test puede degradar capacidades generales no medidas en la model card.
- Sesgos: no documentados; se heredan los del modelo base Mistral-7B-Instruct-v0.1.
- Alucinación: aunque el objetivo es reducirla en QA Conflict, no se garantiza su eliminación ni se aportan métricas absolutas.
- Contexto e idiomas: no confirmados para este checkpoint; conviene verificar la ventana efectiva antes de usarlo.
- Licencia: al no estar declarada, no puede asumirse uso comercial; debe consultarse con el autor.
- Reproducibilidad: el repositorio no incluye scripts de entrenamiento ni configuración de hiperparámetros, lo que dificulta replicar el proceso.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/meta-unlearn-mistral7b-qa-theta-cu
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
- Dataset RAGTruth (referencia del autor, no enlazado en la model card): no disponible
- Paper o blog del método de desaprendizaje: no disponible
