# BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw es una cuantización EXL3 de 4 bits (4,00 bpw con codebook `mul1`) del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez deriva del Qwen/Qwen4-35B-A3B oficial. Lo publica el usuario BobClawblaw y está pensado para servir de forma nativa en TensorFold, un runtime propio del autor, tanto sobre Apple Silicon (Metal 4 NAX) como sobre una única NVIDIA RTX 5090 de 32 GB.

El modelo conserva la arquitectura MoE del Qwen4 original (40 capas, 256 expertos enrutados por capa, atención híbrida con Gated DeltaNet y QSA, hyper-connections y torre de visión de 27 capas), pero solo cuantiza las matrices de los expertos enrutados; el backbone denso, la visión y el cabezal MTP se mantienen en BF16/F32 sin pérdida. La tabla PLE se guarda en FP8 E4M3 y se transmite desde RAM del host, de modo que no ocupa VRAM.

Su relevancia práctica es que comprime los pesos a unos 23 GiB en GPU (frente a los ~65 GB en BF16 del modelo original) con una degradación mínima medida en WikiText-2 (+0,11 % de perplejidad), lo que permite ejecutar un MoE de 32.700 millones de parámetros con contexto de hasta 1M tokens en hardware de consumo y con decodificación especulativa integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + QSA attention, hyper-connections, torre de visión de 27 capas) |
| Parametros totales | 32.742.714.003 (~32,7 B) |
| Parametros activos | ~3 B (denominación A3B del modelo base) |
| Longitud de contexto | 262.144 tokens por defecto en RTX 5090; hasta 1.048.576 en Apple Silicon (Metal 4 NAX) |
| Tipos de cuantizacion | EXL3 4,00 bpw (`mul1` codebook) en expertos enrutados; backbone y visión en BF16/F32; PLE en FP8 E4M3; MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards de expertos, backbone BF16, MTP BF16, 5 shards PLE FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas y 256 expertos enrutados por capa (30.720 matrices de expertos en total, contando las tres proyecciones). Emplea atención híbrida que combina Gated DeltaNet con QSA attention, además de hyper-connections y expertos compartidos. Incluye una torre de visión de 27 capas, lo que explica su pipeline `image-text-to-text`, y un cabezal MTP (multi-token prediction) para decodificación especulativa sin pérdida.

Esta versión concreta no reentrena nada: es una cuantización post-entrenamiento. Los expertos enrutados se cuantizan con ExLlamaV3 1.7.0 a 4,00 bpw usando calibración Hessiana de 250 × 2048, con un SQNR medio por capa de 50,38 dB (rango 42,22-75,59 dB) y similitud coseno de 0,999834. Los 1.227 tensores no expertos (Gated DeltaNet, QSA, hyper-connections, expertos compartidos, embeddings, `lm_head` y visión) se preservan íntegros en BF16/F32 desde el checkpoint OBLITERATUS. El cabezal MTP se trasplanta en BF16 desde el Qwen4 oficial. La tabla PLE de 128 shards se guarda en FP8 E4M3 con escala por tensor.

