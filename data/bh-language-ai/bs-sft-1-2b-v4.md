# BH-Language-AI/bs-sft-1.2b-v4

## Resumen

bs-sft-1.2b-v4 es un modelo de lenguaje de 1.384.987.392 parámetros (1,234B sin contar embeddings) entrenado desde cero por BH-Language-AI para el bosnio. No es un ajuste fino de un modelo existente: la model card indica explícitamente "from-scratch" sobre un corpus propio, con tokenizer propio (bs-65k, ByteLevel BPE de 65.536 tokens) y una arquitectura custom que requiere `trust_remote_code=True` para cargarse en transformers.

El modelo parte de un preentrenamiento de 20.000 millones de tokens (305.175 pasos, 97,9 horas sobre 8×L40S, val_bpb final 0,9323) seguido de una fase SFT de 141 pasos y 9,3 millones de tokens (una época, lr 1,5e-5, val_bpb 0,7899). La versión v4 se publica junto con una corrección de mediciones: los resultados anteriores (50,52) se retiraron por no ser reproducibles desde los pesos publicados, y los nuevos se han vuelto a medir con presupuesto de generación de 128 tokens y ficheros de predicción por ítem.

Su relevancia es doble. Por un lado, es uno de los pocos modelos de 1,2B entrenados íntegramente para una lengua eslava del sur con pocos recursos; por otro, la model card documenta con inusual franqueza los fallos (corpus 93 % ekavica, tareas de reading rotas, divergencia entre runtimes) y publica predicciones verificables, lo que lo convierte en un caso de estudio útil tanto para quien evalúe modelos de bajos recursos como para quien diseñe benchmarks lingüísticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only custom (17 capas, d_model 2304, 18 cabezas, ff 6144, seq 1024, tied embeddings), requiere `trust_remote_code=True` |
| Parámetros totales | 1.384.987.392 (1,234B sin embedding) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | GGUF f16, Q8_0, Q4_K_M publicados y medidos; safetensors en bfloat16 |
| Idiomas soportados | bosnio (bs); el corpus es 93 % ekavica, por lo que rinde mejor en serbio que en bosnio estándar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,8 GB) y GGUF (f16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 17 capas con dimensión de modelo 2304, 18 cabezas de atención, feed-forward de 6144 y embeddings atados (tied embeddings), con una longitud de secuencia de 1024 tokens. El tokenizer es propio: bs-65k, un ByteLevel BPE de 65.536 entradas. El preentrenamiento consumió 20.000 millones de tokens en 305.175 pasos (97,9 horas en 8×L40S), con un val_bpb final de 0,9323. Sobre esa base se aplicó un SFT de una época con 9,3 millones de tokens, 141 pasos y learning rate 1,5e-5, que bajó el val_bpb a 0,7899.

La model card no detalla la composición exacta del dataset más allá de indicar que el corpus es un 93 % ekavica (variante serbia) frente a ijekavica (variante bosnia/croata), con una ratio medida de 0,14 sobre 20.000 párrafos. No se documenta RLHF ni DPO, solo SFT supervisado. La innovación técnica destacable no está en la arquitectura sino en la metodología de evaluación: el autor publica predicciones por ítem para cada configuración de runtime y cuantización, y documenta que la diferencia entre transformers (60,39) y GGUF f16 (58,65) no proviene de la cuantización ni de la precisión (torch fp32 y fp16 dan 300/300 predicciones idénticas; f16 y Q8_0 coinciden al 96 %), sino de la acumulación de atención y rope entre ggml y torch, que en tareas de coincidencia estricta como tool_call invierte aproximadamente el 20 % de los ítems.

## Capacidades

- Generación de texto en bosnio y, por composición del corpus, en serbio ekavico.
- Clasificación de texto: 79,80 en BosnianBench v3, la segunda tarea con mejor resultado tras tool_call.
- Tool calling / function calling: 74,00 con transformers y 128 tokens, aunque el autor advierte que el resultado refleja la abundancia de ejemplos de ese formato en el mix SFT y no garantiza generalización.
- Normalización de variantes lingüísticas: la tarea ijekavica alcanza 88,75 con presupuesto completo de generación.
- Manejo de diacríticos bosnios (č, ć, š, ž, đ): 70,86.
- Razonamiento de sentido común por tema (topic_sib200): 76,47.
- Comprensión lectora: capacidad muy limitada; el propio autor la señala como el punto más débil (ver limitaciones).
- No dispone de visión, audio ni modo thinking documentado.

## Casos de uso

- Clasificación de textos breves en bosnio: con 79,80 en la tarea de classification del benchmark propio, el modelo es adecuado para etiquetar tickets, reseñas o noticias en un pipeline de moderación o enrutado, ejecutándose en una sola GPU de consumo.
- Normalización y corrección de variantes: la puntuación de 88,75 en ijekavica sugiere uso para reescritura o armonización de textos entre variantes del serbocroata, siempre con revisión humana dado el sesgo ekavico del corpus.
- Restauración de diacríticos: con 70,86 en la tarea específica, puede emplearse como paso de postprocesado en digitalización de textos bosnios que hayan perdido č, ć, š, ž o đ.
- Enrutado con function calling en asistentes locales: el formato de tool_call está bien representado en el SFT (74,00), lo que permite usarlo como clasificador de intenciones que emite llamadas estructuradas en un agente pequeño, con la cautela de que la generalización fuera de ese formato no está demostrada.
- Clasificación temática (topic_sib200, 76,47): etiquetado de documentos por tema en corpus periodísticos o académicos bosnios donde no se dispone de un modelo mayor desplegable.
- Investigación sobre modelos de bajos recursos: al publicar pesos, tokenizer, predicciones por ítem y curvas de entrenamiento, sirve como baseline reproducible para estudiar el efecto del desbalance de variantes lingüísticas en modelos pequeños.
- Despliegue en entornos con hardware limitado: con 1,2B parámetros y GGUF Q4_K_M, cabe en GPU de consumo y en CPU vía llama.cpp u Ollama, útil para prototipos offline en bosnio.

## Benchmarks y rendimiento

Resultados en BosnianBench v3 (2.704 ítems, decodificación greedy, 128 tokens de presupuesto):

| Modelo / runtime | Overall | tool_call | classification | ijekavica | reading | topic_sib200 | diacritics |
|---|---|---|---|---|---|---|---|
| bs-sft-1.2b-v4, transformers | 60,39 | 74,00 | 79,80 | 88,75 | 0,83 | 76,47 | 70,86 |
| bs-sft-1.2b-v4, GGUF f16 | 58,65 | 63,00 | 79,20 | 88,25 | 0,83 | 76,96 | 69,43 |
| bs-sft-1.2b-v4, GGUF Q8_0 | 58,58 | 62,33 | 78,60 | 88,75 | 0,83 | 76,47 | 69,71 |
| bs-sft-1.2b-v4, GGUF Q4_K_M | 57,10 | 59,67 | 73,60 | 88,50 | 0,50 | 76,47 | 69,14 |
| bs-sft-375m-v4, transformers | 48,32 | 53,70 | 89,60 | 74,80 | 0,40 | 77,00 | 34,10 |
| bs-base-1.2b-t20b, sin SFT | 3,89 | 0,00 | 14,00 | 8,00 | 0,20 | 0,00 | 0,30 |

Resultados en BosnianBench v3.1 para la tarea de comprensión lectora (reconstruida el 10.12.2026):

| Medición (v3.1) | Este modelo (1.2B SFT) | Referencia (DeepSeek) | Azar / baseline |
|---|---|---|---|
| reading_mc (592 ítems, 4 opciones) | 2,20 % | 84,97 % | azar 25,00 % |
| reading cloze EM (600 ítems) | 0,67 % | 0,00 % | baseline 8,83 % |

El autor documenta que el modelo falla en reading_mc no por falta de comprensión sino por no producir el formato exigido (la letra A–D); el modelo de 375M obtiene 3,72 % y la base 18,07 %. La tarea cloze se publica como resultado negativo porque ni siquiera el modelo de referencia logra coincidencia exacta.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 1,234B parámetros ocupan aproximadamente 2,5-2,8 GB de pesos; en GGUF Q4_K_M, alrededor de 0,8-1 GB. Con caché KV para 1024 tokens de contexto el consumo adicional es reducido.
- GPU recomendadas: cualquier GPU con 4 GB o más para bfloat16 (RTX 3060, RTX 4060, T4). Para mayor throughput, L40S o A100, que es el hardware de referencia del entrenamiento.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y GPUs de portátil con 6-8 GB sin problema, incluso en f16.
- Opciones de despliegue: transformers con `trust_remote_code=True` (runtime de referencia de los benchmarks), llama.cpp y Ollama mediante los GGUF publicados (f16, Q8_0, Q4_K_M). vLLM y TGI no están documentados para esta arquitectura custom.
- Latencia y throughput: no disponibles. La model card solo aporta tiempos de entrenamiento (97,9 h en 8×L40S para el preentrenamiento).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall BosnianBench v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-sft-1.2b-v4 | 1,384B | 1024 | 60,39 (transformers) | Apache 2.0 | safetensors + GGUF |
| bs-sft-375m-v4 | no disponible (375M por nombre) | no disponible | 48,32 | no disponible | no disponible |
| bs-base-1.2b-t20b (sin SFT) | 1,234B | 1024 | 3,89 | no disponible | no disponible |

Los dos modelos comparables son del mismo autor y familia, por lo que la comparación mide el efecto del tamaño y del SFT dentro del mismo proyecto, no frente a alternativas externas. La model card no ofrece comparación con modelos multilingües de tamaño similar (por ejemplo, variantes pequeñas de Qwen o Gemma) y advierte que su benchmark no es limpio para modelos de terceros porque usa su propio tokenizer y su propio mix SFT.

## Limitaciones y advertencias

- El corpus es un 93 % ekavica: el modelo habla mejor serbio que bosnio estándar. La ratio medida sobre 20.000 párrafos es 0,14 de ijekavica frente a ekavica.
- El modelo base sin SFT no sigue instrucciones (3,89 overall, 0,00 en tool_call): la versión utilizable es esta variante SFT.
- La comprensión lectora es prácticamente nula: 2,20 % en reading_mc (por debajo del azar del 25 %) y 0,67 % en cloze. El autor atribuye el fallo al formato de salida, no solo a la capacidad, pero el resultado práctico es el mismo.
- El buen resultado en tool_call (74,00) puede deberse a la sobrerrepresentación de ese formato en el mix SFT y no generalizar a esquemas de herramientas distintos de los vistos en entrenamiento.
- Divergencia entre runtimes: GGUF y transformers difieren en aproximadamente el 10 % de los ítems con los mismos pesos, por acumulación de atención y rope en ggml frente a torch. Los números deben citarse por runtime.
- El benchmark propio no es válido para comparar con modelos de terceros: usa tokenizer y mix SFT del autor.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no documenta evaluación de sesgos sociales ni de seguridad; el desbalance ekavica/ijekavica es en sí un sesgo lingüístico relevante para producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks de factualidad en la información disponible.
- La carga requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor; conviene auditar ese código antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v4
- Dataset de evaluación BosnianBench (predicciones por ítem, v31/): https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval
- Predicciones transformers 128 tokens: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-hf128.jsonl
- Predicciones GGUF f16: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-gguf-f16.jsonl
- Predicciones GGUF Q8_0: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-gguf-q8.jsonl
- Predicciones GGUF Q4_K_M: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-gguf-q4km.jsonl
