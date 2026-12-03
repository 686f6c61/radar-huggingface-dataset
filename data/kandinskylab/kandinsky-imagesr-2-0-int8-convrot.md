# kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot

## Resumen

Kandinsky ImageSR 2.0 INT8 ConvRot es una versión cuantizada a INT8 del modelo de superresolución de imágenes Kandinsky ImageSR 2.0, desarrollado por kandinskylab. Se trata de un transformer de difusión para mejora de imágenes a resolución nativa (factor ×1) y reescalado ×2 y ×4, empaquetado en un único fichero safetensors de 3,73 GiB que conserva las tablas de modulación y timesteps precalculadas del modelo original.

La relevancia de esta variante reside en su compromiso entre VRAM y fidelidad. Frente al modelo BF16 de referencia, reduce el pico de memoria en el reescalado ×4 de 11,00 GiB a 7,43 GiB, a costa de un incremento en el tiempo de inferencia (de 1,29 s a 2,78 s para una imagen de 384 × 288 en una H100) y de una caída de PSNR hasta 39,64 dB respecto a la referencia BF16.

El modelo está pensado para integrarse en flujos de trabajo de ComfyUI mediante el nodo `kandinsky-imagesr` (versión 0.1.1 o superior) y Comfy Kitchen 0.2.42 o superior, y también puede utilizarse desde Python con el runtime `kandinsky-image-sr`. La licencia es MIT y el pipeline declarado es image-to-image. No se especifican idiomas soportados, algo esperable en un modelo puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) para superresolución de imágenes, con tablas de modulación y timesteps precalculadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | INT8 ConvRot (esta variante); el modelo base admite BF16, GGUF Q8_0 y W4A8 ConvRot |
| Idiomas soportados | no disponible (modelo de imagen, sin interfaz de texto) |
| Licencia | MIT |
| Formato de pesos | Safetensors (INT8 ConvRot, 3,73 GiB); el bundle BF16 aporta el VAE FLUX.1-schnell y la configuración del pipeline |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un transformer de difusión (DiT) para superresolución de imágenes, con atención nativa SDPA y modo eager en las validaciones publicadas. La variante INT8 ConvRot es un export cuantizado del modelo base `kandinskylab/Kandinsky-ImageSR-2.0`, que conserva las tablas de modulación y timesteps ya calculadas ("baked") del original. El pipeline completo requiere además el VAE FLUX.1-schnell y la configuración del pipeline que se toman del bundle BF16.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de entrenamiento más allá del esquema de cuantización ConvRot, que combina pesos INT8 con una rotación de canales orientada a preservar la calidad numérica. El modelo base se distribuye también en GGUF Q8_0 y W4A8 ConvRot, lo que sugiere un esfuerzo deliberado por ofrecer múltiples compromisos calidad/memoria.

## Capacidades

- Superresolución de imágenes con factores ×1 (mejora a resolución nativa), ×2 y ×4.
- Mejora de detalle y reducción de artefactos en imágenes de entrada mediante difusión.
- Control de "Creativity level" (nivel de creatividad), que ajusta cuánta síntesis de detalle introduce el modelo frente a la fidelidad al original.
- Integración nativa con ComfyUI a través del nodo `kandinsky-imagesr`, con flujos de trabajo de ejemplo para ×1, ×2 y ×4.
- Uso programático desde Python mediante `kandinsky_image_sr.quantization.load_quantized_pipeline`, con API de tipo `pipe("input.png", upscale_factor=4, creativity=4)`.
- Inferencia en CUDA (validado con PyTorch CUDA 12.8); no se documenta soporte de CPU, MPS ni ROCm en la información disponible.
- No se documentan capacidades de texto, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de imagen.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo puede aplicar un factor ×2 o ×4 para recuperar detalle fino, con el nivel de creatividad ajustable para evitar invención excesiva en caras o texturas.
- Preparación de material gráfico para impresión: reescalado ×4 de imágenes de origen pequeño antes de enviarlas a imprenta, con un PSNR de 39,64 dB respecto a BF16 que mantiene la fidelidad estructural.
- Mejora de miniaturas y assets en pipelines de contenido web: uso del factor ×1 para mejorar nitidez sin cambiar la resolución, reduciendo artefactos de compresión antes de publicar.
- Postprocesado en flujos de generación de imagen: encadenar un modelo texto-a-imagen con ImageSR ×2 para obtener salidas de mayor resolución dentro de ComfyUI, aprovechando el nodo oficial y los workflows de ejemplo.
- Restauración de capturas y fotogramas en proyectos de vídeo: aplicar el modelo fotograma a fotograma para mejorar material de archivo; el autor remite explícitamente a Kandinsky 6.0 Video Super-Resolution para flujos de vídeo nativos.
- Despliegue en entornos con VRAM limitada: la variante INT8 ConvRot reduce el pico a 7,43 GiB en ×4 frente a 11,00 GiB del BF16, lo que permite ejecutarla en GPUs de 8-12 GiB donde el modelo original no cabría con holgura.
- Investigación en cuantización: servir como referencia reproducible para comparar INT8 ConvRot frente a GGUF Q8_0 y W4A8 en términos de PSNR y latencia sobre el mismo pipeline.

## Benchmarks y rendimiento

Validación publicada por el autor en una H100 80 GB, imagen de 384 × 288, Creativity 4, DiT en modo eager, SDPA nativa, Comfy Kitchen sobre PyTorch CUDA 12.8. Medianas de tres ejecuciones con calentamiento; VRAM pico según asignación de PyTorch; PSNR relativo a BF16.

