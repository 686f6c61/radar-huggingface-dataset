# arianraje/kafka-archconv-400m-loop-200b-cd5b

## Resumen

`arianraje/kafka-archconv-400m-loop-200b-cd5b` es un repositorio de checkpoints de entrenamiento reanudable y ramificable (resume y branching) para el modelo `ArchConv-400M`, una arquitectura de tipo transformer con bucles (looped transformer) de 24 capas organizadas en tres bloques de 8 (`8+8+8`), dimensión oculta `d=1024` y 16 cabezas de consulta por 8 de clave-valor (GQA Wide-Q con `head_dim=128`). Lo publica el usuario `arianraje` bajo licencia Apache 2.0 y no es un modelo listo para uso en producción, sino un artefacto de investigación orientado a reproducir y continuar un entrenamiento de preentrenamiento a gran escala (hasta 225.000 millones de tokens sobre Dolma-3).

El modelo tiene 396,5 millones de parámetros no de embedding y 446,8 millones en total (incluyendo el vocabulario de 49.152 tokens heredado de `HuggingFaceTB/SmolLM2-360M`). El repositorio incluye el estado completo reanudable (pesos maestros FP32, momentos AdamW, paso global, tokens vistos y estados RNG por rango), pesos BF16 portables en `safetensors`, configuración de entrenamiento, manifiesto determinista de shards de Dolma-3 y métricas por paso y por dominio (BPB).

Su relevancia es metodológica: documenta un entrenamiento con schedule WSD (warmup-stable-decay), `global_batch_tokens` de 1.048.576, `peak_lr` de 0,002 y un `s_eff` de 2684,36, y permite bifurcar el entrenamiento (por ejemplo, para cirugía GQA tipo `Kafka_Mitosis`) o reanudarlo exactamente en otro clúster. No se han publicado resultados de benchmarks ni una model card orientada a inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer, 24 capas en bloques `8+8+8`, `d=1024`, 16Q/8KV Wide-Q GQA (`head_dim=128`), SwiGLU `3328`, Peri-LN + shared per-head QK-Norm, RoPE `θ=500k` |
| Parametros totales | 446.798.848 (446,8 M) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos BF16 y estado FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16 para inferencia/eval) y `full_state.pt` (FP32 con momentos AdamW y estados RNG) |

## Arquitectura y entrenamiento

El modelo es un transformer con bucles: 24 capas dispuestas en tres bloques de 8 (`8+8+8`), con `d=1024`, atención GQA Wide-Q de 16 cabezas de consulta y 8 de clave-valor con `head_dim=128`, MLP SwiGLU con dimensión intermedia 3328, normalización Peri-LN, QK-Norm compartida por cabeza, RoPE con `θ=500k` y vocabulario de 49.152 tokens tomado de `HuggingFaceTB/SmolLM2-360M` (con `eos_token_id = 0`). El recuento de parámetros es de 50.331.648 en embedding, 396.467.200 no de embedding y 446.798.848 en total.

El entrenamiento se ejecutó sobre Dolma-3 con un manifiesto determinista de shards (`manifest_dolma3_6t.json`), `global_batch_tokens` de 1.048.576, `peak_lr` de 0,002 y schedule WSD. El run registrado (`archconv-400m-loop-fork200B-220B-cd5B`) parte de `start_tokens` = 220.000.000.000 y alcanza `total_tokens` = 225.000.000.000, con `loop_enabled: true` y `s_eff` = 2684,36. El repositorio guarda checkpoints completos (`full_<tokens>M`) con pesos maestros FP32, momentos AdamW, paso global, tokens vistos y RNG por rango, además de checkpoints intermedios BF16 (`weights_<tokens>M`) y un `metrics.jsonl` con BPB de entrenamiento y validación por dominio.

## Capacidades

- Generación de texto autoregresiva como modelo base de preentrenamiento (no se documenta ajuste por instrucciones ni RLHF/DPO).
- Razonamiento y código: capacidades esperables en un modelo base de 446,8 M, pero no verificadas en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales: no se documentan modo thinking, visión ni audio.
- Reanudación exacta de entrenamiento y bifurcación (branching) desde checkpoints completos, incluyendo cirugía GQA tipo `Kafka_Mitosis`.

