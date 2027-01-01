# arianraje/kafka-205m-cosine-loop-80b

## Resumen

`arianraje/kafka-205m-cosine-loop-80b` es un paquete de checkpoints reanudables y ramificables para el modelo `kafka-205m-cosine-loop-fork80B`, una variante de la arquitectura ArchConv-400M desarrollada por el usuario arianraje. El modelo es un transformer "looped" (con bucle de capas) de 254,8 millones de parametros totales (204,5M no-embedding) entrenado en Dolma-3 hasta 100.000 millones de tokens, partiendo de un checkpoint en el paso 80.000 millones con una tasa de aprendizaje coseno.

Su relevancia es de investigacion: permite reproducir exactamente el flujo de tokens (stream determinista via `manifest_dolma3_6t.json`), reanudar el entrenamiento en otro cluster o ramificar el modelo mediante cirugia GQA (`Kafka_Mitosis`). Incluye estado FP32 completo (pesos, momentos AdamW, RNG por rango) ademas de pesos BF16 en safetensors para inferencia y evaluacion.

El repo ocupa 0,5 GB y contiene configuracion de entrenamiento, tokenizer (heredado de HuggingFaceTB/SmolLM2-360M), checkpoints intermedios y metricas por paso y por dominio (BPB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped, 24 capas en grupos 8+8+8, d=1024, GQA 16Q/8KV (Wide-Q, head_dim=128), SwiGLU 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE theta=500k |
| Parametros totales | 254.857.216 (204.525.568 no-embedding + 50.331.648 embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (RoPE con theta=500k, ventana exacta no especificada) |
| Tipos de cuantizacion | no disponible (solo pesos BF16 y FP32 master en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) + full_state.pt (FP32, para reanudar) |

## Arquitectura y entrenamiento

ArchConv-400M es un transformer con un bucle de capas (looped transformer): 24 capas organizadas en tres grupos de 8 (8+8+8), dimension de modelo d=1024, atencion GQA con 16 cabezas de consulta y 8 de clave/valor con head_dim=128 ("Wide-Q"), MLP SwiGLU con dimension intermedia 3328, Peri-LN y QK-Norm compartida por cabeza. Usa RoPE con theta=500k y vocabulario de 49.152 tokens tomado del tokenizer de SmolLM2-360M (eos_token_id=0).

El entrenamiento parte del paso 80.000 millones de tokens y llega hasta 100.000 millones, con *global_batch_tokens* de 1.048.576, pico de learning rate 0,002 y un calendario tipo WSD/coseno (`loop_enabled=true`, `s_eff=2693.08`). El dataset es un split estratificado y determinista de Dolma-3 (6T), reconstruible mediante `kafka_looped.data.prepare_dolma3` a partir de `manifest_dolma3_6t.json`. Se registran metricas por paso y validacion por dominio en BPB. No se menciona RLHF/DPO; es solo preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles (el dataset Dolma-3 es predominantemente ingles); idiomas concretos no declarados.
- Modelo base sin ajuste por instrucciones: no hay garantia de seguir instrucciones ni de formato conversacional.
- Inferencia y evaluacion con pesos BF16 en safetensors y configuracion HF-compatible.
- Reanudacion exacta de entrenamiento en otro cluster (pesos FP32, momentos AdamW, estado RNG, paso global y tokens vistos).
- Ramificacion ("forks") del entrenamiento y cirugia GQA (`Kafka_Mitosis`).
- Trazabilidad reproducible del stream de tokens via manifiesto determinista.
- Evaluacion por dominio en BPB mediante `metrics.jsonl`.
- No consta tool calling, function calling, modo pensamiento, vision ni audio.

## Casos de uso

- Investigacion sobre transformers con bucle de capas: comparar el rendimiento de la variante looped frente al modelo no-loopado de mismo presupuesto mediante ramificacion desde el checkpoint de 80B tokens.
- Reproduccion determinista de experimentos: el manifiesto `manifest_dolma3_6t.json` y `prepare_dolma3` permiten generar el mismo flujo de tokens en otro cluster y verificar `sha256sums.json`.
- Reanudacion de entrenamiento en infraestructura distinta: copiar `checkpoints/full_<tokens>M/` y lanzar `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer` con `rolling_latest`.
- Estudio de escalado y calendarios de learning rate: analizar `metrics.jsonl` para seguir BPB por dominio y por paso en la transicion 80B-100B con coseno.
- Cirugia arquitectonica GQA/`Kafka_Mitosis`: experimentar con cambios en el numero de cabezas o grupos de bucle partiendo del estado completo.
- Evaluacion de modelos base pequenos (~255M parametros) en tareas de lenguaje: usar los pesos BF16 para benchmarks de perplejidad o BPB sobre validacion.
- Analisis forense de entrenamiento: inspeccionar momentos AdamW FP32 y RNG para depurar inestabilidades o diferencias entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repo incluye `metrics.jsonl` con BPB por paso y validacion por dominio, pero no se aportan cifras concretas en la model card.

## Requisitos de hardware

- VRAM para inferencia BF16: ~0,5 GB de pesos; con overhead de activaciones y cache KV, cabe holgadamente en cualquier GPU consumer de 8 GB o menos, e incluso en CPU.
- VRAM para reanudar entrenamiento: el estado completo FP32 (pesos + momentos AdamW) ronda 3-4 GB por copia; el README indica lanzamiento con 4 procesos (`--nproc_per_node=4`), lo que sugiere configuracion multi-GPU.
- GPU recomendadas: consumer (RTX 3060/4060/4090) para inferencia; A100/H100 o GPUs consumer con >=16 GB por rango para reanudar entrenamiento con el batch indicado (1.048.576 tokens globales).
- Despliegue: pesos safetensors compatibles con `transformers`; aunque no se declara soporte explicito de vLLM, llama.cpp u Ollama, la arquitectura custom (looped, Peri-LN, QK-Norm) probablemente requiera codigo de modelado propio del repositorio `kafka_looped`, no el `AutoModel` generico.
- Latencia y throughput: no disponibles; por tamano (~255M) se espera alta velocidad en GPU consumer, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Uso |
|---|---|---|---|---|---|
| kafka-205m-cosine-loop-80b | 254,8M totales (204,5M no-embed) | no disponible | Looped transformer 8+8+8, GQA, SwiGLU | Apache 2.0 | Checkpoints de preentrenamiento reanudables |
| SmolLM2-360M (HuggingFaceTB) | 361M | 2k/8k (segun variante) | Transformer denso estandar | Apache 2.0 | Modelo base + instrucciones |
| Qwen2.5-0.5B | 494M | 32k | Transformer denso GQA | Apache 2.0 | Base + instruct |
| SmolLM2-135M | 135M | 2k | Transformer denso | Apache 2.0 | Base + instruct |

La diferencia clave es el caracter experimental (capas en bucle, Peri-LN, QK-Norm por cabeza) y el foco en reanudacion reproducible, no en rendimiento de producto.

## Limitaciones y advertencias

- Es un modelo base de preentrenamiento sin ajuste de instrucciones: no debe usarse directamente como asistente conversacional.
- Solamente se ha entrenado hasta 100.000 millones de tokens con pico de LR 0,002; no hay evaluacion publicado de calidad.
- El idioma efectivo depende de Dolma-3 (mayoritariamente ingles); no se declara soporte multilingue.
- La arquitectura looped y componentes no estandar (Peri-LN, QK-Norm compartida, Wide-Q) pueden no funcionar en runtimes genericos (llama.cpp, vLLM sin parcheo); requiere el codigo `kafka_looped`.
- Revision con 0 descargas y 0 likes y fecha de subida reciente: no existe validacion independiente.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el checkpoint es de investigacion y carece de garantias de robustez; advertencia de sesgos heredados de Dolma-3 (contenido web sin filtrar del todo).
- Riesgo de alucinacion propio de modelos base pequenos y de entrenamiento parcial en el calendario coseno (la ejecucion finaliza con LR decayendo, pero no se declara ajuste fino posterior).

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-cosine-loop-80b
- W&B (run del entrenamiento): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-cosine-loop-fork80B
- Tokenizer base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset: Dolma-3 (referencia, no se aporta URL en la informacion disponible)
