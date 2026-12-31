# arianraje/kafka-205m-loop-200b-ext320b-cd5b

## Resumen

`arianraje/kafka-205m-loop-200b-ext320b-cd5b` es un punto de control intermedio (checkpoint) de un modelo de lenguaje de tipo transformer con bucles ("looped transformer") que forma parte del proyecto de preentrenamiento Kafka, desarrollado por el usuario arianraje. El modelo, denominado internamente `kafka-205m-loop-fork200B-ext320B-cd5B`, se corresponde con la arquitectura `ArchConv-400M`: 24 capas organizadas en tres bloques de 8 (`8+8+8`), dimensión `d=1024`, atención de tipo Wide-Q GQA con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), SwiGLU con dimensión intermedia `3328`, Peri-LN, QK-Norm compartida por cabeza, RoPE con `θ=500k` y embeddings ligados al vocabulario de `HuggingFaceTB/SmolLM2-360M` (`49,152` tokens).

El objetivo del repositorio no es distribuir un modelo listo para producción, sino ofrecer estados completos y reanudables para continuar el entrenamiento o ramificarlo en otro clúster. Incluye pesos maestros en FP32, momentos de AdamW, paso global y número de tokens exactos, estados RNG por rango, además de pesos de inferencia en BF16 y safetensors. El run registra `325.000.000.000` tokens totales con inicio en `320.000.000.000` y un `s_eff` de `2684,36`, lo que lo convierte en un recurso técnico relevante para estudiar la dinámica de transformers con bucles a gran escala y para reproducir exactamente el flujo de tokens determinista sobre Dolma-3.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), `ArchConv-400M` de 24 capas `8+8+8`, Wide-Q GQA 16Q/8KV con `head_dim=128`, SwiGLU `3328`, Peri-LN y QK-Norm compartida por cabeza |
| Parametros totales | 254.857.216 (embeddings: 50.331.648; no-embedding: 204.525.568) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (RoPE con `θ=500k`) |
| Tipos de cuantizacion | no disponible (pesos de inferencia en BF16 y maestros FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (BF16 de inferencia) y `full_state.pt` (FP32 maestro + momentos AdamW + estados RNG) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con bucles: 24 capas dispuestas como tres subtramas de 8 (`loop_enabled: true`), con `d=1024`. La atención es Wide-Q GQA con 16 cabezas de consulta y 8 de clave/valor, `head_dim=128`, `QK-Norm` compartida por cabeza y codificación posicional RoPE con `θ=500k`. El bloque de alimentación hacia adelante usa SwiGLU con dimensión intermedia `3328`, e incorpora Peri-LN. La vocabulería es la de `HuggingFaceTB/SmolLM2-360M` (`49.152` tokens, `eos_token_id = 0`) con embeddings ligados, lo que reduce el coste total del modelo a `254.857.216` parámetros.

El entrenamiento se realizó con batch global de `1.048.576` tokens, `peak_lr = 0,002`, y un esquema WSD (warmup-stable-decay). El run denominado `kafka-205m-loop-fork200B-ext320B-cd5B` parte de `320.000.000.000` tokens y alcanza `325.000.000.000`, con `s_eff = 2684,36`. El flujo de datos proviene de Dolma-3 (`manifest_dolma3_6t.json`, split estratificado determinista por shards). El repositorio registra métricas a nivel de paso y BPB de validación por dominio en `metrics.jsonl`, e incluye una ruta de reanudación exacta sobre otros clústeres (`torchrun --nproc_per_node=4 -m kafka_looped.train.trainer`).

## Capacidades

- Generación de texto autoregresiva sobre el tokenizador de SmolLM2-360M.
- Soporte de reanudación exacta de entrenamiento: estado FP32, momentos AdamW, paso global, tokens vistos y estados RNG por rango.
- Ramificación ("branching") de checkpoints, incluida la cirugía `Kafka_Mitosis` sobre GQA.
- Inferencia y evaluación con pesos BF16 en `model.safetensors` y `config.json` estándar.
- Registro de métricas por dominio mediante BPB (bits por byte) en validación.
- Arquitectura con bucles habilitada (`loop_enabled: true`) para estudiar los efectos de la reutilización de bloques.
- Capacidad multilingüe y de tool calling no disponible en la información proporcionada.

## Casos de uso

- Reproducción exacta de un run de preentrenamiento: cargar `checkpoints/full_<tokens>M/full_state.pt` junto con el manifiesto determinista de Dolma-3 para retomar el entrenamiento en un clúster distinto sin desviación en el flujo de tokens.
- Estudio de transformers con bucles: comparar el comportamiento del modelo con y sin la ruta de bucle (`loop_enabled`) para medir efectos de la reutilización de bloques de 8 capas.
- Investigación en cirugía de atención: aplicar `Kafka_Mitosis` sobre GQA y medir el impacto de recombinar cabezas en un checkpoint intermedio de 254,8M parámetros.
- Análisis de dinámica de optimización: disponer de momentos AdamW y RNG por rango permite estudiar la trayectoria de la pérdida a la altura de `s_eff = 2684,36` tras `325B` tokens.
- Efecto del esquema WSD: la disponibilidad de checkpoints a distintos hitos de tokens permite analizar la curva de BPB por dominio durante la fase de decaimiento.
- Evaluación rápida de un modelo pequeño: los `model.safetensors` BF16 con `config.json` pueden cargarse con `transformers` para tareas de perplexity y BPB en dominios de validación definidos en `val_meta.json`.
- Benchmarking de la tokenización SmolLM2-360M: al reutilizar el vocabulario `49.152` de SmolLM2, se pueden hacer comparativas directas de BPB frente a modelos de tamaño similar de la misma familia de tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en BF16 (`254,8M` parámetros); en cuantizaciones de 4 bits no disponibles en el repositorio, cabría holgadamente por debajo de 1 GB.
- GPU recomendadas: el checkpoint está pensado para entrenamiento distribuido (`torchrun --nproc_per_node=4`), por lo que se recomienda un nodo con 4 GPU de clase A100/H100 para continuar el entrenamiento. Para inferencia BF16, una GPU consumer con 4-8 GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores, siempre que el contexto no sea muy largo.
- Opciones de despliegue: inferencia con `transformers` y `safetensors` (BF16); entrenamiento con `kafka_looped` y `torchrun`. No se indica compatibilidad con vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `arianraje/kafka-205m-loop-200b-ext320b-cd5b` | 254,8M (50,3M emb + 204,5M no emb) | no disponible | Apache 2.0 | checkpoint intermedio de preentrenamiento |
| `HuggingFaceTB/SmolLM2-360M` | ~360M | no disponible | Apache 2.0 | modelo entrenado completo |
| no disponible | — | — | — | — |

La comparativa con SmolLM2-360M se limita al tokenizador compartido (`49.152` tokens); no hay datos de rendimiento comparado en la información disponible.

## Limitaciones y advertencias

- El repositorio contiene checkpoints intermedios de un run en curso (`total_tokens: 325.000.000.000`, `s_eff: 2684,36`), no un modelo entrenado y validado para uso en producción.
- El pipeline no está declarado (`Pipeline: no disponible`) y no se documentan formatos de uso estándar más allá de `transformers` y el código de `kafka_looped`.
- No hay información sobre idiomas soportados, sesgos o comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero sin garantías ni documentación de calidad de salidas.
- Riesgo de alucinación no evaluado: no se publican benchmarks de MMLU, HumanEval, GSM8K ni métricas equivalentes.
- Longitud de contexto no declarada; aunque RoPE con `θ=500k` sugiere soporte de contextos largos, no se especifica la ventana efectiva.
- Los pesos `full_state.pt` (FP32) son necesarios para reanudar el entrenamiento; los `model.safetensors` BF16 son suficientes para inferencia, pero el autor no garantiza coincidencia numerosamente exacta entre ambos en tareas de evaluación.
- La ejecución de reanudación requiere regenerar el manifiesto Dolma-3 (`python -m kafka_looped.data.prepare_dolma3`) y verificar `sha256sums.json`; cualquier desviación invalida la reproducibilidad declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-200b-ext320b-cd5b
- W&B del run: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork200B-ext320B-cd5B
- Tokenizer base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
