# arianraje/kafka-archconv-400m-trunk-320b-cd5b

## Resumen

`arianraje/kafka-archconv-400m-trunk-320b-cd5b` es un checkpoint de preentrenamiento de la arquitectura ArchConv-400M, un transformer denso de 24 capas organizadas en tres bloques de 8 (8+8+8), con dimensión de modelo d=1024 y mecanismo de atención Wide-Q GQA (16 cabezas de consulta y 8 de clave/valor, head_dim=128). El modelo cuenta con 396,5M de parámetros no pertenecientes a embeddings y 446,8M parámetros totales, e incorpora SwiGLU con dimensión intermedia de 3328, Peri-LN, QK-Norm compartida por cabeza y RoPE con theta=500k.

Lo relevante de este checkpoint no es su rendimiento final, sino su función como estado de entrenamiento reanudable y ramificable. Corresponde a una ejecución de preentrenamiento con 325.000M de tokens totales sobre Dolma-3, de los cuales este checkpoint marca el estado en 320.000M de tokens, con batch global de 1.048.576 tokens, learning rate pico de 0,002 y planificación WSD. Incluye pesos maestros FP32, momentos AdamW FP32, paso global exacto, tokens vistos y estados RNG por rango, lo que permite reanudar en otro clúster o bifurcar el entrenamiento.

El tokenizador es el de `HuggingFaceTB/SmolLM2-360M` con vocabulario de 49.152 entradas y eos_token_id=0. El repositorio está publicado con licencia Apache 2.0 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (looped-transformer deshabilitado en esta ejecución, loop_enabled=false), 24 capas en 8+8+8, Wide-Q GQA 16Q/8KV con head_dim=128, SwiGLU 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE theta=500k |
| Parametros totales | 446.798.848 (446,8M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos BF16 y FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 para inferencia y evaluación) y .pt (FP32 con estado completo de entrenamiento) |

## Arquitectura y entrenamiento

ArchConv-400M es un transformer denso con 24 capas agrupadas en tres segmentos de 8. Emplea Grouped-Query Attention en configuración Wide-Q: 16 cabezas de consulta y 8 de clave/valor con head_dim=128, lo que reduce el coste de memoria de KV frente a la atención multi-cabeza completa. Cada capa incorpora SwiGLU con dimensión intermedia de 3328, normalización Peri-LN (LayerNorm aplicada antes y después de cada subcapa) y QK-Norm compartida por cabeza. La codificación posicional usa RoPE con theta=500k, un valor elevado orientado a contextos largos. El vocabulario está tomado del tokenizador de SmolLM2-360M (49.152 tokens) y los embeddings están separados, con 50.331.648 parámetros en la capa de embeddings frente a 396.467.200 en el resto del modelo.

El entrenamiento se realizó sobre Dolma-3 con un plan de 325.000M de tokens, batch global de 1.048.576 tokens y pico de learning rate de 0,002 con planificación WSD (warmup-stable-decay). Este checkpoint concreto corresponde al estado en 320.000M de tokens, con s_eff=2684,36. El repositorio incluye el manifiesto determinista de partición estratificada de shards de Dolma-3 (`manifest_dolma3_6t.json`), metadatos de entrenamiento y validación (`dataset_meta.json`, `val_meta.json`) y un registro `metrics.jsonl` con métricas de BPB por paso y por dominio de validación. No hay información sobre RLHF, DPO ni ajuste por instrucciones: se trata exclusivamente de un checkpoint de preentrenamiento base.

## Capacidades

- Generación de texto autorregresiva como modelo de lenguaje base preentrenado.
- Capacidad de continuación y modelado de lenguaje, evaluada mediante métricas de BPB por dominio en `metrics.jsonl`.
- Reanudación exacta de entrenamiento en otro clúster mediante `full_state.pt` con pesos maestros FP32, momentos AdamW, paso global, tokens vistos y estados RNG por rango.
- Bifurcación de entrenamiento (branching) mediante el parámetro `fork_from_ckpt`, pensado para ramas con bucle (`looped branch`) o cirugía GQA de tipo `Kafka_Mitosis`.
- Reproducción determinista del flujo de tokens a partir del manifiesto de Dolma-3 incluido.
- Verificación de integridad de checkpoints mediante `sha256sums.json`.
- Capacidad de tool calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento: no disponible en la información proporcionada (el checkpoint no está ajustado para instrucciones ni herramientas).

## Casos de uso

