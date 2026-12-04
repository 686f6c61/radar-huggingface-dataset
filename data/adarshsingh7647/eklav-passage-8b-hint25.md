# AdarshSingh7647/Eklav-Passage-8B-Hint25

## Resumen

Eklav-Passage-8B-Hint25 es un modelo de reranking de pasajes (pointwise reranker) construido a partir de Qwen3-8B y entrenado con el metodo Eklav descrito en el articulo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). Lo desarrolla AdarshSingh7647 y se publica bajo licencia Apache 2.0. El modelo resuelve el problema de determinar si un pasaje es relevante para una consulta, emitiendo razonamiento interno y una decision final binaria ("true" o "false") cuya probabilidad se usa como puntuacion de relevancia.

La particularidad de esta variante, Hint25, es que durante el entrenamiento se usa el primer 25% de la traza filtrada como pista del lado del prompt, en lugar del 50% de la version principal. Segun el autor, esta configuracion es la recomendada por el articulo y obtiene los mejores resultados tanto en BRIGHT (35,50 de nDCG@10 x100) como en las siete colecciones BEIR reservadas (49,89 de media). El modelo base es Qwen3-8B, con 8.190.735.360 parametros totales y pesos en safetensors (repo de 16,4 GB).

Es relevante ahora porque demuestra que el ajuste fino con supervision sobre la respuesta final, combinado con pistas parciales de la cadena de pensamiento, mejora el reranking respecto al chain-of-thought estandar (std-CoT) sin necesidad de usar el contexto del profesor en inferencia. El modelo esta pensado para integrarse en pipelines de recuperacion de dos etapas (retrieval + reranking) en sistemas RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso configura max_model_len=20000) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8B parametros, y se ajusta mediante LoRA con rango 32 y alpha 64 aplicado a todas las capas lineales. El entrenamiento usa learning rate 1e-4 con scheduler coseno y 5% de warmup, batch efectivo de 128, precision bf16, dos epocas y un corte de 2.500 tokens. El repositorio contiene el modelo fusionado (merged), listo para inferencia con transformers o vLLM.

La innovacion del metodo Eklav consiste en entrenar con supervision unicamente sobre la respuesta final, usando como pista (hint) una porcion de la traza de razonamiento del profesor en el lado del prompt. En esta variante Hint25 esa porcion es el primer 25% de la traza filtrada. En inferencia no se usa el contexto del profesor: el modelo genera su propio razonamiento entre etiquetas think y termina con "true" o "false". El autor incluye una comparacion con std-CoT (chain-of-thought estandar) y con un barrido de tamanos de prefijo (10%, 25%, 50%, 75%, 100%), siendo 25% el punto optimo reportado.

## Capacidades

- Reranking pointwise de pasajes: dada una consulta y un pasaje, genera razonamiento y emite "true" o "false"; la probabilidad del token "true" se usa como puntuacion de relevancia.
- Razonamiento interno (thinking mode) activable mediante el parametro enable_thinking del chat template de Qwen3.
- Generacion de texto conversacional heredada del modelo base Qwen3-8B.
- Soporte de chat template con roles system y user.
- Compatible con text-generation-inference y endpoints compatibles (segun los tags del repositorio).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con un retriever vectorial o BM25, el modelo reordena los pasajes candidatos puntuando cada uno con la probabilidad de "true"; su razonamiento interno ayuda en consultas ambiguas.
- Busqueda documental en dominios cientificos: el modelo obtiene 35,50 de nDCG@10 en BRIGHT, un benchmark de 12 dominios tecnicos, por lo que es adecuado para recuperacion en dominios especializados como biologia, matematicas o derecho.
- Filtrado de resultados en motores de busqueda internos: puede integrarse como segunda etapa para descartar pasajes irrelevantes antes de pasarlos al generador de respuestas.
- Evaluacion de relevancia en conjuntos BEIR: los resultados reportados en siete colecciones BEIR (TREC-COVID, Touché-2020, NFCorpus, SciFact, FiQA-2018, DBPedia, SCIDOCS) lo hacen util para experimentos de recuperacion sin reentrenamiento.
- Atencion al cliente con base de conocimiento: al puntuar pasajes de documentacion frente a la consulta del usuario, permite seleccionar los fragmentos mas relevantes antes de que un LLM genere la respuesta.
- Investigacion en recuperacion de informacion: sirve como punto de comparacion frente a std-CoT y otras variantes del metodo Eklav, con modelos hermanos de 0,6B a 32B disponibles en la misma coleccion.
- Moderacion o curaduria de contenido: la puntuacion de relevancia binaria puede adaptarse para decidir si un fragmento cumple criterios definidos en la consulta.

