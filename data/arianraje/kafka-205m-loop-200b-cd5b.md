# arianraje/kafka-205m-loop-200b-cd5b

## Resumen

Kafka-205M-loop-200b-cd5b es un paquete de checkpoints reanudables y ramificables de un transformer con bucles ("looped transformer") llamado `kafka-205m-loop-fork200B-220B-cd5B`, asociado a la arquitectura ArchConv-400M (24 capas, `d=1024`, GQA 16Q/8KV, SwiGLU, RoPE con theta 500k, vocabulario de 49.152 tokens de SmolLM2-360M). Lo publica el usuario de Hugging Face `arianraje` dentro de un proyecto de preentrenamiento propio denominado Kafka_Pretraining.

El modelo tiene 254,86 M de parámetros totales según el recuento del run (50,33 M de embeddings y 204,53 M no-embeddings), aunque la descripción de la ficha cita también una variante ArchConv-400M con 396,5 M no-embeddings y 446,8 M totales. El entrenamiento se documenta en un estado de preentrenamiento real: el paquete corresponde al tramo 220B-225B tokens de una ejecución que maneja un tamaño efectivo de batch de 1.048.576 tokens y un pico de learning rate de 0,002 con horario WSD.

Su relevancia es fundamentalmente técnica: no es un modelo orientado al usuario final ni a producción directa, sino un artefacto de investigación que expone el estado completo (pesos FP32, momentos AdamW, RNG por rank, `global_step`, tokens consumidos) para poder reanudar o ramificar el entrenamiento en otro clúster de forma determinista, con pesos BF16 portables para evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), diseño ArchConv-400M: 24 capas (8+8+8), `d=1024`, GQA 16Q/8KV Wide-Q (`head_dim=128`), SwiGLU `3328`, Peri-LN, QK-Norm compartido por cabeza, RoPE con theta 500k |
| Parámetros totales | 254.857.216 (50.331.648 embeddings + 204.525.568 no-embeddings); la ficha cita alternativamente 396,5 M no-embeddings / 446,8 M totales para ArchConv-400M |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no especificados; pesos publicados en BF16 (inferencia) y FP32 (estado de reanudación) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (BF16 portable), `full_state.pt` (FP32 master weights + momentos AdamW), `config.json`, `meta.json`, `sha256sums.json` |

## Arquitectura y entrenamiento

El modelo se construye como un transformer Apilado de 24 capas con `d=1024`, cabezas GQA de tipo Wide-Q (16 cabezas de consulta y 8 de clave) con `head_dim=128`, FFN SwiGLU de dimensión 3328, normalización Peri-LN con QK-Norm compartida por cabeza y embeddings posicionales rotatorios RoPE con theta 500.000. Utiliza el vocabulario de `HuggingFaceTB/SmolLM2-360M` (49.152 tokens, `eos_token_id=0`). El nombre y las etiquetas indican un mecanismo de "looping" (`loop_enabled: true`, `s_eff=2684.36`), que consiste en reutilizar bloques de capas en múltiples pasadas sobre la representación, dando más profundidad efectiva sin aumentar el número de parámetros.

El entrenamiento se realizó sobre Dolma-3, con un `manifest_dolma3_6t.json` que define un reparto estratificado y determinista de shards. El tramo documentado cubre de 220.000 millones a 225.000 millones de tokens, con `global_batch_tokens` de 1.048.576, `peak_lr` de 0,002 y un horario WSD (warmup-stable-decay). No se documentan fases de RLHF, DPO ni instrucción; es exclusivamente preentrenamiento. El paquete incluye además `metrics.jsonl` con pérdida por paso y BPB de validación por dominio, lo que permite auditar la dinámica de entrenamiento.

## Capacidades

- Generación de texto autorregresiva y modelado del lenguaje base (preentrenamiento, sin ajuste de instrucciones).
- Razonamiento y conocimiento general: no cuantificado en la información disponible.
- Generación de código y matemáticas: no documentada ni evaluada.
- Visión y audio: no disponibles.
- Tool calling / function calling: no documentado; el modelo no ha recibido ajuste para ello.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas; el tokenizador es el de SmolLM2-360M, de uso predominantemente inglés.
- Capacidad especial: estado completo reanudable y ramificable para continuar el preentrenamiento en otro clúster, así como soporte de `fork_from_ckpt` para ramificación con bucle o cirugía GQA (`Kafka_Mitosis`).

## Casos de uso

