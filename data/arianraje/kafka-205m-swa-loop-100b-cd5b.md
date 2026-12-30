# arianraje/kafka-205m-swa-loop-100b-cd5b

## Resumen

`arianraje/kafka-205m-swa-loop-100b-cd5b` es un repositorio de checkpoints de entrenamiento reanudable y ramificable del modelo **Kafka-205M**, un transformer con bucle ("looped transformer") de la familia ArchConv-400M entrenado por el usuario arianraje sobre Dolma-3 durante 125.000 millones de tokens (de los cuales el checkpoint cubre el tramo final, desde 120.000 millones hasta 125.000 millones, con un esquema de desconexión "cd5B"). No es un modelo publicado para uso general: incluye estado completo de entrenamiento en FP32 (pesos maestros, momentos AdamW, paso global y estados RNG por rango) junto a pesos BF16 portables en safetensors.

El interés técnico está en la arquitectura con bucles de capas compartidas, atención SWA en relación 3:1 y un vocabulario de 49.152 tokens prestado de `HuggingFaceTB/SmolLM2-360M`, lo que lo sitúa en la liga de modelos pequeños (en torno a 250-450M parámetros) experimentales, orientados a investigación sobre eficiencia de cómputo y reutilización de capas más que a despliegue en producción.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y sigue la convención de repositorio de investigación: publica configuraciones, manifiestos del dataset y checkpoints con sumas SHA-256, sin model card de uso, sin tokens de chat y sin resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer), atención SWA 3:1, GQA wide-Q (16Q/8KV), 24 capas (8+8+8), `d=1024`, `head_dim=128`, SwiGLU `3328`, Peri-LN + QK-Norm compartida por cabeza, RoPE θ=500k |
| Parametros totales | 254.857.216 (con embeddings); 446,8M totales / 396,5M no-emb según la cabecera de la model card; 204.525.568 no-emb según `param_counts` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publican pesos BF16 y estado FP32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (BF16 portables), `full_state.pt` (FP32 estado de entrenamiento), `config.json`, `meta.json`, `sha256sums.json` |

## Arquitectura y entrenamiento

Núcleo de tipo transformer con **capas en bucle**: 24 capas organizadas en tres bloques de 8 (`8+8+8`) que se reutilizan, con dimensión oculta `d=1024`, atención con 16 cabezas de query y 8 de clave/valor (wide-Q GQA) y `head_dim=128`, MLP SwiGLU con expansión intermedia `3328`, normalización Peri-LN más QK-Norm compartida por cabeza y RoPE con `θ=500k`. El tokenizer es el base de `HuggingFaceTB/SmolLM2-360M` (vocabulario de 49.152 tokens, `eos_token_id = 0`). La cabecera del repositorio describe la configuración como `ArchConv-400M` y el run name indica un bucle `swa3to1`.

El entrenamiento usa Dolma-3 con un reparto estratificado determinista de shards (`manifest_dolma3_6t.json`), batch global de 1.048.576 tokens, LR pico de 0,002, esquema de scheduling WSD ("warmup-stable-decay") y un total de 125.000 millones de tokens, de los que este checkpoint abarca desde 120.000 millones. El identificador `cd5B` corresponde a un corte de 5.000 millones de tokens para desconexión/decay. Los ficheros de estado permiten reanudar exactamente (paso global, tokens vistos, momentos AdamW y RNG por rango) o ramificar, por ejemplo mediante cirugía GQA ("Kafka_Mitosis") o bifurcación con bucle. No se documentan pipelines de RLHF/DPO ni mezclas de datos más allá de Dolma-3.

## Capacidades

