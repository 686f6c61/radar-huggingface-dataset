# arianraje/kafka-205m-trunk-120b

## Resumen

`arianraje/kafka-205m-trunk-120b` es un repositorio de checkpoints reanudables para la fase de *cooldown* del run de preentrenamiento `mitosis-205m-trunk-cooldown-90B-to-100B`, publicado por el usuario arianraje bajo el paraguas del proyecto "kafka-mitosis" (modelado desagregado, *disaggregated-modeling*). El modelo base del experimento es `Mitosis-450M`, descrito por el autor como un escalado exacto a la mitad de Qwen3-4B, con 18 capas, dimensión oculta de 1280, dimensión de feed-forward de 4864 y `head_dim` de 128.

El checkpoint corresponde a un trunk de 205M parámetros no-embebidos (254,8M totales contando los embeddings de 50,3M con vocabulario ligado de SmolLM2, 49.152 tokens) que se entrena entre los 90.000 millones y los 100.000 millones de tokens, con un calendario de learning rate WSD (warmup-stable-decay) partiendo de un pico de 2e-3 hasta 0 en la caída final. Su relevancia es experimental: documenta una receta de preentrenamiento a gran escala (100B tokens) sobre una arquitectura pequeña con configuración de atención asimétrica (16Q/4KV en modo stock, 8Q/8KV en prefill, 32Q/2KV en decode) y CacheAdapter de 8 a 2 cabezas.

El repositorio ocupa 82,6 GB, lo que sugiere múltiples checkpoints intermedios serializados en safetensors. No se proporcionan resultados de evaluación ni información sobre el modelado desagregado concreto fuera de las etiquetas de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3-4B escalado a la mitad; Peri-LN, QK-Norm compartida, RoPE con theta=500k |
| Parametros totales | 254.857.216 (embedding: 50.331.648; no-embedding: 204.525.568) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del run: `decay_start_tokens` = 90.000.000.000, `total_tokens` = 100.000.000.000, `global_batch_tokens` = 1.048.576, `peak_lr` = 0,002, `min_lr` = 0,0, `s_eff` = 2693,08, configuración de atención stock 16Q/4KV, prefill 8Q/8KV, decode 32Q/2KV, CacheAdapter 8→2, vocabulario SmolLM2 de 49.152 tokens.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only derivada de Qwen3-4B a escala reducida (L=18, d=1280, d_ff=4864, head_dim=128) con vocabulario tomado de SmolLM2 (49.152 tokens, embeddings ligados). Incorpora Peri-LN y QK-Norm compartida, y RoPE con base 500.000. La peculiaridad principal es la asimetría de cabezas de atención según la fase: 16 query / 4 key-value en modo estándar, 8Q/8KV en prefill y 32Q/2KV en decode, más un CacheAdapter que reduce de 8 a 2 cabezas KV. Este esquema indica una investigación sobre inferencia desagregada prefill/decode con cachés KV adaptadas.

El entrenamiento se realizó con el framework denominado "kafka-mitosis" durante 100.000 millones de tokens totales, siendo estos checkpoints la fase de *cooldown* que arranca en los 90.000 millones, con batch global de 1.048.576 tokens, learning rate pico 2e-3 linealmente decreciente hasta 0 y programación WSD. No se detalla la composición del dataset, si hubo fases de RLHF/DPO/SFT ni datasets concretos. No se indica si existe un impacto evaluado del "disaggregated-modeling" en calidad downstream.

## Capacidades

- Generación de texto autoregresiva en formato transformer estándar (capacidades asumidas por arquitectura, no verificadas documentalmente).
- Atención configurable por fase (stock/prefill/decode) con cacheo KV adaptativo mediante CacheAdapter.
- Multiplicidad de checkpoints intermedios para reanudar experimentos o analizar la dinámica de cooldown.
- No se documenta soporte de tool calling, function calling, agentes ni modos *thinking*.
- Capacidades multilingües: no disponibles.
- Visión o audio: no disponibles.

## Casos de uso

