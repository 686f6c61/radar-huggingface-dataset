# BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw es una cuantización híbrida EXL3 de 4,00 bits por peso (codebook `mul1`) del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, a su vez derivado de Qwen/Qwen4-35B-A3B. Lo publica el usuario BobClawblaw y está diseñado para servirse de forma nativa en TensorFold, un runtime propio del autor, tanto en Apple Silicon (Metal 4 NAX, 64 GB o más de memoria unificada) como en una única NVIDIA RTX 5090 de 32 GB (`sm_120`).

El modelo es un MoE multimodal (pipeline `image-text-to-text`) que combina atención QSA, capas Gated DeltaNet, hyper-connections, expertos compartidos y una torre de visión de 27 capas. La cuantización solo afecta a los expertos enrutados (30.720 matrices, 40 capas x 256 expertos x 3 proyecciones), mientras que el backbone, la visión, los embeddings y el `lm_head` se conservan en BF16/F32 sin pérdida. La tabla PLE N-gram se guarda en FP8 E4M3 y se transmite desde la RAM del host, por lo que no ocupa VRAM.

Su relevancia radica en que reduce el peso en GPU a unos 23,15-23,27 GiB manteniendo una perplejidad en WikiText-2 de 7,6192 frente a 7,6106 del BF16 original (+0,11%), lo que permite ejecutar un MoE de 35B con contexto muy largo (hasta 1M tokens BF16 en Apple Silicon y 262.144 en la RTX 5090) en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con QSA attention, Gated DeltaNet, hyper-connections y torre de visión de 27 capas (40 capas, 256 expertos enrutados) |
| Parametros totales | 35B (según el nombre del modelo base; no verificado en la model card) |
| Parametros activos | A3B, aproximadamente 3B (según el nombre del modelo base; no verificado) |
| Longitud de contexto | Hasta 1M tokens BF16 en Apple Silicon (Metal 4 NAX, 64 GB+); 262.144 tokens BF16 en RTX 5090 de 32 GB |
| Tipos de cuantizacion | EXL3 4,00 bpw (`mul1` codebook) en expertos enrutados; BF16/F32 en backbone, visión y embeddings; FP8 E4M3 en tabla PLE; BF16 en cabeza MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards `model-00001..00003-of-00003.safetensors`, `backbone-bf16.safetensors`, `mtp-bf16.safetensors`, `ple-fp8-01..05.safetensors`) |

Datos adicionales de la model card: tamaño del repo 45,1 GB; en disco aproximadamente 42,5 GiB; pesos en GPU 23,15-23,27 GiB; calibración con 250 x 2048 Hessian; SQNR medio por capa 50,38 dB (rango 42,22-75,59 dB); similitud coseno 0,999834.

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con 40 capas y 256 expertos enrutados por capa (30.720 matrices de expertos: 40 x 256 x 3 proyecciones). Incorpora atención QSA, capas Gated DeltaNet, hyper-connections, expertos compartidos y una torre de visión de 27 capas. También incluye una tabla PLE N-gram en FP8 E4M3 dividida en 128 shards y una cabeza MTP (multi-token prediction) de 31 tensores BF16 transplantada del Qwen/Qwen4-35B-A3B oficial para decodificación especulativa autónoma con rechazo exacto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ni sobre el proceso de entrenamiento del modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED. La cuantización EXL3 se realizó con ExLlamaV3 1.7.0 y calibración Hessiana de 250 x 2048, aplicada únicamente a los expertos enrutados; el resto de tensores (1.227 tensores no expertos) se preservan en BF16/F32 desde OBLITERATUS/Qwen4-35B-A3B-OBLITERATED@e933657bd3d5. Como innovaciones destacables, el modelo soporta decodificación especulativa con DFlash2 (OTF Q8) y con la cabeza MTP integrada, además de servir la tabla PLE desde RAM del host sin consumo de VRAM.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (thinking) activable y desactivable.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, torre de visión de 27 capas).
- Decodificación especulativa mediante DFlash2 y cabeza MTP integrada, con paridad exacta en salidas greedy.
- Contexto muy largo: hasta 1M tokens BF16 en Apple Silicon y 262.144 tokens en RTX 5090.
- Soporte de cuantización EXL3 de 4 bits con calidad cercana al BF16 original.
- No se documenta en la model card soporte explícito de tool calling, function calling, agentes o capacidades de audio; no disponible.

## Casos de uso

- Razonamiento lógico local con modo thinking: el modelo obtiene 10/10 en el 10-Question Logic Gate con thinking activado (226,5 tok/s en Apple M5 Ultra) y 9/10 con thinking desactivado, adecuado para tareas de razonamiento multi-paso en estaciones de trabajo locales.
- Análisis de documentos e imágenes en escritorio: al ser multimodal con torre de visión, permite procesar capturas, diagramas o documentos escaneados junto con texto en un flujo local sin enviar datos a la nube.
- Asistentes de contexto largo: con hasta 1M tokens de contexto en Apple Silicon, se puede usar para resumir o consultar repositorios completos, libros o transcripciones extensas en una sola pasada.
- Inferencia en una sola RTX 5090: con 23,15-23,27 GiB de pesos en GPU y 262.144 tokens de contexto BF16, encaja en una GPU de consumo de 32 GB para desarrollo y prototipado de agentes o chat multimodal.
- Servicio de decodificación especulativa de alto rendimiento: DFlash2 y MTP ofrecen 1,60x de aceleración (171,2 vs 106,9 tok/s con DFlash2; 159,5 vs 99,6 tok/s con MTP), útil para aplicaciones interactivas con baja latencia percibida.
- Evaluación y benchmarking de cuantizaciones: la model card incluye telemetría reproducible (WikiText-2, KL, acuerdo greedy) y recetas clonables, útil para investigadores que comparan técnicas de cuantización en MoE.
- Despliegue en Apple Silicon con memoria unificada: la receta Metal 4 NAX permite servir el modelo en equipos con 64 GB o más, adecuado para entornos de desarrollo sin GPU NVIDIA.