- Investigación en arquitecturas con bucles: el checkpoint permite partir de un estado de preentrenamiento real a 225B tokens para probar variantes con distintos patrones de bucle (`s_eff`) sin repetir el coste de un entrenamiento completo.
- Reproducibilidad de entrenamientos a gran escala: la inclusión de `manifest_dolma3_6t.json`, `full_state.pt` con RNG por rank y sumas SHA-256 facilita reproducir exactamente el flujo de tokens y continuar desde el mismo paso en otro clúster mediante `python -m kafka_looped.data.prepare_dolma3` y `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer`.
- Ramificación de modelos (forking): el campo `fork_from_ckpt` permite bifurcar la ejecución y comparar, con la misma base, un modelo con bucle frente a otro sin él, o aplicar una cirugía GQA para estudiar el efecto sobre la pérdida.
- Estudio del horario WSD y de la dinámica de pérdida: `metrics.jsonl` con BPB por dominio sirve para analizar cómo evoluciona el modelo por tipo de documento durante el tramo de decaimiento.
- Evaluación de modelos pequeños en tareas downstream: los pesos BF16 portables pueden cargarse en un marco estándar (transformers) para medir perplejidad y tareas de clasificación o generación.
- Base para experimentos de destilación o ajuste fino posterior: al ser un modelo de 255-447 M de parámetros con licencia Apache 2.0, es viable usarlo como punto de partida en entornos académicos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El paquete incluye mediciones internas de entrenamiento (`metrics.jsonl` con pérdida por paso y BPB de validación por dominio), pero no se han proporcionado cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16, aproximadamente 0,5 GB solo para los parámetros (255 M × 2 bytes), más KV-cache y activaciones; con FP32, unos 1 GB. Cabe holgadamente en GPU de consumo.
- GPU recomendadas para inferencia: cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4070, RTX 4090, A10, L4, A100, H100). La ejecución de entrenamiento documentada usa `torchrun --nproc_per_node=4`, es decir, 4 dispositivos.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU moderna; la limitación real es la longitud de contexto y el tamaño de batch, no el peso.
- Opciones de despliegue: no se documentan explícitamente. Los pesos están en `safetensors` con `config.json`, por lo que son compatibles con marcos estándar (transformers, llama.cpp tras conversión, vLLM/TGI tras conversión a su formato). El entrenamiento/reanudación usa un paquete propio `kafka_looped` con `torchrun`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Nota |
|---|---|---|---|---|---|
| kafka-205m-loop-200b-cd5b | 254,9 M (recuento del run); 446,8 M según ArchConv-400M | no disponible | Apache 2.0 | Hugging Face, 0 descargas / 0 likes | Checkpoint de investigación con estado reanudable |
| SmolLM2-360M | 362 M | no disponible en esta ficha | Apache 2.0 | Hugging Face | Comparte el tokenizador (49.152 tokens) |
| Qwen2.5-0.5B | ~494 M | no disponible en esta ficha | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con ajuste de instrucciones |

Los modelos comparables son de la misma franja de tamaño (0,25-0,5 B de parámetros), pero difieren en propósito: los alternativos son modelos de propósito general con versiones ajustadas para instrucciones; este artefacto es un checkpoint de preentrenamiento con utilidades de reanudación y ramificación. No hay benchmarks publicados del presente modelo, por lo que la comparación de rendimiento no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se ha entrenado sobre Dolma-3 y no se ha documentado un análisis de sesgo o toxicidad.
- Riesgo de alucinación: alto, al tratarse de un modelo preentrenado sin ajuste de instrucciones ni alineamiento.
- Limitaciones de contexto e idioma: la longitud de contexto efectiva no se documenta; los idiomas soportados no constan, y el uso previsto del tokenizador de SmolLM2-360M es predominantemente inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso; aún así, el artefacto es experimental y no está validado para producción.
- Caveats para producción: no hay pipeline declarado, ni evaluación de benchmarks, ni versiones ajustadas; el paquete `kafka_looped` es un código propio del autor y no se documenta en la ficha como dependencia publicada. La discrepancia entre los recuentos de parámetros (254,9 M del run frente a 446,8 M de ArchConv-400M) debe resolverse antes de usar el modelo en cualquier entorno.
- Estado de reanudación: `full_state.pt` ocupa significativamente más que los pesos BF16 (FP32 de pesos y momentos AdamW) y su descarga exige verificar `sha256sums.json`.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-200b-cd5b
- Run de Weights & Biases: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork200B-220B-cd5B
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Otros enlaces (papers, repositorios, demos): no disponibles en la información proporcionada.
