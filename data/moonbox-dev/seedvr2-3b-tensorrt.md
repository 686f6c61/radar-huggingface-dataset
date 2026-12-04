# moonbox-dev/SeedVR2-3B-TensorRT

## Resumen

SeedVR2-3B-TensorRT es un conjunto de motores TensorRT precompilados para SeedVR2-3B, el modelo de restauración y superresolución de vídeo de una sola etapa desarrollado por ByteDance Seed. Moonbox-dev publica esta variante orientada a GPUs NVIDIA RTX, empaquetando los grafos DiT y VAE del modelo original como motores TensorRT con compatibilidad de hardware (Ampere y posteriores) y de versión (TensorRT 10.x desde 10.13), de modo que no es necesario recompilar para cada tarjeta.

El modelo subyacente resuelve la restauración de vídeo de baja calidad y la superresolución mediante difusión de un solo paso (un único paso de difusión en t = 1000, guidance 1), con el embedding de texto positivo horneado dentro del DiT. Esta variante no aporta pesos nuevos: es una cuantización/exportación del modelo base ByteDance-Seed/SeedVR2-3B a formato de motores TensorRT, con un runner en numpy que evita por completo PyTorch y ONNX Runtime.

Es relevante para desarrolladores que necesiten desplegar restauración de vídeo en producción sobre GPUs de consumo: el repositorio ocupa 9,4 GB y el pico de memoria medido es de 10,7 GB, lo que lo sitúa en el rango de una RTX 4090. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (DiT de 8 bloques divididos + VAE encoder/decoder) exportada a TensorRT |
| Parametros totales | 3B (según nombre del modelo base; no disponible desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | fp16 (única precisión publicada) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Motores TensorRT (`.engine`) + scripts Python; no safetensors ni GGUF |
| Pipeline | image-to-video (restauración/superresolución de vídeo) |
| Compatibilidad hardware | Ampere y posteriores (RTX 30, 40 y 50 series) |
| Compatibilidad TensorRT | 10.x desde 10.13 (runtime lean) |
| Tamaño del repo | 9,4 GB |
| Dependencias | tensorrt-cu12 o tensorrt-lean-cu12, polygraphy, numpy, Pillow |

## Arquitectura y entrenamiento

El modelo base SeedVR2-3B es un modelo de difusión para restauración de vídeo y superresolución de un solo paso. La exportación a TensorRT divide el DiT en ocho motores (`dit_0.engine` a `dit_7.engine`, con un `dit_split.json` que describe la partición) y separa el VAE en cuatro motores (`vae_enc_first`, `vae_enc_next`, `vae_dec_first`, `vae_dec_next`). El pipeline replica el script `projects/inference_seedvr2_3b.py` del repositorio original: un único paso de difusión en t = 1000 con guidance 1, embedding de texto positivo horneado en el DiT y sin corrección de color.

Los motores se construyen a partir de los grafos ONNX fp16 del modelo base y se compilan como *hardware compatible* y *version compatible*, lo que sacrifica algo de velocidad frente a un motor compilado para una GPU concreta pero elimina la necesidad de recompilar. El runner (`trt_runner.py`) usa únicamente TensorRT, Polygraphy y numpy, sin PyTorch ni ONNX Runtime. No se proporcionan en la información disponible datos sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF/DPO (no aplicable a un modelo de difusión de vídeo).

## Capacidades

- Restauración de vídeo de baja calidad y superresolución a partir de fotogramas de entrada ya redimensionados al tamaño de salida.
- Procesamiento por lotes de fotogramas (el ejemplo usa 17 fotogramas) devolviendo una lista de fotogramas RGB uint8.
- Control de semilla para reproducibilidad (`seed=666` en el ejemplo).
- Inferencia sin PyTorch ni ONNX Runtime, solo TensorRT + Polygraphy + numpy.
- Ejecución mediante API Python (`SeedVR2Trt`) o línea de comandos (`pipeline_trt.py frames_dir out_dir --seed 666`).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo de visión para vídeo, no un modelo de lenguaje.

## Casos de uso

- Restauración de archivo audiovisual: digitalización de metraje antiguo o de baja resolución, aplicando el modelo sobre fotogramas extraídos y reensamblando el vídeo posteriormente; el pipeline de un solo paso reduce el coste frente a difusión iterativa.
- Superresolución en tiempo casi real sobre GPUs de consumo: con ~6 s de inferencia por clip de 17 fotogramas en fp16, es viable para procesamiento por lotes en una RTX 4090.
- Mejora de vídeo generado por IA: corrección de artefactos y aumento de resolución en salidas de modelos generativos de vídeo antes de su publicación.
- Preprocesado para pipelines de visión por computador: mejorar la calidad de clips de vigilancia o de cámaras de bajo coste antes de pasarlos a detectores o trackers.
- Restauración de vídeo en producción sin dependencia de PyTorch: al requerir solo TensorRT y numpy, simplifica el despliegue en contenedores ligeros y reduce el tamaño de la imagen de runtime.
- Integración en herramientas de edición y postproducción: al ser motores version-compatible, se pueden distribuir con la aplicación sin recompilar para cada GPU del usuario (RTX 30/40/50).
- Procesamiento en estaciones de trabajo con una sola GPU: el pico de 10,7 GB de memoria commit encaja en GPUs de 12-16 GB o superiores.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la variante TensorRT fp16 con la exportación ONNX fp16 del mismo modelo, midiendo PSNR frente al original:

| Metrica | TensorRT fp16 | ONNX fp16 |
|---|---|---|
| PSNR medio | 40,0 / 32,4 dB | 40,8 / 33,3 dB |
| Peor fotograma | 39,7 / 32,0 dB | 40,5 / 32,9 dB |
| Tiempo por clip (17 fotogramas) | 24-28 s (~6 s de inferencia, resto carga de motores) | ~25 s |
| Pico de memoria (commit) | 10,7 GB | ~15 GB (decode) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: pico de 10,7 GB de memoria commit en fp16; se recomienda GPU con al menos 12 GB para margen.
- GPU recomendadas: NVIDIA Ampere o posterior (RTX 30, 40 y 50 series); los motores son hardware-compatible para estas generaciones.
- Cabe en GPU de consumo: sí, en RTX 3090, 4080, 4090, 5080/5090 y similares con ≥12 GB.
- Despliegue: runtime TensorRT 10.13+ (`tensorrt-cu12` o `tensorrt-lean-cu12`) más Polygraphy y numpy; no requiere vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia: ~6 s de inferencia por clip de 17 fotogramas en fp16; 24-28 s totales incluyendo carga de motores.
- Throughput: no disponible más allá de la métrica por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| SeedVR2-3B-TensorRT (este) | 3B | Motores TensorRT fp16 | Apache 2.0 | Optimizado para RTX, sin PyTorch, version-compatible |
| ByteDance-Seed/SeedVR2-3B (base) | 3B | Pesos originales (PyTorch/ONNX) | Apache 2.0 | Requiere PyTorch o ONNX Runtime; mayor consumo de memoria (~15 GB en decode) |
| Otras variantes de superresolución de vídeo | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Solo se publica precisión fp16; no hay variantes int8 ni fp32, lo que limita el ajuste fino de memoria/velocidad.
- Los fotogramas de entrada deben redimensionarse previamente al tamaño de salida; el pipeline no lo hace automáticamente.
- Un único paso de difusión con guidance 1 y sin corrección de color: la fidelidad cromática puede diferir del original en algunos contenidos.
- Pérdida de PSNR respecto a ONNX fp16 (40,0 frente a 40,8 dB de media), atribuible a la compilación TensorRT.
- El tiempo total por clip está dominado por la carga de motores (18-22 s); para lotes pequeños la latencia efectiva es alta.
- Compatibilidad limitada a TensorRT 10.x desde 10.13 y a GPUs Ampere o posteriores; no funciona en Turing o anteriores.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; los campos de idiomas y contexto no aplican.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base ByteDance-Seed/SeedVR2-3B y del paper asociado.
- Riesgo de artefactos o alucinación visual en contenido muy degradado, propio de los modelos de difusión.

## Enlaces

- Hugging Face: https://huggingface.co/moonbox-dev/SeedVR2-3B-TensorRT
- Modelo base: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Paper (arXiv:2506.05301): https://arxiv.org/abs/2506.05301
