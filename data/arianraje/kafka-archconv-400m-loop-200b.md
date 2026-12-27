# arianraje/kafka-archconv-400m-loop-200b

## Resumen

`kafka-archconv-400m-loop-200b` es un punto de control (checkpoint) de entrenamiento reanudable publicado por el usuario `arianraje` para la arquitectura `ArchConv-400M`, un transformer con bucle de capas (`looped transformer`) de 446,8 M de parámetros totales. No es un modelo final ajustado para conversación, sino un estado intermedio de preentrenamiento pensado para reanudar o bifurcar experimentos entre clústeres distintos.

El repositorio corresponde al tramo de entrenamiento que va de 200.000 a 220.000 millones de tokens dentro de la ejecución `archconv-400m-loop-fork200B-to-220B-ramp5B`, con un planificador de tasa de aprendizaje WSD (`peak_lr=0.002`) y un lote global de 1.048.576 tokens por paso. Incluye el estado completo del optimizador AdamW en FP32, los estados RNG por rango, el manifiesto determinista del conjunto de datos Dolma-3 y pesos BF16 listos para evaluación.

Su relevancia es metodológica: permite reproducir exactamente el flujo de tokens a partir de un manifiesto estratificado, verificar la integridad con sumas SHA-256 y retomar el entrenamiento con `torchrun` en 4 procesos, o bien derivar una rama nueva (por ejemplo, con la cirugía GQA que el autor denomina `Kafka_Mitosis`). Publicado el 26 de diciembre de 2026, no registra descargas ni menciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de capas (`looped transformer`), 24 capas en tres bloques de 8 (`8+8+8`) |
| Parámetros totales | 446.798.848 (446,8 M) |
| Parámetros activos | No aplica (no es MoE); 396.467.200 no de embedding |
| Longitud de contexto | No disponible (RoPE con theta = 500.000) |
| Tipos de cuantización | No disponible (pesos publicados en BF16; estado maestro en FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16) y `full_state.pt` (FP32, estado de entrenamiento) |

Configuración adicional: dimensión del modelo `d=1024`, atención Wide-Q GQA con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), SwiGLU con dimensión intermedia 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE con theta 500.000 y embeddings atados con el vocabulario de `HuggingFaceTB/SmolLM2-360M` (49.152 entradas, `eos_token_id=0`).

## Arquitectura y entrenamiento

El modelo emplea un transformer con recirculación de capas: los 24 bloques se organizan en tres grupos de 8 y el bucle está activado (`loop_enabled: true`), con un parámetro `s_eff` de 2684,36. La atención usa GQA asimétrica (16 cabezas Q frente a 8 KV) con normalización QK compartida por cabeza, y la normalización de cada bloque es Peri-LN combinada con SwiGLU en la capa feed-forward. El vocabulario y el tokenizador se heredan de SmolLM2-360M, lo que reduce el coste del embedding (50,3 M de parámetros) respecto al total.

El preentrenamiento consume un flujo determinista y estratificado derivado de Dolma-3 (manifiesto `manifest_dolma3_6t.json`), con 1.048.576 tokens por lote global y una tasa máxima de aprendizaje de 0,002 bajo el planificador WSD. El tramo publicado cubre de 200.000 a 220.000 millones de tokens, pero el estado completo incluye el paso global, los tokens vistos y los estados RNG por rango, lo que permite una reanudación exacta o una bifurcación (`fork_from_ckpt`). No se documenta el uso de RLHF, DPO ni ajuste por instrucciones en esta información.

## Capacidades

- Modelo base de preentrenamiento: genera texto autorregresivamente y sirve como punto de partida para ajuste posterior.
- No se han documentado capacidades específicas de razonamiento, matemáticas, código o visión en el repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales: estado de entrenamiento reanudable y bifurcable, con verificación de integridad mediante `sha256sums.json` y registro de métricas BPB por dominio en `metrics.jsonl`.

## Casos de uso

