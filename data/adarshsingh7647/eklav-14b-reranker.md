# AdarshSingh7647/Eklav-14B-Reranker

## Resumen

Eklav-14B-Reranker (publicado en la model card como Eklav-Passage-14B) es un modelo de reranking pointwise de pasajes construido sobre Qwen3-14B. Lo desarrolla AdarshSingh7647 y se entrena con el método Eklav, descrito en el artículo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). El modelo resuelve el problema de la segunda fase de recuperación de información: dado un par consulta-pasaje, emite un veredicto booleano de relevancia cuya probabilidad se usa como score de ordenación.

La innovación central es el esquema de supervisión. En lugar de entrenar con cadenas de razonamiento completas (std-CoT) o sin razonamiento (naive-SFT), el prompt incluye la primera mitad del razonamiento de un modelo profesor con las frases de veredicto eliminadas, y la pérdida se calcula únicamente sobre el token final true/false. Según el artículo, esto supera al entrenamiento estándar con CoT en el benchmark BRIGHT: 34,7 frente a 32,5 de nDCG@10×100 en promedio sobre 12 dominios.

El modelo tiene 14.768.307.200 parámetros, se distribuye en safetensors con licencia Apache 2.0 y está pensado para despliegue con vLLM. Su relevancia actual radica en que ofrece calidad de reranking de dominio científico y técnico con un tamaño que cabe en una sola GPU de 80 GB, y en que el recetario Eklav se publica junto con una familia completa de modelos (0.6B, 4B, 8B, 9B, 14B, 32B) y ablaciones, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) con LoRA fusionado |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso configura max_model_len=20000) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bf16 en el repo) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B, un transformer decoder-only denso, y se ajusta mediante LoRA con rango 32 y alpha 64 aplicado a todas las capas lineales, tasa de aprendizaje 1e-4 con scheduler coseno y 5% de warmup, batch efectivo de 128, precisión bf16, dos épocas y un corte de 2.500 tokens. El repositorio contiene el modelo ya fusionado (merged), no los adaptadores LoRA por separado.

El entrenamiento sigue la receta Eklav con filtrado al 50% del prefijo: el prompt incorpora la primera mitad del razonamiento del profesor con las oraciones de veredicto eliminadas, y la función de pérdida se aplica solo sobre el token final de veredicto (true o false). En inferencia no se usa el contexto del profesor; el modelo genera su propio razonamiento dentro de etiquetas think y termina con el veredicto. El score de relevancia es la probabilidad del token true en esa posición final. El mismo recetario se aplicó de forma homogénea a todos los tamaños de la colección (Qwen3-0.6B, 4B, 8B, 14B, 32B y GLM-Z1-9B), lo que permite comparaciones controladas entre escalas.

## Capacidades

- Reranking pointwise de pasajes: emite un veredicto de relevancia binario por par consulta-pasaje, convertible en score continuo mediante la probabilidad del token true.
- Razonamiento explícito previo al veredicto, generado dentro de etiquetas think.
- Recuperación en dominios científicos y técnicos: el benchmark BRIGHT cubre biología, ciencias de la Tierra, economía, psicología, robótica, StackOverflow, sostenibilidad, LeetCode, Pony, AoPS, TheoremQA y Theorems.
- Generación de texto conversacional heredada de Qwen3-14B, aunque el ajuste está orientado a la tarea de reranking.
- Soporte de plantilla de chat con enable_thinking, integrable con el tokenizer de Qwen3.
- Compatibilidad con text-generation-inference y endpoints compatibles según los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Reranking en pipelines RAG técnicos: tras una recuperación densa inicial, el modelo reordena los candidatos con un score calibrado de true/false. Su rendimiento en StackOverflow (33,7) y LeetCode (24,7) lo hace adecuado para asistentes de documentación de software.
- Búsqueda científica y académica: con 50,6 en biología, 50,0 en ciencias de la Tierra y 44,7 en Theorems, es útil para motores de búsqueda sobre literatura científica donde los embeddings genéricos fallan en vocabulario especializado.
- Filtrado de contexto antes de generación: al puntuar cada pasaje recuperado, permite recortar el contexto que se envía al modelo generador, reduciendo coste y alucinaciones por contexto irrelevante.
- Evaluación de calidad de recuperación: el score continuo sirve para monitorizar y comparar indexadores o modelos de embedding en producción sin anotación humana.
- Atención al cliente con base de conocimiento: el modelo decide si un fragmento de la documentación interna responde a la consulta del usuario antes de que el generador lo use, con veredicto interpretable.
- Búsqueda jurídica o normativa: el razonamiento previo al veredicto permite auditar por qué un pasaje se considera relevante, algo útil en dominios con requisitos de trazabilidad.
- Routing de consultas: el score de relevancia puede alimentar un umbral que derive consultas sin respuesta en la base de conocimiento a un flujo alternativo.

