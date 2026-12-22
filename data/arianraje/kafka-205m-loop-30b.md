# arianraje/kafka-205m-loop-30b

## Resumen

`arianraje/kafka-205m-loop-30b` es un checkpoint de preentrenamiento de un transformer con bucles (looped transformer) denominado `ArchConv-400M` y apodado `kafka-205m-loop-fork30B-to-50B-ramp5B`. Lo publica el usuario arianraje en Hugging Face bajo licencia Apache 2.0, con el foco puesto en ofrecer estado de entrenamiento reanudable y checkpoints ramificables (branching) para continuar el preentrenamiento en otro clúster.

El modelo tiene 24 capas organizadas como `8+8+8` (tres bloques que se recorren en bucle, de ahí el término "looped"), dimensión oculta `d=1024`, atención Wide-Q GQA con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), SwiGLU con dimensión intermedia `3328`, Peri-LN, QK-Norm compartida por cabeza y RoPE con `θ=500k`. Usa el vocabulario y tokenizador de `HuggingFaceTB/SmolLM2-360M` (49.152 tokens, `eos_token_id=0`), con embeddings atados.

El recuento de parámetros declarado en la model card es de 396,5 M no-embedding y 446,8 M totales para la configuración `ArchConv-400M`; sin embargo, el bloque de metadatos de la ejecución (`Run Metadata`) indica 204.525.568 parámetros no-embedding y 254.857.216 totales, coherente con el nombre `kafka-205m-loop-30b`. Esta discrepancia entre ambas cifras debe tenerse en cuenta al evaluar el modelo. El checkpoint corresponde a una horquilla de entrenamiento entre 30.000 M y 50.000 M de tokens sobre Dolma-3, con un schedule WSD (warmup-stable-decay) y `peak_lr=0.002`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (`ArchConv-400M`, 24 capas en 3 bloques `8+8+8`), Wide-Q GQA 16Q/8KV, SwiGLU, Peri-LN, QK-Norm compartida por cabeza, RoPE θ=500k |
| Parametros totales | 446,8 M segun descripcion de `ArchConv-400M`; 254.857.216 segun `Run Metadata` (204.525.568 no-embedding + 50.331.648 embedding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no declara ventana de contexto; RoPE con θ=500k sugiere soporte de contextos largos, pero no se especifica) |
| Tipos de cuantizacion | No disponible (solo se publican pesos BF16 y estado FP32 de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16 para inferencia/evaluacion) y `full_state.pt` (FP32 master weights + momentos AdamW + RNG por rank) para reanudacion |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con una innovacion estructural: las 24 capas se agrupan en tres bloques de 8 capas que se ejecutan en bucle (`loop_enabled: true`), de modo que los pesos de cada bloque se reutilizan varias veces por token. La atencion emplea Wide-Q GQA (16 cabezas de consulta, 8 de clave/valor, `head_dim=128`), con QK-Norm compartida por cabeza y normalizacion Peri-LN, mas SwiGLU con dimensión intermedia 3328. El vocabulario y tokenizador provienen de `HuggingFaceTB/SmolLM2-360M` (49.152 tokens, `eos_token_id=0`) y los embeddings están atados a la capa de salida.

El entrenamiento se realizó sobre Dolma-3 con un reparto estratificado determinista de shards (`manifest_dolma3_6t.json`) y un schedule de learning rate WSD con `peak_lr=0.002` y `global_batch_tokens=1.048.576`. El checkpoint publicado corresponde a una horquilla de reanudacion entre 30.000 M y 50.000 M de tokens (`start_tokens: 30000000000`, `total_tokens: 50000000000`), con `s_eff=2693.08`. No se documenta en la informacion disponible si hubo fases de RLHF, DPO o instruction tuning; el material describe exclusivamente preentrenamiento.

La publicación incluye el estado completo para reanudar en otro clúster: `full_state.pt` con pesos maestros FP32, momentos AdamW FP32, `step` global exacto, `tokens_seen` y estados RNG por rank, ademas de `model.safetensors` en BF16 para evaluacion, `config.json`, `meta.json` y `sha256sums.json`. Tambien se publican checkpoints intermedios en `checkpoints/weights_<tokens>M/` y un `metrics.jsonl` con BPB de entrenamiento y validacion por dominio.

## Capacidades

- Generacion de texto autoregresiva en el formato estandar de un modelo causal de lenguaje.
- Razonamiento y modelado de lenguaje general, condicionado por el preentrenamiento sobre Dolma-3.
- Capacidad de reanudacion exacta de entrenamiento (pesos, optimizador, RNG, `step`, `tokens_seen`) en otro clúster.
- Capacidad de ramificacion (branching) de checkpoints para continuar el entrenamiento con modificaciones, incluyendo cirugia GQA (`Kafka_Mitosis`).
- Reconstruccion determinista del flujo de tokens de entrenamiento a partir del manifiesto de shards de Dolma-3.
- Soporte de evaluacion con `metrics.jsonl` (BPB por dominio) y validacion de integridad con `sha256sums.json`.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- No se documenta soporte multilingue explicito; los idiomas no estan declarados.

