# auryn-macmillan/Qwen4-35B-A3B-EXL3-4.05bpw

## Resumen

Qwen4-35B-A3B-EXL3-4.05bpw es una cuantización de precisión reducida del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario auryn-macmillan. Se trata de un MoE híbrido de 35B parámetros totales con aproximadamente 3B activos por token, que combina 30 capas de atención lineal (GatedDeltaNet) con 10 capas de atención completa (una de cada cuatro) y una ventana de contexto de hasta 1.048.576 tokens. El checkpoint emplea el formato EXL3 (trellis, codebook mul1) con una tasa media de 4,05 bits por peso en el cuerpo, 6 bpw en cabeza y visión, y 4 bpw en la capa MTP.

La relevancia de esta ficha es doble. Por un lado, demuestra que un modelo de 35B con contexto de 1M puede servirse en cuatro GPU de 24 GB (RTX 3090) gracias a la combinación de cuantización EXL3 y una tabla n-gram externa que reside en el host en lugar de la VRAM. Por otro, evidencia las limitaciones del ecosistema: el checkpoint solo funciona con exllamav3 (builds recientes con soporte de `Qwen4MoeForConditionalGeneration`), no con transformers, vLLM ni llama.cpp, y requiere mantener junto a los pesos un fichero auxiliar de 10,56 GB.

El autor documenta mediciones de rendimiento reales sobre 4× RTX 3090 con TabbyAPI, incluyendo decodificación especulativa MTP y un drafter externo DFlash2, así como una ejecución parcial de GPQA-Diamond. No se han publicado comparaciones de perplejidad o divergencia KL frente al modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (componente de texto `qwen4_moe_text`), híbrida: 30 capas `linear_attention` (GatedDeltaNet) + 10 `full_attention` |
| Parametros totales | 35B (según model card); 10.188.414.592 parámetros reportados en los safetensors del repo (ver limitaciones) |
| Parametros activos | ~3B por token (MoE con 256 expertos, 8 activos) |
| Longitud de contexto | 1.048.576 tokens (1M) máximos; configuración probada a 262.144 tokens |
| Tipos de cuantizacion | EXL3 trellis, codebook `mul1`, out_scales auto; 4,05 bpw medio en cuerpo, 6 bpw en cabeza/visión, 4 bpw en MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors EXL3 (3 shards de 20,4 GB) + `ngram_embedding.safetensors` (10,56 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atención híbrida. De sus 40 capas, 30 usan atención lineal GatedDeltaNet y 10 usan atención completa, intercaladas con una capa completa cada cuatro. La dimensión oculta es 2048, con 16 cabezas Q y 2 cabezas KV de dimensión 256, RoPE parcial de 0,25 y vocabulario de 248.320 tokens. El bloque MoE contiene 256 expertos con tamaño intermedio de 512 y 8 expertos activos por token. Además, el modelo incorpora streams adicionales: embeddings por capa y una tabla de embeddings n-gram con hashing (`ExpandStreams`) de 10,56 GB, que el runtime lee bajo demanda desde disco o mantiene en RAM del host.

Esta ficha corresponde únicamente al proceso de cuantización, no al entrenamiento del modelo base. El autor generó el checkpoint con exllamav3 1.6.9 sobre 5× RTX 3090, usando 250 filas × 2048 columnas del dataset de calibración estándar de exllamav3. No se documentan en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del dataset, si hubo RLHF/DPO). La innovación técnica destacable del checkpoint es la preservación de la capa MTP (`draft_mode: mtp`) y de la tabla n-gram externa, que permiten decodificación especulativa y contexto largo sin cargar todo el estado en VRAM.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento implícito en el modelo base (etiquetas think, según la arquitectura Qwen4).
- Procesamiento de imagen y texto (`image-text-to-text`), gracias al componente de visión cuantizado a 6 bpw.
- Generación de código, incluyendo formato estructurado y doctests, con aceptación de especulación del 39,1% en MTP sobre código Python.
- Tool calling y function calling: el autor reporta aceptación de especulación del 48,1% en JSON de tool call, lo que indica salidas muy estructuradas.
- Razonamiento multi-paso y agentes: soporta decodificación especulativa MTP y drafter externo DFlash2, útil en pipelines agénticos.
- Contexto ultralargo de hasta 1M tokens, con estado recurrente reducido (~500 MiB por secuencia) gracias a las capas lineales.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: tabla n-gram externa (`ExpandStreams`) y capa MTP para draft interno.

