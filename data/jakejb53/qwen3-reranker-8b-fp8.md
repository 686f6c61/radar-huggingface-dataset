# jakejb53/Qwen3-Reranker-8B-FP8

## Resumen

Qwen3-Reranker-8B-FP8 es una cuantización en FP8 E4M3 del modelo de reranking Qwen3-Reranker-8B, publicada por el usuario jakejb53 en el Hub de Hugging Face. El modelo original pertenece a la familia Qwen3 Embedding de Alibaba (Qwen), disenada especificamente para tareas de embedding y ranking de texto sobre modelos densos de la serie Qwen3.

Se trata de un modelo de 8.188.548.096 parametros (8B) con 36 capas y una ventana de contexto de 32K tokens, orientado a reranking de documentos en pipelines de recuperacion de informacion, busqueda semantica y sistemas RAG. Su valor anadido inmediato es que el backbone del transformer se comprime a FP8 reduciendo la huella de memoria, mientras que `lm_head` se mantiene en BF16 para preservar la precision de la puntuacion de relevancia.

La relevancia actual del checkpoint radica en que permite servir un reranker de 8B con vLLM en modo sequence classification, evitando la generacion autoregresiva de texto y el calculo de logits sobre todo el vocabulario, lo que reduce la latencia y el consumo de VRAM en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (36 capas), adaptado a sequence classification para reranking |
| Parametros totales | 8.188.548.096 (aproximadamente 8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | FP8 E4M3 en el backbone del transformer; `lm_head` en BF16 original |
| Idiomas soportados | 100+ idiomas (incluidos lenguajes de programacion) segun la documentacion de la serie Qwen3 Embedding |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors`), transformado a GGUF y otros formatos derivados no disponible |

## Arquitectura y entrenamiento

El modelo base Qwen3-Reranker-8B es un transformer denso de 36 capas derivado de los modelos fundacionales densos de la serie Qwen3. Para el reranking, el checkpoint original se adapta a la arquitectura `Qwen3ForSequenceClassification`, en la que la puntuacion de relevancia se extrae de los pesos de los tokens "yes" y "no" mediante `classifier_from_token: ["yes", "no"]` e `is_original_qwen3_reranker: true`. De este modo, el modelo no necesita generar texto ni evaluar el vocabulario completo para puntuar pares consulta-documento.

La cuantizacion FP8 ha sido realizada con `llmcompressor`, aplicando FP8 E4M3 unicamente a las capas del backbone y preservando el `lm_head` en BF16 para evitar perdida de precision en la cabeza de clasificacion. El coste de esta decision es un incremento de aproximadamente 590 MiB en el almacenamiento del checkpoint y un mayor pico de memoria durante la carga; en vLLM, tras extraer los pesos de clasificacion, el `lm_head` se descarta, por lo que el sobrecoste en VRAM en regimen estable es despreciable. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO especificas para la variante de reranking en la informacion proporcionada. El modelo original puntua No.1 en la categoria multilingue del leaderboard MTEB (puntuacion 70,58 a 5 de junio de 2025 segun la documentacion de la serie).

## Capacidades

- Reranking de texto: puntua pares consulta-documento para ordenar resultados de busqueda o recuperacion.
- Soporte de instrucciones personalizadas por tarea, idioma o escenario (instruct-aware), con mejoras de entre el 1 % y el 5 % segun la documentacion de la serie.
- Capacidades multilingues sobre mas de 100 idiomas, incluyendo recuperacion entre idiomas y recuperacion de codigo.
- Comprension de textos largos gracias a su ventana de contexto de 32K tokens.
- Integracion con `sentence-transformers` y con vLLM en modo sequence classification.
- No es un modelo de generacion de texto, tool calling ni razonamiento multi-paso; su funcion es la puntuacion de relevancia.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Pipeline RAG en produccion: reordenar los documentos recuperados por un retriever vectorial antes de pasarlos al modelo generador. El reranker puntua cada par consulta-documento y descarta los fragmentos menos relevantes, reduciendo las alucinaciones del generador.
- Busqueda semantica en bases documentales: combinar un indice de embeddings Qwen3 con este reranker para una segunda fase de ordenacion con mayor precision, usando su ventana de 32K para documentos extensos sin troceado agresivo.
- Recuperacion de codigo en entornos de desarrollo: el soporte multilingue incluye lenguajes de programacion, lo que permite reordenar fragmentos de codigo o documentacion tecnica ante consultas de desarrolladores.
- Sistemas de busqueda interna empresarial: puntuar documentos de distintas areas y en distintos idiomas en un unico pipeline gracias al soporte de mas de 100 idiomas y a las instrucciones personalizadas por tarea.
- Filtrado y duplicado semantico en convocatorias o licitaciones: ordenar grandes volumenes de propuestas o anuncios por relevancia respecto a una consulta estructurada, con coste reducido por inferencia en FP8.
- Atencion al cliente con base de conocimiento: priorizar articulos de ayuda antes de que el agente generador construya la respuesta, manteniendo latencia baja gracias a la puntuacion directa sin generacion de texto.
- Construccion de datasets de entrenamiento: usar el reranker para filtrar pares positivos y negativos de alta calidad en tareas de recuperacion o clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion de la serie Qwen3 Embedding menciona que el modelo de embedding de 8B alcanza el puesto No.1 en el leaderboard MTEB multilingue con una puntuacion de 70,58 a 5 de junio de 2025, pero no se han facilitado cifras especificas para la variante reranker en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa aproximadamente 9,4 GB en el repositorio; en regimen de inferencia con vLLM, tras descartar el `lm_head` completo, la huella puede situarse en torno a los 8-9 GB en FP8, mas overhead de activaciones y KV cache para contextos de hasta 32K tokens.
- GPU recomendadas para produccion: H100, A100 80GB, L40S o L4 para despliegues de mayor escala; el modelo en FP8 requiere GPU con soporte de FP8 (Ada Lovelace o Hopper) para aprovechar el formato.
- GPU de consumo: puede caber en tarjetas de 16-24 GB (RTX 4090, RTX 4080) en FP8 si el runtime soporta el formato; en GPU Ampere o anteriores sera necesario de-cuantizar o usar variantes BF16/GGUF, lo que incrementa el requisito de memoria a aproximadamente 16 GB en BF16.
- Opciones de despliegue: vLLM con `--hf_overrides` y `--chat-template qwen3_reranker.jinja` (recomendado por el autor), transformers, sentence-transformers y llama.cpp/Ollama si existe conversion GGUF (no confirmada en la informacion disponible).
- Latencia y throughput: no disponible. La puntuacion directa por sequence classification elimina la generacion autoregresiva y el calculo de logits sobre el vocabulario completo, lo que reduce la latencia frente a una implementacion generativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FP8 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Reranker-8B-FP8 (este) | 8B | 32K | Si | Apache 2.0 | Hugging Face (jakejb53) |
| Qwen3-Reranker-8B (base) | 8B | 32K | No | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-Reranker-4B | 4B | 32K | No | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-Reranker-0.6B | 0.6B | 32K | No | Apache 2.0 | Hugging Face (Qwen) |

El modelo se posiciona como una alternativa cuantizada del reranker de 8B para despliegues con memoria limitada, manteniendo la misma arquitectura, contexto y licencia que la version original. Frente a las variantes de 4B y 0.6B de la misma familia, ofrece mayor capacidad de representacion a cambio de mayor consumo de memoria. No se dispone de informacion sobre benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al tratarse de una cuantizacion FP8, puede haber degradacion de la precision respecto al modelo base en BF16; no existe evaluacion publicada del impacto en la informacion disponible.
- Riesgo de sesgo: como modelo derivado de Qwen3, hereda los sesgos de los datos de entrenamiento del modelo fundacional, no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no es un modelo generativo, por lo que no alucina texto, pero puede ordenar de forma incorrecta documentos ambiguos o fuera de dominio.
- La ventana de contexto de 32K limita el tamano de los pares consulta-documento evaluados conjuntamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. El modelo base original es de Qwen y la cuantizacion es de un tercero, jakejb53; conviene verificar la procedencia y exactitud de la conversion.
- El `lm_head` en BF16 anade aproximadamente 590 MiB de almacenamiento y aumenta el pico de memoria durante la carga; en vLLM se elimina tras la conversion, pero otros runtimes pueden no hacerlo.
- Para el despliegue con vLLM son necesarios `--hf_overrides` y la plantilla `qwen3_reranker.jinja`; sin ellos, el modelo puede interpretarse incorrectamente como generativo.
- El repo tiene un uso muy bajo (82 descargas, 1 like en el momento de la consulta), por lo que conviene validar el checkpoint en un entorno controlado antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jakejb53/Qwen3-Reranker-8B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-8B
- Blog de Qwen3 Embedding: https://qwenlm.github.io/blog/qwen3-embedding/
- Repositorio GitHub de Qwen3-Embedding: https://github.com/QwenLM/Qwen3-Embedding
- Plantilla `qwen3_reranker.jinja`: https://github.com/vllm-project/vllm/blob/main/examples/pooling/score/template/qwen3_reranker.jinja
- Paper referenciado: arXiv:2506.05176 (https://arxiv.org/abs/2506.05176)
