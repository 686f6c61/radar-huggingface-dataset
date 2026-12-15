# BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw es una cuantización híbrida EXL3 de 4,00 bits por peso (bpw, codebook `mul1`) del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, a su vez derivado de Qwen/Qwen4-35B-A3B. Lo publica el usuario BobClawblaw y está pensado para servirse de forma nativa en TensorFold, tanto en Apple Silicon (Metal 4 NAX, 64 GB o más de memoria unificada, contexto KV BF16 de hasta 1M) como en una única NVIDIA RTX 5090 de 32 GB (`sm_120`, contexto KV BF16 de 262.144 tokens) con soporte de visión y decodificación especulativa DFlash2 o MTP sin pérdida.

El modelo base es un MoE (mezcla de expertos) de Qwen con arquitectura híbrida que combina Gated DeltaNet, atención QSA y hyper-connections, con 40 capas, 256 expertos enrutados por capa y un tower de visión de 27 capas. La cuantización solo afecta a los expertos enrutados (30.720 matrices, 40 capas x 256 expertos x 3 proyecciones); el backbone, los expertos compartidos, los embeddings, el `lm_head` y el tower de visión se conservan en BF16/F32 sin pérdida. La tabla PLE (N-Gram) se almacena en FP8 E4M3 y se transmite desde la RAM del host, sin ocupar VRAM.

