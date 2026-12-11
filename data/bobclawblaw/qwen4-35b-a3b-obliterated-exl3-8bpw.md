# BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw

## Resumen

Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw es una cuantización EXL3 de 8 bits por peso (8.00 bpw, codebook `mul1`) del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez deriva del Qwen/Qwen4-35B-A3B de Alibaba. El autor de esta build es BobClawblaw, que la publica junto con un fork propio de TensorFold orientado a Metal 4 NAX para Apple Silicon. El modelo conserva la arquitectura MoE del original (35B nominales, ~3B activos por token) y añade la capa de "abliteration" del checkpoint intermedio, es decir, la supresión de comportamientos de rechazo.

La relevancia de esta ficha es doble: por un lado demuestra que es posible cuantizar a 8 bpw los 30.720 expertos enrutados de un MoE de 40 capas manteniendo una fidelidad muy alta respecto al BF16 (KL medio de 0,0224, top-1 del 94,72% global y 98,63% en código); por otro, documenta un stack de inferencia específico para Apple Silicon (Metal 4 NAX, memoria unificada, KV cache BF16 sin pérdida, decodificación especulativa DFlash2) con métricas de throughput medidas.

El pipeline declarado es image-text-to-text, lo que indica que el modelo base incorpora una torre de visión de 27 capas que se conserva íntegra en BF16 dentro de esta build. La licencia es Apache 2.0 y el repo ocupa 59,4 GB en disco (55,36 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención GQA-8 sparse QSA, GDN-v3 y torre de visión de 27 capas |
| Parametros totales | 39.937.152.915 (~39,9B, según safetensors) |
| Parametros activos | ~3B (denominación A3B del modelo base) |
| Longitud de contexto | 65.536 tokens (verificado en el harness del autor) |
| Tipos de cuantizacion | EXL3 8.00 bpw `mul1` (expertos enrutados), BF16/F32 sin pérdida (backbone, dense, visión), FP8 E4M3 con escala por tensor (tabla PLE N-Gram) |
| Idiomas soportados | no disponible (la model card no detalla la lista; el corpus de evaluación incluye texto multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards `experts-L00..L39`, `backbone-bf16`, `ple-fp8-01..05`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa (3 matrices por experto: `gate_up_proj` y `down_proj`), lo que suma 30.720 matrices de expertos enrutados. La build aquí descrita no reentrena el modelo: aplica cuantización post-entrenamiento con calibración Hessiana. En concreto, se recogieron 65.536 tokens (128 lotes de 512) de estadísticas de activación Hessiana capa por capa desde el BF16 de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, y se codificaron con QTIP lattice encoding a 8.00 bpw con codebook `mul1`, rotación Hadamard, feedback de error LDLQ y trellis Viterbi.

La innovación técnica principal está en la receta de cuantización y en el stack de serving: los expertos enrutados ocupan 30,16 GiB en EXL3, el backbone denso y la torre de visión se mantienen en BF16/F32 sin pérdida (6,09 GiB) y la tabla PLE N-Gram de 128 shards se comprime a FP8 E4M3 con escala por tensor (19,07 GiB). El autor reporta SQNR de reconstrucción por capa de 41,89 dB de media en `gate_up_proj` (rango 41,13-42,87 dB) y 37,13 dB en `down_proj` (rango 36,38-37,42 dB). El checkpoint incluye el tokenizer oficial de Qwen4, la plantilla de chat `chat_template.jinja` y `tiktoken.model` en la raíz para soportar tool calling, visión y los toggles de modo thinking sin configuración adicional.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 65.536 tokens.
- Razonamiento con modo thinking activable (etiquetas think gestionadas por la plantilla de chat).
- Generación de código: el dominio de código es donde la cuantización presenta menor degradación (KL medio 0,0049, top-1 98,63%).
- Capacidades de visión: pipeline image-text-to-text con torre de visión de 27 capas conservada en BF16.
- Tool calling y function calling: la model card declara soporte de structured outputs y tool calling con la plantilla oficial.
- Capacidades multilingües: el corpus de evaluación incluye un dominio multilingüe, aunque no se publica la lista de idiomas.
- Decodificación especulativa: compatible con el drafter RadixArk/Qwen4-35B-A3B-Dflash2 (bloque 8, NAX Q6/Q8).
- Comportamiento "abliterated": el checkpoint intermedio suprime las respuestas de rechazo del modelo original (ver limitaciones).

## Casos de uso

- Inferencia local en Apple Silicon: es el caso de uso central de esta build. El stack TensorFold con Metal 4 NAX y memoria unificada permite servir el modelo en un Mac con M5 Ultra a 5.304 tok/s en prefill de 8K y 5.955 tok/s en régimen estable, con KV cache BF16 sin pérdida. Adecuado para desarrolladores que quieran un MoE de ~40B sin GPU dedicada.
- Asistentes de código en local: el dominio de código es el que menos degradación sufre con la cuantización (top-1 del 98,63% frente al BF16), por lo que es una opción razonable para autocompletado, revisión de parches y generación de tests en un entorno de desarrollo sin conexión.
- Procesamiento de documentos con imagen: al conservar la torre de visión en BF16, puede extraer información de capturas, diagramas o PDFs renderizados y combinarla con razonamiento sobre texto largo dentro de la misma ventana de 65K.
- Agentes con tool calling: la plantilla oficial y el soporte de structured outputs permiten integrarlo en pipelines de agentes que encadenan llamadas a APIs, con la ventaja de que el modo thinking puede activarse para pasos de planificación.
- Análisis de corpus técnicos largos: con 65.536 tokens de contexto puede procesar especificaciones, RFCs o documentación de sistemas completos en una sola pasada, un escenario donde el dominio técnico muestra KL medio de 0,0206 frente al BF16.
- Experimentación en investigación sobre cuantización: la model card publica métricas de fidelidad por dominio (PPL, KL, top-1, top-5) y un checkpoint hermano a 4 bpw, lo que lo convierte en un caso de estudio útil para comparar recetas EXL3 y evaluar el impacto de la abliteración frente al de la cuantización.
- Despliegue con decodificación especulativa: combinado con el drafter DFlash2, es adecuado para entornos interactivos donde la latencia por token importa, siempre que se disponga del hardware Apple Silicon soportado.

## Benchmarks y rendimiento

Fidelidad frente al BF16 de OBLITERATUS en corpus held-out de 4 dominios (2.048 tokens, 512 por dominio):

| Checkpoint | PPL global | Delta PPL | KL medio | KL mediana | KL p95 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| OBLITERATED BF16 (referencia) | 5,5513 | 0,0000 | 0,000000 | 0,000000 | 0,000000 | 100,00% | 100,00% |
| EXL3 8.00 bpw (este repo) | 5,5100 | -0,0413 | 0,022393 | 0,004910 | 0,099206 | 94,72% | 99,85% |
| EXL3 4.00 bpw (referencia) | 5,5918 | +0,0405 | 0,046543 | 0,009746 | 0,207061 | 91,88% | 99,56% |
| Base BF16 vs OBLITERATED BF16 | 5,5057 | -0,0456 | 0,052857 | 0,013082 | 0,245279 | 91,10% | 99,76% |

Desglose por dominio para el 8.00 bpw frente al BF16 (511 tokens puntuados por dominio):

| Dominio | PPL BF16 | PPL 8bpw | KL medio | KL mediana | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Código | 2,4406 | 2,4382 | 0,004924 | 0,000504 | 98,63% | 100,00% |
| Técnico | 9,5661 | 9,5942 | 0,020570 | 0,013964 | 93,15% | 100,00% |
| Wikipedia | 6,1493 | 6,0465 | 0,025467 | 0,006303 | 94,91% | 99,41% |
| Multilingüe | 6,6149 | 6,5166 | 0,038610 | 0,005499 | 92,17% | 100,00% |

Rendimiento en Apple M5 Ultra con Metal 4 NAX y drafter DFlash2 (run `20261207-151337-logic`):

| Métrica | Valor |
|---|---|
| Prefill a 8K | 5.304 tok/s |
| Prefill a 16K | 5.611 tok/s |
| Régimen estable | 5.955 tok/s (7,64x frente a configuración de 16 filas) |
| Logic gate de 10 preguntas (thinking on) | 10/10 (100,0%), 0 fugas, 0 cortes |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio en disco: el repo ocupa 59,44 GB (55,36 GiB). En memoria unificada de Apple Silicon se necesita al menos ese espacio más el overhead del runtime y la KV cache; con contexto de 65.536 tokens y KV cache BF16 el requisito crece de forma proporcional a la longitud de secuencia servida.
- GPU dedicadas: no se documenta soporte en CUDA. El stack verificado es exclusivamente Metal 4 NAX sobre Apple Silicon (M5 Ultra en las mediciones). Para GPUs NVIDIA habría que recurrir a otro runtime EXL3 o a otra build del modelo, sin garantías de compatibilidad con estos shards.
- GPU de consumo: no cabe en GPUs de consumo tipo RTX 4090 (24 GB) por el tamaño total del checkpoint; sí está pensado para equipos Apple Silicon con memoria unificada amplia (el autor mide sobre M5 Ultra).
- Opciones de despliegue: TensorFold en la rama `feat/qwen4-metal4-unified` (commit `52df8ca5e2`), con soporte de prefill de 2048 filas en Metal 4 NAX, MoE EXL3 `p64` `BK=32`, GDN-v3 y FlashAttention QSA. Se recomienda el drafter RadixArk/Qwen4-35B-A3B-Dflash2 para decodificación especulativa. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 5.304 tok/s a 8K, 5.611 tok/s a 16K y 5.955 tok/s en régimen estable según las mediciones del autor en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw (este) | ~39,9B totales / ~3B activos | 65.536 | EXL3 8.00 bpw + BF16 + FP8 | Apache 2.0 | Hugging Face, stack Metal propio |
| Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw | ~39,9B totales / ~3B activos | no disponible | EXL3 4.00 bpw | Apache 2.0 | Hugging Face (checkpoint hermano del mismo autor) |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (BF16) | ~39,9B totales / ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~39,9B totales / ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparación relevante es interna a la familia: frente al 4.00 bpw, el 8.00 bpw reduce el KL medio a menos de la mitad (0,0224 frente a 0,0465) y sube el top-1 del 91,88% al 94,72%, a costa de duplicar el espacio de los expertos (30,16 GiB frente a la build de 4 bpw). Frente al BF16, la cuantización a 8 bpw introduce menos distorsión (KL 0,0224) que la propia abliteración del checkpoint intermedio (KL 0,0529). No se dispone de datos para comparar con modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- El checkpoint está "abliterated": se ha eliminado el comportamiento de rechazo del modelo original. Esto implica que puede generar contenido que el Qwen4 base rechazaría, con implicaciones de seguridad y cumplimiento en producción.
- La abliteración introduce por sí misma una divergencia mayor que la cuantización a 8 bpw (KL 0,0529 frente a 0,0224), por lo que parte de la degradación respecto al Qwen4 original no es atribuible a esta build.
- Riesgo de alucinación estándar en modelos de lenguaje; no se documentan evaluaciones de veracidad ni de sesgo.
- El soporte de serving está limitado al stack TensorFold en Metal 4 NAX sobre Apple Silicon; no hay receta verificada para CUDA, vLLM, llama.cpp ni Ollama, lo que restringe su uso en infraestructura convencional.
- La lista de idiomas soportados no está publicada; el dominio multilingüe es el que presenta mayor KL (0,0386) y menor top-1 (92,17%) en la evaluación de fidelidad.
- El contexto máximo verificado es de 65.536 tokens con KV cache BF16; no se documenta el comportamiento más allá de esa longitud ni el coste de memoria exacto a contexto completo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated en aplicaciones sensibles.
- El modelo se publicó en diciembre de 2026 y cuenta con 125 descargas y 0 likes, por lo que la validación comunitaria es todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw
- Modelo base abliterated: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint hermano a 4 bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw
- Fork de TensorFold (rama Metal 4 NAX): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Guía de serving en Apple Silicon: https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-8bpw-metal
- Receipts del harness (run de lógica): https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-obliterated-exl3-8bpw-m5/20261207-151337-logic/
- Logic gate de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-obliterated-exl3-8bpw-m5/
- Ledger de estadísticas: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-obliterated-exl3-8bpw-m5.md
