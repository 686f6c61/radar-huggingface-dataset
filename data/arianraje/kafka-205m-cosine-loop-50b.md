# arianraje/kafka-205m-cosine-loop-50b

## Resumen

`arianraje/kafka-205m-cosine-loop-50b` es un punto de control intermedio de un modelo de lenguaje de tipo transformer con bucles ("looped transformer") desarrollado bajo el proyecto Kafka por el usuario `arianraje`. Pertenece a la familia de arquitecturas ArchConv-400M y forma parte de una ejecución de preentrenamiento que abarca de 50.000 a 70.000 millones de tokens, con un tamaño total de 254.857.216 parámetros (de los cuales 204.525.568 no corresponden a embeddings).

El modelo está pensado como material de investigación para reanudación determinista de entrenamiento entre clústeres y bifurcación (branching) del proceso de preentrenamiento, no como un modelo listo para producción. La ficha técnica del modelo describe una arquitectura de 24 capas organizadas en tres bloques `8+8+8` con reutilización de capas (loop), dimensión de modelo `d=1024`, atención GQA con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), activación SwiGLU de dimensión `3328`, normalización Peri-LN con QK-Norm compartida por cabeza y RoPE con `θ=500k`.

Es relevante en el contexto de la investigación abierta sobre arquitecturas eficientes: los transformers con bucle reutilizan bloques para escalar efectivamente la profundidad computacional sin aumentar proporcionalmente el coste de memoria de parámetros. La publicación de estados completos reanudables (pesos maestros FP32, momentos AdamW, estados RNG por ranking y `step` global) es poco común y facilita reproducir exactamente una curva de entrenamiento en otro clúster.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (ArchConv-400M), 24 capas en 3 bloques `8+8+8`, Wide-Q GQA 16Q/8KV con `head_dim=128`, SwiGLU 3328, Peri-LN + QK-Norm compartida por cabeza, RoPE θ=500k |
| Parametros totales | 254.857.216 (aprox. 255M) |
| Parametros activos | No es MoE; la reutilización de bloques por bucle reduce el coste efectivo en inferencia |
| Longitud de contexto | No disponible (la config solo cita RoPE θ=500k, sin ventana máxima declarada) |
| Tipos de cuantizacion | No disponible (solo se publican pesos BF16 y estados FP32) |
| Idiomas soportados | No disponibles (usa el vocabulario de SmolLM2-360M) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16) y `full_state.pt` (PyTorch, FP32) |

## Arquitectura y entrenamiento

El modelo sigue una topología de transformer con bucles: 24 capas divididas en tres bloques de 8 que se reutilizan en iteraciones sucesivas mediante un mecanismo de "loop". La atención completa usa GQA con 16 cabezas de consulta y 8 de clave/valor y `head_dim=128`, lo que reduce la huella de KV-cache respecto a atención multi-cabeza clásica. Las capas incluyen Peri-LN, QK-Norm compartida por cabeza y RoPE con `θ=500k`. El Módulo FFN emplea SwiGLU con dimensión intermedia 3328 y el tokenizador es el de `HuggingFaceTB/SmolLM2-360M` (vocabulario de 49.152 entradas, `eos_token_id=0`).

El entrenamiento se realizó sobre Dolma-3 con un reparto estratificado determinista de shards documentado en `manifest_dolma3_6t.json` (hasta 6T tokens disponibles), con `global_batch_tokens = 1.048.576`, `peak_lr = 0.002` y una programación de tipo WSD (warmup-stable-decay, sugerida por el tag `wsd`). El run cubre de 50.000 a 70.000 millones de tokens y tiene `s_eff = 2693.08`. La arquitectura del proyecto ("Kafka") permite "mitosis" o bifurcación de entrenamiento mediante cirugía GQA, tal y como indican las instrucciones de resume/branch de la model card.

## Capacidades

