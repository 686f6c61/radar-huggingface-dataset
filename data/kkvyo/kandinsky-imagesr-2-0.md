# kkvYO/Kandinsky-ImageSR-2.0

## Resumen

Kandinsky ImageSR 2.0 es un modelo de superresolución de imágenes desarrollado por KandinskyLab (el repositorio consultado pertenece al usuario kkvYO, que replica el bundle oficial). Resuelve el problema del reescalado de imágenes con restauración de detalle: no solo amplía la resolución, sino que regenera texturas y estructura mediante un transformer de difusión. Es relevante porque ofrece un pipeline nativo en Diffusers con soporte de ×1 (mejora a resolución nativa), ×2 y ×4, y porque incluye versiones cuantizadas (GGUF Q8_0, INT8, W4A8) y un nodo para ComfyUI, lo que facilita su integración en flujos de producción.

El modelo se distribuye como un bundle de Diffusers con un transformer en BF16 de unos 3.960 millones de parámetros (7,39 GiB en disco). Incorpora condicionamiento de texto cero precalculado y modulación visual para 26 pasos de difusión, de modo que no requiere un codificador de texto en tiempo de inferencia. El VAE incluido procede de FLUX.1-schnell (Apache-2.0), mientras que el transformer y el pipeline se publican bajo licencia MIT.

La propuesta encaja en el nicho del upscaling generativo: compite con enfoques como Real-ESRGAN o los modos de upscaling de Stable Diffusion, pero con un pipeline dedicado y un parámetro de "creatividad" (0 a 8) que permite controlar cuánta síntesis de detalle se aplica en cada escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) con VAE; bundle Diffusers (KandinskyImageSRPipeline) |
| Parametros totales | 3.958.950.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); condicionamiento visual para 26 timesteps |
| Tipos de cuantizacion | BF16 (principal), GGUF Q8_0, INT8 ConvRot, W4A8 ConvRot |
| Idiomas soportados | no disponible (no procesa texto; condicionamiento de texto cero precalculado) |
| Licencia | MIT (transformer y pipeline); VAE bajo Apache-2.0 (FLUX.1-schnell) |
| Formato de pesos | safetensors (BF16); GGUF; variantes cuantizadas INT8 y W4A8 |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión (DiT) que opera sobre latentes del VAE y genera la imagen de salida condicionada por la imagen de entrada y por una modulación visual precalculada. El bundle incluye condicionamiento de texto cero ya computado y modulación visual para 26 timesteps, lo que elimina la necesidad de un codificador de texto durante la inferencia y reduce la latencia. El transformer ocupa 7,39 GiB en disco en BF16. El VAE proviene de la release FLUX.1-schnell con licencia Apache-2.0.

El pipeline expone un parámetro de creatividad de 0 a 8 (valor por defecto 4) y un umbral de difusión `t` dependiente de la escala: 0,05 por defecto en ×1 (rango 0,005–0,118), 0,15 en ×2 (rango 0,07–0,30) y 0,244 en ×4 (rango 0,17–0,38). El procesamiento se realiza por tiles con un 25 % de solapamiento, lo que permite escalar imágenes grandes de forma controlada. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Superresolución de imágenes con factores ×1 (mejora a resolución nativa), ×2 y ×4.
- Restauración de detalle y texturas mediante generación difusiva, con control de creatividad de 0 a 8.
- Procesamiento por tiles con solapamiento del 25 %, adecuado para imágenes de gran tamaño.
- Integración nativa con Diffusers mediante `KandinskyImageSRPipeline`.
- Soporte de ComfyUI mediante nodo oficial (`kandinsky-imagesr`).
- Variantes cuantizadas para despliegue con menor huella de memoria (GGUF Q8_0, INT8 ConvRot, W4A8 ConvRot).
- Modo compilado con FlashAttention-3 y bloques DiT compilados para reducir latencia.
- No procesa texto: el condicionamiento de texto cero está precalculado, por lo que no hay capacidades multilingües ni de prompt.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modo ×1 con creatividad baja (por ejemplo 2–4) regenera detalle sin alterar la estructura original, útil en digitalización de archivos.
- Upscaling de material gráfico para impresión: el modo ×4 permite pasar de 2048 × 2048 a 8192 × 8192 en 19,56 s con una H100 en modo compilado, adecuado para artes finales.
- Mejora de imágenes generadas por otros modelos: se puede encadenar tras un pipeline de text-to-image para aumentar resolución y corregir artefactos de muestreo.
- Preparación de datasets de visión por computador: ampliar imágenes de entrenamiento de baja resolución a resoluciones mayores manteniendo coherencia semántica.
- Postprocesado en flujos de ComfyUI: el nodo oficial permite insertar el upscaling como etapa dentro de grafos existentes de generación o edición de imagen.
- Restauración de capturas o renders de videojuegos: el modo ×2 con creatividad moderada recupera detalle en texturas y bordes sin introducir alucinaciones excesivas.
- Despliegue en entornos con VRAM limitada: las variantes W4A8 e INT8 reducen la huella frente al BF16, permitiendo ejecutar el pipeline en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, LPIPS) en la información disponible. Sí se han publicado tiempos de inferencia en H100 80 GB con entrada de 1024 × 1024, solapamiento del 25 % y un tile por llamada (mediana de tres ejecuciones en caliente, `t = 0,025` en ×1 y creatividad 4 en ×2 y ×4; la columna compilada usa bloques DiT compilados, decodificador VAE compilado y FlashAttention-3; el tiempo excluye la exportación a PNG):