## Casos de uso

- Servicio de chat conversacional con contexto largo: el modelo mantiene 8 slots de 256K tokens residentes en 4× RTX 3090 con caché KV Q8, lo que permite conversaciones multi-turno muy extensas sin recargar el contexto. Adecuado por su bajo coste de estado recurrente (~500 MiB por secuencia).
- Agentes con tool calling: la aceptación de especulación del 48,1% en JSON de tool call y el soporte de MTP lo hacen apto para pipelines agénticos donde la latencia de salida estructurada es crítica.
- Generación de código en producción: con 114 T/s en MTP sobre código Python y doctests, puede integrarse en pipelines de CI/CD o asistentes de IDE que requieran respuestas estructuradas y verificación.
- Análisis de documentos largos con visión: al ser image-text-to-text y soportar 1M de contexto, permite procesar informes escaneados, tablas e imágenes junto a texto extenso en una sola pasada.
- Razonamiento científico y QA de alta precisión: la ejecución parcial de GPQA-Diamond (70,0% sobre 90 preguntas en subconjunto estricto) sugiere que la cuantización a 4,05 bpw no rompe el razonamiento; útil para asistentes de investigación que toleren verificación humana.
- Despliegue en infraestructura modesta: con 2×24 GB funciona a contexto reducido y con 4×24 GB a 256K, lo que permite ofrecer un modelo de 35B/1M en servidores con RTX 3090 en lugar de A100/H100.
- Prototipado de investigación sobre MoE híbridos: la combinación de atención lineal, tabla n-gram y MTP permite estudiar el comportamiento de decodificación especulativa en cargas reales de prosa frente a código.

## Benchmarks y rendimiento

Rendimiento medido por el autor en 4× RTX 3090 con TabbyAPI, 128 tokens de salida, sin reutilización de prefijo, chunk 4096, KV Q8, 8 slots de 256K:

| Configuración | 2K ×1 | 12K ×1 | 48K ×1 | 2K ×8 (agg / por stream) | 48K ×4 (agg / por stream / TTFT) |
|---|---|---|---|---|---|
| Sin draft | 117 T/s | 118 T/s | 116 T/s | 118 / 27 T/s | — |
| MTP, 4 tokens | 136,6 T/s | 128,5 T/s | 127,6 T/s | 128,3 / 37,6 T/s | — |
| DFlash2 draft (externo) | 249 T/s | 197 T/s | 161 T/s | 173 / 92 T/s | 31,9 / 83 T/s, 14,5 s |

Datos adicionales reportados:

| Métrica | Valor |
|---|---|
| Decodificación a 256K, petición única | 156 T/s, 28,5 s TTFT |
| TTFT a 48K, petición única | ~4,1 s |
| Carga del modelo desde NVMe | 10–16 s, sin warmup |
| GPQA-Diamond (subconjunto estricto, 90/161) | 70,0% con DFlash2 |
| GPQA-Diamond (subconjunto estricto, 114 preguntas) | 72,8% con MTP |

Aceptación de especulación sobre tráfico real (temp 0,01, seed 7):

| Prompt | MTP T/s | Aceptación MTP | DFlash2 T/s | Aceptación DFlash2 | Sin draft |
|---|---|---|---|---|---|
| Prosa explicativa (~450 tok) | 88,5 | 25,1% | 81,9 | 15,6% | 128,0 |
| Código Python + doctests | 114,0 | 39,1% | 126,8 | 31,7% | 128,5 |
| JSON tool call (38 tok) | 130,2 | 48,1% | 167,3 | 46,0% | 129,4 |

No se han publicado comparaciones de perplejidad o divergencia KL frente al modelo BF16/FP8 original.

## Requisitos de hardware