## Casos de uso

- Investigacion en arquitecturas con bucles (looped transformers): el checkpoint permite comparar el efecto del bucle de capas frente a un transformer estandar de parametros equivalentes, reanudando el entrenamiento desde 30.000 M de tokens con el estado completo.
- Reanudacion de preentrenamiento en otro clúster: gracias a `full_state.pt` con momentos AdamW, RNG por rank y `step`/`tokens_seen` exactos, se puede migrar la ejecucion sin perder continuidad numerica, verificando integridad con `sha256sums.json`.
- Ramificacion experimental (`fork_from_ckpt`): permite lanzar variantes del entrenamiento (por ejemplo, cambios en el numero de bucles o cirugia GQA) desde el checkpoint de 30.000 M sin reiniciar desde cero.
- Estudio de schedules WSD: al publicarse `metrics.jsonl` con BPB por dominio y la configuracion WSD (`peak_lr=0.002`), el modelo sirve como caso de estudio reproducible de la fase de decaimiento del learning rate.
- Evaluacion de eficiencia de tokenizador y vocabulario: al reutilizar el tokenizador de SmolLM2-360M (49.152 tokens), permite comparar el rendimiento de una arquitectura looped con un vocabulario ya conocido frente a modelos de tamano similar.
- Base para modelos pequenos de generacion de texto en entornos con recursos limitados: con ~205-255 M de parametros activos en BF16, es viable como punto de partida para fine-tuning en una unica GPU consumer, aunque no se documenta su calidad final.
- Reproducibilidad de pipelines de datos: el manifiesto determinista de Dolma-3 (`manifest_dolma3_6t.json`) y el script `kafka_looped.data.prepare_dolma3` permiten reproducir exactamente el flujo de tokens de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona `metrics.jsonl` con BPB (bits per byte) de entrenamiento y validacion por dominio, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo de ~205-255 M de parametros en BF16 ocupa aproximadamente 0,5 GB de pesos, y en FP32 alrededor de 1 GB; el estado completo de entrenamiento (`full_state.pt` con pesos maestros FP32, momentos AdamW FP32 y estados RNG) requiere varias veces ese tamano.
- GPU recomendadas: no se especifican en la informacion disponible. El comando de entrenamiento documentado usa `torchrun --nproc_per_node=4`, lo que implica al menos 4 GPU para reanudar el entrenamiento tal como se publico.
- Cabe en GPU consumer: si, por el tamano de parametros (~205-255 M), es previsible que quepa en GPU consumer para inferencia, aunque no se documenta una configuracion concreta ni se confirma.
- Opciones de despliegue: no se documentan en la informacion disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El flujo documentado es `torchrun` con el paquete `kafka_looped` para entrenamiento/reanudacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-loop-30b` | 205-255 M (segun metadatos) / 446,8 M (segun descripcion) | No disponible | Looped transformer, GQA 16Q/8KV, SwiGLU | Apache 2.0 | Hugging Face |
| `HuggingFaceTB/SmolLM2-360M` | 360 M | No disponible en esta ficha | Transformer decoder-only | Apache 2.0 | Hugging Face |
| `Qwen2.5-0.5B` | ~500 M | No disponible en esta ficha | Transformer decoder-only | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma categoria por tamano (sub-500 M). No se dispone de datos de benchmarks del modelo `kafka` que permitan comparar rendimiento con SmolLM2-360M o Qwen2.5-0.5B; la comparacion relevante es arquitectonica (looped vs. estandar) y de proposito (checkpoint de preentrenamiento reanudable frente a modelos finales listos para uso).

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento, no un modelo instruido: no se ha documentado fine-tuning con RLHF, DPO ni instruction tuning, por lo que no cabe esperar comportamiento de asistente ni seguimiento fiable de instrucciones.
- Discrepancia en el recuento de parametros: la descripcion de `ArchConv-400M` indica 446,8 M totales y 396,5 M no-embedding, mientras que `Run Metadata` indica 254.857.216 totales y 204.525.568 no-embedding. Debe verificarse antes de usar el modelo en produccion.
- No se declaran idiomas soportados ni ventana de contexto; el uso en contextos largos solo esta sugerido por RoPE θ=500k y no esta documentado.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de toxicidad; al ser un modelo de preentrenamiento sobre Dolma-3, hereda los sesgos del corpus.
- No se publican benchmarks de calidad (MMLU, HumanEval, GSM8K u otros), por lo que no hay evidencia de rendimiento downstream.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- El flujo de reanudacion depende de scripts y manifiestos especificos (`kafka_looped`, `manifest_dolma3_6t.json`) que deben obtenerse y verificarse; sin ellos no es posible reproducir el flujo de tokens.
- No se documentan opciones de cuantizacion ni formatos GGUF, lo que limita el despliegue en herramientas de inferencia estandar sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-30b
- W&B (proyecto de entrenamiento): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork30B-to-50B-ramp5B
- Tokenizador base (SmolLM2-360M): https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- No se han encontrado otros enlaces (papers, repositorios, demos) en la informacion disponible.
