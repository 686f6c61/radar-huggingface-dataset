# litert-community/Z-Image-Turbo-LiteRT

## Resumen

Z-Image-Turbo-LiteRT es la conversión al runtime LiteRT (el nuevo nombre de TensorFlow Lite) del modelo de generación de imágenes por texto Z-Image-Turbo de Alibaba Tongyi-MAI. Se trata de un Diffusion Transformer de flujo único (S3-DiT) de 6.000 millones de parámetros, redistribuido en grafos TFLite con cuantización INTEGER-int8 de menos de 1 GB cada uno para poder ejecutarse íntegramente en la GPU de un móvil de gama media.

El modelo resuelve un problema concreto: hasta ahora la generación de imágenes con modelos de difusión de 6B exigía GPUs de centro de datos o tarjetas de consumo de gama alta. Esta versión demuestra que un teléfono con 8 GB de RAM (Pixel 8a, GPU Mali) puede generar una imagen de 256 px en 8 pasos de forma local, mediante residencia secuencial troceada de los grafos. La salida int8 alcanza un PSNR de 40,4 dB y una correlación de 0,9994 frente a la referencia en FP32, lo que la hace visualmente indistinguible.

Es relevante para desarrolladores de Android interesados en IA en dispositivo, porque muestra el patrón de integración completo: encoder de texto Qwen3-4B, refinadores de contexto, 30 capas S3-DiT repartidas en seis grafos, proyección final y decodificador VAE, todo con la API `CompiledModel` de LiteRT. Publicado bajo Apache-2.0 y con 4.291 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Single-Stream Diffusion Transformer (S3-DiT) con encoder de texto Qwen3-4B y VAE |
| Parametros totales | 6B (modelo base); el repositorio ocupa 9,8 GB en total |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el encoder de texto usa 64 tokens de prompt y 32 tokens de caption en la configuración de 256 px) |
| Tipos de cuantizacion | INTEGER-int8 (compute int8); int4 descartado por calidad (PSNR 18) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT `CompiledModel` (grafos `.tflite` independientes) |

## Arquitectura y entrenamiento

El modelo base es Z-Image-Turbo de Tongyi-MAI, un Diffusion Transformer de flujo único (S3-DiT) de 6B parámetros. La conversión a LiteRT trocea el DiT monolítico de 6 GB (que excede el límite de carga de LiteRT y el presupuesto de memoria de un móvil) en grafos int8 de menos de 1 GB que se cargan de uno en uno: `qwen_enc.tflite` (~3,5 GB, encoder de texto Qwen3-4B que emite el estado oculto penúltimo `hidden_states[-2]`), `z_embx.tflite` y `z_refx.tflite` (embebido de parches de imagen y refinador de ruido), `z_embc.tflite` y `z_refc.tflite` (embebido de caption y refinador de contexto), `zc_main0..5.tflite` (seis grafos de 866 MB con cinco capas S3-DiT cada uno, 30 capas en total), `zc_final.tflite` (adaLN final y proyección) y `zvae.tflite` (decodificador VAE, 50 MB).

Los tokens refinados de imagen y contexto se unen en un único estado oculto `[1,288,3840]` que se pasa entre bloques; la composición es bit-exacta respecto al DiT monolítico (correlación 1,000000 en escritorio, 0,966 en int8/GPU-FP32 en dispositivo). La máscara de pad, la concatenación x/c, el classifier-free guidance y el (un)patchify se ejecutan en el host. Se recomienda precisión FP32 en la GPU delegada porque la ruta adaLN/atención desborda fp16 a NaN. La model card no detalla el dataset de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) completamente en dispositivo.
- Pipeline de difusión con classifier-free guidance (CFG) y actualización Euler del latente.
- Ejecución de 30 capas S3-DiT por residencia secuencial troceada en la GPU del móvil.
- Encoder de texto Qwen3-4B integrado (tokenización BPE de Qwen2 en el host).
- Compilación en delegado GPU en todos los grafos excepto `qwen_enc.tflite` (no compila ni en GPU ni en NPU en un Galaxy S26).
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio o modo thinking.

## Casos de uso