## Benchmarks y rendimiento

Resultados reportados en la model card (paper):

| Metrica | Valor |
|---|---|
| BRIGHT media nDCG@10 x100 (12 dominios) | 35,50 |
| Eklav principal (Qwen3-8B, prefijo 50%) | 34,24 |
| std-CoT (Qwen3-8B) | 31,51 |

Colecciones BEIR reservadas, sin reentrenamiento (tabla 24 del paper):

| TREC-COVID | Touché-2020 | NFCorpus | SciFact | FiQA-2018 | DBPedia | SCIDOCS | Media |
|---|---|---|---|---|---|---|---|
| 89,98 | 31,6 | 37,75 | 79,01 | 43,26 | 47,59 | 20,06 | 49,89 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16,4 GB solo para pesos, mas memoria para el contexto (hasta 20.000 tokens en el ejemplo de uso); se recomienda al menos 24 GB para margen.
- GPU recomendadas: A100 (40/80 GB), H100, L40S; en consumer, RTX 4090 (24 GB) puede ejecutar el modelo en bf16 con contexto moderado.
- Cuantizacion: no se publican pesos GGUF en el repositorio; habria que generarlos a partir del modelo fusionado para ejecutarlo en GPUs con menos VRAM.
- Opciones de despliegue: vLLM (usado en el ejemplo oficial con logprobs y stop tokens), transformers, text-generation-inference (segun tags). llama.cpp u Ollama requeririan conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste por consulta depende del numero de pasajes a puntuar y de los max_tokens de razonamiento (4096 en el ejemplo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT (nDCG@10 x100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eklav-Passage-8B-Hint25 | 8,19B | no disponible | 35,50 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B (prefijo 50%) | 8,19B | no disponible | 34,24 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-8B | 8,19B | no disponible | no disponible (std-CoT Qwen3-8B: 31,51) | Apache 2.0 | Hugging Face |
| Eklav-Passage-14B | 14B (aprox.) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Eklav-Passage-32B | 32B (aprox.) | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado en reranking: fuera de esa tarea su calidad como generador de texto no esta evaluada y puede degradarse respecto a Qwen3-8B original.
- El razonamiento interno consume tokens (hasta 4096 en el ejemplo); en produccion conviene limitar max_tokens y usar stop tokens exactos para evitar latencia y coste excesivos.
- La puntuacion depende de la probabilidad del token "true" en la ultima posicion; cambios en el chat template o en el tokenizador pueden alterar los resultados.
- Riesgo de alucinacion en el razonamiento interno: el texto entre etiquetas think no debe tratarse como explicacion fiable, solo la decision final.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Idiomas soportados no documentados; el rendimiento multilingue es incierto.
- Longitud de contexto oficial no documentada; el ejemplo usa max_model_len=20000, pero no se garantiza un rendimiento optimo mas alla de ese valor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema limitado y poca validacion independiente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B y del paper asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint25
- Paper: https://arxiv.org/abs/2607.25182
- Codigo y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante principal: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Variante Hint10: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint10
- Variante Hint75: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint75
- Variante Hint100: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint100
- Std-SFT-Passage-8B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B
- Eklav-Table-8B: https://huggingface.co/AdarshSingh7647/Eklav-Table-8B