- **Investigación en dinámica de preentrenamiento**: reanudar el run desde el token 90.000 millones o comparar checkpoints intermedios para estudiar el efecto del cooldown WSD sobre una arquitectura de 205M no-embebidos.
- **Experimentación con atención asimétrica**: evaluar el impacto de las configuraciones 16Q/4KV, 8Q/8KV y 32Q/2KV sobre perplejidad y calidad de generación, comparando con la configuración estándar de Qwen3-4B.
- **Estudio de CacheAdapter 8→2**: investigar la pérdida de calidad que supone comprimir la caché KV de 8 a 2 cabezas en modelos de esta escala, útil para reducir memoria en serving.
- **Reproducción de recetas a gran escala en modelos pequeños**: usar el run como referencia para validar la receta 100B tokens sobre un modelo de ~255M parámetros totales.
- **Base para fine-tuning ascendente**: partir de checkpoints intermedios como base de SFT/DPO en tareas pequeñas (clasificación, generación estructurada) y comparar frente a checkpoints finales.
- **Benchmark de inferencia desagregada**: aprovechar las múltiples configuraciones de atención para medir latencia/throughput en deployments prefill y decode separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada en inferencia**: para 254,8M parámetros totales, ~510 MB en FP16, ~255 MB en INT8, ~130 MB en INT4 (sin contar caché KV ni activaciones).
- **GPU recomendadas**: cualquier GPU con >1 GB de VRAM para FP16; RTX 3060, RTX 4090, A100, H100 son ampliamente suficientes. No se reporta hardware de entrenamiento más allá del proyecto en CoreWeave (wandb_url apunta a forge.coreweave.com).
- **Consumer GPU**: sí, cabe en GPUs domésticas modestas incluso sin cuantizar; con cuantización INT4 son viables Mini-PC/Pi5 en CPU.
- **Opciones de despliegue**: los formatos safetensors son compatibles con Hugging Face Transformers, vLLM (requiriendo adaptación a la configuración asimétrica de atención si se quiere explotar), llama.cpp solo si se convierte a GGUF, TGI si se exporta a formato compatible. Ollama requeriría crear un Modelfile a partir de un GGUF convertido. No se documenta soporte oficial en ninguno.
- **Latencia y throughput**: no disponibles. Se espera que el throughput con prefill 8Q/8KV y decode 32Q/2KV requiera kernels adaptados al esquema de cabezas, lo que complica el uso directo con frameworks estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| arianraje/kafka-205m-trunk-120b | 254,8M totales | no disponible | Apache 2.0 | HF (checkpoints) | sin benchmarks |
| SmolLM2-135M | ~135M totales | 8.192 tokens (publicado) | Apache 2.0 | HF, llama.cpp, etc. | benchmarks públicos |
| Qwen3-4B | ~4B | 32.768+ (publicado) | Apache 2.0 | HF, GGUF, Ollama | benchmarks públicos |
| Mitosis-450M (objetivo nominal del run) | ~450M nominales | no disponible | Apache 2.0 | no publicado aún | sin benchmarks |

`kafka-205m-trunk-120b` no encaja estrictamente en ninguna categoría estándar: es un checkpoint experimental de un run de investigación desagregado más que un modelo final pulido.

## Limitaciones y advertencias

- **Sin benchmarks**: no hay evaluación de MMLU, HumanEval, GSM8K ni perplejidad. No hay evidencia pública de calidad.
- **Checkpoint intermedio de cooldown**: representa los pasos 90B→100B tokens del run; no es necesariamente el punto final óptimo del modelo.
- **Configuración de atención no estándar**: 16Q/4KV, 8Q/8KV y 32Q/2KV requieren kernels y código compatibles; muchos frameworks (vLLM, llama.cpp, TGI) pueden no soportar este esquema sin adaptaciones.
- **Documentación limitada**: la model card no describe el dataset, los idiomas, el tokenizer (más allá de ser SmolLM2), ni instrucciones de uso.
- **Tamaño del repo (82,6 GB)**: sugiere múltiples checkpoints empaquetados; conviene inspeccionar la estructura para usar solo el checkpoint deseado.
- **Licencia Apache 2.0**: permite uso comercial, pero el autor no ofrece garantías; tratar como modelo de investigación.
- **Riesgo de alucinación**: inherente a un modelo pretraining-only sin SFT/RLHF declarado; su capacidad instructiva no está documentada.
- **Idiomas**: no declarados; el vocabulario SmolLM2 sugiere sesgo hacia inglés y varios idiomas europeos, pero no está verificado.
- **Autores y motivación**: única referencia al usuario arianraje; no hay paper asociado ni revisión por pares.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-trunk-120b
- Run en Weights & Biases (CoreWeave): https://forge.coreweave.com/wandb/araje/Kafka_Mitosis/runs/mitosis-205m-trunk-cooldown-90B-to-100B
- Proyecto wandb: `araje/Kafka_Mitosis`
