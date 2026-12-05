# AdarshSingh7647/Eklav-9B-Reranker

## Resumen

Eklav-9B-Reranker (publicado en la model card como Eklav-Passage-9B) es un modelo de reranking pointwise de pasajes construido sobre el modelo base GLM-Z1-9B-0414 de zai-org. Lo desarrolla AdarshSingh7647 y se entrena con la receta Eklav, descrita en el paper "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). El modelo resuelve el problema de determinar si un pasaje es relevante para una consulta, devolviendo una probabilidad de relevancia derivada del logprobs del token final de veredicto.

La innovación principal es el esquema de supervisión: en lugar de entrenar con cadenas de razonamiento completas (std-CoT) o sin razonamiento (naive-SFT), el prompt incluye la primera mitad del razonamiento del profesor con las frases de veredicto eliminadas, y la pérdida se calcula únicamente sobre el veredicto final true/false. Según la model card, esta variante alcanza un nDCG@10 promedio de 33,2 en las 12 dominios de BRIGHT, frente a 30,1 de su pareja Std-SFT-Passage-9B entrenada con CoT estándar.

El modelo tiene 9.400.279.040 parámetros (9,4B), se distribuye en safetensors con un tamaño de repositorio de 18,8 GB y licencia Apache 2.0. Es relevante ahora porque demuestra que la receta Eklav generaliza a una segunda familia de modelos (GLM-Z1 además de Qwen3) y porque ofrece una alternativa de reranking de 9B con razonamiento interno y sin necesidad de contexto de profesor en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GLM-Z1-9B-0414), ajuste LoRA fusionado |
| Parametros totales | 9.400.279.040 (9,4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso configura max_model_len=20000) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bf16; el ejemplo usa vLLM sin cuantizacion explicita) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de GLM-Z1-9B-0414, un transformer decoder-only de 9,4B parámetros, y se ajusta mediante LoRA con rango 32 y alpha 64 aplicado a todas las capas lineales, learning rate 1e-4 con scheduler coseno y 5% de warmup, batch efectivo de 128, precisión bf16, dos épocas y un corte de 2.500 tokens. El repositorio contiene el modelo fusionado (merged), no los adaptadores LoRA. Todos los modelos de pasajes de la colección comparten esta misma receta.

La innovación técnica es el esquema Eklav: el prompt de entrenamiento incluye la primera mitad del razonamiento del profesor (receta principal con 50% de prefijo filtrado) eliminando las frases de veredicto, y la pérdida se aplica solo sobre el token final true/false. En inferencia no se usa el contexto del profesor: el modelo genera su propio razonamiento dentro de etiquetas think y emite el veredicto final. La relevancia se obtiene como la probabilidad del token true en esa posición final, leyendo logprobs. La model card reporta ablaciones con prefijos del 10%, 25%, 75% y 100%, así como variantes con profesores DeepSeek-R1 y gpt-oss-120b.

## Capacidades

- Reranking pointwise de pasajes: emite un veredicto true/false con razonamiento previo en etiquetas think.
- Puntuación de relevancia calibrada mediante probabilidad del token true (logprobs).
- Razonamiento interno (thinking mode) activado con enable_thinking=True en la plantilla de chat.
- Generación de texto conversacional y multi-turno, heredada del modelo base GLM-Z1.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingües: no documentadas en la informacion proporcionada.
- Capacidad específica de reranking de tablas disponible en la colección (Eklav-Table-8B), no en esta variante.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial por embedding o BM25, el modelo puntúa cada pasaje candidato frente a la consulta y se reordena por probabilidad de true. Su ventana de 20.000 tokens en el ejemplo permite pasajes largos sin truncar.
- Búsqueda semántica en dominios científicos: los resultados de BRIGHT por dominio (48,5 en Bio, 45,3 en Earth, 43,6 en TheoT) lo hacen adecuado para motores de búsqueda especializados en literatura científica y técnica.
- Filtrado de contexto para asistentes conversacionales: dado un historial de conversación, se evalúa qué pasajes recuperados son realmente relevantes antes de inyectarlos en el prompt, reduciendo ruido y coste de tokens.
- Evaluación de calidad de recuperación: al devolver una probabilidad calibrada, sirve para medir y monitorizar la relevancia de un índice documental en producción.
- Reranking de documentación técnica y código: con 32,7 en StackOverflow y 24,9 en Leet, puede integrarse en asistentes de programación para priorizar fragmentos de documentación y ejemplos de código.
- Reranking de tablas y datos estructurados: la receta Eklav cuenta con una variante específica de tablas (Eklav-Table-8B) que permite cubrir escenarios de consulta sobre tablas en pipelines de análisis.
- Investigación sobre supervisión de CoT: al ser un punto de la ablación principal del paper, sirve como referencia reproducible para estudiar el efecto de la supervisión solo sobre la respuesta.

