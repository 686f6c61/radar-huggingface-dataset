# arianraje/kafka-archconv-400m-loop-300b-cd5b

## Resumen

`kafka-archconv-400m-loop-300b-cd5b` es un repositorio de checkpoints de entrenamiento (estado completo reanudable, pesos BF16 y metadatos) publicado por el usuario arianraje en Hugging Face. No es un modelo listo para inferencia en conversacion, sino una instantanea intermedia de un run de preentrenamiento a gran escala llamado `archconv-400m-loop-fork300B-320B-cd5b`, parte del proyecto Kafka. El modelo subyacente se denomina ArchConv-400M y es un transformer de 24 capas dispuestas en tres bloques de 8 con mecanismo de bucle (looped transformer).

La arquitectura emplea parametros de atencion con GQA de 16 cabeceras de consulta y 8 de clave/valor, `head_dim=128`, normalizacion qk compartida por cabecera (QK-Norm), Peri-LN, RoPE con theta 500k y SwiGLU con dimension intermedia 3328. El modelo tiene 396,5 M de parametros no de embedding y 446,8 M en total, con un vocabulario de 49.152 tokens tomado del tokenizer de SmolLM2-360M y embeddings atados.

El run se reanuda desde los 320.000 M de tokens y alcanza los 325.000 M, sobre un dataset Dolma-3 de 6 billones de tokens con particion determinista por estratos. Su relevancia practica esta en la reproducibilidad: permite reanudar exactamente el entrenamiento en otro cluster o ramificar el bucle (o aplicar cirugia GQA del proyecto Mitosis) desde un checkpoint intermedio. El estado completo incluye pesos maestros FP32, momentos AdamW FP32, `step`, `tokens_seen` y estados RNG por rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer de 24 capas (3 bloques de 8), GQA Wide-Q (16Q/8KV, head_dim=128), Peri-LN, QK-Norm compartida por cabecera, RoPE theta=500k, SwiGLU 3328 |
| Parametros totales | 446.798.848 (446,8 M) |
| Parametros activos | no disponible (no es MoE; el parametro loop no altera el conteo de activos por capa) |
| Longitud de contexto | no disponible (la model card no especifica la ventana de inferencia; el preentrenamiento usa `global_batch_tokens=1.048.576`) |
| Tipos de cuantizacion | no disponible (solo pesos FP32 master y BF16 safetensors; no se distribuyen GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `model.safetensors` (BF16) y `full_state.pt` (FP32 master + momentos AdamW + RNG) |
| Embeddings | 50.331.648 parametros, atados con la proyeccion de salida |
| Parametros no de embedding | 396.467.200 |
| Tokenizer | `HuggingFaceTB/SmolLM2-360M` (49.152 tokens, `eos_token_id=0`) |
| Estado del run | start_tokens 320.000.000.000, total_tokens 325.000.000.000 |
| s_eff | 2684,36 |
| Peak LR | 0,002 (esquema WSD) |

## Arquitectura y entrenamiento

ArchConv-400M es un transformer denso de 24 capas organizadas en tres bloques de 8, con reutilizacion de bloques (looped transformer) indicada por `loop_enabled=true` y `global_batch_tokens` de 1.048.576 tokens por paso. La atencion usa GQA con 16 cabeceras de query frente a 8 de key/value, `head_dim` de 128, QK-Norm compartida por cabecera y Peri-LN, ademas de RoPE con theta 500k. El bloque MLP es SwiGLU con dimension intermedia 3328. Las embeddings (50,3 M) estan atadas al proyector de salida, lo que explica la diferencia entre 396,5 M no-emb y 446,8 M totales.

El entrenamiento se ejecuta sobre Dolma-3 (manifiesto de 6 billones de tokens con split estratificado determinista, `manifest_dolma3_6t.json`), con esquema de learning rate WSD (warmup-stable-decay) a peak LR 0,002. El run concreto arranca en 320.000 M de tokens y finaliza en 325.000 M, con `s_eff` de 2684,36. No se documenta en la informacion disponible si hubo fases de RLHF, DPO o SFT; las etiquetas indican unicamente preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva sobre vocabulario de 49.152 tokens heredado de SmolLM2-360M.
- Preentrenamiento base: no se documenta ajuste por instrucciones ni chat.
- Estado reanudable para continuacion exacta de entrenamiento (pesos maestros, momentos AdamW, step, tokens y RNG por rango).
- Ramificacion del run (`fork_from_ckpt`) para rama looped o cirugia GQA del proyecto Kafka_Mitosis.
- Registro por paso de metricas de entrenamiento y validacion por dominio en BPB (`metrics.jsonl`).
- Capacidades de tool calling, agentes, vision, audio y modo pensamiento: no disponibles en la model card.

## Casos de uso

- Reanudar un entrenamiento interrumpido en otro cluster: a partir del checkpoint `full_<tokens>M` se reconstruye el estado exacto (pesos FP32, momentos AdamW, step, tokens_seen y RNG por rango) y se relanza con `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer`, garantizando continuidad bit-a-bit respecto al run original.
- Investigacion de looped transformers: el checkpoint intermedio permite comparar el efecto del bucle a 325.000 M de tokens frente a variantes no-bucle, aislando el impacto de `loop_enabled` en BPB.
- Cirugia GQA / branching (Kafka_Mitosis): usando `fork_from_ckpt` se puede ramificar el checkpoint para modificar el ratio de cabeceras Q/KV o la configuracion del bucle y volver a entrenar, manteniendo la particion determinista del dataset.
- Evaluacion de tecnicas de escalado de contexto: con RoPE theta 500k y 24 capas, se puede medir BPB en longitudes crecientes sobre Dolma-3 antes de decidir una extension SFT.
- Reproduccion academica: el manifiesto determinista `manifest_dolma3_6t.json` y `metrics.jsonl` permiten replicar curvas de perdida por dominio y comparar con otros modelos de ~400 M.
- Benchmarking de modelos pequenos (~400 M): util como referencia base en estudios de scaling laws o destilacion, dado el conteo exhaustivo de parametros y el log por paso.
- Estudio de esquemas WSD: el run captura la fase final del WSD (peak LR 0,002) con `s_eff` 2684,36, util para analizar la decaida final de la tasa de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metadatos de entrenamiento (`s_eff`, tokens totales, BPB por dominio en `metrics.jsonl`) sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,9 GB en BF16 (446,8 M parametros, ~893 MB) o ~1,9 GB en FP32; con KV cache adicional segun longitud de secuencia (no especificada).
- VRAM estimada para continuar entrenamiento: el estado completo (`full_state.pt`) incluye pesos FP32 + momentos AdamW FP32 (~4 copias de ~447 M parametros, ~7,2 GB en disco), mas optimizador y activaciones; el entorno documentado usa `nproc_per_node=4` (4 GPUs).
- GPU recomendadas: para entrenamiento, GPUs de centro de datos (A100/H100) dado que el entorno documentado corre sobre CoreWeave; para inferencia, cualquier GPU consumer con >= 2 GB, como RTX 3050, RTX 4060 o superiores.
- Cabe en GPU consumer: si, en BF16 con margen amplio (inferencia); el entrenamiento completo no es viable en consumer single-GPU por el optimizador FP32 y batch de 1.048.576 tokens.
- Opciones de despliegue: carga directa de `model.safetensors` con transformers (configuracion Hugging Face); el repositorio referencia el paquete `kafka_looped` para entrenamiento (`kafka_looped.train.trainer`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arianraje/kafka-archconv-400m-loop-300b-cd5b | 446,8 M (396,5 M no-emb) | no disponible | Looped transformer, 24 capas, GQA 16Q/8KV | Apache-2.0 | HF, checkpoints de entrenamiento |
| HuggingFaceTB/SmolLM2-360M | ~362 M | 8.192 | Transformer denso, GQA | Apache-2.0 | HF, modelo final + instruct |
| Qwen2-0.5B | ~494 M | 32.768 | Transformer denso, GQA | Apache-2.0 | HF, base + instruct |
| Llama 3.2 1B | ~1.240 M | 8.192 | Transformer denso, GQA | Llama 3.2 Community | HF, base + instruct |

Nota: este repositorio no es un modelo final de inferencia sino un checkpoint intermedio de preentrenamiento; la comparativa con SmolLM2-360M y Qwen2-0.5B es por rango de parametros, no por rendimiento. No hay datos de benchmark del repositorio para comparar.

## Limitaciones y advertencias

- Checkpoint intermedio de preentrenamiento a 325.000 M de tokens: no esta ajustado por instrucciones ni alineado; no debe usarse como asistente conversacional en produccion sin SFT y evaluacion previa.
- Idoneidad de idiomas no declarada: el vocabulario proviene de SmolLM2-360M pero no se garantiza cobertura ni calidad multilingue, en particular para castellano.
- Longitud de contexto de inferencia no documentada; la configuracion de RoPE theta=500k permite posiciones largas en teoria, pero no se publican mediciones.
- Riesgo de alucinacion y sesgos propios de un modelo base preentrenado sobre Dolma-3, sin filtros de seguridad documentados.
- La licencia Apache-2.0 permite uso comercial, pero la provenance de Dolma-3 puede imponer condiciones adicionales que no se detallan en la model card.
- El repositorio pesa varios GB (estado FP32 + momentos AdamW) y no es una distribucion ligera de inferencia; para produccion conviene exportar solo `model.safetensors`.
- No se documenta soporte para runtimes de inferencia habituales (vLLM, llama.cpp, Ollama); la integracion depende del paquete `kafka_looped` y de la configuracion Hugging Face suministrada.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion externa del artefacto ni reportes independientes.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-archconv-400m-loop-300b-cd5b
- W&B del run: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/archconv-400m-loop-fork300B-320B-cd5b
- Tokenizer base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset Dolma-3 (referenciado en el manifiesto): https://huggingface.co/datasets/allenai/dolma3 (no enlazado explicitamente en la model card)
