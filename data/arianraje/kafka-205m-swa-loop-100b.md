# arianraje/kafka-205m-swa-loop-100b

## Resumen

`arianraje/kafka-205m-swa-loop-100b` es un conjunto de checkpoints reanudables y ramificables publicados por el usuario arianraje para el run de preentrenamiento `kafka-205m-swa3to1-loop-fork100B`, perteneciente a la familia `ArchConv-400M`. No es un modelo afinado para instrucciones, sino un estado de entrenamiento intermedio (entre 100.000 y 120.000 millones de tokens) con pesos maestros en FP32, momentos de AdamW y estados RNG por rank, pensado para reanudar o bifurcar el entrenamiento en otro clúster.

El modelo emplea una arquitectura de transformer con bucles (`looped-transformer`) y atención de ventana deslizante con proporción 3:1, con 24 capas organizadas en tres bloques `8+8+8`, dimensión `d=1024`, atención GQA Wide-Q de 16 cabezas de consulta y 8 de clave/valor con `head_dim=128`, SwiGLU de dimensión intermedia 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE con `θ=500k` y vocabulario de 49.152 tokens tomado de `HuggingFaceTB/SmolLM2-360M`. Los recuentos declarados son 50.331.648 parámetros de embedding, 204.525.568 no-embedding y 254.857.216 totales (la model card cita además 396,5 M no-embed y 446,8 M totales para la variante ArchConv-400M completa).

Su relevancia es acotada pero técnica: publica un esquema reproducible de reanudación determinista sobre Dolma-3 (manifest de shards estratificados), con logs de entrenamiento por dominio (`metrics.jsonl`) y checkpoints intermedios en BF16, además del estado completo de optimizador. Resulta útil para ingenieros de entrenamiento que quieran auditar la curva de pérdida en BPB o practicar cirugía GQA/branching documentada en el README (`fork_from_ckpt`, `Kafka_Mitosis`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped-transformer) y atención de ventana deslizante 3:1; 24 capas en bloques `8+8+8` |
| Parametros totales | 254.857.216 (recuento del run: 50.331.648 embedding + 204.525.568 no-embedding); la model card cita 446,8 M totales para ArchConv-400M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (configuración de SWA con RoPE `θ=500k`; longitud efectiva no declarada) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32 `full_state.pt` y BF16 `model.safetensors`) |
| Idiomas soportados | No disponible (tokenizador basado en `HuggingFaceTB/SmolLM2-360M`, `eos_token_id = 0`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 para inferencia) y `full_state.pt` (PyTorch, FP32 con momentos de AdamW) |

## Arquitectura y entrenamiento

La configuración declarada corresponde a `ArchConv-400M`: 24 capas en tres bloques de 8 (`8+8+8`), dimensión de modelo 1024, atención GQA Wide-Q con 16 cabezas de consulta y 8 de clave/valor con `head_dim=128`, capa SwiGLU de dimensión intermedia 3328, Peri-LN, QK-Norm compartida por cabeza y RoPE con `θ=500k`. El run activa el bucle (`loop_enabled: true`), por lo que las capas se reutilizan de forma repetida; la etiqueta `swa3to1` indica atención de ventana deslizante combinada en proporción 3:1. El vocabulario se toma del tokenizador de `HuggingFaceTB/SmolLM2-360M` con 49.152 entradas (50.331.648 parámetros de embedding) y `eos_token_id = 0`.

El entrenamiento parte de los 100.000 millones de tokens y se extiende hasta 120.000 millones, con lote global de 1.048.576 tokens, `peak_lr = 0.002`, `s_eff = 2693.08` y planificador WSD (warmup-stable-decay), según los tags y el bloque `Run Metadata`. El flujo de datos se define de forma determinista a partir de un manifiesto estratificado de shards de Dolma-3 (`manifest_dolma3_6t.json`, generado con `python -m kafka_looped.data.prepare_dolma3`). No se documentan fases de RLHF, DPO ni ajuste por instrucciones; el registro se limita a métricas de entrenamiento paso a paso y validación por dominio en BPB (`metrics.jsonl`). Los checkpoints se exponen en dos formatos: `checkpoints/full_<tokens>M/` (estado completo reanudable, con `sha256sums.json` para verificación) y `checkpoints/weights_<tokens>M/` (pesos BF16 intermedios).

## Capacidades

- Generación de texto autoregresiva a partir de un modelo de lenguaje base preentrenado; no se documenta ajuste instructivo ni formato de chat.
- Razonamiento de secuencia y modelado de lenguaje largo mediante atención de ventana deslizante y RoPE con `θ=500k`.
- Reanudación exacta del entrenamiento: pesos maestros FP32, momentos de AdamW, `step` y `tokens_seen` globales y estado RNG por rank.
- Bifurcación de runs (`fork_from_ckpt`) y cirugía GQA documentada bajo el nombre `Kafka_Mitosis`.
- Verificación de integridad de checkpoints mediante `sha256sums.json`.
- Trazabilidad de datos con un manifiesto de shards determinista de Dolma-3.
- Registro de métricas de entrenamiento y validación por dominio en BPB.
- Tool calling, uso de agentes, visión, audio y modo de razonamiento explícito: no disponibles.

## Casos de uso