- Modelo base de preentrenamiento (no instruct, sin formato de chat documentado): la capacidad esperable es completado de texto a partir de un prompt.
- Generación de texto autoregresiva con vocabulario de 49.152 tokens; no hay tokens especiales de conversación documentados.
- Entrenamiento sobre Dolma-3 (web, código, ciencia, libros y similares en su composición estándar); no se detalla la proporción de cada dominio.
- Tool calling y function calling: no disponibles (no se documenta inventario de herramientas ni tokens funcionales).
- Agentes y razonamiento multi-paso: no documentados.
- Capacidades multilingües: no documentadas; el manifiesto de Dolma-3 no se describe a nivel de idioma en la información disponible.
- No hay modo "thinking" ni capacidades de visión/audio.
- Función real del repositorio: reanudación y ramificación de entrenamiento (comprobación de `sha256sums.json`, `fork_from_ckpt` para ramas y `rolling_latest` para reanudar el tronco).

## Casos de uso

- **Reanudación exacta de entrenamiento en otro clúster**: reconstruir el flujo de tokens determinista con `python -m kafka_looped.data.prepare_dolma3` y el manifiesto, descargar `checkpoints/full_120M`/`full_125M` y lanzar `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer --config <yaml>` con `checkpoints/rolling_latest`. La ventaja es que el estado guarda momento AdamW, paso y RNG por rango, así que la continuación es bit-a-bit equivalente.
- **Ramificación experimental con bucles o cirugía GQA ("Kafka_Mitosis")**: apuntar `fork_from_ckpt` a un checkpoint completo a 120B tokens y cambiar el número de bucles o la configuración de grupo de consultas para comparar curvas de validación (BPB por dominio en `metrics.jsonl`) frente al tronco original.
- **Estudio de curvas de escalado y eficiencia en modelos con capas compartidas**: usar los checkpoints intermedios (`weights_<tokens>M`) y el log `metrics.jsonl` para medir BPB por dominio a lo largo del entrenamiento y comparar la relación entre tokens, bucles y pérdida.
- **Evaluación de atenciones SWA en relación 3:1 frente a atención completa**: cargar los `model.safetensors` BF16 en vLLM o transformers (si la implementación de bucle está adaptada) y medir calidad en tareas estándar; el 3:1 reduce coste cuadrático de atención.
- **Base para fine-tuning ligero (LoRA/QLoRA) de modelos pequeños**: al ser ~255M con embeddings incluidos, un fine-tuning con LoRA cabe en una única GPU consumer de 24 GB, útil para prototipar dominios concretos antes de escalar la receta.
- **Investigación de reutilización de vocabulario**: el uso del tokenizer de SmolLM2-360M (49.152 tokens) permite alinear embeddings con otros modelos de la familia y comparar curvas de convergencia relativas a tokenizaciones alternativas.
- **Análisis de estabilidad de Peri-LN y QK-Norm**: los estados guardados permiten reanudar a partir de puntos concretos y aislar el efecto de cambios en normalización o en `θ=500k` de RoPE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se reportan MMLU, HumanEval, GSM8K, ARC, HellaSwag ni métricas de BPB numéricas en la información proporcionada.

## Requisitos de hardware

