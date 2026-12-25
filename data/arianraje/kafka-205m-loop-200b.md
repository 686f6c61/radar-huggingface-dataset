# arianraje/kafka-205m-loop-200b

## Resumen

`arianraje/kafka-205m-loop-200b` es un checkpoint de entrenamiento resumible y ramificable de un transformer con bucles ("looped transformer") de 205 millones de parametros no de embedding (254,8 M totales, 446,8 M segun la ficha de arquitectura ArchConv-400M). Lo publica el usuario `arianraje` bajo licencia Apache 2.0, con fecha de creacion del 25 de diciembre de 2026 y sin descargas ni likes registrados en el momento de la consulta.

El modelo corresponde al run `kafka-205m-loop-fork200B-to-220B-ramp5B`, una bifurcacion ("fork") de un entrenamiento previo que retoma desde los 200.000 millones de tokens vistos y prolonga el preentrenamiento hasta 220.000 millones, con una rampa de learning rate de 5.000 millones de tokens y un scheduler WSD (warmup-stable-decay). La arquitectura se describe como `ArchConv-400M`: 24 capas divididas en tres bloques de 8 (`8+8+8`), dimension de modelo `d=1024` y atencion GQA "Wide-Q" con 16 cabezas de consulta y 8 de clave/valor.

Su interes practico no esta en un rendimiento brillante ni en benchmarks, sino en el formato de publicacion: incluye estado completo de reanudacion (pesos maestros FP32, momentos AdamW FP32, `step`, `tokens_seen` exactos y estados RNG por rango), manifiestos deterministicos del dataset y pesos BF16 portables, lo que permite reanudar o ramificar el entrenamiento en otro cluster. No hay datos de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), 24 capas en tres bloques de 8 (`8+8+8`), `d=1024`, GQA Wide-Q 16Q/8KV (`head_dim=128`), SwiGLU `3328`, Peri-LN + QK-Norm compartida por cabeza, RoPE `theta=500k` |
| Parametros totales | 254.857.216 (ficha del run: 205 M no de embedding); la ficha de arquitectura cita 446,8 M totales y 396,5 M no de embedding para `ArchConv-400M` |
| Parametros activos | No aplica (no es un MoE); el bucle reutiliza los mismos pesos por iteracion |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se publican pesos BF16 y maestros FP32; no se listan formatos cuantizados) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (BF16) y `full_state.pt` (PyTorch, FP32 con momentos AdamW) |

Metadata adicional del run: `global_batch_tokens` de 1.048.576, `peak_lr` de 0,002, `s_eff` de 2684,36, `loop_enabled: true`, `start_tokens` de 200.000.000.000 y `total_tokens` de 220.000.000.000.

## Arquitectura y entrenamiento

El modelo es un transformer "looped": en lugar de apilar 24 capas independientes, organiza 24 capas en tres bloques de 8 que se recorren mas de una vez, reutilizando pesos en cada iteracion del bucle (`loop_enabled: true`). Esta compresion reduce el numero de parametros unicos frente a un transformer equivalente en profundidad efectiva. Detalles concretos de la arquitectura: dimension `d=1024`, atencion con GQA de 16 cabezas de consulta y 8 de clave/valor con `head_dim=128`, MLP SwiGLU de dimension intermedia 3328, normalizacion Peri-LN combinada con QK-Norm por cabeza compartida, y embeddings rotatorios con `theta=500k`, un valor alto que suele asociarse a ventanas de contexto extendidas.

El entrenamiento se realizo sobre Dolma-3, repartido de forma estratificada y determinista segun el manifiesto `manifest_dolma3_6t.json` (6 T tokens totales de dataset; el run consume de 200 B a 220 B). El tokenizador es el de `HuggingFaceTB/SmolLM2-360M`, con vocabulario de 49.152 entradas y `eos_token_id=0`. El schedule de learning rate es WSD con pico de 0,002 y una rampa de 5 B tokens en la fase de fork. Los logs por paso, incluida la validacion en bits por byte (BPB) por dominio, estan en `metrics.jsonl`. No se documenta uso de RLHF, DPO ni SFT.

## Capacidades

- Generacion de texto autoregresiva y modelado de lenguaje de caracter general (modelo base, no ajustado por instrucciones).
- Preentrenamiento sobre corpus Dolma-3, con validacion por dominio expresada en BPB.
- Tokenizacion compatible con el vocabulario de SmolLM2-360M (49.152 tokens).
- Reanudacion exacta de entrenamiento en otro cluster: el checkpoint conserva pesos maestros FP32, momentos AdamW, contador global de pasos y tokens, y estados RNG por rango.
- Ramificacion de entrenamiento (`fork_from_ckpt`), incluida la cirugia GQA del procedimiento `Kafka_Mitosis`.
- Uso de bucles de capas reconfigurables mediante `loop_enabled` y `s_eff`.
- No consta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (no disponible).

## Casos de uso