- Generación de texto autorregresiva con el tokenizador de SmolLM2-360M.
- Preentrenamiento base (no está documentado como instruction-tuned ni alineado con RLHF/DPO).
- Reanudación exacta de entrenamiento en otro clúster a partir de `full_state.pt` (pesos FP32 + momentos AdamW + estados RNG por rango + step global + tokens vistos).
- Bifurcación ("branching") del entrenamiento con modificaciones estructurales como la cirugía GQA del proyecto Kafka.
- Validación por dominio con métrica de bits por byte (BPB) registrada en `metrics.jsonl`.
- No hay evidencia documentada de soporte de tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Investigación sobre transformers con bucle: comparar el impacto de reutilizar bloques (`8+8+8`) frente a profundidad densa a presupuesto de parámetros similar, partiendo de un punto de control reproducible.
- Reanudación determinista de entrenamiento entre clústeres: usar `full_state.pt` con `torchrun --nproc_per_node=4` para continuar los 20.000 millones de tokens restantes hasta 70B sin perder estado RNG ni optimizador.
- Bifurcación de experimentos: crear ramas de entrenamiento con cambios en la topología (por ejemplo, "Kafka_Mitosis" GQA surgery) sin partir desde cero.
- Estudio de programación de learning rate WSD: el `metrics.jsonl` a nivel de paso y por dominio permite analizar la fase de decay a partir del token 50B.
- Evaluación de scaling laws: comparar BPB por dominio a 50B tokens frente a otros checkpoints intermedios de la misma run.
- Análisis de eficiencia de memoria de inferencia: la combinación de GQA y bucle reduce el coste de KV-cache, adecuada para estudiar el compromiso calidad/eficiencia en modelos de ~255M parámetros.
- Fine-tuning posterior para tareas con vocabulario SmolLM2 (clasificación de texto, perplejidad, generación corta), aprovechando compatibilidad con `safetensors` y configs estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente indica que `metrics.jsonl` contiene "step-level training and per-domain validation BPB log", pero no incluye valores concretos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~510 MB de pesos (255M × 2 bytes) más overhead de activaciones y KV-cache; cómodamente por debajo de 4 GB en cualquier configuración práctica.
- Para entrenamiento reanudable con estado completo: el `full_state.pt` incluye pesos FP32 y momentos AdamW FP32 (dos tensores de igual tamaño), lo que supone del orden de ~3 GB solo para el estado, más activaciones; la card menciona `--nproc_per_node=4`, por lo que se asume entrenamiento en 4 GPUs.
- GPU recomendadas para reanudar entrenamiento: A100, H100 o similar de 40–80 GB (no hay tamaño exacto recomendado en la documentación).
- GPU de consumo: el modelo en BF16 cabe en RTX 3080/4080/4090 y similares con margen amplio. Para reanudar entrenamiento completo conviene al menos 24 GB combinados entre las 4 GPUs.
- Opciones de despliegue: `safetensors` + `config.json` permiten cargar con `transformers` o `vLLM` una vez registrada la arquitectura (no se documenta soporte nativo en `transformers`, `llama.cpp` u `Ollama`). La card no menciona conversiones cuantizadas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-cosine-loop-50b` | 254,9M (204,5M no-embed) | Looped transformer 8+8+8, GQA 16Q/8KV | No disponible | Apache 2.0 | Checkpoint intermedio de preentrenamiento con estado reanudable |
| `HuggingFaceTB/SmolLM2-360M` | ~362M | Transformer denso, GQA | 8.192 tokens (referencia pública) | Apache 2.0 | Modelo base de referencia usado por el tokenizador; ampliamente evaluado |
| `HuggingFaceTB/SmolLM2-135M` | ~135M | Transformer denso, GQA | 8.192 tokens (referencia pública) | Apache 2.0 | Alternativa más pequeña para entornos muy limitados |

Nota: los valores de SmolLM2 se basan en documentación pública de Hugging Face y no aparecen en la información de la model card; sirven solo como referencia de la misma clase de tamaño.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento intermedio (50B de 70B tokens planificados): la calidad final esperada puede mejorar si se continúa el entrenamiento.
- No está alineado (no se documenta SFT, RLHF ni DPO); no debe usarse como asistente conversacional sin post-entrenamiento.
- Idiomas soportados: no disponibles. El tokenizador SmolLM2 está orientado a inglés de forma predominantemente, pero no hay garantías documentadas.
- Sesgos de dominio: el entrenamiento usa Dolma-3, con los sesgos conocidos de un corpus web filtrado de gran escala. No hay filtrado diferencial documentado.
- Riesgo de alucinación propio de un modelo base de ~255M parámetros, mayor que en modelos más grandes.
- Contexto máximo no declarado: aunque RoPE θ=500k sugiere ventanas largas, la ventana efectiva de entrenamiento no se especifica.
- No se documento soporte en `transformers`: la integración requiere código del proyecto `kafka_looped`.
- El `manifest_dolma3_6t.json` es necesario para reproducir exactamente el flujo de tokens; una reproducción con otro manifest invalida el resume determinista.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint de investigación sin evaluación ni garantías de calidad, su uso en producción no está avalado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-cosine-loop-50b
- Repositorio del proyecto `kafka_looped`: no disponible (referenciado en la model card como `python -m kafka_looped` sin URL en la información proporcionada)
- Run de Weights & Biases: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-cosine-loop-fork50B
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