## Benchmarks y rendimiento

Datos publicados en la model card (paper, Tabla 2). Métrica: nDCG@10 x100 en BRIGHT (12 dominios).

| Modelo | BRIGHT promedio |
|---|---|
| Eklav-Passage-9B (este modelo) | 33,2 |
| Std-SFT-Passage-9B (pareja con CoT estándar) | 30,1 |

Desglose por dominio de Eklav-Passage-9B (nDCG@10 x100):

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT | Avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48,5 | 45,3 | 30,4 | 40,1 | 23,6 | 32,7 | 36,6 | 24,9 | 36,1 | 7,8 | 28,8 | 43,6 | 33,2 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos, más KV cache; en la práctica se recomienda 24 GB o más para secuencias moderadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto contenido.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto limitado; en GPUs de 16 GB requeriría cuantización, no documentada en la informacion disponible.
- Opciones de despliegue: vLLM (el ejemplo oficial usa vLLM con max_model_len=20000 y SamplingParams con logprobs=20); compatible con transformers. Compatibilidad con llama.cpp, Ollama o TGI no documentada en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT avg (nDCG@10 x100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eklav-Passage-9B | 9,4B | No disponible (ejemplo a 20.000) | 33,2 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-9B | 9,4B (GLM-Z1-9B) | No disponible | 30,1 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B | 8B (Qwen3-8B) | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Eklav-Passage-14B | 14B (Qwen3-14B) | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Rendimiento muy bajo en dominios matemáticos de razonamiento: 7,8 en AoPS y 23,6 en Rob, lo que desaconseja su uso como reranker principal en esos dominios sin evaluación previa.
- El modelo está diseñado para reranking pointwise con veredicto true/false; usarlo como generador de texto general no es su propósito y puede degradar la calidad respecto al GLM-Z1-9B original.
- Dependencia de la lectura de logprobs del token final: un servidor de inferencia que no exponga logprobs impide obtener la puntuación calibrada.
- Riesgo de alucinación en el razonamiento interno: el veredicto puede ser incorrecto aunque la cadena think sea plausible; conviene calibrar umbrales sobre datos propios.
- Idiomas soportados no documentados: no hay garantía de rendimiento multilingüe más allá del inglés de los benchmarks.
- Sesgos: no documentados en la informacion proporcionada; hereda los del modelo base GLM-Z1-9B-0414.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales que conviene revisar.
- Modelo con pocas descargas (260) y sin likes: ecosistema de validación externa limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-9B-Reranker
- Paper: https://arxiv.org/abs/2607.25182
- Código y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/zai-org/GLM-Z1-9B-0414
- Eklav-Passage-4B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-4B
- Std-SFT-Passage-4B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-4B
- Eklav-Passage-8B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Std-SFT-Passage-8B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B
- Std-SFT-Passage-9B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-9B
- Eklav-Passage-14B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-14B
- Std-SFT-Passage-14B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-14B
- Eklav-Passage-32B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-32B
- Std-SFT-Passage-32B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-32B
- Eklav-Passage-0.6B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-0.6B
- Std-SFT-Passage-0.6B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-0.6B
- Eklav-Table-8B: https://huggingface.co/AdarshSingh7647/Eklav-Table-8B
- Std-SFT-Table-8B: https://huggingface.co/AdarshSingh7647/Std-SFT-Table-8B
- Naive-SFT-Table-8B: https://huggingface.co/AdarshSingh7647/Naive-SFT-Table-8B
- Eklav-Passage-8B-Hint25 (recomendado en la colección): https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint25
- Eklav-Passage-8B-R1-10k: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-R1-10k
- Eklav-Passage-8B-GPTOSS-10k: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-GPTOSS-10k
