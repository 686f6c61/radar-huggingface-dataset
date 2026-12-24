# arianraje/kafka-205m-loop-100b

## Resumen

`arianraje/kafka-205m-loop-100b` es un punto de control intermedio de un entrenamiento de tipo "looped transformer" denominado `kafka-205m-loop-fork100B-to-120B-ramp5B`, dentro de la familia de configuraciones `ArchConv-400M` del autor `arianraje`. El modelo está disponible en formato safetensors (BF16) junto con su estado completo de reanudación (pesos maestros FP32, momentos de AdamW, contador global de pasos y tokens vistos, y estados RNG por rango), lo que lo convierte en una pieza pensada para reanudación exacta entre clústeres y bifurcación de ramas de entrenamiento más que para uso como modelo de inferencia final.

Arquitecturalmente es un transformer con pesos compartidos en bucle: 24 capas organizadas como tres bloques de 8 (`8+8+8`), dimensión de modelo `d=1024`, atención GQA Wide-Q con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), SwiGLU con dimensión intermedia `3328`, Peri-LN con QK-Norm compartida por cabeza, RoPE con `θ=500k` y vocabulario ligado del tokenizador de `HuggingFaceTB/SmolLM2-360M` (49.152 tokens, `eos_token_id=0`). Los recuentos reportados son 396,5 M de parámetros no de embedding y 446,8 M totales, si bien el bloque de metadatos del run indica 254,9 M totales; esta discrepancia entre la descripción de arquitectura y los contadores del checkpoint conviene verificarla antes de cualquier uso en producción.

El checkpoint corresponde al estado de entrenamiento en 100.000 millones de tokens de un run que va hasta 120.000 millones, con `global_batch_tokens=1048576`, `peak_lr=0.002` y un esquema de tasa de aprendizaje WSD (warmup-stable-decay). Su relevancia es de investigación: permite reproducir el flujo determinista de tokens sobre Dolma-3 y continuar o bifurcar el entrenamiento sin reiniciar, algo poco frecuente en publicaciones de modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos en bucle (looped transformer); 24 capas en 3 bloques de 8 (`8+8+8`), SwiGLU, Peri-LN, QK-Norm por cabeza compartida, RoPE `θ=500k`, GQA Wide-Q 16Q/8KV |
| Parametros totales | 446,8 M (descripción de arquitectura) / 254.857.216 (metadatos del run); discrepancia no aclarada por el autor |
| Parametros activos | no disponible (no es un MoE; el bucle reaprovecha pesos en cada iteración) |
| Longitud de contexto | no disponible (no se declara en la información proporcionada) |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16 y estado FP32) |
| Idiomas soportados | no disponible (no se declaran; el tokenizador proviene de SmolLM2-360M) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) para inferencia; `full_state.pt` (PyTorch, FP32 con momentos AdamW) para reanudación |

## Arquitectura y entrenamiento

El modelo emplea una configuración `ArchConv-400M` con dimensión `d=1024`, dimensión intermedia SwiGLU de `3328`, 16 cabezas de consulta y 8 de clave/valor con `head_dim=128` (GQA de relación 2:1, variante Wide-Q), normalización Peri-LN, QK-Norm por cabeza compartida y embeddings rotatorios con base `θ=500k`. La capa se ejecuta en bucle sobre 24 capas organizadas como `8+8+8`, con `loop_enabled=true` en los metadatos del run y un valor `s_eff=2693.08` (parámetro no definido en la documentación publicada). El vocabulario está ligado (tied) y se hereda del tokenizador de `HuggingFaceTB/SmolLM2-360M`, con 49.152 entradas y `eos_token_id=0`.

El entrenamiento se realiza sobre Dolma-3 con un reparto estratificado determinista de shards descrito en `config/manifest_dolma3_6t.json`, consumido mediante `python -m kafka_looped.data.prepare_dolma3`. El run `kafka-205m-loop-fork100B-to-120B-ramp5B` parte de 100.000 millones de tokens y llega a 120.000 millones, con tamaño de lote global de 1.048.576 tokens, `peak_lr=0.002` y programación WSD (`wsd`). El registro `metrics.jsonl` contiene pérdida por paso y validación por dominio en bits por byte (BPB). No se mencionan fases de RLHF o DPO en la información disponible. El paquete incluye un mecanismo de cirugía GQA denominado `Kafka_Mitosis`, referenciado pero no descrito.

## Capacidades

- Generación de texto y modelado de lenguaje autorregresivo sobre el vocabulario de SmolLM2-360M.
- Reanudación exacta de entrenamiento: pesos maestros FP32, momentos de AdamW FP32, paso global, tokens vistos y estados RNG por rango.
- Bifurcación de ramas de entrenamiento (`fork_from_ckpt`) y cirugía GQA (`Kafka_Mitosis` GQA surgery), según la model card.
- Evaluación reproducible por dominio en bits por byte a partir de `metrics.jsonl` y de los conjuntos de validación declarados (`val_meta.json`).
- Compatibilidad con carga estándar de pesos BF16 para inferencia mediante `model.safetensors` + `config.json`.
- Verificación de integridad mediante `sha256sums.json` en los checkpoints completos.
- Capacidades de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; no se declara ningún conjunto de idiomas.