- VRAM para pesos: 20,4 GB de pesos EXL3 del transformer, repartibles entre 2 y 4 GPU. Una sola tarjeta de 24 GB no aloja el pool de 256K.
- VRAM para KV: ~1,1 GiB para 256K de contexto a Q8; estado recurrente de ~500 MiB por secuencia. La caché KV Q4 es neutra en rendimiento (260 vs 249 T/s a 2K) y duplica la capacidad de slots.
- Tabla n-gram: 10,56 GB en el host, ya sea streameada desde disco (por defecto) o fijada en RAM con `EXL3_NGRAM_STREAM=0` / `--ngram_ram`.
- GPU recomendadas: 4× RTX 3090 es la configuración probada en producción; 2×24 GB funciona a contexto reducido. No se documentan pruebas en A100/H100.
- Configuración probada: `max_seq_len: 262144`, `cache_size: 2097152` (8 slots de 256K), `cache_mode: Q8`, `max_batch_size: 8`, `chunk_size: 4096`, `gpu_split: [14.0, 14.0, 14.0, 14.0]`.
- Escalado: `max_batch_size: 16` colapsa a 7,3 T/s por stream con 16 peticiones concurrentes; 8 es el punto óptimo. `dynamic_draft: true` está roto en este modelo (19 T/s).
- Opciones de despliegue: exclusivamente exllamav3 (build con soporte Qwen4, p. ej. dev tree `ba401909`) y TabbyAPI. No compatible con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; decodificación de 117–249 T/s según draft y longitud; TTFT de 28,5 s a 256K y ~4,1 s a 48K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.05bpw (este) | 35B totales / ~3B activos | 1M | Apache 2.0 | Hugging Face, solo exllamav3/TabbyAPI | Cuantización 4,05 bpw, tabla n-gram externa |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | 1M | Apache 2.0 | Hugging Face, transformers/vLLM | Referencia de calidad; mayor VRAM |
| Qwen3-30B-A3B | 30B totales / ~3B activos | 256K (típico) | Apache 2.0 | Amplia, múltiples runtimes | Generación anterior, sin atención híbrida GatedDeltaNet |
| Otros MoE ~30B con cuantización EXL3 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparación con Qwen3-30B-A3B se ofrece como referencia de categoría; no se han publicado en la información disponible mediciones cruzadas de rendimiento entre ambos.

## Limitaciones y advertencias

- Solo funciona con exllamav3 con soporte de Qwen4 (`Qwen4MoeForConditionalGeneration`, `qwen4_moe`, añadido upstream en `3843db68`) y builds recientes como `ba401909`. Un exllamav3 publicado sin los ficheros de arquitectura Qwen4 rechazará el checkpoint. No es usable con transformers, vLLM ni llama.cpp.
- El fichero `ngram_embedding.safetensors` (10,56 GB) debe mantenerse junto a los pesos; sin él el modelo no carga.
- La decodificación especulativa pierde rendimiento en prosa libre: la aceptación cae al 15–25% y MTP rinde 88,5 T/s frente a 128,0 T/s sin draft. Los prompts sintéticos del barrido sobreestiman la aceptación (62–73%) respecto al tráfico real. Para servir chat, conviene desactivar el drafting.
- `dynamic_draft: true` está roto en este modelo (19 T/s).
- `max_batch_size: 16` colapsa el rendimiento (7,3 T/s por stream); el óptimo es 8.
- La ejecución de GPQA-Diamond es parcial (90 o 114 de 161 preguntas del subconjunto estricto), con muestreo casi greedy a temperatura 0 y sobre un subconjunto filtrado, no sobre las 198 filas diamond. No debe interpretarse como puntuación de benchmark frente al release BF16.
- No se realizó comparación de perplejidad ni divergencia KL frente al modelo BF16/FP8; la validación de calidad fue manual en prosa, código y formato de tool calls.
- Discrepancia de parámetros: la model card declara 35B totales, pero los safetensors del repo reportan 10.188.414.592 parámetros. Esta ficha refleja ambos datos; conviene verificar la integridad del checkpoint antes de usarlo en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue queda condicionado a la disponibilidad y estabilidad de exllamav3 con soporte Qwen4.

## Enlaces

- Hugging Face: https://huggingface.co/auryn-macmillan/Qwen4-35B-A3B-EXL3-4.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio exllamav3: no disponible en la información proporcionada (commit upstream citado: `3843db68`; build usada: `ba401909`)
- Paper o blog del modelo base: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
