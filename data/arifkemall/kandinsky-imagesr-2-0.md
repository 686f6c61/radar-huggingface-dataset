# ArifKemall/Kandinsky-ImageSR-2.0

## Resumen

Kandinsky ImageSR 2.0 es un modelo de superresolución de imágenes basado en difusión, empaquetado como bundle para la librería Diffusers. Lo desarrolla KandinskyLab y se distribuye bajo licencia MIT. El modelo resuelve la mejora de resolución de imágenes en tres escalas: ×1 (enhancement a resolución nativa), ×2 y ×4, además de permitir upscaling de imágenes de alta resolución mediante un esquema de tiles con solapamiento.

Arquitectura de tipo DiT (Diffusion Transformer) con un transformer principal de aproximadamente 3.958 millones de parámetros y un VAE decodificador heredado de `black-forest-labs/FLUX.1-schnell`. El transformer incluye condicionamiento de texto cero precalculado y modulación visual para 26 timesteps, lo que simplifica la inferencia y elimina la necesidad de un codificador de texto en tiempo de ejecución.

Es relevante para pipelines de restauración y ampliación de imágenes porque ofrece tiempos de inferencia medidos en H100 (0,172 s compilado a ×1 y 4,04 s compilado a ×4 sobre 1024×1024) y un control explícito de "creatividad" que permite equilibrar fidelidad frente a generación de detalle. La disponibilidad de variantes GGUF Q8_0 e INT8 ConvRot facilita su despliegue en entornos con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con VAE decodificador |
| Parametros totales | 3.958.950.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | BF16, GGUF Q8_0, INT8 ConvRot |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT (VAE incluido bajo Apache-2.0 de FLUX.1-schnell) |
| Formato de pesos | safetensors (BF16); variantes GGUF e INT8 |
| Tamano del repo | 8,1 GB |
| Tamano del transformer en disco | 7,39 GiB (BF16) |
| Pipeline Diffusers | KandinskyImageSRPipeline |
| Escalas soportadas | ×1, ×2, ×4 |
| Timesteps de modulacion | 26 |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) que opera en el espacio latente de un VAE. El transformer incorpora condicionamiento de texto cero precalculado y modulación visual embebida para 26 timesteps, de modo que la inferencia no requiere un encoder de texto ni un scheduler configurable externamente. El VAE decodificador proviene de la release Apache-2.0 de `black-forest-labs/FLUX.1-schnell`, lo que explica que el bundle combine dos licencias distintas.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO (técnicas propias de modelos de lenguaje, no aplicables directamente aquí). La model card tampoco detalla la estrategia de entrenamiento del DiT ni el proceso de destilación, si lo hubiera. La innovación técnica documentada es el esquema de tiles con solapamiento del 25 % para procesar imágenes de alta resolución, junto con la compilación opcional de bloques DiT, decodificador VAE y FlashAttention-3 para reducir latencia.

## Capacidades

- Superresolución de imágenes con factores ×1, ×2 y ×4.
- Enhancement a resolución nativa (×1) para restauración y mejora de detalle sin cambio de tamaño.
- Control de "creatividad" en rango 0–8 por escala, con nivel 4 por defecto, que ajusta el equilibrio entre fidelidad y generación de detalle.
- Procesamiento de imágenes de alta resolución mediante tiles con 25 % de solapamiento (por ejemplo, 2048×2048 a 8192×8192).
- Integración nativa con ComfyUI mediante nodo publicado en el registro.
- Compatibilidad con Diffusers a través de `KandinskyImageSRPipeline`.
- Variantes cuantizadas para despliegue con menor huella de memoria (GGUF Q8_0, INT8 ConvRot).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente de imagen.

## Casos de uso

- Restauración de fotografías antiguas o de baja calidad: usar ×1 con creatividad moderada (nivel 3–4) para recuperar detalle sin alterar la composición original, aprovechando el condicionamiento visual embebido que evita desviaciones semánticas.
- Ampliación de imágenes para impresión: aplicar ×4 sobre originales de 1024×1024 para obtener salidas de 4096×4096, con tiempos compilados de aproximadamente 4 s por tile en H100.
- Preparación de assets para producción gráfica: escalar imágenes de catálogo o marketing a ×2 con creatividad baja (nivel 2) para preservar fidelidad de color y forma, integrándolo en un pipeline batch con Diffusers.
- Mejora de frames en pipelines de vídeo: aplicar el modelo por frame con tiles y solapamiento para evitar costuras, aunque para vídeo se recomienda la variante específica Kandinsky 6.0 Video Super-Resolution.
- Integración en flujos de ComfyUI para artistas técnicos: instalar el nodo `kandinsky-imagesr` y encadenar el modelo tras un generador de imágenes para ampliar salidas antes de la exportación final.
- Despliegue en entornos con VRAM limitada: usar la variante GGUF Q8_0 o INT8 ConvRot para reducir el consumo frente a los 9,35 GiB pico medidos en BF16 compilado a ×4.
- Procesamiento de imágenes satelitales o médicas de gran tamaño: emplear el esquema de tiles con solapamiento del 25 % para ampliar regiones de 2048×2048 a 8192×8192, con la posibilidad de repartir la carga entre dos H100 (11,88 s medidos frente a 19,56 s en una sola).

