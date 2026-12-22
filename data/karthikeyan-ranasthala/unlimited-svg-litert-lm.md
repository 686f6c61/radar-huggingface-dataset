# karthikeyan-ranasthala/Unlimited-SVG-LiteRT-LM

## Resumen

Unlimited-SVG-LiteRT-LM es una conversión del modelo multimodal `baidu/Unlimited-SVG` al formato `.litertlm` de LiteRT-LM, orientada a ejecución en dispositivo (móvil, navegador y escritorio) mediante delegación GPU. El modelo base emplea la arquitectura vision-language de DeepSeek-OCR con un decoder MoE disperso (top-6 sobre 64 expertos enrutados más 2 expertos compartidos) y un encoder de visión DeepEncoder de 2048×2048. La conversión la publica el usuario karthikeyan-ranasthala a partir del checkpoint BF16 oficial de Baidu, sin depender de artefactos intermedios de terceros.

El interés de esta ficha radica en que permite vectorizar imágenes a SVG (generación de XML SVG a partir de imagen) en hardware de consumo: iPhone 15, tablets Android, Chrome WebGPU y MacBook con GPU Metal. La cuantización se ofrece en dos variantes (`int4_b32` y `int8_ch`) y con ventanas de contexto de 4K, 8K, 16K y 32K, con tamaños de fichero entre 2,7 GB y 3,8 GB y un presupuesto de tensor activo estático de 96 MiB en presets móviles/navegador y 192 MiB en escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer con decoder MoE disperso (top-6 de 64 expertos enrutados + 2 expertos compartidos) y DeepEncoder 2048×2048 |
| Parametros totales | 3,34 B |
| Parametros activos | 574 M |
| Longitud de contexto | 4.096 / 8.192 / 16.384 / 32.768 tokens según variante |
| Tipos de cuantizacion | `int4_b32` y `int8_ch` (decoder en FP32, vision encoder en FP16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); checkpoint base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeepSeek-OCR VLM: un encoder de visión DeepEncoder a resolución nativa 2048×2048 que produce 1.057 embeddings visuales, un adaptador de visión ligero de 4 nodos y un decoder MoE disperso. El MoE despacha solo 6 expertos enrutados de 64 por token, con router en FP32, reducción ponderada y softmax top-6 no normalizado (`norm_topk_prob=False`) con activación SiLU (SwiGLU). La conversión aplica `prefer_activation_type: fp32` al decoder y `prefer_activation_type: fp16` exclusivamente al vision encoder para preservar precisión numérica.

La conversión incluye grafos de computación con SDPA fusionado (`odml.sdpa_transposed`) y caché KV in-place (`odml.cache_update`), con delegación GPU completa en los grafos principales: `prefill_1060` (711/711 nodos), `decode` (684/684) y `vision_encoder` (6.555/6.555) sobre `LITERT_CL` en Mali, sin avisos de fallback a CPU en macOS/WebGPU. El adaptador de visión y el embedder se ejecutan en CPU XNNPACK dentro de `litert-lm` por diseño. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de SVG (XML) a partir de imágenes: vectorización de diagramas, iconos y escenas.
- Comprensión de imagen y texto (pipeline `image-text-to-text`).
- Escalado adaptativo de contexto 8K → 16K → 32K cuando la salida alcanza el límite.
- Razonamiento multimodal de un solo turno orientado a tareas de vectorización.
- Ejecución en dispositivo con delegación GPU en Metal (macOS/iOS), OpenCL (Android) y WebGPU (navegador).
- Soporte de cuantización dual (`int4_b32` para menor huella, `int8_ch` para mayor fidelidad).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Vectorización de logotipos e iconos en aplicaciones móviles: con la variante `unlimited-svg-m7-mobile-4k-int4_b32` (2,734 GB, 96 MiB de tensor activo) el modelo cabe en un iPhone 15 o tablet Android y convierte capturas o fotos en SVG sin conexión, evitando enviar imágenes a la nube.
- Conversión de diagramas técnicos y esquemas en herramientas de escritorio: la variante `unlimited-svg-m5-16k-int4_b32` (2,888 GB) cubre diagramas de hasta ~7K tokens de salida y permite integrar la vectorización en editores de documentación o suites ofimáticas.
- Escenas complejas de alta fidelidad: la variante `unlimited-svg-m5-32k-int8_ch` (3,813 GB) alcanza 49/50 XML válidos con escalado adaptativo hasta 32K, adecuada para ilustraciones densas donde la precisión de color y trazado importa.
- Vectorización en el navegador sin backend: la variante `unlimited-svg-m7-browser-8k-int4_b32` (2,736 GB, ~180-190 tok/s en Chrome WebGPU sobre M4 Pro) permite ofrecer una herramienta de conversión imagen→SVG completamente cliente-side.
- Digitalización de material impreso y bocetos: el encoder a 2048×2048 preserva detalle de trazos finos, útil para escanear planos o esquemas y obtener SVG editable.
- Procesado por lotes en portátiles Apple Silicon: con 198-224 tok/s de decode corto en GPU Metal sobre M4 Pro, se pueden vectorizar decenas de imágenes por minuto en local sin GPU dedicada.
- Automatización de pipelines de diseño: la salida XML SVG validada (94-98% en el subconjunto de evaluación) permite encadenar la salida a validadores o renderizadores sin intervención manual.

