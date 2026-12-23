# arianraje/kafka-205m-loop-10b-abrupt

## Resumen

`arianraje/kafka-205m-loop-10b-abrupt` es un checkpoint de entrenamiento (no un modelo final listo para uso general) publicado por el usuario arianraje. Contiene el estado completo y reanudable de un modelo transformer con mecanismo de bucle (looped transformer) de arquitectura `ArchConv-400M`, entrenado sobre el dataset Dolma-3 con un presupuesto de tokens que va de 10.000 millones a 30.000 millones en una ejecución denominada `kafka-205m-loop-fork10B-to-30B-abrupt`.

El modelo tiene 254.857.216 parámetros totales (50.331.648 en embeddings y 204.525.568 no-embedding), 24 capas organizadas en tres bloques de 8 (`8+8+8`), dimensión oculta `d=1024`, atención GQA con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), SwiGLU con dimensión intermedia 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE con `θ=500k` y vocabulario de 49.152 tokens tomado de `HuggingFaceTB/SmolLM2-360M`. El repositorio ocupa 0,5 GB e incluye checkpoints completos (pesos maestros FP32, momentos AdamW, estado de RNG y paso global) pensados para reanudar o ramificar el entrenamiento en otro clúster.

Su relevancia es metodológica: documenta un pipeline reproducible de preentrenamiento con schedule WSD (warmup-stable-decay), tokenizador y vocabulario abiertos, manifiesto determinista de shards de Dolma-3 y checkpoints intermedios en BF16 para evaluación. No es un modelo instructivo ni tiene datos publicados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer), `ArchConv-400M`, 24 capas en 3 bloques de 8 (`8+8+8`) |
| Parametros totales | 254.857.216 (50.331.648 de embedding + 204.525.568 no-embedding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 y FP32; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y `.pt` (estado completo FP32) |

Otras especificaciones técnicas extraídas de la model card:

| Parametro | Valor |
|---|---|
| Dimensión oculta (`d`) | 1024 |
| Cabezas de atención | 16 Q / 8 KV (GQA Wide-Q), `head_dim=128` |
| MLP | SwiGLU, dimensión intermedia 3328 |
| Normalización | Peri-LN + QK-Norm compartida por cabeza |
| RoPE | `θ=500k` |
| Vocabulario | 49.152 tokens (tokenizador de `HuggingFaceTB/SmolLM2-360M`, `eos_token_id=0`) |
| Tokens de entrenamiento | De 10.000 M a 30.000 M (ejecución `fork10B-to-30B`) |
| Batch global | 1.048.576 tokens |
| LR pico | 0,002 |
| Schedule | WSD (warmup-stable-decay), `s_eff=2693.08` |
| Dataset | Dolma-3 (manifiesto determinista `manifest_dolma3_6t.json`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con bucle: 24 capas dispuestas en tres bloques de 8 que se ejecutan de forma iterativa (el bucle está activado, `loop_enabled: true`). La atención usa GQA con 16 cabezas de consulta y 8 de clave/valor, con `head_dim=128`, y aplica QK-Norm compartida por cabeza junto con Peri-LN. El MLP es SwiGLU con dimensión intermedia 3328. Las posiciones se codifican con RoPE de `θ=500k`, lo que sugiere intención de soportar contextos largos, aunque no se declara la longitud máxima efectiva.

El entrenamiento parte de 10.000 millones de tokens y continúa hasta 30.000 millones en la ejecución `kafka-205m-loop-fork10B-to-30B-abrupt`, con batch global de 1.048.576 tokens, LR pico 0,002 y schedule WSD. Los datos provienen de Dolma-3, con un manifiesto determinista de shards (`manifest_dolma3_6t.json`) que permite reconstruir el flujo exacto de tokens mediante `python -m kafka_looped.data.prepare_dolma3`. No se documenta RLHF, DPO ni ajuste por instrucciones: es un checkpoint de preentrenamiento puro. El repositorio incluye métricas por paso y validación por dominio en bits por byte (`metrics.jsonl`).

## Capacidades

- Generación de texto autoregresiva en modo preentrenamiento (completado de secuencias), sin ajuste instructivo declarado.
- Modelado de lenguaje base: predicción del siguiente token sobre texto de Dolma-3.
- Entrenamiento reanudable y ramificable: checkpoints con pesos maestros FP32, momentos AdamW, paso global, tokens vistos y estados de RNG por rango.
- Soporte de cirugía de arquitectura (`Kafka_Mitosis` GQA surgery) para ramificar el entrenamiento con cambios en la atención.
- Evaluación intermedia mediante checkpoints BF16 portables (`model.safetensors`) con `config.json` y `meta.json`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación sobre looped transformers: el checkpoint permite estudiar el efecto del número de iteraciones del bucle en la pérdida y en la validación por dominio usando `metrics.jsonl` y los checkpoints intermedios.
- Reanudación de preentrenamiento en otro clúster: descargando `checkpoints/full_<tokens>M/`, verificando `sha256sums.json` y apuntando `checkpoints/rolling_latest` en el YAML, se continúa el entrenamiento exacto con `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer`.
- Ramificación de experimentos (`fork_from_ckpt`): a partir de un checkpoint de 10.000 M de tokens se pueden lanzar ramas con cambios de hiperparámetros o de arquitectura sin repetir el coste de los primeros 10.000 M.
- Reproducción de pipelines de datos: el manifiesto determinista de Dolma-3 permite reconstruir el flujo exacto de tokens para auditorías de datos o comparaciones controladas entre ejecuciones.
- Estudio de schedules WSD: con LR pico 0,002 y `s_eff=2693.08`, el modelo sirve como caso de referencia para analizar la fase de decaimiento en presupuestos de 30.000 M de tokens.
- Base para ajuste posterior: los pesos BF16 en safetensors con tokenizador de SmolLM2-360M pueden servir como punto de partida para fine-tuning en tareas concretas, aunque no hay evaluación publicada de su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia `metrics.jsonl` con pérdida de entrenamiento y BPB de validación por dominio, sin valores numéricos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,5 GB de pesos (254,9 M de parámetros × 2 bytes) más overhead de activaciones y caché KV; el repositorio completo ocupa 0,5 GB.
- VRAM estimada para reanudar entrenamiento completo: los pesos maestros FP32 (≈1 GB), momentos AdamW FP32 (≈2 GB) y estados adicionales elevan el requisito muy por encima de la inferencia; no se especifica el consumo real.
- GPU recomendadas: el script de entrenamiento usa `torchrun --nproc_per_node=4`, lo que indica configuración multi-GPU de 4 dispositivos; no se detalla el modelo de GPU.
- Cabe en GPU de consumo: sí para inferencia en BF16 (≈0,5 GB de pesos), en cualquier GPU con al menos 1-2 GB de VRAM libre; para entrenamiento completo no hay datos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato safetensors BF16 es compatible con cargadores estándar de Hugging Face, pero no hay confirmación de soporte en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `arianraje/kafka-205m-loop-10b-abrupt` | 254,9 M totales (204,5 M no-embedding) | No disponible | Apache 2.0 | Looped transformer, checkpoint de preentrenamiento, sin benchmarks |
| `HuggingFaceTB/SmolLM2-360M` | 360 M | No disponible en esta ficha | Apache 2.0 | Modelo base de referencia; comparte tokenizador y vocabulario (49.152) |
| `HuggingFaceTB/SmolLM2-135M` | 135 M | No disponible en esta ficha | Apache 2.0 | Alternativa de menor tamaño de la misma familia de tokenizador |

La comparación es limitada: el checkpoint de Kafka no publica métricas de calidad, por lo que no se puede establecer una comparación de rendimiento con SmolLM2-360M más allá del tamaño y del vocabulario compartido.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento, no un modelo ajustado por instrucciones: no se espera un comportamiento fiable de chat, tool calling ni seguimiento de instrucciones.
- No hay benchmarks publicados; se desconoce su calidad frente a modelos de tamaño similar.
- No se declara la longitud de contexto efectiva, aunque RoPE con `θ=500k` sugiere entrenamiento con contextos largos.
- No se especifican los idiomas cubiertos; Dolma-3 es mayoritariamente inglés, pero la model card no lo confirma.
- El repositorio incluye estados de entrenamiento (pesos FP32, momentos AdamW, RNG) que no son necesarios para inferencia y aumentan el tamaño de descarga.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin evaluación no hay garantías de idoneidad en producción.
- El campo `pipeline` no está definido en Hugging Face, por lo que la carga automática con `pipeline()` puede requerir configuración manual.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-10b-abrupt
- W&B (proyecto de entrenamiento): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork10B-to-30B-abrupt
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