- Reanudación de preentrenamiento a gran escala en otro clúster: el estado completo de `checkpoints/full_320000M/` permite migrar la ejecución sin perder el paso global, los momentos AdamW ni los estados RNG por rango, y continuar desde los 320.000M hasta los 325.000M de tokens del plan.
- Bifurcación experimental de arquitecturas: con `fork_from_ckpt` se puede lanzar una rama con bucle habilitado (`loop_enabled=true`) partiendo de los pesos y el optimizador de este checkpoint, manteniendo el mismo flujo de tokens determinista del manifiesto de Dolma-3.
- Investigación en cirugía de atención GQA: el checkpoint proporciona un punto de partida entrenado para aplicar transformaciones de cabezas (GQA surgery) y comparar estabilidad o métricas de validación por dominio con la línea base.
- Estudios de leyes de escalado y planificación WSD: el registro `metrics.jsonl` con BPB por paso y por dominio permite analizar la dinámica de la fase de decaimiento final del schedule WSD sin volver a entrenar.
- Benchmarking de arquitecturas alternativas: archconv-400m sirve como línea base densa de ~400M de parámetros no-embeddings con la que comparar modelos del mismo tamaño sobre el mismo tokenizador (SmolLM2-360M) y el mismo corpus.
- Evaluación de reproducibilidad de datos: el manifiesto estratificado de Dolma-3 permite reconstruir exactamente el flujo de tokens y validar que dos ejecuciones en clústeres distintos consumen la misma secuencia.
- Fine-tuning posterior sobre dominio específico: los pesos BF16 en `model.safetensors` permiten partir de un modelo base de 446,8M de parámetros con RoPE theta=500k para ajuste supervisado o continuación de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos BF16 de 446,8M de parámetros, aproximadamente 0,9 GB solo de pesos, algo más de 1 GB contando activaciones y caché KV en contextos moderados. Para entrenamiento y reanudación completa, `full_state.pt` incluye pesos FP32 y momentos AdamW FP32, e incluso estado RNG por rango: aproximadamente 4 bytes × 3 × 446,8M = ~5,4 GB solo de estado de modelo y optimizador, más activaciones y gradientes.
- GPU recomendadas: la información del repositorio menciona `torchrun --nproc_per_node=4` como comando de reanudación, lo que indica una ejecución de referencia con 4 GPUs; no se especifica el modelo de GPU empleado. No hay datos de latencia ni throughput.
- GPU de consumo: los pesos BF16 (~1 GB) caben sin problema en GPUs consumer (RTX 3060 12 GB, RTX 4070, RTX 4090, etc.). El estado completo de entrenamiento será más exigente por los momentos AdamW y las activaciones.
- Opciones de despliegue: no se listan en el repositorio. Inferencia con `model.safetensors` estándar vía transformers; reanudación de entrenamiento mediante `kafka_looped.train.trainer` con `torchrun --nproc_per_node=4`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (no-emb / total) | Contexto | Licencia | Notas |
|---|---|---|---|---|
| arianraje/kafka-archconv-400m-trunk-320b-cd5b | 396,5M / 446,8M | no disponible | Apache 2.0 | Checkpoint de preentrenamiento en 320B tokens de un plan de 325B, con estado de reanudación completo |
| HuggingFaceTB/SmolLM2-360M | 360M (total) | no disponible | Apache 2.0 | Mismo tokenizador (49.152 entradas); modelo base de referencia de tamaño comparable |
| SmolLM2-360M-Instruct | 360M (total) | no disponible | Apache 2.0 | Versión ajustada para instrucciones del anterior; herramienta comparativa de despliegue, no de preentrenamiento |
| Otros checkpoints del mismo autor (archconv-400m, variantes trunk/looped) | 396,5M / 446,8M | no disponible | Apache 2.0 | Misma arquitectura, distinto punto del schedule y posiblemente con `loop_enabled` distinto |

La comparativa se limita a modelos con los que se comparte tokenizador o arquitectura. No hay datos de rendimiento publicados en el repositorio que permitan comparar métricas de BPB o de benchmarks estándar frente a estos modelos.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento base: no está ajustado para instrucciones ni para chat, por lo que puede generar texto incoherente o repetitivo en uso conversacional.
- No hay información sobre longitud de contexto efectiva, aunque RoPE theta=500k sugiere una orientación a contextos largos que no está validada en el repositorio.
- No se declaran idiomas soportados ni composición multilingüe del corpus; aunque Dolma-3 es multilingüe, no se detalla el reparto.
- Riesgo de alucinación y sesgos típicos de modelos preentrenados de 400M; no se documentan evaluaciones de seguridad, sesgo ni toxicidad.
- El repositorio no cuenta con descargas ni likes, y `pipeline` no está definido: el uso se orienta a investigación y reproducción de entrenamiento, no a producción directa.
- Para reanudar el entrenamiento es necesario reconstruir el flujo de tokens desde `manifest_dolma3_6t.json` con `python -m kafka_looped.data.prepare_dolma3`, lo que implica acceso al corpus Dolma-3 y al paquete `kafka_looped`, no distribuido en el repositorio.
- La verificación de integridad con `sha256sums.json` es obligatoria antes de usar `full_state.pt`, dado el tamaño y la naturaleza del estado completo.
- Licencia Apache 2.0: uso comercial permitido sin restricciones adicionales, pero no exime de revisar el régimen de uso de Dolma-3 si se reutilizan datos o derivados del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianraje/kafka-archconv-400m-trunk-320b-cd5b
- Tokenizador base (HuggingFaceTB/SmolLM2-360M): https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Panel de entrenamiento (W&B, URL referenciada en el repositorio): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/archconv-400m-trunk-320B-cd5B
