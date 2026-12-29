# arianraje/kafka-205m-swa-trunk-120b

## Resumen

`arianraje/kafka-205m-swa-trunk-120b` es un repositorio de checkpoints de entrenamiento reanudable y ramificable del trunk `kafka-205m-swa3to1-trunk-120B`, perteneciente a la familia de arquitecturas `ArchConv-400M` desarrollada por el autor `arianraje`. El modelo es un transformer de 24 capas organizadas en tres bloques de 8, con dimensión oculta `d=1024`, atención Wide-Q GQA de 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), SwiGLU con dimensión intermedia 3328 y normalización Peri-LN más QK-Norm compartida por cabeza con RoPE `θ=500k`. El recuento exacto es de 204 525 568 parámetros no de embedding y 254 857 216 parámetros totales (con embedding de 50 331 648, vocabulario compartido de 49 152 tokens de `HuggingFaceTB/SmolLM2-360M`).

El interés del repositorio no está en el modelo final, sino en la infraestructura de reproducibilidad: incluye el manifiesto determinista de partición estratificada de shards de Dolma-3 (`manifest_dolma3_6t.json`), estados completos de entrenamiento en FP32 (pesos maestros, momentos AdamW, `step` y `tokens_seen` globales, estados RNG por rango) y checkpoints BF16 intermedios a lo largo de un entrenamiento planificado de 120 000 millones de tokens con `global_batch_tokens` de 1 048 576 y `peak_lr` de 0.002 (etiqueta `wsd`, presumiblemente warmup-stable-decay). Está pensado para reanudar exactamente el entrenamiento en otro clúster o para ramificar desde un punto intermedio (por ejemplo, activar el bucle del looped transformer o aplicar una cirugía GQA de `Kafka_Mitosis`).

El repositorio se publicó el 29 de diciembre de 2026, cuenta con cero descargas y cero likes, y no está orientado a inferencia directa de producto sino a investigación en entrenamiento y arquitecturas. Su relevancia actual radica en que documenta de forma exhaustiva un experimento de preentrenamiento a escala de cientos de millones de parámetros con trazabilidad de datos y estado reanudable, algo poco habitual en publicaciones de modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bloques `8+8+8` (24 capas), Wide-Q GQA 16Q/8KV con `head_dim=128`, SwiGLU 3328, Peri-LN + QK-Norm por cabeza compartida, RoPE `θ=500k`, vocabulario atado de 49 152 tokens |
| Parametros totales | 254 857 216 (204 525 568 no de embedding + 50 331 648 de embedding) |
| Parametros activos | No aplica (modelo denso, `loop_enabled: false` en este run) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 y FP32 maestro) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (BF16 portable e inferencia/evaluación) y `full_state.pt` (FP32 maestro con momentos AdamW y estados RNG) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño `ArchConv-400M` de 24 capas dispuestas en tres bloques de 8 (`8+8+8`), lo que sugiere un trunk configurado para admitir bucle posterior (looped transformer) aunque el run registrado tiene `loop_enabled: false`. La dimensión de modelo es `d=1024`; la atención es Wide-Q Grouped Query Attention con 16 cabezas de consulta, 8 de clave/valor compartidas y dimensión por cabeza `head_dim=128`. La MLP es SwiGLU con dimensión intermedia 3328. Incluye Peri-LN (LayerNorm periférica) y QK-Norm compartida por cabeza, con RoPE de frecuencia base 500 000. El vocabulario es de 49 152 tokens, tomado del tokenizador de `HuggingFaceTB/SmolLM2-360M` con `eos_token_id = 0`, y usa pesos atados entre embedding y cabeza de salida.

El entrenamiento se realizó sobre un flujo determinista de tokens derivado de Dolma-3 (`manifest_dolma3_6t.json`, partición estratificada de shards) con un presupuesto total de 120 000 millones de tokens, `global_batch_tokens` de 1 048 576 y pico de tasa de aprendizaje de 0.002 bajo etiqueta `wsd` (warmup-stable-decay). El campo `s_eff = 2693.08` es un hiperparámetro de escalado del autor sin definición pública en la información disponible. Los checkpoints se publican en dos variantes: `full_<tokens>M/` (estado reanudable completo con pesos maestros FP32, momentos AdamW y RNG por rango) y `weights_<tokens>M/` (solo `model.safetensors` BF16). El repositorio incluye `metrics.jsonl` con pérdida por paso y bits por byte (BPB) por dominio en validación, verificación de integridad vía `sha256sums.json`, y utilidades para ramificar (`fork_from_ckpt`) o reanudar (`checkpoints/rolling_latest`) sobre otro clúster con `torchrun --nproc_per_node=4`.

## Capacidades

