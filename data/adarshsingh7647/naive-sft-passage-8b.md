# AdarshSingh7647/Naive-SFT-Passage-8B

## Resumen

Naive-SFT-Passage-8B es un reranker de pasajes punto a punto construido sobre Qwen3-8B mediante ajuste fino supervisado con LoRA. Lo desarrolla AdarshSingh7647 en el marco del trabajo EKLAV ("Elicited Key CoT Learning via Answer-Only Supervision", arXiv:2607.25182), y corresponde al punto de 0 % de prefijo en el barrido de tamaño de prefijo del paper: el modelo se entrena únicamente con la respuesta final, sin contexto de razonamiento del profesor. Su función es decidir si un pasaje es relevante para una consulta, emitiendo un veredicto booleano.

La relevancia se calcula como la probabilidad del token "true" (o "false") en la posición final de la secuencia. El modelo sigue siendo un modelo de lenguaje generativo de 8.190 millones de parámetros, con la plantilla de chat de Qwen3 y modo de razonamiento activado, pero su uso previsto es la puntuación de pares consulta-pasaje para reordenar resultados de recuperación.

Es relevante como referencia de ablación: permite aislar el efecto del entrenamiento con supervisión de solo respuesta frente a variantes con razonamiento destilado (std-CoT) o con prefijos de razonamiento parcial (Eklav). Su rendimiento medio en BRIGHT (nDCG@10 ×100) es de 33,39, ligeramente por debajo del modelo emparejado Eklav-Passage-8B (34,24).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B, base del modelo) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura max_model_len=20000 y cutoff de entrenamiento de 2500 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 16,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8.190 millones de parámetros. El ajuste se realiza mediante LoRA con rango 32 y alpha 64 aplicado a todas las capas lineales, con tasa de aprendizaje 1e-4 (coseno, 5 % de warmup), batch efectivo de 128, precisión bf16, dos épocas y longitud de corte de 2.500 tokens. El repositorio contiene el modelo fusionado (merged), no los adaptadores.

La innovación metodológica reside en el esquema de supervisión: entrenamiento "answer-only" sin contexto del profesor, es decir, el 0 % del prefijo en el barrido de tamaños de prefijo del paper EKLAV. El modelo aprende a emitir el veredicto directamente, sin que se le proporcione razonamiento intermedio del profesor durante el entrenamiento. En inferencia, el modelo genera su propio razonamiento dentro de etiquetas think y termina con "true" o "false"; la puntuación de relevancia es la probabilidad del token "true" en esa posición final. El contexto del profesor no se utiliza en inferencia.

## Capacidades

- Reranking punto a punto de pasajes: emite un veredicto booleano de relevancia para un par consulta-pasaje.
- Puntuación calibrada mediante logprobs: la probabilidad del token "true" en la posición final sirve como score de relevancia.
- Generación de razonamiento interno con etiquetas think antes del veredicto (modo thinking de Qwen3 activado vía plantilla de chat).
- Reranking de tablas: existe un modelo hermano (Naive-SFT-Table-8B) con la misma receta aplicada a tablas.
- Capacidades heredadas de Qwen3-8B (generación de texto, multilingüismo, tool calling): no documentadas específicamente para este ajuste en la model card.
- Soporte de agentes y multi-step reasoning: no documentado en la información disponible.

## Casos de uso

- Reordenación de resultados en un pipeline RAG: tras una recuperación inicial por BM25 o embeddings, el modelo puntúa cada par consulta-pasaje y reordena por la probabilidad de "true", mejorando la precisión del contexto entregado al generador.
- Búsqueda en dominios científicos y técnicos: los resultados en BRIGHT cubren 12 dominios (biología, ciencias de la tierra, economía, psicología, robótica, StackOverflow, sostenibilidad, LeetCode, Pony, AoPS, TheoQ, TheoT), con mejor rendimiento en Bio (53,06) y Earth (56,26), lo que lo hace adecuado para recuperación especializada.
- Evaluación de calidad de recuperación: servir como juez automático de relevancia en experimentos de retrieval, aprovechando el score continuo por logprobs.
- Filtrado de candidatos en motores de búsqueda internos: descartar pasajes irrelevantes antes de etapas costosas de generación.
- Base para investigación en destilación de razonamiento: al ser el punto de 0 % de prefijo, sirve como referencia de ablación frente a variantes con razonamiento parcial (Hint10, Hint25, Hint75, Hint100) y frente a std-CoT.
- Reranking en pipelines de atención al cliente o documentación: integrar el modelo en vLLM y puntuar fragmentos de documentación frente a consultas de usuario para seleccionar el contexto más relevante.
- Experimentación con LoRA y esquemas de supervisión: la receta reproducible (rango 32, alpha 64, 2 épocas, cutoff 2.500) permite replicar el ajuste sobre otros modelos base de la colección (4B, 9B, 14B, 32B, 0.6B).