| Escala | Eager | Compilado |
|---|---:|---:|
| ×1 | 0,327 s | 0,172 s |
| ×2 | 2,86 s | 1,46 s |
| ×4 | 7,96 s | 4,04 s |

La ejecución compilada en ×4 alcanzó un pico de 9,35 GiB de VRAM de PyTorch. Para ×4 de 2048 × 2048 a 8192 × 8192, una ejecución compilada en BF16 tardó 19,56 s en una H100 y 11,88 s en dos H100.

## Requisitos de hardware

- VRAM estimada: el pico medido en ×4 compilado es de 9,35 GiB de VRAM de PyTorch; el transformer en BF16 ocupa 7,39 GiB en disco. Las variantes INT8 y W4A8 reducen la huella, aunque no se han publicado cifras exactas de VRAM para ellas.
- GPU recomendadas: H100 80 GB para los tiempos publicados; A100 80 GB como alternativa de clase similar. Para GPUs de consumo, las variantes cuantizadas son la vía recomendada, aunque no se han publicado mediciones específicas en RTX 4090 u otras.
- ¿Cabe en GPU de consumo? Con la variante BF16 el pico de ~9,35 GiB más overhead del pipeline es ajustado en GPUs de 12–16 GB; las variantes INT8 y W4A8 están pensadas para ese escenario, pero no hay cifras publicadas.
- Opciones de despliegue: Diffusers con `KandinskyImageSRPipeline` (runtime `kandinsky-image-sr` 1.1.1), ComfyUI mediante el nodo `kandinsky-imagesr`, y variantes GGUF Q8_0 para runtimes compatibles con GGUF.
- Latencia y throughput: ver tabla de la sección anterior (H100, 1024 × 1024 de entrada).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Escalas | Licencia | Formato |
|---|---|---|---|---|---|
| Kandinsky ImageSR 2.0 | DiT + VAE (difusión) | 3.958.950.976 | ×1, ×2, ×4 | MIT (VAE Apache-2.0) | safetensors, GGUF, INT8, W4A8 |
| Real-ESRGAN | GAN (RRDB) | no disponible en la información | ×2, ×4 | BSD-3-Clause (habitual) | pth, ONNX |
| Modos de upscaling de Stable Diffusion | Latent diffusion | no disponible en la información | ×2, ×4 | depende del modelo base | safetensors, ckpt |

No se dispone de datos de benchmarks comunes (PSNR, SSIM, LPIPS) en la información proporcionada para establecer una comparación cuantitativa con Real-ESRGAN u otras alternativas. La comparación se limita a características estructurales.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo; al ser un modelo de imagen, puede reproducir o amplificar sesgos presentes en los datos de entrenamiento (no documentados).
- Riesgo de alucinación visual: con creatividad alta, el modelo puede inventar detalles o texturas que no estaban en la imagen original; conviene usar valores bajos en contextos forenses o de restauración fiel.
- El condicionamiento de texto cero está precalculado: no acepta prompts de texto, por lo que no se puede guiar la generación por lenguaje natural.
- Procesamiento por tiles: con solapamiento del 25 % pueden aparecer costuras en imágenes con contenido repetitivo o gradientes suaves; no se documentan estrategias de mitigación.
- Licencia MIT para transformer y pipeline, pero el VAE incluido es Apache-2.0 (FLUX.1-schnell); hay que respetar ambas licencias en uso comercial.
- El repositorio consultado (kkvYO/Kandinsky-ImageSR-2.0) tiene 0 descargas y 0 likes y replica el bundle oficial de kandinskylab; conviene verificar la integridad de los pesos frente al repositorio original.
- No hay datos publicados sobre idiomas ni sobre robustez ante dominios específicos (médico, satelital, etc.).

## Enlaces

- Repositorio consultado: https://huggingface.co/kkvYO/Kandinsky-ImageSR-2.0
- Repositorio oficial (referenciado en la model card): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Guía de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Variante W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Modelo de superresolución de vídeo relacionado: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de superresolución de vídeo: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- GitHub de superresolución de vídeo: https://github.com/kandinskylab/kandinsky-video-sr
- Sitio de KandinskyLab: https://kandinskylab.ai/