- Investigacion en transformers con bucles: el checkpoint permite medir el efecto de reutilizar bloques de 8 capas frente a profundidad independiente, comparando curvas de BPB en `metrics.jsonl`.
- Reanudacion de preentrenamiento de largo alcance en un cluster distinto: usando `checkpoints/full_<tokens>M/`, `sha256sums.json` y el manifiesto determinista de Dolma-3 para reconstruir exactamente el flujo de tokens y continuar desde los 220 B.
- Experimentos de bifurcacion ("branching"): entrenar variantes desde el punto de 200 B con distinta configuracion de bucle o de GQA (`Kafka_Mitosis`) sin repetir los primeros 200 B de computo.
- Estudios de schedules WSD: la rampa de 5 B tokens documentada permite analizar el impacto de la fase de decaimiento y de la reanudacion con `peak_lr=0,002`.
- Base para ajuste posterior (SFT/DPO) en tareas concretas: al ser un modelo base pequeno (205 M no de embedding) y con pesos BF16 portables, sirve como punto de partida para afinado en GPU de consumo.
- Evaluacion de eficiencia de atencion con RoPE `theta=500k`: util para medir extrapolacion de contexto en modelos con embeddings rotatorios de frecuencia alta.
- Reproducibilidad de entrenamientos: los manifiestos, sumas SHA-256 y estados RNG permiten auditoria exacta de un run de 220 B tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de evaluacion mencionada es la validacion por dominio en BPB registrada en `metrics.jsonl`, sin valores publicados en la model card.

## Requisitos de hardware

- Inferencia en BF16: ~0,51 GB solo de pesos (254,9 M parametros x 2 bytes); con estados de atencion y KV cache, el consumo real depende del contexto, que no esta especificado.
- Cuantizacion a 8 bits: ~0,25 GB de pesos; a 4 bits: ~0,13 GB (estimacion a partir del conteo de parametros; no se publican ficheros GGUF).
- Cualquier GPU de consumo reciente (RTX 3060, RTX 4090, etc.) o incluso CPU es suficiente para inferencia, dado el tamano.
- Para entrenamiento y reanudacion: el run se lanzo con `torchrun --nproc_per_node=4`, lo que indica 4 GPU por nodo; `global_batch_tokens` de 1.048.576 exige memoria de activaciones y gradientes muy superior a la de inferencia. No se especifica el modelo de GPU (A100/H100) en la documentacion.
- Opciones de despliegue: los pesos `model.safetensors` con `config.json` son cargables mediante la libreria `transformers`; no se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Benchmark publicado |
|---|---|---|---|---|---|
| kafka-205m-loop-200b | 205 M no-emb (254,9 M totales) | Looped transformer, 24 capas en 3 bloques de 8 | No disponible | Apache 2.0 | No disponible |
| SmolLM2-135M | ~135 M | Transformer denso estandar | 8.192 (segun documentacion publica del modelo) | Apache 2.0 | Si (MMLU, HumanEval, GSM8K en su model card) |
| SmolLM2-360M | ~360 M | Transformer denso estandar | 8.192 (segun documentacion publica del modelo) | Apache 2.0 | Si |
| Qwen2.5-0.5B | ~500 M | Transformer denso estandar | 32.768 (segun documentacion publica del modelo) | Apache 2.0 | Si |

La comparativa con modelos de la misma familia no esta disponible en la informacion proporcionada; los datos de SmolLM2 y Qwen2.5 proceden de sus respectivas fichas publicas y se incluyen solo como referencia de categoria y tamano. La diferencia clave de `kafka-205m-loop-200b` es que se publica como artefacto de investigacion con estado de entrenamiento reanudable, no como modelo listo para produccion.

## Limitaciones y advertencias

- No es un modelo ajustado por instrucciones: no debe esperarse adherencia a instrucciones, formato de chat ni calidad de asistente.
- No hay evaluacion publica de calidad (benchmarks, MMLU, codigo, matematicas), por lo que su rendimiento frente a modelos densos del mismo tamano es desconocido.
- Riesgo de alucinacion propio de un modelo base de 205 M no de embedding entrenado sobre Dolma-3 en fase de preentrenamiento; la factibilidad se reduce a tareas de modelado de lenguaje o punto de partida para afinado.
- La longitud de contexto real no esta documentada, pese a usar RoPE con `theta=500k`; no hay pruebas publicadas de extrapolacion.
- Idiomas soportados no documentados; el tokenizador de SmolLM2 cubre principalmente ingles y algo de multilingue, pero no hay confirmacion en la ficha.
- Discrepancia de conteos: la metadata del run indica 254,9 M totales y la cabecera de arquitectura cita 446,8 M totales / 396,5 M no de embedding para `ArchConv-400M`. Conviene verificar el `meta.json` del checkpoint antes de asumir cualquiera de las dos cifras.
- La licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de preentrenamiento sin evaluaciones ni garantias de calidad, cualquier uso en produccion requiere evaluacion propia previa.
- El reanudado exacto depende de reconstruir el flujo de tokens con la herramienta `kafka_looped.data.prepare_dolma3` y de verificar las sumas SHA-256; no hacerlo invalida la continuidad del entrenamiento.
- Presencia de 0 descargas y 0 likes: no hay evidencia de uso ni de validacion externa por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-200b
- Run de Weights & Biases: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork200B-to-220B-ramp5B
- Tokenizer base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