## Benchmarks y rendimiento

La model card proporciona tiempos de inferencia medidos en H100 80 GB con entrada de 1024×1024, solapamiento del 25 %, un tile por llamada, `t = 0,025` a ×1 y creatividad 4 a ×2 y ×4. La columna "compiled" usa bloques DiT compilados, decodificador VAE compilado y FlashAttention-3. Los tiempos excluyen la exportación a PNG.

| Escala | Eager | Compiled |
|---|---:|---:|
| ×1 | 0,327 s | 0,172 s |
| ×2 | 2,86 s | 1,46 s |
| ×4 | 7,96 s | 4,04 s |

Pico de VRAM en PyTorch para la ejecución compilada a ×4: 9,35 GiB. Para ×4 de 2048×2048 a 8192×8192: 19,56 s en una H100 y 11,88 s en dos H100 (ejecución compilada BF16 emparejada).

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, LPIPS, FID) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9,35 GiB pico en BF16 compilado a ×4 con entrada 1024×1024; el transformer ocupa 7,39 GiB en disco en BF16. Las variantes GGUF Q8_0 e INT8 ConvRot reducen la huella, aunque no se especifica el consumo exacto.
- GPU recomendadas: H100 80 GB para los tiempos documentados; A100 80 GB como alternativa de clase similar; se desconoce el rendimiento en GPUs de gama consumer.
- Cabe en GPU consumer: no confirmado en la información disponible; por el tamaño del transformer (7,39 GiB en BF16) es probable que quepa en GPUs con 12–16 GiB usando cuantización, pero no hay mediciones publicadas.
- Opciones de despliegue: Diffusers con `KandinskyImageSRPipeline`, ComfyUI (nodo oficial), runtime `kandinsky_image_sr` instalable vía wheel; soporte de FlashAttention-3 y compilación de bloques DiT y VAE.
- Latencia y throughput: ver tabla de benchmarks; los tiempos por tile a ×4 compilado rondan los 4 s en H100 para 1024×1024, y las imágenes grandes requieren múltiples tiles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de comparativas directas con otros modelos de superresolución en la información proporcionada. A continuación se comparan parámetros y características estructurales con alternativas conocidas, marcando como "no disponible" los datos no confirmados.

| Modelo | Parametros | Escalas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kandinsky ImageSR 2.0 | 3.958.950.976 | ×1, ×2, ×4 | MIT (VAE Apache-2.0) | safetensors, GGUF, INT8 | DiT con modulación visual embebida; nodo ComfyUI |
| Real-ESRGAN | no disponible en esta ficha | ×2, ×4 | BSD-3-Clause | pth, ONNX | GAN, no difusión; sin control de creatividad |
| StableSR | no disponible en esta ficha | ×2, ×4 | no disponible | safetensors | Basado en difusión (SD); requiere texto |
| FLUX.1-schnell (VAE reutilizado) | no disponible en esta ficha | no aplica | Apache-2.0 | safetensors | Origen del VAE decodificador del bundle |

La comparación de rendimiento (PSNR, SSIM, FID) entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, y al ser un modelo de imagen el riesgo de sesgo se manifiesta en la ampliación de rostros o contenidos con distribución desigual en los datos de entrenamiento (no documentados).
- Riesgo de alucinación visual: el control de creatividad por encima del nivel 4 puede introducir detalle inventado no presente en la imagen original, especialmente en texturas y rostros.
- El condicionamiento de texto es cero y está precalculado; el modelo no acepta prompts de texto, lo que limita el control semántico de la ampliación.
- La licencia MIT del transformer no cubre el VAE, que se rige por Apache-2.0 de FLUX.1-schnell; conviene revisar ambas al redistribuir el bundle.
- El procesamiento de imágenes grandes requiere tiles con solapamiento del 25 %, lo que multiplica el coste computacional y puede generar costuras si el solapamiento se reduce.
- No hay datos publicados sobre el rendimiento en GPUs consumer ni sobre calidad objetiva (PSNR, SSIM, LPIPS), lo que dificulta la validación en producción.
- El repositorio tiene muy pocas descargas (16) y ningún "like" en el momento de la consulta; se trata de un artefacto reciente y poco validado por la comunidad.
- La fecha de creación indicada (2026-12-01) es futura respecto a la redacción habitual de fichas; conviene verificar la vigencia del repositorio antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArifKemall/Kandinsky-ImageSR-2.0
- Repositorio original del autor: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- GitHub del proyecto: https://github.com/kandinskylab/kandinsky-image-sr
- Guía de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Web de KandinskyLab: https://kandinskylab.ai/
- Modelo de superresolución de vídeo relacionado: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de superresolución de vídeo: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- GitHub de superresolución de vídeo: https://github.com/kandinskylab/kandinsky-video-sr