- Preentrenamiento autoregresivo de texto en inglés (no se especifican chips y solo logrados "Dolma-3", que es mayoritariamente inglés en el preentrenamiento estándar; no obstante, la model card no explicita los idiomas soportados).
- Generación de texto de longitud variable: es un modelo de preentrenamiento base sin ajuste instructivo descrito en la información.
- Reproducción exacta de un flujo de datos determinista (tokenizador SmolLM2 y manifiesto de shards Dolma-3) para reanudación o ramificación de entrenamiento.
- Ramificación de entrenamiento: posibilidad de activar bucle (`loop_enabled`) desde checkpoints intermedios o aplicar cirugía GQA (`Kafka_Mitosis`) según el flujo de reanudación documentado.
- Evaluación por dominio mediante métricas BPB registradas en `metrics.jsonl`.
- Integración con el marco `kafka_looped` para entrenamiento distribuido vía `torchrun`.
- No se describen soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Reproducibilidad experimental: reconstruir el flujo de tokens con `python -m kafka_looped.data.prepare_dolma3` y el manifiesto `manifest_dolma3_6t.json`, descargar `full_<tokens>M` y reanudar con `fork_from_ckpt` o `rolling_latest` para reproducir el run exactamente en otro clúster. Es adecuado porque se publican pesos FP32, momentos AdamW y RNG por rango.
- Investigación sobre looped transformers: partir de un checkpoint intermedio del trunk `swa3to1` y activar el bucle para comparar pérdida frente al run base, aprovechando que la arquitectura está diseñada como trunk `8+8+8`.
- Cirugía de arquitectura: aplicar el procedimiento `Kafka_Mitosis` de reconfiguración GQA (16Q/8KV) desde un checkpoint intermedio para estudiar el efecto de cabezas compartidas en modelos de ~200M.
- Estudios de curriculum y mezcla de datos: usar `metrics.jsonl` con BPB por dominio para analizar cómo evoluciona el modelado de dominios de Dolma-3 a lo largo de 120B tokens.
- Benchmark de eficiencia en escalado: medir el efecto de `s_eff` y de la tasa de aprendizaje 0.002 con batch global de 1,05M tokens en modelos de 200-250M parámetros para validar hiperparámetros de escalado.
- Punto de partida para ajuste fino: cargar `model.safetensors` BF16 en un marco estándar (por su formato safetensors y config.json) para pruebas de continuación de secuencia o fine-tuning en dominio.
- Docencia y divulgación técnica: usar un repositorio con trazabilidad completa (manifiestos SHA-256, configs YAML, logs de métricas) como ejemplo de entrenamiento reproducible a escala de cientos de millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `metrics.jsonl` con pérdida y BPB por dominio de validación, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos BF16 de 254.857.216 parámetros ocupan aproximadamente 510 MB; con KV cache y activaciones para un contexto típico se puede asumir un rango de 1 a 2 GB en BF16, aunque no hay medición publicada.
- GPU recomendadas: no se especifican; por tamaño, una RTX 4090 (24 GB), A100 80 GB, H100 80 GB y cualquier GPU consumer de 8 GB o más pueden albergar los pesos BF16 en inferencia.
- Cabe en consumer GPU: sí; una RTX 3060/4060 de 8 GB o superior debería ser suficiente en BF16 o cuantizado, sin medir latencia oficial.
- Entrenamiento: el run documentado usa `torchrun --nproc_per_node=4` con `full_state.pt` FP32 (306 MB por copia maestra más momentos AdamW y optimizador), por lo que requiere al menos 4 GPU con memoria suficiente para batch global de 1 048 576 tokens.
- Opciones de despliegue: `model.safetensors` + `config.json` son compatibles en principio con librerías que lean safetensors estándar; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. El entrenamiento usa `kafka_looped.train.trainer`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-swa-trunk-120b` | 254,9M totales (204,5M no embedding) | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Checkpoints de entrenamiento reanudable de 120B tokens |
| `HuggingFaceTB/SmolLM2-360M` | 360M | 2048 (según información pública del autor; no en la disponible) | Apache 2.0 | Hugging Face | Base instructiva popular, mismo tokenizador |
| `kafka-205m-swa3to1-trunk-120B` (run nombrado) | No disponible | No disponible | Apache 2.0 (según el repo) | WandB del autor | Nombre del run registrado en el repositorio |

## Limitaciones y advertencias

- Es un modelo base de preentrenamiento, no ajustado a instrucciones: no debe usarse como asistente conversacional sin fine-tuning posterior.
- El repositorio contiene estados de entrenamiento de gran tamaño (`full_state.pt` FP32 con momentos AdamW y RNG) y métricas internas; se trata de material de investigación, no de un artefacto listo para producción.
- La longitud de contexto no está documentada; la inferencia estándar requiere confirmar `max_position_embeddings` en `config.json`.
- No se documenta la calidad final del modelo tras 120B tokens ni resultados de benchmarks; el run registrado tiene `loop_enabled: false`, por lo que la variante "looped" no está activada en estos checkpoints.
- No se especifican idiomas soportados ni rendimiento fuera de inglés (Dolma-3 es principalmente inglés).
- Los modelos de ~250M parámetros tienen alta tasa de alucinación y capacidad limitada de razonamiento factual sin apoyo externo.
- Riesgo de sesgos heredados del corpus Dolma-3 en dominio técnico e investigación.
- La descarga y verificación (`sha256sums.json`) de checkpoints completos implica varios cientos de MB por carpeta; convertir los archivos `.pt` requiere los scripts del marco `kafka_looped`.
- Aunque la licencia es Apache 2.0, la tarjeta no detalla términos sobre datos o uso comercial; se recomienda leer el README y las dependencias de Dolma-3 antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-swa-trunk-120b
- WandB / CoreWeave (run del autor): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-swa3to1-trunk-120B
- Tokenizador base referenciado: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Repositorio de código genuino no listado; los scripts `kafka_looped` aparecen referenciados en la model card sin URL pública disponible.