- **VRAM para inferencia (estimación)**: el checkpoint de inferencia en BF16 ocupa en torno a 0,5-0,9 GB según se cuente 254,9M o 446,8M parámetros. En FP32 serían ~1,0-1,8 GB. Con cuantización a 8 bits o 4 bits (no publicadas, pero aplicables con herramientas estándar) bajaría a menos de 500 MB.
- **Estado de entrenamiento reanudable**: `full_state.pt` incluye pesos maestros FP32 y momentos AdamW FP32; para 254,9M parámetros son ~1,0 GB por copia, más momentos (~2 GB) y estados RNG. Para 446,8M serían aproximadamente el doble. El script documentado usa 4 GPUs (`torchrun --nproc_per_node=4`).
- **GPU recomendadas**: para inferencia, cualquier GPU consumer de 8-16 GB (RTX 3060, RTX 4060, RTX 4090) es suficiente. Para reproducir el entrenamiento documentado con 4 rangos se recomienda un nodo con 4 GPU tipo A100/H100 o 4× RTX 4090; la información no especifica el hardware exacto usado.
- **Despliegue**: pesos en safetensors compatibles con `transformers` si se implementa la arquitectura con bucle; también admite conversión a GGUF para llama.cpp/Ollama, aunque la arquitectura con capas compartidas requiere que el runtime soporte ese patrón (no documentado). vLLM y TGI solo si existe kernel compatible con la arquitectura; no hay confirmación en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-swa-loop-100b-cd5b` | 254.857.216 (con embeddings) / ~446,8M según cabecera | no disponible | no disponible | Apache-2.0 | HF, 0 descargas, 0 likes |
| `HuggingFaceTB/SmolLM2-360M` | ~362M | 8192 tokens (según documentación pública de SmolLM2) | no disponible en la información | Apache-2.0 | HF, ampliamente usado |
| `HuggingFaceTB/SmolLM2-360M-Base` (tokenizer compartido) | ~362M | 8192 tokens | no disponible en la información | Apache-2.0 | HF |
| `Qwen/Qwen2.5-0.5B` | ~0,49B (0,36B sin embeddings) | 32.768 tokens | no disponible en la información | Apache-2.0 | HF |

La comparación es únicamente estructural: no hay métricas propias del modelo Kafka para contrastar calidad. SmolLM2-360M funciona como referencia natural por compartir tokenizer y escala, mientras que Qwen2.5-0.5B representa el modelo instructivo pequeño más común en este tamaño.

## Limitaciones y advertencias

- **Sin model card de uso**: el repositorio se presenta como paquete de checkpoints para reanudar/ramificar entrenamiento, no como modelo listo para producción; no hay formatos de prompt ni instrucciones de uso.
- **Riesgo de alucinación**: al ser un modelo base preentrenado de ~250-450M parámetros, la generación libre tenderá a divagar y a producir contenido plausible pero incorrecto; no se ha evaluado.
- **Sin datos de idiomas**: la model card no especifica cobertura lingüística ni calidad en español; no asumas buen rendimiento en castellano sin evaluar.
- **Ventana de contexto**: no documentada. Con arquitectura SWA en 3:1 y RoPE θ=500k, el contexto efectivo depende de la configuración de entrenamiento, que no se detalla.
- **Reproducibilidad**: los metadatos de entrenamiento (`param_counts` total 254.857.216 frente a cabecera 446,8M total / 396,5M no-emb) son inconsistentes entre sí; conviene verificar cuál corresponde al checkpoint antes de citar cifras.
- **Licencia Apache-2.0**: permite uso comercial, pero el estado de entrenamiento incluye derivados del tokenizer de SmolLM2-360M (también Apache-2.0); sin restricciones conocidas.
- **Fiabilidad de infraestructura**: 0 descargas y una fecha de subida de 2026-12-30 (inmediata a la consulta) indican que el repositorio no ha sido validado por terceros; los ficheros pueden ser incompletos.
- **Hardware y despliegue**: no hay confirmación de soporte en vLLM, llama.cpp o TGI para la arquitectura con bucle; la conversión a GGUF requeriría portar el patrón de capas compartidas.
- **Estado de entrenamiento de gran tamaño**: `full_state.pt` en FP32 con momentos AdamW puede ocupar varios GB; verifica el espacio antes de descargar.

## Enlaces

- [Repositorio de Hugging Face](https://huggingface.co/arianraje/kafka-205m-swa-loop-100b-cd5b)
- [Run de W&B del entrenamiento](https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-swa3to1-loop100B-120B-cd5B)
- [Tokenizer base: HuggingFaceTB/SmolLM2-360M](https://huggingface.co/HuggingFaceTB/SmolLM2-360M)
- Documentación de Dolma-3 y manifiesto `config/manifest_dolma3_6t.json`: no se proporcionan URLs en la información disponible.
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