- Generación de avatares o ilustraciones en apps Android: el usuario escribe un prompt y la imagen se genera íntegramente en la GPU del Pixel 8a en 8 pasos a 256 px, sin enviar datos a la nube.
- Edición rápida de contenido para redes sociales: con 256 px y 8 pasos, el modelo produce borradores locales que el usuario puede previsualizar antes de un upscale en servidor.
- Privacidad en apps de salud o educación: al no salir el prompt ni la imagen del dispositivo, se cumplen requisitos de RGPD para contenido sensible.
- Prototipado offline: aplicaciones de campo o sin conectividad que necesitan generar ilustraciones de apoyo a partir de descripciones textuales.
- Investigación en modelos de difusión en dispositivo: como referencia reproducible de cuantización int8 con PSNR 40,4 dB frente a FP32.
- Integración en pipelines de automatización móvil: generación de miniaturas o placeholders a partir de metadatos textuales dentro de una app de gestión de contenidos.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| PSNR int8 vs FP32 | 40,4 dB | Pixel 8a, 256 px, 8 pasos |
| Correlación int8 vs FP32 | 0,9994 | Idem |
| Correlación composición DiT | 1,000000 (escritorio) / 0,966 (int8/FP32-GPU) | Frente a DiT monolítico |
| PSNR int4 | 18 dB | Descartado por calidad |
| Error de conversión `litert_torch` | 4e-7 | Galaxy S26, LiteRT 2.2.0, Android 16, 2026-09-05 |

No se han publicado resultados de benchmarks de MMLU, HumanEval ni GSM8K porque no aplican a un modelo text-to-image. No se publican datos de latencia o throughput por paso.

## Requisitos de hardware

- VRAM/RAM: ejecución demostrada en un Pixel 8a con 8 GB de RAM (GPU Mali); cada grafo pesa menos de 1 GB y se carga secuencialmente.
- Encoder de texto: `qwen_enc.tflite` pesa ~3,5 GB y no compila ni en GPU ni en NPU en un Galaxy S26, por lo que requiere planificación de memoria adicional.
- GPU recomendadas: GPU Mali de Pixel 8a con Precision.FP32; Snapdragon con NPU no soporta el encoder de texto.
- FP32 obligatorio: la ruta adaLN/atención desborda fp16 a NaN.
- Opciones de despliegue: LiteRT `CompiledModel` (Android, dependencia `com.google.ai.edge.litert:litert`), API Python `ai_edge_litert`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-LiteRT | 6B | no disponible | PSNR 40,4 dB int8 vs FP32; 256 px en 8 pasos en Pixel 8a | Apache-2.0 | Hugging Face, LiteRT |
| Z-Image-Turbo (original, Tongyi-MAI) | 6B | no disponible | Referencia FP32 | Apache-2.0 | Hugging Face |
| Otros modelos de difusión on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay más comparativas publicadas en la información disponible.

## Limitaciones y advertencias

- Calidad en int4 insuficiente (PSNR 18); solo int8 es utilizable.
- El encoder de texto (`qwen_enc.tflite`) no compila en GPU ni en NPU en un Galaxy S26: no hay aceleración NPU de extremo a extremo.
- Es necesario ejecutar en FP32 en la GPU; fp16 produce NaN por desbordamiento en adaLN/atención.
- Dos detalles del bucle en host corrompen la imagen si se omiten: cond y uncond tienen prompts de distinta longitud y requieren máscaras propias.
- Un entorno nulo (`null Environment`) filtra el contexto OpenCL y aborta tras ~20 compilaciones FP32; debe compartirse un único `Environment`.
- Riesgo de alucinación en la imagen generada: no aplica evaluación de fidelidad a la instrucción en la model card.
- Idiomas soportados no documentados; el encoder Qwen3-4B podría degradar en prompts no ingleses.
- Restricción de licencia: Apache-2.0 permite uso comercial con atribución.
- Tamaño de salida limitado a 256 px en la demostración; no hay datos de mayor resolución.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Z-Image-Turbo-LiteRT
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Samples LiteRT: https://github.com/google-ai-edge/litert-samples
- Benchmark de conversión: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