| Formato | ×1 | ×2 | ×4 | VRAM pico en ×4 | PSNR en ×4 |
|---|---:|---:|---:|---:|---:|
| BF16 | 0,32 s | 0,33 s | 1,29 s | 11,00 GiB | Referencia |
| GGUF Q8_0 | 0,35 s | 0,36 s | 1,39 s | 7,57 GiB | 43,14 dB |
| INT8 ConvRot | 0,69 s | 0,70 s | 2,78 s | 7,43 GiB | 39,64 dB |

Estas mediciones corresponden a la ruta de compatibilidad CUDA 12.8; los kernels de CUDA 13 quedan fuera del benchmark. No se han publicado otros resultados (por ejemplo, métricas perceptuales como LPIPS o FID) en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: 7,43 GiB de pico en ×4 según la validación del autor (asignación de PyTorch); en ×1 y ×2 el consumo será inferior, aunque no se publican cifras concretas.
- GPU validadas: H100 80 GB (única GPU con mediciones publicadas). No se documentan pruebas en A100, RTX 4090 u otras.
- GPU de consumo: con 7,43 GiB de pico en ×4, el modelo debería caber en GPUs de 8 GiB o más (por ejemplo, RTX 3060 Ti 8 GB, RTX 4060 Ti 8 GB/16 GB, RTX 4070 en adelante), si bien no hay validación oficial en estas tarjetas.
- Despliegue: ComfyUI con el nodo `kandinsky-imagesr` ≥ 0.1.1 y Comfy Kitchen ≥ 0.2.42; también vía Python con el wheel `kandinsky-image-sr[convrot]` (versión 1.1.2). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen de difusión.
- Latencia: 0,69 s (×1), 0,70 s (×2) y 2,78 s (×4) para una imagen de 384 × 288 en H100 con la ruta CUDA 12.8.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | VRAM pico ×4 | Tiempo ×4 | PSNR ×4 | Licencia |
|---|---|---:|---:|---:|---|
| Kandinsky ImageSR 2.0 (BF16) | BF16 | 11,00 GiB | 1,29 s | Referencia | MIT |
| Kandinsky ImageSR 2.0 GGUF Q8_0 | GGUF Q8_0 | 7,57 GiB | 1,39 s | 43,14 dB | MIT |
| Kandinsky ImageSR 2.0 INT8 ConvRot (este) | Safetensors INT8 ConvRot | 7,43 GiB | 2,78 s | 39,64 dB | MIT |
| Kandinsky ImageSR 2.0 W4A8 ConvRot | Safetensors W4A8 ConvRot | no disponible | no disponible | no disponible | MIT |

Las tres variantes comparten arquitectura y pipeline; la comparativa se limita a los compromisos de cuantización publicados por el autor. No se dispone de datos para comparar con modelos de superresolución de otros desarrolladores (por ejemplo, Real-ESRGAN o SwinIR) en la información proporcionada.

## Limitaciones y advertencias

- El PSNR en ×4 cae a 39,64 dB frente a la referencia BF16, una diferencia notable respecto a los 43,14 dB del GGUF Q8_0; para aplicaciones sensibles a la fidelidad píxel a píxel, el BF16 o el GGUF Q8_0 pueden ser preferibles.
- El tiempo de inferencia en ×4 es aproximadamente 2,15 veces el del BF16 (2,78 s frente a 1,29 s) en la H100 validada, lo que puede ser relevante en lotes grandes.
- Solo se han publicado mediciones en una H100 80 GB con CUDA 12.8; el rendimiento en otras GPU y en CUDA 13 no está validado.
- El nivel de "Creativity" introduce síntesis de detalle: valores altos pueden generar contenido plausible pero no presente en la imagen original, con riesgo de alterar caras, texto o estructuras finas.
- No se documentan sesgos específicos, pero al ser un modelo de difusión entrenado sobre datos no especificados, puede reproducir sesgos de los datasets de entrenamiento (no disponibles).
- No se especifican idiomas soportados ni capacidades de texto; cualquier uso que requiera comprensión semántica del contenido de la imagen queda fuera del alcance del modelo.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las licencias del modelo base y del VAE FLUX.1-schnell que se toma del bundle BF16, ya que el pipeline completo depende de ellos.
- Requiere versiones mínimas concretas de software (nodo ComfyUI 0.1.1, Comfy Kitchen 0.2.42, wheel 1.1.2); versiones anteriores pueden no cargar los pesos ConvRot correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Modelo base BF16: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Variante W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Guía de instalación ComfyUI (INT8 ConvRot): https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui#int8-convrot
- Nodo en Comfy Registry: https://registry.comfy.org/nodes/kandinsky-imagesr
- Pesos ConvRot (safetensors): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot/resolve/main/Kandinsky-ImageSR-2.0-INT8-ConvRot.safetensors
- Workflow de ejemplo ComfyUI: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot/blob/main/examples/Kandinsky%20ImageSR%202.0%20-%20INT8%20ConvRot.json
- Wheel Python del runtime: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot/resolve/main/python/kandinsky_image_sr-1.1.2-py3-none-any.whl
- Modelo de superresolución de vídeo relacionado: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de superresolución de vídeo: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Repositorio GitHub de vídeo SR: https://github.com/kandinskylab/kandinsky-video-sr