Su relevancia radica en que permite ejecutar un MoE de ~35B de parámetros totales con contexto de hasta 1M tokens en hardware de consumo (RTX 5090 de 32 GB o Apple Silicon de 64 GB), con una degradación de perplejidad de solo +0,11 % respecto al BF16 original en WikiText-2 y una tasa de coincidencia greedy del 92,03 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (Gated DeltaNet + atención QSA + hyper-connections), 40 capas, 256 expertos enrutados por capa |
| Parametros totales | ~35B (según nombre del modelo; el recuento de parámetros del repo no está verificado) |
| Parametros activos | ~3B (A3B, según nombre del modelo; no verificado) |
| Longitud de contexto | Hasta 1.048.576 tokens en Apple Silicon (Metal 4 NAX); 262.144 tokens por defecto en RTX 5090 |
| Tipos de cuantizacion | EXL3 4,00 bpw (`mul1` codebook) en expertos enrutados; BF16/F32 sin pérdida en backbone; FP8 E4M3 en tabla PLE; BF16 en cabeza MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (EXL3, BF16, FP8) |
| Tamano en disco | ~42,5 GiB (repo de 45,1 GB) |
| Pesos en GPU | 23,15-23,27 GiB |
| Visión | Sí (tower de 27 capas, pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida con 40 capas y 256 expertos enrutados por capa, combinando Gated DeltaNet (atención lineal con estado recurrente), atención QSA y hyper-connections. La variante OBLITERATED es un ajuste derivado de Qwen/Qwen4-35B-A3B; no se dispone de detalles sobre el proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

La cuantización EXL3 de 4,00 bpw se aplicó con ExLlamaV3 1.7.0 usando calibración Hessiana de 250 x 2048, con un SQNR medio por capa de 50,38 dB (rango 42,22-75,59 dB) y similitud coseno de 0,999834. El backbone (1.227 tensores no expertos, 6,1 GiB) se preserva en BF16/F32, la tabla PLE se almacena en FP8 E4M3 (19,4 GiB, 128 shards) y se transmite desde RAM. Incluye una cabeza MTP (multi-token prediction) en BF16 (1,60 GiB, 31 tensores) para decodificación especulativa sin pérdida mediante muestreo de rechazo exacto, además de soporte para DFlash2 (Q8 on-the-fly).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo "thinking" activable (etiquetas think).
- Comprensión de imágenes (pipeline image-text-to-text, tower de visión de 27 capas).
- Soporte de tool calling y function calling (verificado 5/5 en RTX 5090).
- Salidas estructuradas (verificado 18/18 en RTX 5090).
- Decodificación especulativa: DFlash2 y MTP integrado, con paridad exacta en salidas greedy.
- Contexto largo: hasta 1M tokens en Apple Silicon y 262.144 en RTX 5090.
- Capacidades multilingües: no disponible (idiomas no declarados en la model card).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens en RTX 5090 o 1M en Apple Silicon, lo que permite mantener historiales extensos y documentación de producto en el prompt sin truncar.
- Generación de código en producción: con soporte verificado de tool calling y salidas estructuradas, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o agentes de refactorización.
- Asistentes con visión: el tower de visión de 27 capas permite analizar capturas de pantalla, diagramas o documentos escaneados en aplicaciones de soporte técnico o accesibilidad.
- Agentes autónomos multi-paso: el modo thinking y la decodificación especulativa (1,60x de aceleración) permiten cadenas de razonamiento largas con latencia reducida; verificado 10/10 en el Logic Gate con thinking activado.
- Procesamiento de documentos largos: el contexto de 1M tokens en Apple Silicon permite analizar contratos, informes o bases de código completas en una sola pasada.
- Despliegue en estación de trabajo local: con 23,15-23,27 GiB de pesos en GPU, cabe en una RTX 5090 de 32 GB o en un Mac con 64 GB de memoria unificada, lo que permite inferencia privada sin depender de la nube.
- Extracción estructurada de datos: las salidas estructuradas verificadas (18/18) lo hacen adecuado para pipelines de extracción de entidades o generación de JSON validado.

## Benchmarks y rendimiento

Calidad frente al BF16 original (WikiText-2 Test, 100 x 2048 = 204.800 tokens):

| Metrica | BF16 original | EXL3 4bpw + FP8 PLE | Delta |
|---|---:|---:|---:|
| Perplejidad WikiText-2 | 7,6106 | 7,6192 | +0,0087 (+0,11 %) |
| Ground-Truth en Top-1 / Top-5 | 56,38 % / 79,34 % | 56,33 % / 79,32 % | -0,05 pp / -0,02 pp |
| Coincidencia greedy Top-1 | - | 92,03 % | - |
| KL medio (EXL3 \|\| BF16) | - | 0,0398 (mediana 0,0132; alta confianza >=0,95: mediana 0,00030) | - |

Rendimiento verificado en Apple M5 Ultra (Metal 4 NAX, `--vision`):

| Benchmark | DFlash2 (Q8 OTF) | MTP integrado |
|---|---|---|
| Logic Gate 10 preguntas (thinking off) | 9/10 (90,0 %) - 208,6 tok/s (pico 266,1) | Mismas salidas greedy |
| Logic Gate 10 preguntas (thinking on) | 10/10 (100,0 %) - 226,5 tok/s (pico 336,3) | Mismas salidas greedy |
| Decodificación especulativa | 171,2 vs 106,9 tok/s (1,60x, pico 231,8, 4/4 exacto, 3,00 tok/rnd, 35 % aceptación) | 159,5 vs 99,6 tok/s (1,60x, 2,72 tok/rnd, 61,6 % aceptación) |
| Prefill HTTP en vivo | 5.196 tok/s sin caché a 9,9K tokens (1,906 s TTFT) / 5.043 tok/s a 19,8K | Igual (prefill Metal 4 NAX de 2048 filas) |
| Visión / Estructurado / Tools | 6/6 (109,3 tok/s) / 18/18 / 5/5 | Igual |

Rendimiento verificado en 1x NVIDIA RTX 5090 (32 GB, CUDA, contexto 262.144 + `--vision`):

| Benchmark | DFlash2 (23,27 GiB) | MTP integrado (23,15 GiB) |
|---|---|---|
| Logic Gate 10 preguntas (thinking off) | 9/10 (90,0 %) - 383,3 tok/s (pico 543,6) | Mismas salidas greedy |
| Logic Gate 10 preguntas (thinking on) | 10/10 (100,0 %) | No disponible en la información proporcionada |

## Requisitos de hardware

- VRAM para inferencia: 23,15-23,27 GiB de pesos en GPU; la tabla PLE (19,4 GiB) se transmite desde RAM del host (0 GiB de VRAM).
- GPU recomendadas: NVIDIA RTX 5090 de 32 GB (`sm_120`, CUDA) con contexto de 262.144 tokens; Apple Silicon con 64 GB o más de memoria unificada (Metal 4 NAX) con contexto de hasta 1M tokens.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB; en Apple Silicon de 64 GB o más. No cabe en GPUs de 24 GB o menos con este formato.
- Opciones de despliegue: TensorFold (servidor nativo con soporte EXL3, Metal 4 NAX y CUDA); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: en RTX 5090, 383,3 tok/s (pico 543,6) con thinking off y DFlash2; en Apple M5 Ultra, 208,6 tok/s (pico 266,1) con thinking off y DFlash2, y 226,5 tok/s (pico 336,3) con thinking on. Prefill de 5.196 tok/s sin caché a 9,9K tokens en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw | ~35B totales / ~3B activos (no verificado) | 262.144 en RTX 5090; 1M en Apple Silicon | EXL3 4 bpw + FP8 PLE | Apache 2.0 | Hugging Face (94 descargas) |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | ~35B totales / ~3B activos (no verificado) | No disponible | BF16 (modelo base) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | ~35B totales / ~3B activos (no verificado) | No disponible | BF16 (modelo original) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos base ni de alternativas de otros fabricantes en la información proporcionada para establecer comparativas de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos específicos en la model card.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización introduce una degradación mínima (KL medio 0,0398, coincidencia greedy 92,03 %), pero no se han publicado evaluaciones de alucinación específicas.
- Limitaciones de contexto: el contexto máximo depende del hardware (262.144 en RTX 5090, 1M en Apple Silicon); el rendimiento en contextos muy largos no está verificado más allá de 19,8K tokens en prefill.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED y de Qwen/Qwen4-35B-A3B, cuyas condiciones deben respetarse.
- Caveats para producción: el despliegue requiere TensorFold (no compatible con vLLM, llama.cpp u Ollama según la información disponible); la tabla PLE necesita al menos 19,4 GiB de RAM del host; el recuento de parámetros del repo no está verificado y no debe inferirse de él el tamaño de pesos ni la VRAM; el modelo tiene solo 94 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw
- Modelo base OBLITERATUS: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta Apple Silicon Metal: https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-metal
- Receta NVIDIA RTX 5090 CUDA: https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-5090
- TensorFold (rama Metal 4): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- TensorFold (rama RTX 5090): https://github.com/BobClawblaw/TensorFold/tree/qwen4-35b-5090-exl3
- Telemetría M5 Ultra: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-obliterated-exl3-m5/20261208-163903-logic/
- Telemetría RTX 5090: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-obliterated-exl3-5090/20261206-230532-logic/
