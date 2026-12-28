# arianraje/kafka-205m-loop-200b-learned-alpha

## Resumen

`kafka-205m-loop-200b-learned-alpha` es un modelo de lenguaje de tipo transformer con bucles (*looped transformer*) publicado por el usuario arianraje en Hugging Face, derivado de la familia interna `ArchConv-400M` / `kafka-205m-loop-fork200B-learned-alpha`. El repositorio no contiene un modelo final pulido, sino el estado completo de un entrenamiento de preentrenamiento reanudable a 220.000 millones de tokens sobre Dolma-3, con checkpoints intermedios y finales en BF16 y estado completo en FP32 para reanudar o ramificar el entrenamiento en otro clúster.

El modelo tiene 254.857.217 parámetros totales (de los cuales 204.525.569 son no-embebidos y 50.331.648 corresponden a los embeddings), usa 24 capas organizadas en tres bloques de 8 (`8+8+8`) con bucle, dimensión `d=1024`, atención GQA 16Q/8KV con `head_dim=128`, SwiGLU con dimensión intermedia 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE con `θ=500k` y vocabulario de 49.152 tokens tomado de `HuggingFaceTB/SmolLM2-360M`. Su relevancia es experimental: documenta un esquema de entrenamiento con `s_eff=2684.36`, bucle activado, programación WSD y partición determinista de Dolma-3, permitiendo reproducir o bifurcar el entrenamiento en otro clúster.