## Casos de uso

- Reanudación entre clústeres de un entrenamiento en curso: descargar un `checkpoints/full_<tokens>M/`, verificar `sha256sums.json` y apuntar `checkpoints/rolling_latest` a esa carpeta para continuar con `torchrun --nproc_per_node=4` sin desviaciones en el flujo de datos.
- Bifurcación experimental de ramas de preentrenamiento: partir del estado de 100B tokens y lanzar variantes de hiperparámetros (`peak_lr`, programación WSD) apuntando `fork_from_ckpt` al checkpoint, manteniendo la misma secuencia determinista de Dolma-3.
- Reproducción académica de esquemas de pesos compartidos en bucle: comparar el efecto de `loop_enabled` y del número de iteraciones del bucle frente a una línea base de transformer estándar de tamaño comparable.
- Estudio de eficiencia de GQA Wide-Q (16Q/8KV, `head_dim=128`): evaluar el compromiso memoria-rendimiento reduciendo las cabezas KV mientras se mantiene la resolución de las cabezas de consulta.
- Desarrollo y depuración del arnés de entrenamiento `kafka_looped.train.trainer`: validar reanudación exacta, cambios de nodo y detección de corrupción de shards con el manifiesto determinista.
- Evaluación en bits por byte por dominio sobre Dolma: usar `metrics.jsonl` y `val_meta.json` para aislar regresiones por subconjunto (código, matemáticas, web, etc.) durante la continuación del run.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos BF16 de ~0,45 GB en el caso de 446,8 M parámetros (~0,5 GB en el caso de 254,9 M); la KV cache depende de la longitud de contexto, que no se declara, y del número de capas efectivas, que cambia según las iteraciones del bucle.
- Entrenamiento descrito con lanzamiento en 4 nodos/rango (`--nproc_per_node=4`); no se especifica el hardware exacto empleado.
- Cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o cualquier GPU con ≥2 GB de VRAM para inferencia BF16 (sin cuantización publicada).
- Para entrenamiento en FP32 con momentos AdamW, el estado completo (`full_state.pt`) contiene pesos maestros y momentos en FP32 además de los estados RNG, por lo que requiere varias veces el tamaño del modelo en memoria, repartido entre los 4 rangos.
- Opciones de despliegue: solo se documenta el entrenamiento/inferencia con PyTorch (`torchrun -m kafka_looped.train.trainer`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-loop-100b` | 254,9 M (run) / 446,8 M (arquitectura) | no disponible | no publicado | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la consulta) |
| SmolLM2-360M (proveedor del tokenizador) | ~360 M | no disponible en esta ficha | no disponible en esta ficha | Disponible en Hugging Face | Ampliamente distribuido |
| Otros modelos looped/universal transformers de la misma escala | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa no está disponible: el checkpoint no publica evaluaciones frente a alternativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio de entrenamiento (100B de 120B tokens), no un modelo final ajustado; su calidad de generación no ha sido evaluada ni documentada.
- Discrepancia en el número de parámetros: los metadatos del run indican 254.857.216 totales, mientras que la descripción de arquitectura cita 446,8 M totales y 396,5 M no de embedding. Verificar con `config.json` antes de dimensionar recursos.
- No se documentan idiomas soportados, longitud de contexto ni capacidades instruccionales; no hay evidencia de ajuste por instrucciones, RLHF ni DPO.
- Riesgo de alucinación plausible en cualquier uso generativo: no hay evaluaciones de benchmarks publicadas.
- No hay cuantizaciones disponibles (GGUF, AWQ, GPTQ) ni soporte declarado en motores de inferencia de alto rendimiento; el despliegue queda limitado a PyTorch.
- El flujo de datos es determinista y depende del manifiesto `manifest_dolma3_6t.json`; cualquier reanudación fuera de ese manifiesto invalida la reproducibilidad declarada.
- La licencia Apache 2.0 permite uso comercial y modificaciones, pero el autor no ofrece garantías sobre el estado del entrenamiento ni sobre la procedencia/licencia de los datos Dolma-3 subyacentes.
- El repo ocupa 0,5 GB y contiene checkpoints completos con estado de optimizador; conviene auditar el contenido antes de redistribuirlo.
- No se ha publicado información sobre sesgos, y el modelo proviene de preentrenamiento sobre datos web/científicos sin filtrado documentado en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-100b
- Run de Weights & Biases (según metadatos): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork100B-to-120B-ramp5B
- Tokenizador de referencia: HuggingFaceTB/SmolLM2-360M (https://huggingface.co/HuggingFaceTB/SmolLM2-360M)
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada.
