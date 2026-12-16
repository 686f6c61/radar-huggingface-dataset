# arianraje/kafka-archconv-400m-trunk-120b

## Resumen

`arianraje/kafka-archconv-400m-trunk-120b` es un modelo de lenguaje tipo transformer denso de arquitectura `ArchConv-400M`, publicado por el usuario arianraje en Hugging Face. No se trata de un modelo final ajustado, sino de un paquete de checkpoints reanudables y ramificables de un entrenamiento de preentrenamiento a gran escala (120.000 millones de tokens) sobre el dataset Dolma-3. El modelo tiene 24 capas organizadas en tres bloques de 8, dimensión oculta de 1024, atención GQA con 16 cabezas de consulta y 8 de clave/valor, y un total de 446,8 millones de parámetros (396,5 millones sin contar embeddings).

La relevancia de este repositorio es de infraestructura de investigación: ofrece el estado completo de entrenamiento (pesos maestros FP32, momentos de AdamW, RNG por rango y contador de tokens) para poder reanudar el entrenamiento exactamente en otro clúster o ramificarlo hacia variantes con bucle (`looped-transformer`) o cirugía de atención GQA (`Kafka_Mitosis`). El esquema de entrenamiento usa un planificador de tasa de aprendizaje WSD (warmup-stable-decay) con pico de 0,002 y un presupuesto de 120.000 millones de tokens, con un tamaño de lote global de 1.048.576 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso `ArchConv-400M` (24 capas en bloques 8+8+8, `d=1024`, GQA Wide-Q 16Q/8KV, `head_dim=128`, SwiGLU `3328`, Peri-LN, QK-Norm compartida por cabeza, RoPE `θ=500k`) |
| Parametros totales | 446.798.848 (446,8 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (BF16 para inferencia/evaluación) y `full_state.pt` (FP32 con momentos de AdamW para reanudación) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 24 capas distribuidas en tres bloques de 8, con dimensión de modelo de 1024 y atención de consulta agrupada (GQA) en configuración Wide-Q de 16 cabezas de consulta y 8 de clave/valor, con `head_dim=128`. Usa SwiGLU con dimensión intermedia de 3328, Peri-LN (normalización de capa periférica), QK-Norm compartida por cabeza, y RoPE con base `θ=500k`. El vocabulario está tomado del tokenizador de `HuggingFaceTB/SmolLM2-360M` (49.152 tokens, `eos_token_id=0`) y los pesos de embedding están atados (tied). El recuento de parámetros desglosa 50.331.648 en embeddings y 396.467.200 no-embedding.

El entrenamiento se realizó sobre Dolma-3 con un reparto estratificado determinista de shards (manifest `manifest_dolma3_6t.json`), un presupuesto total de 120.000 millones de tokens, lote global de 1.048.576 tokens, tasa de aprendizaje pico de 0,002 con planificador WSD, y `s_eff` de 2693,08. El campo `loop_enabled` está a `false`, lo que indica que este checkpoint corresponde a la rama troncal sin bucle; el repositorio está diseñado para permitir ramificar hacia variantes con bucle o cirugía GQA. El repositorio incluye métricas por paso y validación por dominio en BPB (`metrics.jsonl`), además de estados completos por rango para reanudación exacta.

## Capacidades

- Generación de texto autoregresiva en inglés (idioma inferido del tokenizador SmolLM2; no se declaran idiomas oficialmente).
- Modelo base de preentrenamiento: no se ha aplicado ajuste por instrucciones ni RLHF/DPO, por lo que no tiene capacidades de seguimiento de instrucciones ni de chat.
- Razonamiento y matemáticas: no disponible (modelo base de 446,8 M de parámetros, sin evaluación publicada).
- Generación de código: no disponible.
- Tool calling / function calling: no soportado (modelo base sin ajuste).
- Soporte de agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no disponibles (vocabulario SmolLM2, preentrenamiento sobre Dolma-3).
- Capacidad especial: el repositorio está orientado a reanudación exacta de entrenamiento y ramificación (bucle, cirugía GQA) en otros clústeres.

## Casos de uso

- Reanudación exacta de entrenamiento en otro clúster: descargar un `checkpoints/full_<tokens>M/`, verificar `sha256sums.json`, apuntar `checkpoints/rolling_latest` al directorio y lanzar `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer --config <yaml>`. El estado FP32 con momentos de AdamW y RNG por rango permite continuar sin divergencia.
- Ramificación hacia un transformer con bucle: usar `fork_from_ckpt` apuntando a un checkpoint intermedio para entrenar una variante con `loop_enabled=true` y comparar curvas de pérdida frente a la rama troncal.
- Cirugía de atención GQA (`Kafka_Mitosis`): partir de un checkpoint troncal para experimentar con configuraciones alternativas de cabezas de consulta/clave-valor y medir el impacto en BPB por dominio.
- Investigación de planificadores de tasa de aprendizaje: el repositorio incluye `metrics.jsonl` con BPB por paso y por dominio, útil para estudiar el comportamiento de WSD con pico 0,002 y presupuesto de 120B tokens.
- Evaluación de modelos pequeños de 446,8 M en tareas de lenguaje: los pesos BF16 en `safetensors` permiten inferencia con `transformers` sobre el tokenizador SmolLM2 para obtener líneas base en benchmarks de lenguaje.
- Reproducibilidad de pipelines de datos: el manifest determinista de Dolma-3 (`manifest_dolma3_6t.json`) permite reconstruir el flujo exacto de tokens con `python -m kafka_looped.data.prepare_dolma3`, útil para auditorías de datos de entrenamiento.
- Estudio de arquitecturas con Peri-LN, QK-Norm compartida y RoPE θ=500k: el modelo sirve como banco de pruebas controlado de estas decisiones de diseño a escala de 400 M de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en BF16 para los pesos (446,8 M de parámetros), más overhead de activaciones y KV cache; alrededor de 0,5 GB en cuantización de 8 bits y 0,3 GB en 4 bits (estimación a partir del recuento de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en BF16; para reanudación de entrenamiento se requiere el estado FP32 completo (pesos maestros + momentos de AdamW, aproximadamente 3,6 GB solo de estado del modelo) más activaciones, y el autor indica `torchrun --nproc_per_node=4`, lo que sugiere un mínimo de 4 GPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores para inferencia; para entrenamiento completo con estado FP32 se recomienda al menos 4 GPU con 16 GB o más.
- Opciones de despliegue: `transformers` con los pesos `safetensors` BF16 y el tokenizador SmolLM2; el entrenamiento y reanudación usan el paquete `kafka_looped` con `torchrun`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `arianraje/kafka-archconv-400m-trunk-120b` | 446,8 M (396,5 M no-embed) | No disponible | Apache-2.0 | Checkpoint de preentrenamiento reanudable, 120B tokens Dolma-3, sin benchmarks publicados |
| `HuggingFaceTB/SmolLM2-360M` | 360 M | 8192 tokens | Apache-2.0 | Modelo base de referencia; comparte tokenizador (49.152) con este modelo |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | 360 M | 8192 tokens | Apache-2.0 | Variante ajustada por instrucciones; este modelo no tiene ajuste equivalente |

La comparación con SmolLM2-360M es la más directa por tamaño y por compartir tokenizador, pero este repositorio no publica evaluaciones que permitan comparar rendimiento. Frente a SmolLM2-360M-Instruct, la diferencia principal es que `kafka-archconv-400m-trunk-120b` es un modelo base sin ajuste por instrucciones y con un propósito distinto: servir como estado de entrenamiento reanudable y ramificable, no como modelo listo para uso conversacional.

## Limitaciones y advertencias

- Modelo base de preentrenamiento: no sigue instrucciones, no tiene ajuste por RLHF/DPO ni modo chat; su uso directo en producción conversacional no es adecuado sin ajuste posterior.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares que permitan estimar su calidad frente a alternativas.
- Idiomas no declarados: el tokenizador es el de SmolLM2 (orientado a inglés) y el dataset es Dolma-3; no hay garantía de rendimiento multilingüe.
- Longitud de contexto no especificada: aunque RoPE usa θ=500k, no se indica la ventana de contexto efectiva de entrenamiento, lo que limita el diseño de aplicaciones con contexto largo.
- Riesgo de alucinación: no evaluado; al ser un modelo base de 446,8 M de parámetros, la coherencia factual a largo plazo es limitada.
- Sesgos: no documentados; Dolma-3 es un dataset web a gran escala con sesgos potenciales no analizados en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repositorio incluye estados de entrenamiento (FP32, momentos de AdamW) cuyo uso previsto es la reanudación de investigación, no el despliegue en producción.
- Requisito de infraestructura: la reanudación exacta depende de reconstruir el flujo de tokens con el manifest determinista de Dolma-3 y de disponer de 4 GPU según el comando `torchrun` indicado; sin ese manifest, la reanudación no es reproducible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-archconv-400m-trunk-120b
- Tokenizador de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Panel de entrenamiento (W&B): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/trunk-dense-0B-to-120B