La licencia es Apache 2.0 y el repositorio ocupa 1.5 GB. No se han publicado datos de evaluación de calidad (benchmarks) ni una descripción de caso de uso final; el propósito declarado es servir como artefacto de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (*looped transformer*), 24 capas en 3 bloques de 8 (`8+8+8`) |
| Parametros totales | 254.857.217 (50.331.648 de embedding + 204.525.569 no embebidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (RoPE con θ=500k, sin ventana declarada) |
| Tipos de cuantizacion | No disponible (pesos en BF16 y estado FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16) y `full_state.pt` (FP32 con momentos AdamW y estados RNG) |

Detalles adicionales de configuración declarados en la model card: dimensión del modelo `d=1024`, atención GQA Wide-Q con 16 cabezas de consulta y 8 de clave/valor, `head_dim=128`, FFN SwiGLU de dimensión 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE `θ=500k`, vocabulario de 49.152 tokens con `eos_token_id=0`, `global_batch_tokens=1048576`, `peak_lr=0.002`, `s_eff=2684.36`, `start_tokens=200.000.000.000` y `total_tokens=220.000.000.000`.

## Arquitectura y entrenamiento

El modelo es un transformer de tipo *looped* (recurrente en profundidad): las 24 capas se agrupan en tres bloques de 8 y, con `loop_enabled: true`, el modelo reutiliza parámetros a lo largo de iteraciones adicionales del bucle. La normalización usa Peri-LN (normalización previa y posterior a cada subcapa) junto con QK-Norm compartida por cabeza, una combinación orientada a estabilizar el entrenamiento cuando se reutilizan bloques repetidamente. La atención emplea Wide-Q GQA (16 cabezas de consulta, 8 de clave/valor con `head_dim=128`), lo que reduce el coste de KV-cache frente a MHA. El FFN es SwiGLU de dimensión intermedia 3328, y la codificación posicional es RoPE con base 500k.

El entrenamiento se realizó sobre Dolma-3 con una partición estratificada determinista de shards (`manifest_dolma3_6t.json`), alcanzando 220.000 millones de tokens a partir de un punto de reanudación en 200.000 millones, con `global_batch_tokens` de 1.048.576 y pico de learning rate de 0.002 bajo un programa WSD (warmup-stable-decay). El sufijo `learned-alpha` indica que la trayectoria del bucle (o su ponderación) se aprendió durante este tramo. No se especifica en la información disponible el uso de RLHF, DPO ni instrucción supervisada; se trata de un modelo estrictamente preentrenado. El valor `s_eff=2684.36` se reporta como métrica efectiva del esquema de bucle, sin definición explícita en la model card.

## Capacidades

- Modelo base de preentrenamiento: genera texto continuando contexto, sin ajuste instruccional declarado.
- Capacidad de razonamiento iterativo en profundidad mediante el bucle de bloques (reutilización de parámetros).
- Tokenización subword compatible con `SmolLM2-360M` (49.152 tokens, `eos_token_id=0`).
- No se declara soporte de tool calling, function calling ni uso como agente.
- No se declara multimodalidad (visión, audio) ni modo de pensamiento explícito.
- Capacidades multilingües: no disponibles en la documentación; dependen de la cobertura de Dolma-3 y del tokenizador heredado.

## Casos de uso

- Investigación sobre transformers con bucles: permite reproducir un entrenamiento con reutilización de parámetros (8+8+8) y comparar arquitecturas recurrentes en profundidad frente a transformers estándar con el mismo presupuesto de parámetros.
- Reproducción determinista de un run de preentrenamiento: el manifiesto `manifest_dolma3_6t.json` y el estado FP32 (`full_state.pt`) permiten reconstruir el flujo exacto de tokens y reanudar el entrenamiento de forma bit a bit en otro clúster.
- Ramificación (*branching*) de experimentos: la card describe `fork_from_ckpt` para lanzar ramas con bucle o una cirugía GQA tipo `Kafka_Mitosis` sin volver a entrenar desde cero, útil para barridos de ablación sobre 220B tokens.
- Estudios de escalado y transferencia entre configuraciones: al tener checkpoints intermedios (`weights_<tokens>M/`) y métricas por dominio (`metrics.jsonl`), se pueden trazar curvas de BPB por dominio de Dolma-3 a lo largo del entrenamiento.
- Investigación sobre la transición desde modelos de 200M a 400M: el repositorio documenta el paso `kafka-205m` → `ArchConv-400M` mediante reanudación de pesos, un caso concreto de expansión de arquitectura con datos ya consumidos.
- Análisis de eficiencia de atención: la combinación Wide-Q GQA + QK-Norm compartida permite medir ahorro de KV-cache y estabilidad con `head_dim=128` en modelos pequeños.
- Evaluación y fine-tuning como base de investigación: para tareas de generación o clasificación de bajo coste en un entorno con una GPU consumer, aunque sin métricas publicadas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única señal pública de rendimiento es `metrics.jsonl`, con log a nivel de paso de entrenamiento y BPB por dominio de validación, cuyo contenido numérico no se ha incluido en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: con 254,9M parámetros, en BF16 se requieren aproximadamente 0,51 GB solo de pesos (alrededor de 0,9-1,2 GB de pico contando activaciones y KV-cache para contextos moderados); en FP16 equivale a lo mismo (~0,51 GB). No hay pesos cuantizados publicados, pero a 250M es viable convertir a GGUF para Q4/Q8.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM es suficiente para inferencia BF16; para reanudar el entrenamiento con estado completo se debe dimensionar según el paralelismo empleado (`torchrun --nproc_per_node=4` en el ejemplo), lo que implica al menos 4 GPUs con memoria suficiente para pesos FP32 (≈1 GB), momentos AdamW (≈2 GB) y activaciones a `batch_tokens=1048576`.
- GPU consumer: cabe sin problemas en RTX 3060 12GB, RTX 4070, RTX 4090 o incluso GPUs integradas con más de 3-4 GB de memoria compartida para inferencia en cuantización baja; para entrenamiento, una RTX 4090 permitiría continuar el run en BF16 con técnicas de ahorro de memoria si se reduce el batch.
- Despliegue: `llama.cpp` u `Ollama` tras conversión a GGUF, `vLLM` y `TGI` (requieren arquitectura compatible estándar, lo que no se confirma con el transformer con bucles), y PyTorch nativo mediante el paquete `kafka_looped`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `arianraje/kafka-205m-loop-200b-learned-alpha` | 254.857.217 | no disponible | Apache 2.0 | Transformer con bucles 8+8+8, preentrenado 220B tokens sobre Dolma-3, artefacto de investigación con estado completo reanudable |
| `HuggingFaceTB/SmolLM2-360M` | ~361M | 8192 tokens (según model card pública) | Apache 2.0 | Modelo base de referencia con el que se comparte tokenizador; no usa bucle en profundidad ni Wide-Q GQA |
| `HuggingFaceTB/SmolLM2-135M` | ~135M | 8192 tokens | Apache 2.0 | Alternativa más pequeña en la misma familia; no publica el mismo esquema de loop |
| `kafka-205m-loop-fork200B-learned-alpha` (run referenciado) | 254.857.217 | no disponible | Apache 2.0 (según este repo) | Run original de la misma arquitectura del que este repositorio es continuación; su ficha no está disponible en la información proporcionada |

Los valores de contexto y rendimiento comparativo no están disponibles para el modelo principal en la información proporcionada; las cifras de SmolLM2 son de conocimiento previo y se incluyen solo como referencia estructural.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo ni RLHF/DPO declarado: no está pensado para uso en producción como asistente sin fine-tuning posterior.
- No se publican benchmarks, evaluación de seguridad ni métricas de calidad; no es posible comparar objetivamente con alternativas de su tamaño.
- Riesgo elevado de alucinación y de continuar texto de forma incoherente en contextos que no se parecen a Dolma-3, al no haber alineamiento.
- La arquitectura con bucles (*looped transformer*) puede no ser compatible con los runners estándar (`vLLM`, `llama.cpp`, `Ollama`) sin una conversión o soporte específico del paquete `kafka_looped`.
- No se documentan idiomas soportados ni longitudes de contexto evaluadas; el uso de RoPE con θ=500k sugiere capacidad de contextos largos, pero no está validado.
- El repositorio incluye estados completos de entrenamiento (FP32, momentos AdamW, RNG por rank), lo que requiere verificar `sha256sums.json` antes de reanudar para evitar corrupción del estado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no tiene garantías de calidad y el autor no declara soporte ni mantenimiento.
- El run referenciado en W&B (`https://forge.coreweave.com/...`) está alojado en un servicio de WandB privado del autor; las métricas no son verificables públicamente.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-200b-learned-alpha
- Run de W&B referenciado: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork200B-learned-alpha
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset referenciado (Dolma-3): no disponible en la información proporcionada (sin enlace directo en la model card)
- Paquete de entrenamiento `kafka_looped`: no disponible en la información proporcionada (sin URL en la model card)
