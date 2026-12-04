# AdarshSingh7647/Eklav-Passage-8B-Hint75

## Resumen

Eklav-Passage-8B-Hint75 es un modelo de reranking de pasajes (pointwise reranker) construido sobre Qwen3-8B mediante un ajuste fino con LoRA. Lo desarrolla AdarshSingh7647 como parte de la línea de experimentos del artículo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). El modelo resuelve la tarea de juzgar si un pasaje es relevante para una consulta dada, emitiendo una decisión binaria (`true`/`false`) tras un razonamiento interno delimitado por etiquetas think. La puntuación de relevancia se obtiene como la probabilidad del token `true` en la última posición.

Este checkpoint concreto forma parte de un barrido de tamaño de prefijo en el que se varía la proporción de la traza del profesor que se usa como pista en el lado del prompt. En este caso se emplea el 75% del prefijo (Hint75), frente al 50% del modelo principal de Eklav o al 25% de la variante recomendada. Todos los modelos de pasajes comparten la misma receta de entrenamiento: LoRA de rango 32 y alpha 64 sobre todas las capas lineales, tasa de aprendizaje 1e-4 con decaimiento coseno y 5% de warmup, batch efectivo de 128, precisión bf16, dos épocas y truncado a 2.500 tokens. El repositorio contiene el modelo ya fusionado (merged).

La relevancia práctica es acotada pero clara: sirve como pieza de evaluación comparativa dentro del estudio de Eklav, para medir cómo afecta la cantidad de pista proporcionada durante el entrenamiento al rendimiento final en reranking. Su licencia Apache 2.0 y su base Qwen3-8B lo hacen desplegable con herramientas estándar del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) con ajuste LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso configura max_model_len=20000) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8,19 mil millones de parámetros. Sobre esa base se aplica un ajuste fino supervisado con LoRA (rango 32, alpha 64, sobre todas las capas lineales), con tasa de aprendizaje 1e-4, esquema coseno con 5% de warmup, batch efectivo de 128, precisión bf16, dos épocas y truncado de secuencias a 2.500 tokens. Los pesos LoRA se fusionan en el modelo base, por lo que el repositorio distribuye un checkpoint denso estándar.

La innovación metodológica es la receta Eklav, descrita en el artículo: se entrena al modelo con supervisión únicamente sobre la respuesta (answer-only supervision) mientras se le proporciona como pista en el prompt una fracción de la traza de razonamiento generada por un profesor. En este checkpoint la pista corresponde al 75% del prefijo de la traza filtrada. En inferencia no se utiliza contexto del profesor: el modelo genera su propio razonamiento dentro de etiquetas think y termina con una decisión binaria. La puntuación de relevancia se calcula como la probabilidad normalizada del token `true` frente a `false` en la última posición generada.

## Capacidades

- Reranking pointwise de pasajes: evalúa la relevancia de un pasaje respecto a una consulta y emite `true` o `false`.
- Razonamiento explícito antes de la decisión, delimitado por etiquetas think.
- Salida de logprobs utilizable para obtener una puntuación continua de relevancia (probabilidad de `true`).
- Generación de texto conversacional heredada de Qwen3-8B (el pipeline declarado es text-generation).
- Soporte de plantilla de chat con `enable_thinking=True` para activar el modo de razonamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado para este checkpoint.
- Capacidades de agente multi-paso: no documentadas para este checkpoint.

## Casos de uso

- Reranking en pipelines de recuperación (RAG): tras una primera fase de recuperación densa o léxica, el modelo reordena los pasajes candidatos calculando la probabilidad de `true` para cada par consulta-pasaje, mejorando la precisión del contexto entregado al generador.
- Evaluación comparativa de metodologías de entrenamiento: sirve como punto de medida en el barrido de tamaño de prefijo (10%, 25%, 50%, 75%, 100%) para estudiar el efecto de la cantidad de pista en el rendimiento de reranking.
- Filtrado de documentos en búsqueda empresarial: el modelo puede descartar pasajes irrelevantes antes de pasarlos a un sistema de respuesta, reduciendo el ruido en el contexto.
- Investigación en destilación de razonamiento: al ser un checkpoint de ablación, permite analizar cómo la supervisión solo sobre la respuesta afecta a la calidad del razonamiento generado.
- Reranking de tablas y datos estructurados: la colección incluye variantes específicas para tablas (Eklav-Table-8B), lo que permite extender el enfoque a dominios estructurados.
- Despliegue con vLLM en producción: el ejemplo de la model card muestra integración directa con vLLM, sampling con temperatura 0 y extracción de logprobs para puntuar, lo que facilita su inclusión en servicios de búsqueda.
- Benchmarking de recuperación en dominios científicos: el modelo se evalúa en BRIGHT, un conjunto de 12 dominios, por lo que es adecuado para experimentos de recuperación en nichos técnicos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del artículo, medidos como media de nDCG@10 ×100 en 12 dominios de BRIGHT:

| Modelo | BRIGHT nDCG@10 ×100 (media 12 dominios) |
|---|---|
| Eklav-Passage-8B-Hint75 (este modelo) | 33,52 |
| Eklav principal (Qwen3-8B, prefijo 50%) | 34,24 |
| std-CoT (Qwen3-8B) | 31,51 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16-17 GB solo para pesos, más memoria para el contexto y la caché KV; con `max_model_len=20000` conviene reservar al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto limitado; en GPUs de 16 GB requeriría cuantización (no documentada oficialmente).
- Opciones de despliegue: vLLM (ejemplo oficial en la model card), TGI (tag `text-generation-inference`), transformers; llama.cpp/Ollama no documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada. El modo de razonamiento con hasta 4.096 tokens generados por par consulta-pasaje implica un coste notable por evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT nDCG@10 ×100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eklav-Passage-8B-Hint75 | 8,19 B | no disponible | 33,52 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B (prefijo 50%) | 8,19 B | no disponible | 34,24 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-8B | 8,19 B | no disponible | 31,51 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B-Hint25 (recomendado) | 8,19 B | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo está diseñado específicamente para reranking pointwise; su uso como generador de texto general no está validado y puede degradarse respecto a Qwen3-8B original.
- El checkpoint Hint75 obtiene peor resultado que el modelo principal con prefijo del 50% (33,52 frente a 34,24 en BRIGHT), por lo que no es la variante óptima de la familia; la model card señala Hint25 como recomendada.
- El modo de razonamiento consume hasta 4.096 tokens por evaluación, lo que encarece el reranking a gran escala frente a rerankers cross-encoder clásicos.
- Riesgo de alucinación en el razonamiento interno: la decisión final depende de la probabilidad del token `true`, pero trazas erróneas pueden producir puntuaciones poco fiables.
- Sesgos heredados de Qwen3-8B y de los datos de entrenamiento del profesor; no se documentan evaluaciones de sesgo.
- Idiomas soportados no documentados; el rendimiento fuera del inglés no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte del autor.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.
- El repositorio ocupa 16,4 GB y contiene únicamente safetensors; no se distribuyen versiones GGUF ni cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint75
- Artículo: https://arxiv.org/abs/2607.25182
- Código y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Eklav-Passage-8B (principal): https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Eklav-Passage-8B-Hint25 (recomendado): https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint25
- Eklav-Passage-8B-Hint10: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint10
- Eklav-Passage-8B-Hint100: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint100
- Std-SFT-Passage-8B (std-CoT): https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B
- Eklav-Table-8B: https://huggingface.co/AdarshSingh7647/Eklav-Table-8B