La innovación destacable es el pipeline de despliegue: decodificación especulativa dual (DFlash2 de RadixArk o MTP integrado), muestreo por rechazo exacto que no altera las salidas del modelo objetivo, y un esquema de memoria que mantiene la PLE en RAM del host (0 GiB de VRAM) mientras el resto de pesos ocupa 23,15-23,27 GiB en GPU.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo "thinking" activable (etiquetas think) que mejora los resultados en pruebas de lógica.
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`, torre de visión de 27 capas).
- Generación de código y matemáticas, con soporte de decodificación especulativa optimizada para código (312,8 tok/s en RTX 5090 con MTP).
- Tool calling y function calling, verificado con 5/5 en pruebas de herramientas.
- Salidas estructuradas (JSON y similares), verificado con 18/18 en las pruebas del autor.
- Capacidades de agente y razonamiento multi-paso con contexto largo (hasta 262.144 tokens en RTX 5090 y 1M en Apple Silicon).
- Decodificación especulativa integrada (DFlash2 o MTP) con paridad exacta en salidas greedy.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de razonamiento con contexto largo: con 262.144 tokens de ventana en una RTX 5090, permite analizar documentos extensos, bases de código completas o historiales de conversación prolongados sin truncar.
- Generación de código en producción: el modo MTP alcanza 312,8 tok/s en código sobre RTX 5090, adecuado para autocompletado en IDE o pipelines de CI/CD que necesiten latencia baja.
- Análisis de documentos con imágenes: la torre de visión integrada permite procesar capturas, diagramas o PDFs escaneados junto con texto en un mismo prompt, útil para extracción de datos o revisión de contratos.
- Agente autónomo con tool calling: el soporte verificado de function calling (5/5) y salidas estructuradas (18/18) lo hace apto para orquestar APIs, consultas a bases de datos o flujos multi-paso.
- Despliegue en estación de trabajo Apple Silicon: con 64 GB o más de memoria unificada y Metal 4 NAX se obtienen 208-226 tok/s y contexto de hasta 1M tokens, suficiente para investigación local sin GPU dedicada.
- Servicio de atención al cliente multi-turno: el contexto largo y la paridad exacta entre modos especulativos garantizan respuestas deterministas y coherentes en conversaciones extensas, con throughput de 383 tok/s en RTX 5090.
- Evaluación de modelos y benchmarking: la telemetría pública del autor (`recipe-harness`) permite reproducir las pruebas de lógica, herramientas y visión en el mismo hardware.

## Benchmarks y rendimiento

Calidad frente al BF16 original (WikiText-2, 204.800 tokens):

| Métrica | BF16 original | EXL3 4bpw + FP8 PLE | Delta |
|---|---:|---:|---:|
| Perplejidad WikiText-2 | 7,6106 | 7,6192 | +0,11 % |
| Ground-truth en Top-1 / Top-5 | 56,38 % / 79,34 % | 56,33 % / 79,32 % | -0,05 pp / -0,02 pp |
| Acuerdo greedy Top-1 | - | 92,03 % exacto | - |
| KL medio (EXL3 vs BF16) | - | 0,0398 (mediana 0,0132) | - |

Rendimiento verificado en Apple M5 Ultra (Metal 4 NAX, con visión):

| Prueba | DFlash2 (Q8 OTF) | MTP integrado |
|---|---|---|
| Logic Gate 10 preguntas (thinking off) | 9/10 (90,0 %) - 208,6 tok/s (pico 266,1) | mismas salidas greedy |
| Logic Gate 10 preguntas (thinking on) | 10/10 (100,0 %) - 226,5 tok/s (pico 336,3) | mismas salidas greedy |
| Decodificación especulativa | 171,2 vs 106,9 tok/s (1,60x) | 159,5 vs 99,6 tok/s (1,60x) |
| Prefill HTTP en vivo | 5.196 tok/s sin caché a 9,9K tokens (TTFT 1,906 s) | mismo prefill Metal 4 NAX |
| Visión / estructurado / herramientas | 6/6 / 18/18 / 5/5 | idéntico |

Rendimiento verificado en 1x NVIDIA RTX 5090 (32 GB, contexto 262.144, con visión):

| Prueba | DFlash2 (23,27 GiB) | MTP integrado (23,15 GiB) |
|---|---|---|
| Logic Gate 10 preguntas (thinking off) | 9/10 (90,0 %) - 383,3 tok/s (pico 543,6) | mismas salidas greedy |
| Logic Gate 10 preguntas (thinking on) | 10/10 (100,0 %) - 382,9 tok/s (pico 568,5) | mismas salidas greedy |
| Decodificación especulativa | 296,7 vs 153,2 tok/s (1,94x) | 312,8 tok/s en código |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 23,15-23,27 GiB de pesos en GPU; la tabla PLE (19,4 GiB en FP8) se transmite desde RAM del host y no ocupa VRAM.
- GPU recomendadas: NVIDIA RTX 5090 de 32 GB (sm_120) como objetivo principal en CUDA; Apple Silicon con 64 GB o más de memoria unificada (M5 Ultra probado) con Metal 4 NAX.
- Cabe en GPU de consumo: sí, en una RTX 5090 de 32 GB; en GPUs de 24 GB no hay margen para los 23 GiB de pesos más KV cache, por lo que no se recomienda.
- Opciones de despliegue: TensorFold (runtime propio del autor, ramas `feat/qwen4-metal4-unified` y `qwen4-35b-5090-exl3`); no se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput: 383 tok/s (pico 543-568) en RTX 5090; 208-226 tok/s (pico 336) en M5 Ultra; prefill de 5.196 tok/s a 9,9K tokens en M5 Ultra; factor de aceleración especulativa de 1,60x-1,94x.
- Contexto KV: 262.144 tokens BF16 en RTX 5090; hasta 1.048.576 en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw (este) | 32,7 B totales / ~3 B activos | 262.144-1.048.576 | EXL3 4 bpw + BF16 backbone | Apache 2.0 | Hugging Face, runtime TensorFold |
| Qwen/Qwen4-35B-A3B (original) | 32,7 B totales / ~3 B activos | no disponible | BF16 (~65 GB) | Apache 2.0 | Hugging Face |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (base de esta cuantización) | 32,7 B totales / ~3 B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado de una variante "OBLITERATED" cuyo proceso de modificación no se detalla; los sesgos y comportamientos pueden diferir del Qwen4 oficial.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equivalente al del modelo original.
- La cuantización introduce una degradación pequeña pero medible (+0,11 % de perplejidad, 92,03 % de acuerdo greedy Top-1); no es una réplica exacta del BF16.
- Solo se ha verificado en TensorFold; no hay integración documentada con vLLM, llama.cpp, Ollama o TGI, lo que limita su adopción en stacks estándar.
- Requiere hardware específico: RTX 5090 de 32 GB o Apple Silicon con 64 GB o más de memoria unificada; no cabe en GPUs de 24 GB.
- El contexto de 1M tokens solo está verificado en Apple Silicon; en RTX 5090 el máximo práctico es 262.144 tokens.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base OBLITERATUS y del Qwen4 original.
- El modelo tiene solo 55 descargas y 0 likes, sin validación independiente de la comunidad; los benchmarks proceden del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw
- Modelo base OBLITERATUS: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta Apple Silicon Metal 4 NAX: https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-metal
- Receta NVIDIA RTX 5090 CUDA: https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-5090
- TensorFold (rama Metal): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- TensorFold (rama 5090): https://github.com/BobClawblaw/TensorFold/tree/qwen4-35b-5090-exl3
- Telemetría M5 Ultra: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-obliterated-exl3-m5/20261208-163903-logic/
- Logic Gate M5 Ultra: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-obliterated-exl3-m5/
- Telemetría RTX 5090: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-obliterated-exl3-5090/20261206-230532-logic/
- Logic Gate RTX 5090: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-obliterated-exl3-5090/
