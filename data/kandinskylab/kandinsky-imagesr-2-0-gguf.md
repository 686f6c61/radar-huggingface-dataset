# kandinskylab/Kandinsky-ImageSR-2.0-GGUF

## Resumen

Kandinsky-ImageSR-2.0-GGUF es la versión cuantizada en formato GGUF (Q8_0) del modelo de superresolución de imágenes Kandinsky ImageSR 2.0, desarrollado por kandinskylab. Se trata de un modelo de difusión image-to-image especializado en mejora de resolución nativa (×1) y reescalado ×2 y ×4 de imágenes, construido sobre una arquitectura DiT (Diffusion Transformer) con pesos de transformador cuantizados a 8 bits.

El modelo resuelve el problema del reescalado de imágenes de alta calidad con control creativo ajustable (parámetro `creativity` de 0 a 8), permitiendo tanto la restauración fiel de detalle como la generación de detalle nuevo plausible. Su relevancia actual radica en que ofrece una alternativa de código abierto (licencia MIT) a soluciones propietarias de upscaling, con pesos de 3,95 GiB en disco que caben en GPUs de consumo, y con integración nativa en ComfyUI y en el runtime `kandinsky-image-sr`.

Con 3.958.950.976 parámetros en el transformador y un VAE FLUX.1-schnell (Apache-2.0) asociado, el modelo alcanza tiempos de inferencia de 0,178 s (×1), 1,52 s (×2) y 4,25 s (×4) sobre una H100 80 GB con bloques DiT compilados y FlashAttention-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con arquitectura `kandinsky-imagesr`; VAE FLUX.1-schnell (Apache-2.0) |
| Parametros totales | 3.958.950.976 (transformador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | GGUF Q8_0 (esta versión); el modelo base ofrece BF16, INT8 ConvRot y W4A8 ConvRot |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0); el modelo base en safetensors |
| Tamano en disco | 3,95 GiB (transformador Q8_0); repo de 4,4 GB |
| Pipeline | image-to-image |
| Factores de escala | ×1 (mejora nativa), ×2, ×4 |
| Control creativo | `creativity` de 0 a 8 (por defecto 4) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de Diffusion Transformer (DiT) identificada como `kandinsky-imagesr`, con pesos de transformador cuantizados a Q8_0 en formato GGUF. El pipeline de inferencia combina el transformador con un VAE FLUX.1-schnell bajo licencia Apache-2.0, que se encarga de la codificación y decodificación latente de las imágenes. El modelo base Kandinsky-ImageSR-2.0 se distribuye en BF16 y dispone de variantes cuantizadas adicionales (INT8 ConvRot y W4A8 ConvRot) orientadas a reducir huella de memoria y acelerar la inferencia.

El proceso de superresolución opera mediante tiles con solapamiento (25% de overlap en las mediciones publicadas) y permite tres escalas: ×1 para mejora de detalle a resolución nativa, ×2 y ×4 para reescalado. El parámetro `creativity` (0 a 8) controla el compromiso entre fidelidad y generación de detalle; en ×1 el valor por defecto de `t` es 0,05 (y 0,025 en las mediciones de rendimiento). El runtime nativo ofrece además la opción `--taef1` para previsualizaciones más rápidas a costa de detalle. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Superresolución de imágenes con factores ×1 (mejora de detalle a resolución nativa), ×2 y ×4.
- Control de creatividad ajustable (0-8) para equilibrar fidelidad y generación de detalle plausible.
- Procesamiento por tiles con solapamiento, lo que permite escalar imágenes de alta resolución sin requerir memoria proporcional al área total.
- Integración con ComfyUI mediante el nodo `kandinsky-imagesr` y con el runtime `kandinsky-image-sr` (extra `[gguf]`).
- Compatibilidad con el pipeline `KandinskyImageSRPipeline` de diffusers.
- No es un modelo de texto: no soporta generación de lenguaje, tool calling, agentes ni capacidades multilingües.
- No se documentan capacidades de visión por comprensión (VQA, captioning) ni de audio.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modo ×1 con `creativity` bajo (0-2) permite recuperar detalle fino sin inventar contenido, adecuado para archivo y digitalización patrimonial.
- Upscaling de imágenes para impresión: el factor ×4 lleva una entrada de 1024×1024 a 4096×4096 en 4,25 s en H100, suficiente para preparar material gráfico de alta densidad de píxeles.
- Mejora de miniaturas y assets en comercio electrónico: el pipeline image-to-image permite normalizar la calidad de catálogos de producto con un coste de inferencia bajo (0,178 s en ×1).
- Integración en flujos de trabajo de ComfyUI para artistas y estudios: el nodo oficial permite encadenar el upscaling con otros modelos de difusión en un mismo grafo, con control de tiles y overlap.
- Preprocesado para modelos de visión: reescalar imágenes de entrada a resolución objetivo antes de pasarlas a detectores o segmentadores que requieren tamaños mínimos.
- Superresolución de fotogramas en pipelines de vídeo: aunque existe un modelo específico (Kandinsky 6.0 Video Super-Resolution), este modelo puede aplicarse fotograma a fotograma cuando no se requiere consistencia temporal.
- Prototipado e investigación en difusión: al ser MIT y estar disponible en GGUF, permite experimentar con cuantización Q8_0 y comparar frente a BF16 en entornos de recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, LPIPS, FID) en la información disponible. Los únicos datos de rendimiento proporcionados son tiempos de inferencia en H100 80 GB (mediana de tres ejecuciones en caliente, con bloques DiT compilados, VAE decoder compilado y FlashAttention-3, entrada 1024×1024, 25% de overlap, un tile por llamada):