- Reanudación exacta de preentrenamiento en otro clúster: descargar `checkpoints/full_200M/`, verificar las sumas SHA-256 y apuntar `checkpoints/rolling_latest` al directorio para continuar el tramo 200B–220B con `torchrun --nproc_per_node=4`.
- Bifurcación de experimentos (`fork_from_ckpt`): partir del estado de 200B para probar variantes de configuración del bucle sin volver a entrenar desde cero, ahorrando los 200.000 millones de tokens previos.
- Cirugía de arquitectura GQA: aplicar la operación `Kafka_Mitosis` sobre los pesos BF16 para explorar cambios en el número de cabezas Q/KV y medir su efecto en la BPB.
- Validación reproducible de la metodología de tokens: reconstruir el flujo determinista con `python -m kafka_looped.data.prepare_dolma3` y el manifiesto Dolma-3 para auditar la estratificación del dataset.
- Análisis de dinámica de entrenamiento: usar `metrics.jsonl` (BPB por paso y por dominio de validación) para estudiar la curva de aprendizaje en el tramo 200B–220B.
- Base para ajuste supervisado en tareas concretas: los pesos BF16 en formato `safetensors` más `config.json` son cargables en el ecosistema Hugging Face para continuar con SFT o evaluación posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,9 GB (cuantización de 4 bits, si se generase) y ~1 GB en BF16 para 446,8 M de parámetros; no se publican cifras oficiales.
- Estado completo de entrenamiento: `full_state.pt` en FP32 con pesos maestros, momentos AdamW y estados RNG, lo que supone varios GB de disco y memoria adicional.
- GPU recomendadas: el entrenamiento documentado usa `torchrun --nproc_per_node=4`; el tipo concreto de GPU no está disponible.
- Cabida en GPU de consumo: el tamaño de 446,8 M de parámetros permite inferencia en GPUs de consumo (por ejemplo, RTX 3060 8 GB o superiores), aunque esta afirmación es una estimación por tamaño y no un dato del autor.
- Opciones de despliegue: `torchrun` con `kafka_looped.train.trainer` para entrenamiento; los `safetensors` son portables para inferencia en el ecosistema Hugging Face. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad de estado de entrenamiento |
|---|---|---|---|---|
| `arianraje/kafka-archconv-400m-loop-200b` | 446,8 M totales (396,5 M no leídos) | No disponible | Apache 2.0 | Sí: estado FP32 reanudable por paso y tokens |
| `HuggingFaceTB/SmolLM2-360M` | 360 M | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | 360 M | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |

La comparación es parcial: el único dato verificable en esta información es que el modelo comparte vocabulario y tokenizador con SmolLM2-360M, lo que sitúa su rango de tamaño en la misma familia de modelos pequeños.

## Limitaciones y advertencias

- No es un modelo instructivo ni conversacional: es un estado de preentrenamiento intermedio, sin ajuste documentado por instrucciones.
- Riesgo de alucinación: no evaluado; no hay resultados de benchmarks ni de validación cualitativa.
- Sesgos: no documentados; el corpus se declara derivado de Dolma-3, cuyos sesgos no se caracterizan en la model card.
- Idiomas: no declarados, por lo que no hay garantía de cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el repositorio no incluye las obligaciones derivadas del dataset de entrenamiento (Dolma-3), que deben verificarse por separado.
- El repositorio está pensado para reanudar entrenamiento, no para producción: requiere descargar la carpeta de checkpoint completa y verificar `sha256sums.json`.
- Metadatos incompletos en Hugging Face: pipeline no disponible, idiomas no disponibles, 0 descargas y 0 likes en el momento de la consulta.
- El cálculo de parámetros totales (446,8 M) no coincide con la nomenclatura "400m" del nombre del repositorio, que hace referencia a los parámetros no de embedding (396,5 M).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arianraje/kafka-archconv-400m-loop-200b
- Tokenizador base referenciado: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Ejecución de Weights & Biases (instancia CoreWeave): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/archconv-400m-loop-fork200B-to-220B-ramp5B
- Otros enlaces (papers, blogs, repositorios de código o demos): no disponibles en la información proporcionada.
