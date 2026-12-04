# AdarshSingh7647/Eklav-8B-Reranker

## Resumen

Eklav-8B-Reranker (publicado en la model card como Eklav-Passage-8B) es un reranker pointwise de pasajes construido sobre Qwen3-8B. Lo desarrolla AdarshSingh7647 y se entrena con el método Eklav, descrito en el artículo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). El modelo recibe una consulta y un pasaje, genera un razonamiento dentro de etiquetas think y emite un veredicto final `true` o `false`; la puntuación de relevancia es la probabilidad del token `true`.

La innovación del método consiste en incluir en el prompt la primera mitad del razonamiento de un modelo profesor, eliminando las frases de veredicto, y calcular la pérdida únicamente sobre el veredicto final. En inferencia no se usa el contexto del profesor. Según el artículo, esta receta supera al entrenamiento estándar con cadena de pensamiento (std-CoT) sobre el mismo modelo base: 34,24 frente a 31,51 de nDCG@10 medio en BRIGHT.

El modelo es relevante porque demuestra que se puede mejorar el reranking de razonamiento con supervisión selectiva en lugar de imitar cadenas de pensamiento completas, y porque se publica con licencia Apache 2.0 y un ecosistema amplio de ablaciones (tamaños de prefijo, profesores alternativos, controles de longitud y colocación) que facilitan la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B), ajuste LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 20.000 tokens en el ejemplo de uso con vLLM; contexto nativo de Qwen3-8B no especificado en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 16,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de 8.190 millones de parámetros, y se ajusta con LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales, con tasa de aprendizaje 1e-4 (coseno, 5 % de calentamiento), batch efectivo de 128, precisión bf16, dos épocas y truncado a 2.500 tokens. El repositorio contiene el modelo fusionado, listo para inferencia con transformers o vLLM.

La receta Eklav introduce en el prompt la primera mitad del razonamiento de un profesor (50 % de prefijo filtrado en el modelo principal), elimina las frases de veredicto y calcula la pérdida solo sobre el token final `true`/`false`. El artículo incluye ablaciones con prefijos del 10 %, 25 %, 75 % y 100 %, controles de longitud y colocación, y profesores alternativos (DeepSeek-R1 y gpt-oss-120b con 10.000 filas). No se detalla en la información disponible la composición exacta del dataset de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reranking pointwise de pasajes: puntúa la relevancia consulta-pasaje mediante la probabilidad del token `true` tras un razonamiento interno.
- Razonamiento explícito en etiquetas think antes del veredicto, activable con `enable_thinking=True` en la plantilla de chat.
- Generación de texto conversacional heredada de Qwen3-8B, aunque el ajuste está orientado a la tarea de reranking.
- Soporte de plantilla de chat con roles system/user mediante `apply_chat_template`.
- Integración con vLLM y text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con un retriever bi-encoder, el modelo reordena los candidatos calculando la probabilidad de `true` para cada par consulta-pasaje, mejorando la precisión del contexto que se envía al generador.
- Búsqueda científica y técnica: los resultados en BRIGHT (bio 50,0; earth 49,25; theo 40,95 en nDCG@10) lo hacen adecuado para dominios especializados donde los retrievers densos genéricos fallan.
- Filtrado de documentos en atención al cliente: con ventana de hasta 20.000 tokens puede evaluar pasajes largos de manuales o FAQs y descartar los irrelevantes antes de la respuesta.
- Evaluación de calidad de datasets de recuperación: sirve para puntuar pares consulta-documento y detectar etiquetas ruidosas en corpus de entrenamiento.
- Reranking en dominios biomédicos y de salud: el rendimiento en BEIR (TREC-COVID 86,5; NFCorpus 36,14) permite su uso en búsqueda de literatura, con validación adicional en el dominio concreto.
- Búsqueda empresarial interna: reordenación de resultados sobre colecciones como FiQA-2018 (41,05) o DBPedia (44,85) en escenarios financieros y enciclopédicos.
- Investigación sobre supervisión de cadenas de pensamiento: el ecosistema de ablaciones (Hint10/25/75/100, profesores alternativos) permite reproducir experimentos sobre destilación de razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (artículo arXiv:2607.25182).