## Benchmarks y rendimiento

Evaluación sobre un subconjunto estratificado de 50 imágenes (10%) que cubre las 15 categorías de `ernie-research/Unlimited-SVG-Bench`, con escalado adaptativo 8K → 16K → 32K:

| Variante | XML válido | PSNR alineado | Notas |
|---|---|---|---|
| `int4_b32` | 47/50 (94,0%) | 13,67/25 | 0 bucles de repetición |
| `int8_ch` | 49/50 (98,0%) | 14,72/25 | 0 salidas truncadas por límite |

Rendimiento de inferencia medido en Apple M4 Pro (GPU Metal):

| Métrica | Valor |
|---|---|
| Decode corto (GPU, 4K-32K) | 198-224 tok/s |
| Decode en generación larga (7K-19K tokens) | 104-151 tok/s |
| Prefill | 3.062-4.191 tok/s según contexto |
| Latencia de visión en caliente | 3,20 s (frente a 5,07 s del encoder original, 1,58× más rápido) |
| WebGPU en navegador (8K) | ~180-190 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: ficheros `.litertlm` de 2,734 GB (móvil 4K int4) a 3,813 GB (escritorio 32K int8). Presupuesto de tensor activo estático máximo de 96 MiB en presets móvil/navegador y 192 MiB en escritorio.
- GPU verificadas: Apple M4 Pro (Metal/WebGPU), iPhone 15 (Metal nativo), iQOO Z10R (CPU y Mali-G615 OpenCL), OnePlus Pad Lite (CPU y Mali-G57 OpenCL).
- Cabe en hardware de consumo: sí, en móviles de gama alta y portátiles Apple Silicon; no se documenta ejecución en GPUs NVIDIA de escritorio.
- Opciones de despliegue: `litert-lm==0.21.0` (macOS), `CLiteRTLM.xcframework v0.21.0` (iOS), `litertlm-android:0.21.0` (Android) y `@litert-lm/core@0.22.0-nightly` (Chrome WebGPU). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; decode de 198-224 tok/s y prefill de 3.062-4.191 tok/s en M4 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-LiteRT-LM | 3,34 B (574 M activos) | 4K-32K | `.litertlm`, on-device GPU | MIT | Hugging Face (0 descargas) |
| `baidu/Unlimited-SVG` | 3,34 B (574 M activos) | no disponible | safetensors BF16 | MIT | Hugging Face (oficial) |
| DeepSeek-OCR | no disponible | no disponible | safetensors | no disponible | Hugging Face |

La comparativa se limita al modelo base y a DeepSeek-OCR, del que hereda la arquitectura VLM. No se dispone de datos de benchmarks ni de otros modelos de vectorización SVG comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado únicamente en vectorización imagen→SVG; no es un asistente general ni soporta conversación multi-turno.
- Idiomas soportados no documentados; la salida es XML SVG, no texto libre.
- La evaluación se realizó sobre un subconjunto de 50 imágenes (10% del benchmark); el rendimiento en el conjunto completo no está verificado.
- En `int4_b32` la tasa de XML válido cae al 94% y el PSNR a 13,67/25, con degradación notable frente a `int8_ch`.
- La variante móvil limita el contexto a 4K, lo que puede truncar escenas complejas.
- Requiere runtimes LiteRT-LM 0.21.0/0.22.0-nightly; la versión de navegador es nightly y no estable.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; es una conversión comunitaria sin validación externa más allá de las pruebas del autor.
- Licencia MIT del modelo base, pero conviene verificar los términos del checkpoint de Baidu y de DeepSeek-OCR antes de uso comercial.
- Riesgo de alucinación en la reconstrucción de trazos y colores no presentes en la imagen; el PSNR de 13,67-14,72 sobre 25 indica fidelidad moderada.

## Enlaces

- Hugging Face: https://huggingface.co/karthikeyan-ranasthala/Unlimited-SVG-LiteRT-LM
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio de conversión y verificación: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert
- Release v0.1.0: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert/releases/tag/v0.1.0
- Benchmark de evaluación: `ernie-research/Unlimited-SVG-Bench` (referenciado en la model card)
- Paper referenciado: arXiv:2612.24780 (etiqueta de la model card)