## Casos de uso

- Reproducción de experimentos de preentrenamiento: el repositorio permite reconstruir el flujo determinista de tokens desde `manifest_dolma3_6t.json` y reanudar exactamente el entrenamiento con `torchrun --nproc_per_node=4`, lo que es útil para validar resultados de investigación sobre arquitecturas con bucles.
- Estudio de looped transformers: los checkpoints `full_<tokens>M` con `loop_enabled: true` permiten analizar el efecto del bucle en la pérdida (BPB) y comparar con variantes sin bucle.
- Bifurcación de entrenamiento (branching): el campo `fork_from_ckpt` permite iniciar ramas desde un checkpoint dado, por ejemplo para probar cambios de arquitectura o de schedule sin repetir los 220.000 millones de tokens previos.
- Cirugía de atención GQA: el repositorio menciona `Kafka_Mitosis` GQA surgery, por lo que sirve como base para experimentos de modificación de cabezas de atención y evaluar su impacto en BPB.
- Evaluación de modelos pequeños en dominios específicos: `metrics.jsonl` incluye BPB de validación por dominio, útil para analizar el comportamiento del modelo en subconjuntos de Dolma-3.
- Investigación sobre schedules WSD: al incluir `peak_lr`, `s_eff` y métricas por paso, el artefacto permite estudiar la dinámica de decaimiento del learning rate en modelos de ~400 M.
- Base para fine-tuning posterior: los pesos BF16 en `safetensors` con `config.json` son portables y pueden cargarse en frameworks estándar para experimentos de ajuste, aunque no hay garantías de calidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye `metrics.jsonl` con BPB de entrenamiento y validación por dominio, sin cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 446,8 M de parámetros, en BF16 serían aproximadamente 0,9 GB de pesos, y en FP32 unos 1,8 GB, sin contar caché KV ni overhead del runtime.
- GPU recomendadas: no se especifican; el entrenamiento se lanzó con `torchrun --nproc_per_node=4`, lo que implica al menos 4 GPU, pero no se indica el modelo.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos (menos de 1 GB en BF16), pero no está confirmado en la documentación.
- Opciones de despliegue: no se documentan; el repositorio está orientado a entrenamiento con `kafka_looped.train.trainer`. No hay mención a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `arianraje/kafka-archconv-400m-loop-200b-cd5b` | 446,8 M totales (396,5 M no embedding) | No disponible | Apache 2.0 | Looped transformer, checkpoints de entrenamiento reanudable, sin benchmarks publicados |
| `HuggingFaceTB/SmolLM2-360M` | ~360 M | No disponible en esta ficha | Apache 2.0 | Modelo base de referencia; comparte tokenizador (49.152 tokens) |
| Otros modelos de ~400 M | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación directa con `SmolLM2-360M` es pertinente porque el modelo reutiliza su vocabulario y tokenizador, pero no hay datos de rendimiento que permitan establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un modelo base de preentrenamiento, no ajustado por instrucciones: no debe esperarse comportamiento de asistente ni seguimiento fiable de instrucciones.
- No se han publicado benchmarks, por lo que no hay evidencia de calidad frente a alternativas.
- La longitud de contexto no está documentada; no se debe asumir una ventana concreta.
- Los idiomas soportados no están declarados; el comportamiento multilingüe es desconocido.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al entrenarse sobre Dolma-3, hereda los sesgos y sesgos de esa fuente.
- Licencia Apache 2.0 permite uso comercial, pero el artefacto está pensado para investigación en entrenamiento; no hay garantías de idoneidad para producción.
- Los checkpoints `full_state.pt` en FP32 con momentos AdamW ocupan más que los pesos BF16 y están pensados para reanudar entrenamiento, no para inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.
- La fecha de creación indicada (2026-12-30) es posterior a la fecha actual habitual de consulta; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-archconv-400m-loop-200b-cd5b
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Run de W&B (según model card): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/archconv-400m-loop-fork200B-220B-cd5B
- Repositorio de código mencionado (`kafka_looped`): no disponible como enlace directo en la información proporcionada