## Benchmarks y rendimiento

Calidad frente al BF16 original (WikiText-2 test, 100 x 2048 = 204.800 tokens):

| Metrica | BF16 original | EXL3 4bpw + FP8 PLE | Delta |
|---|---:|---:|---:|
| Perplejidad WikiText-2 | 7,6106 | 7,6192 | +0,0087 (+0,11%) |
| Ground-Truth en Top-1 / Top-5 | 56,38% / 79,34% | 56,33% / 79,32% | -0,05 pp / -0,02 pp |
| Acuerdo greedy Top-1 | - | 92,03% match exacto | - |
| KL medio `KL(EXL3 \|\| BF16)` | - | 0,0398 (mediana 0,0132; alta confianza >=0,95 mediana 0,00030) | - |

Rendimiento verificado en Apple M5 Ultra (Metal 4 NAX, `52df8ca5e2`, `--vision`):

| Benchmark | DFlash2 (OTF Q8, por defecto) | MTP integrado (`DRAFTER=mtp`) |
|---|---|---|
| 10-Q Logic Gate (thinking off) | 9/10 (90,0%), 208,6 tok/s (pico 266,1) | Mismas salidas greedy exactas |
| 10-Q Logic Gate (thinking on) | 10/10 (100,0%), 226,5 tok/s (pico 336,3) | Mismas salidas greedy exactas |
| Decodificación especulativa | 171,2 vs 106,9 tok/s (1,60x, pico 231,8, 4/4 exacto, 3,00 tok/rnd, 35% aceptación) | 159,5 vs 99,6 tok/s (1,60x, paridad exacta, 2,72 tok/rnd) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,15-23,27 GiB de pesos en GPU; la tabla PLE (19,4 GiB en FP8) se transmite desde RAM del host con 0 GiB de VRAM; el tamaño total en disco es de aproximadamente 42,5 GiB.
- GPU recomendadas: NVIDIA RTX 5090 de 32 GB (`sm_120`) con 262.144 tokens de contexto BF16; Apple Silicon con Metal 4 NAX y 64 GB o más de memoria unificada (hasta 1M tokens BF16 de contexto).
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB; no se documenta compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: TensorFold con recetas específicas para Apple Silicon (`BobClawblaw/qwen4-35b-obliterated-exl3-metal`) y para RTX 5090 (`BobClawblaw/qwen4-35b-obliterated-exl3-5090`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Apple M5 Ultra, 208,6-226,5 tok/s con picos de 266,1-336,3 tok/s; decodificación especulativa con 1,60x de aceleración (171,2 vs 106,9 tok/s con DFlash2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw | 35B totales / ~3B activos | Hasta 1M (Apple Silicon) / 262.144 (RTX 5090) | EXL3 4,00 bpw + BF16 backbone + FP8 PLE | Apache 2.0 | Hugging Face, 136 descargas |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B totales / ~3B activos | No disponible | BF16 (modelo base sin cuantizar) | No disponible en esta ficha | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | BF16 original | No disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al ser una cuantización de un modelo base, hereda los sesgos del modelo original.
- Riesgo de alucinación: la cuantización introduce una pérdida mínima (perplejidad +0,11%, acuerdo greedy 92,03%), pero el riesgo de alucinación del modelo base no está cuantificado en la información disponible.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto máximo depende del hardware (1M en Apple Silicon, 262.144 en RTX 5090).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED no tiene licencia documentada en esta ficha, por lo que conviene verificar sus términos antes de uso comercial.
- Caveats para producción: el despliegue está orientado a TensorFold, un runtime propio del autor sin soporte documentado en vLLM, llama.cpp, Ollama o TGI; la tabla PLE requiere streaming desde RAM del host; el modelo está pensado para Apple Silicon con 64 GB+ o RTX 5090 de 32 GB, sin compatibilidad documentada con GPUs de menor VRAM; el número de descargas (136) y likes (0) es bajo, lo que indica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta Apple Silicon Metal: https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-metal
- Receta NVIDIA RTX 5090 CUDA: https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-5090
- TensorFold (rama Metal 4): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- TensorFold (rama RTX 5090): https://github.com/BobClawblaw/TensorFold/tree/qwen4-35b-5090-exl3
- Telemetría Apple M5 Ultra: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-obliterated-exl3-m5/20261208-163903-logic/
- Telemetría RTX 5090: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-obliterated-exl3-5090/20261206-230532-logic/
- Logic Gate Apple M5 Ultra: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-obliterated-exl3-m5/
- Logic Gate RTX 5090: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-obliterated-exl3-5090/
- Mirror de recetas y telemetría: https://recipes.c21r.com/