## Benchmarks y rendimiento

Resultados publicados en el paper (BRIGHT, nDCG@10 ×100):

| Metrica | Valor |
|---|---|
| BRIGHT media (12 dominios) | 33,39 |
| Eklav-Passage-8B (modelo emparejado) | 34,24 |

Desglose por dominio (nDCG@10 ×100):

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT | Media |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 53,06 | 56,26 | 31,18 | 41,77 | 26,76 | 34,56 | 37,18 | 23,55 | 27,96 | 8,55 | 22,87 | 36,92 | 33,39 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de KV cache; se recomienda un mínimo de 20-24 GB.
- En cuantización de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits: alrededor de 4-5 GB (no se publican GGUF oficiales, requeriría conversión propia).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para bf16 en single-GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado; en RTX 3090 (24 GB) igualmente; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: vLLM (ejemplo oficial en la model card con max_model_len=20000), TGI (tag text-generation-inference), transformers; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Esquema de entrenamiento | BRIGHT medio | Licencia |
|---|---|---|---|---|---|
| Naive-SFT-Passage-8B | Qwen3-8B | 8,19B | Answer-only (0 % prefijo) | 33,39 | Apache 2.0 |
| Eklav-Passage-8B | Qwen3-8B | 8,19B | Eklav (con razonamiento elicitado) | 34,24 | Apache 2.0 |
| Std-SFT-Passage-8B | Qwen3-8B | 8,19B | std-CoT | no disponible | Apache 2.0 |
| Eklav-Passage-8B-Hint25 | Qwen3-8B | 8,19B | Eklav, 25 % prefijo (recomendado) | no disponible | Apache 2.0 |

Los modelos de la colección con otros tamaños (0.6B, 4B, 9B, 14B, 32B) permiten comparar el efecto del tamaño, aunque sus puntuaciones no se detallan en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado en reranking de pasajes; su uso como modelo de chat general no está validado y podría degradarse respecto a Qwen3-8B original.
- Rendimiento muy bajo en dominios de matemáticas y razonamiento formal: AoPS 8,55 y TheoQ 22,87, frente a Bio 53,06; no es adecuado para recuperación en esos dominios.
- El entrenamiento con solo respuesta (sin razonamiento del profesor) puede limitar la calidad del razonamiento interno generado; el paper lo compara precisamente contra variantes con supervisión de CoT.
- Riesgo de alucinación en el veredicto: al ser un clasificador generativo, puede emitir "true" de forma espuria; se recomienda umbralizar sobre la probabilidad del token y no sobre el texto generado.
- Idiomas soportados no documentados; los benchmarks son en inglés (BRIGHT), por lo que el rendimiento en castellano no está evaluado.
- Longitud de contexto efectiva no documentada; el entrenamiento usa corte de 2.500 tokens, por lo que pasajes o consultas más largas pueden degradar el rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones de la licencia de Qwen3-8B; conviene verificar la model card del modelo base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.
- El ejemplo de la model card está truncado en el código de puntuación; conviene consultar el repositorio de GitHub para la implementación completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Naive-SFT-Passage-8B
- Paper EKLAV: https://arxiv.org/abs/2607.25182
- Repositorio de código y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo emparejado Eklav-Passage-8B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Variante std-CoT: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B
- Variante recomendada Hint25: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint25
- Modelo de tablas equivalente: https://huggingface.co/AdarshSingh7647/Naive-SFT-Table-8B