| Benchmark | Metrica | Eklav-8B-Reranker | Std-SFT-Passage-8B |
|---|---|---|---|
| BRIGHT (media 12 dominios) | nDCG@10 x100 | 34,24 | 31,51 |

Desglose por dominio en BRIGHT (nDCG@10 x100): Bio 50,0; Earth 49,25; Econ 30,88; Psych 42,42; Rob 27,87; StackOverflow 32,41; Sus 35,59; Leet 25,7; Pony 37,6; AoPS 9,7; TheoQ 28,46; TheoT 40,95.

Colecciones BEIR retenidas, sin reentrenamiento (tabla 24 del artículo):

| Coleccion | nDCG@10 |
|---|---|
| TREC-COVID | 86,5 |
| Touché-2020 | 29,82 |
| NFCorpus | 36,14 |
| SciFact | 73,82 |
| FiQA-2018 | 41,05 |
| DBPedia | 44,85 |
| SCIDOCS | 18,0 |
| Media | 47,17 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos, más caché KV; se recomienda al menos 24 GB para secuencias largas.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto moderado.
- Cuantización a 8 bits o 4 bits permitiría ejecución en GPUs de 16 GB o menos, aunque no se publican pesos GGUF en el repositorio.
- Despliegue: vLLM (ejemplo oficial con `max_model_len=20000`), text-generation-inference; llama.cpp y Ollama requerirían conversión propia a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un reranker pointwise, el coste escala linealmente con el número de pasajes a puntuar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT (nDCG@10 x100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eklav-8B-Reranker | 8,19 B | hasta 20.000 en uso | 34,24 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-8B | 8,19 B | no disponible | 31,51 | Apache 2.0 | Hugging Face |
| Eklav-Passage-14B | no disponible | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Eklav-Passage-4B | no disponible | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |

Las variantes 4B, 9B, 14B y 32B del mismo autor permiten escalar según presupuesto de hardware; los resultados comparativos de esas variantes no se detallan en la información disponible.

## Limitaciones y advertencias

- El rendimiento es muy desigual por dominio: AoPS (9,7) y SCIDOCS (18,0) están muy por debajo de la media, por lo que no es adecuado sin validación en dominios matemáticos o de citas científicas.
- Es un reranker pointwise: no está diseñado para generación abierta ni para tareas conversacionales generales, pese a heredar la arquitectura de Qwen3-8B.
- El uso requiere respetar la plantilla de chat y activar el modo thinking; un prompt distinto puede degradar la calibración de la probabilidad de `true`.
- Riesgo de alucinación en el razonamiento interno: el veredicto se basa en la probabilidad del token final, pero el texto intermedio puede contener afirmaciones incorrectas que no afectan directamente a la puntuación.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Idiomas: no se especifica qué lenguas están cubiertas; el entrenamiento parece centrado en inglés (BRIGHT y BEIR son en inglés).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y citar el artículo.
- No hay pesos cuantizados publicados, lo que limita el despliegue en hardware modesto sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-8B-Reranker
- Artículo: https://arxiv.org/abs/2607.25182
- Código y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante recomendada con prefijo del 25 %: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint25
- Baseline estándar: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B
- Colección completa: https://huggingface.co/AdarshSingh7647/Eklav-Passage-4B, https://huggingface.co/AdarshSingh7647/Eklav-Passage-9B, https://huggingface.co/AdarshSingh7647/Eklav-Passage-14B, https://huggingface.co/AdarshSingh7647/Eklav-Passage-32B, https://huggingface.co/AdarshSingh7647/Eklav-Passage-0.6B
