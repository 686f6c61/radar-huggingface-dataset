# arianraje/kafka-205m-postanneal-225b-reheat-loop

## Resumen

`kafka-205m-postanneal-225b-reheat-loop` es un checkpoint de un modelo de lenguaje de tipo transformer con arquitectura "looped" (pesos compartidos entre bloques), desarrollado por el usuario arianraje dentro de un proyecto de preentrenamiento denominado Kafka. El modelo pertenece a la familia `ArchConv-400M` y se describe en la model card como un modelo de 24 capas organizadas en tres bloques de 8 (`8+8+8`) con dimensión oculta `d=1024`, atención Wide-Q GQA (16 cabezas de consulta y 8 de clave/valor, `head_dim=128`), activación SwiGLU con dimensión intermedia 3328, normalización Peri-LN con QK-Norm compartida por cabeza, RoPE con `θ=500k` y embeddings atados heredados del tokenizador de `HuggingFaceTB/SmolLM2-360M` (vocabulario de 49.152 tokens).

El checkpoint corresponde a la fase post-anneal de un entrenamiento que parte de 225.000 millones de tokens y alcanza 250.000 millones, con un esquema de learning rate WSD y un ciclo de "reheat" sobre el tramo final. Su relevancia es fundamentalmente metodológica: el repositorio publica estado completo de reanudación (pesos maestros en FP32, momentos de AdamW, step global, tokens vistos y estados RNG por rango) junto con manifiestos deterministas del dataset Dolma-3, lo que permite reanudar o ramificar el entrenamiento en otro clúster.

El modelo tiene 254.857.216 parámetros totales (50.331.648 en embeddings y 204.525.568 no-embeddings), lo que lo sitúa en la escala de modelos pequeños de investigación más que en un modelo listo para producción. No hay información publicada sobre benchmarks ni sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (24 capas en 3 bloques de 8, `8+8+8`), Wide-Q GQA 16Q/8KV con `head_dim=128`, SwiGLU `3328`, Peri-LN + QK-Norm compartida por cabeza, RoPE `θ=500k` |
| Parametros totales | 254.857.216 (446,8M según la model card en su descripción de arquitectura; el bloque de metadatos de ejecución indica 254.857.216) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publican pesos BF16 y estado FP32; no se documentan esquemas de cuantización) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) y `full_state.pt` (FP32) para reanudación de entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es un transformer con pesos compartidos ("looped transformer"): 24 capas organizadas en tres bloques de 8 capas que se reutilizan en bucle, con dimensión `d=1024`, atención Wide-Q GQA de 16 cabezas de consulta y 8 de clave/valor con `head_dim=128`, SwiGLU de dimensión intermedia 3328, Peri-LN, QK-Norm compartida por cabeza y RoPE con `θ=500k`. Los embeddings están atados y usan el vocabulario de `HuggingFaceTB/SmolLM2-360M` (49.152 tokens, `eos_token_id=0`).

El entrenamiento se realizó sobre Dolma-3 con un manifiesto determinista de partición estratificada de shards (`manifest_dolma3_6t.json`). El run parte de 225.000 millones de tokens y llega a 250.000 millones, con `global_batch_tokens=1048576`, `peak_lr=0.002`, `s_eff=2684.36` y un esquema de learning rate WSD con ciclo de reheat en la fase final. Se registran métricas por paso y validación por dominio en BPB (`metrics.jsonl`). El repositorio incluye estado completo de reanudación (pesos maestros FP32, momentos AdamW FP32, `step` y `tokens_seen` globales, estados RNG por rango) para permitir reanudar el tronco o ramificar el entrenamiento (por ejemplo, cirugía GQA tipo `Kafka_Mitosis`) en otro clúster.

## Capacidades

- Generación de texto autoregresiva en fase de preentrenamiento; no se documenta ajuste por instrucciones ni RLHF/DPO.
- No hay evidencia publicada de soporte de tool calling ni function calling.
- No hay evidencia publicada de capacidades de agente o razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el vocabulario proviene de SmolLM2-360M, pero no se documenta cobertura idiomática).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad destacable: reanudación exacta y ramificación del entrenamiento desde checkpoints completos, con reconstrucción determinista del flujo de tokens.

## Casos de uso

- Investigación en arquitecturas looped: el checkpoint permite estudiar el efecto del peso compartido entre bloques y comparar curvas de pérdida por dominio (BPB) frente a transformers estándar de tamaño similar.
- Reanudación de preentrenamiento en otro clúster: gracias a `full_state.pt` (pesos FP32, momentos AdamW, step, tokens vistos y estados RNG), se puede continuar el entrenamiento exactamente donde se dejó sin divergencias numéricas.
- Ramificación de experimentos: el campo `fork_from_ckpt` permite lanzar ramas alternativas (por ejemplo, cambios de atención o cirugía GQA) desde el mismo punto de entrenamiento y comparar resultados de forma controlada.
- Estudio de esquemas de learning rate: el run implementa WSD con reheat sobre el tramo 225B–250B, útil para analizar estabilidad y recuperación de pérdida tras el ciclo de reheat.
- Validación reproducible de pipelines de datos: el manifiesto Dolma-3 y el script `prepare_dolma3` permiten reconstruir el flujo de tokens de forma determinista, útil para auditar pipelines de preentrenamiento.
- Evaluación de modelos pequeños en investigación: con 254,9M parámetros totales y pesos BF16 en safetensors, sirve como base para experimentos de evaluación y ablaciones en entornos con recursos limitados.
- Base para ajuste posterior: al estar en licencia Apache 2.0 y en formato safetensors estándar, puede utilizarse como punto de partida para fine-tuning en tareas concretas, aunque no se documenta su rendimiento en ellas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en BF16 para los pesos (254,9M parámetros × 2 bytes), más overhead de activaciones y KV cache; el tamaño del repositorio es de 0,5 GB.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en BF16.
- Cabe en GPU consumer: sí, con margen amplio; también en CPU para inferencia en cuantización baja, aunque no se documentan formatos GGUF.
- Opciones de despliegue: no se documentan explícitamente; los pesos en `model.safetensors` con `config.json` son compatibles con frameworks estándar de Hugging Face (transformers, vLLM, TGI) siempre que la arquitectura looped esté soportada por el framework correspondiente. Para entrenamiento se indica `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kafka-205m-postanneal-225b-reheat-loop | 254,9M totales (204,5M no-emb) | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Arquitectura looped, checkpoint de investigación |
| SmolLM2-360M | 360M | no disponible en la información | Apache 2.0 | Hugging Face | Mismo tokenizador; modelo de referencia de escala similar |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos looped comparables en la información |

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento, no un modelo ajustado por instrucciones: no cabe esperar comportamiento de asistente ni seguimiento fiable de instrucciones.
- No hay benchmarks publicados, por lo que no se puede estimar su calidad relativa frente a modelos de tamaño similar.
- No se documentan idiomas soportados ni longitud de contexto; el uso multilingüe o con contextos largos no está garantizado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- La arquitectura looped requiere soporte específico en el framework de inferencia; los pesos safetensors pueden no cargarse directamente en herramientas estándar sin adaptación.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es un artefacto de investigación sin validación comunitaria.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El estado completo de reanudación (`full_state.pt`) está en FP32 y requiere más espacio que los pesos BF16; para reanudar entrenamiento se necesita además reconstruir el flujo de tokens con el manifiesto Dolma-3.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-postanneal-225b-reheat-loop
- WandB del run: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-postanneal-225b-reheat-loop
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