- Reanudación exacta de un preentrenamiento en otro clúster: se descarga `checkpoints/full_<tokens>M/`, se verifica `sha256sums.json`, se apunta `checkpoints/rolling_latest` a la carpeta y se lanza `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer --config <yaml>`, reproduciendo el mismo estado de optimizador, lote y RNG.
- Bifurcación experimental (`branching`) desde los 100.000 millones de tokens para comparar curvas de decaimiento (WSD) o hiperparámetros distintos sin repetir el coste de los 100.000 millones de tokens iniciales.
- Cirugía de arquitectura GQA (`Kafka_Mitosis`): partir del checkpoint y modificar el particionado de cabezas para estudiar el impacto en loss y en el ratio de compresión de KV-cache.
- Auditoría de la curva de aprendizaje por dominio: `metrics.jsonl` permite reconstruir el comportamiento en BPB por subconjunto de Dolma-3 y detectar divergencias entre dominios antes de continuar el entrenamiento.
- Reproducción de datos para estudios de determinismo: regenerar el flujo de tokens desde `manifest_dolma3_6t.json` y comprobar que una copia local produce el mismo consumo de tokens por paso.
- Base para un posterior ajuste supervisado: los pesos BF16 en `safetensors` son cargables como modelo de lenguaje base de ~255 M parámetros en fp32 master/bf16 inferencia, adecuado para experimentos de SFT o destilación en entornos con recursos limitados.
- Evaluación de esquemas `looped-transformer` con ventana deslizante: permite comparar coste de cómputo frente a pérdida con respecto a un transformer convencional del mismo presupuesto de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia métricas de entrenamiento y validación por dominio en BPB (`metrics.jsonl`) y metadatos de ejecución (`s_eff = 2693.08`, `peak_lr = 0.002`, 120.000 millones de tokens objetivo), sin cifras concretas de benchmark.

## Requisitos de hardware

- VRAM para inferencia en BF16: ~0,5 GB solo de pesos; sumando activaciones y caché KV es viable en GPUs con 4-8 GB de VRAM (estimación a partir de 254,9 M parámetros; no publicada).
- Con `full_state.pt` (FP32 master + momentos de AdamW) el estado completo ocupa aproximadamente 1,5 GB en disco y algo más en memoria de entrenamiento; no es un requisito publicado.
- GPU recomendadas: no disponibles en la documentación; el comando de ejemplo usa `torchrun --nproc_per_node=4`, es decir, entrenamiento en 4 GPUs.
- GPU de consumo: por tamaño cabe holgadamente en RTX 3060, RTX 4070 o RTX 4090 en inferencia BF16; la reanudación de entrenamiento depende del lote de 1.048.576 tokens por paso global.
- Despliegue: no hay instrucciones de inferencia ni compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI; el flujo documentado es PyTorch (`kafka_looped.train.trainer`, `torchrun`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-swa-loop-100b` | 254,9 M (205 M no-embed) | no disponible | Apache-2.0 | safetensors BF16 + `full_state.pt` FP32 | Checkpoint intermedio de run looped con SWA y estado de optimizador; publica 2026-12-30 |
| `HuggingFaceTB/SmolLM2-360M` | ~362 M | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Modo de solo texto con vocabulario 49.152 compartido con Kafka |
| `HuggingFaceTB/SmolLM2-135M` | ~135 M | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Referencia de tamaño inferior en la misma familia de vocabulario |

La comparación se limita al tamaño y vocabulario; no hay datos de rendimiento (benchmarks) para ninguno de los modelos en la información proporcionada, por lo que no es posible comparar calidad.

## Limitaciones y advertencias

- No es un modelo ajustado para instrucciones: sin SFT ni DPO/RLHF documentados, esperar salidas no conversacionales y riesgo elevado de degeneración en prompts de usuario.
- Riesgo de alucinación propio de un base model preentrenado; no se han publicado evaluaciones de factualidad.
- No se declaran idiomas soportados; el comportamiento multilingüe no está verificado.
- Longitud de contexto efectiva no disponible: la ventana deslizante 3:1 y RoPE con `θ=500k` no implican un contexto utilizable sin evaluación.
- Licencia Apache-2.0, permisiva para uso comercial; sin embargo, el modelo es un checkpoint intermedio entre 100.000 y 120.000 millones de tokens, no un modelo final.
- Los recuentos de parámetros son inconsistentes en la propia model card: el bloque `Run Metadata` declara 254.857.216 totales, mientras que la descripción cita 446,8 M para `ArchConv-400M`. Conviene verificar con `config.json` antes de usarlo en producción.
- Repositorio con 0 descargas y 0 likes y creado el mismo día de la consulta: no existe validación de la comunidad.
- No se proporcionan ejemplos de inferencia ni integración en frameworks habituales, lo que incrementa el coste de adopción.
- El entorno de reanudación depende de código externo (`python -m kafka_looped...`) no incluido en el repositorio; la reproducibilidad del run no es autocontenida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianraje/kafka-205m-swa-loop-100b
- Run de Weights & Biases (URL declarada en la model card): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-swa3to1-loop-fork100B
- Tokenizador base de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Paper o blog del modelo: no disponible
- Repositorio de código (`kafka_looped`): no disponible como enlace directo