| Escala | Salida | GGUF Q8_0 compilado |
|---|---:|---:|
| ×1 | 1024 × 1024 | 0,178 s |
| ×2 | 2048 × 2048 | 1,52 s |
| ×4 | 4096 × 4096 | 4,25 s |

El run compilado en ×4 alcanzó un pico de 5,92 GiB de VRAM de PyTorch. Como referencia, el modelo base en BF16 pasa de 7,98 s a 6,02 s en 1024² → 4096² con la ruta acelerada (H100 80 GB, Creativity 4, mediana de tres ejecuciones en caliente sin compilación ni exportación PNG).

## Requisitos de hardware

- VRAM estimada para inferencia: el transformador Q8_0 ocupa 3,95 GiB en disco; el pico medido en ×4 compilado es de 5,92 GiB de VRAM de PyTorch, por lo que se recomienda un mínimo de 8 GB de VRAM para trabajar con margen.
- GPU recomendadas: H100 80 GB para los tiempos publicados; A100 40/80 GB como alternativa de datacenter; RTX 4090 (24 GB) para uso profesional en estación de trabajo.
- GPU de consumo: cabe en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080) gracias a la cuantización Q8_0 y al procesamiento por tiles; en 6-8 GB puede requerir reducir el tamaño de tile.
- Opciones de despliegue: runtime nativo `kandinsky-image-sr` con extra `[gguf]`, ComfyUI (nodo `kandinsky-imagesr`), y el pipeline `KandinskyImageSRPipeline` de diffusers para el modelo base. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (son runtimes de texto).
- Latencia y throughput: 0,178 s (×1), 1,52 s (×2) y 4,25 s (×4) en H100 80 GB con compilación y FlashAttention-3; los tiempos en GPUs de consumo no están publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Escalas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-GGUF | 3,96 B (Q8_0) | ×1, ×2, ×4 | MIT | GGUF | Esta ficha; VAE FLUX.1-schnell |
| Kandinsky-ImageSR-2.0 (base) | 3,96 B (BF16) | ×1, ×2, ×4 | MIT | safetensors | Referencia BF16; 6,02 s en ×4 en H100 |
| Kandinsky-ImageSR-2.0-INT8-ConvRot | 3,96 B (INT8) | ×1, ×2, ×4 | MIT | safetensors | Cuantización INT8 con ConvRot |
| Kandinsky-ImageSR-2.0-W4A8-ConvRot | 3,96 B (W4A8) | ×1, ×2, ×4 | MIT | safetensors | Cuantización 4 bits pesos / 8 bits activaciones |
| Kandinsky-ImageSR-2.0-Flash | ~2 B (según nombre) | ×1, ×2, ×4 | MIT | BF16/GGUF/INT8/W4A8 | Variante ligera "Flash" |
| Kandinsky 6.0 Video Super-Resolution | no disponible | no disponible | no disponible | Diffusers | Específico para vídeo, no comparable directamente en imagen fija |

No se dispone de datos de benchmarks de calidad que permitan comparar numéricamente frente a alternativas de la misma categoría (por ejemplo, modelos de upscaling basados en GAN o difusión de otros autores), por lo que la comparativa se limita a variantes del propio modelo.

## Limitaciones y advertencias

- No se han publicado métricas de calidad objetivas (PSNR, SSIM, LPIPS) en la información disponible; la evaluación cualitativa queda a cargo del usuario.
- El parámetro `creativity` alto puede introducir detalle inventado no presente en la imagen original; para aplicaciones forenses o de archivo se recomienda `creativity` bajo.
- El procesamiento por tiles con solapamiento puede generar costuras visibles si el overlap es insuficiente o si la imagen tiene contenido repetitivo.
- El modelo está diseñado para imágenes; no procesa texto, audio ni vídeo de forma nativa (para vídeo existe un modelo separado).
- Los tiempos de inferencia publicados corresponden a H100 80 GB con compilación y FlashAttention-3; en GPUs de consumo y sin compilación serán sensiblemente mayores.
- La cuantización Q8_0 puede introducir diferencias menores de calidad frente al BF16 de referencia; no se cuantifica esa degradación en la documentación.
- La licencia MIT del repositorio GGUF es permisiva para uso comercial, pero el VAE FLUX.1-schnell asociado se distribuye bajo Apache-2.0, por lo que conviene verificar el cumplimiento de ambas licencias en producción.
- No se documentan sesgos conocidos ni limitaciones idiomáticas (el modelo no procesa lenguaje).

## Enlaces

- Repositorio Hugging Face (esta versión): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Variante W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Demo Gradio: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Variante Flash (BF16): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Variante Flash GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-GGUF
- Vídeo de la variante Flash: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash/blob/main/assets/flash.mp4
- Modelo de superresolución de vídeo: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de vídeo: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Repositorio GitHub de vídeo: https://github.com/kandinskylab/kandinsky-video-sr
- Repositorio GitHub del runtime de imagen: https://github.com/kandinskylab/kandinsky-image-sr
- Guía de inferencia acelerada: https://github.com/kandinskylab/kandinsky-image-sr#faster-inference-with-the-original-4b-model
- Guía de configuración de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