## Benchmarks y rendimiento

Resultados publicados en el artículo para BRIGHT (nDCG@10×100):

| Metrica | Eklav-Passage-14B | Std-SFT-Passage-14B |
|---|---|---|
| BRIGHT promedio (12 dominios) | 34,7 | 32,5 |

Desglose por dominio de Eklav-Passage-14B (nDCG@10×100):

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 50,6 | 50,0 | 32,7 | 42,4 | 27,4 | 33,7 | 35,5 | 24,7 | 36,1 | 9,7 | 28,3 | 44,7 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este modelo.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 29,5 GB solo para pesos, más overhead de KV cache; en la práctica requiere una GPU de 40-48 GB o superior para contextos largos.
- VRAM con cuantización de 8 bits: en torno a 15-16 GB de pesos; con 4 bits, en torno a 8-9 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados por el autor.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB. En consumer, una RTX 4090 de 24 GB solo es viable con cuantización de 8 o 4 bits y contextos moderados.
- Despliegue: el autor proporciona ejemplo con vLLM (max_model_len=20000, SamplingParams con temperature=0, max_tokens=4096 y logprobs=20 para extraer la probabilidad del token de veredicto). También es compatible con text-generation-inference según los tags; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada. El coste por par es alto en comparación con rerankers cross-encoder pequeños, porque el modelo genera razonamiento completo antes del veredicto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT promedio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eklav-Passage-14B | 14,8B | no disponible | 34,7 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-14B | 14,8B | no disponible | 32,5 | Apache 2.0 | Hugging Face |
| Eklav-Passage-32B | no disponible | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B | no disponible | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparación directa más fiable es con Std-SFT-Passage-14B, entrenado sobre la misma base con cadenas de razonamiento estándar: Eklav gana 2,2 puntos de promedio en BRIGHT. No se dispone de datos de rerankers comerciales (Cohere Rerank, Voyage rerank) en la información proporcionada para establecer comparaciones cruzadas.

## Limitaciones y advertencias

- El rendimiento cae notablemente en dominios matemáticos: AoPS obtiene 9,7 y LeetCode 24,7, muy por debajo de los dominios científicos. No es adecuado como reranker principal en matemáticas competitivas o código sin una evaluación previa.
- El modelo genera razonamiento completo antes del veredicto, lo que encarece la inferencia frente a cross-encoders ligeros; en producción conviene limitar max_tokens y medir el coste por consulta.
- La extracción del score depende de la posición del token de veredicto y de las secuencias de parada; un cambio en la plantilla de chat o en el tokenizer puede degradar la calibración.
- Riesgo de alucinación en el razonamiento intermedio: el texto generado dentro de las etiquetas think no está supervisado directamente y no debe presentarse al usuario como justificación fiable.
- No se documentan idiomas soportados; el entrenamiento se describe sobre BRIGHT, mayoritariamente en inglés, por lo que el rendimiento en castellano no está validado.
- No se han publicado evaluaciones de sesgo ni de robustez adversarial en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-14B tiene sus propios términos que conviene revisar.
- El identificador del repositorio (Eklav-14B-Reranker) difiere del nombre usado en la model card (Eklav-Passage-14B), lo que puede causar confusión en referencias cruzadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-14B-Reranker
- Artículo: https://arxiv.org/abs/2607.25182
- Código y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Modelo pareado Std-SFT-Passage-14B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-14B
- Eklav-Passage-32B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-32B
- Eklav-Passage-8B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Eklav-Passage-4B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-4B
- Eklav-Passage-0.6B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-0.6B
- Eklav-Table-8B: https://huggingface.co/AdarshSingh7647/Eklav-Table-8B
