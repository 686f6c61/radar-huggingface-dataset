# Mfaal/Kandinsky-ImageSR-2.0

## Resumen

Kandinsky ImageSR 2.0 es un modelo de superresolución de imágenes desarrollado por KandinskyLab (el mismo equipo detrás de la familia de modelos generativos Kandinsky). Se distribuye como un bundle para la librería Diffusers y resuelve la mejora de resolución nativa (×1) y el reescalado ×2 y ×4 de imágenes, apoyándose en un transformer de difusión de 3.958.950.976 parámetros (aproximadamente 3,96 mil millones) en precisión BF16.

A diferencia de los modelos de superresolución clásicos basados en CNN o GAN, este utiliza un transformer de difusión (estilo DiT) con condicionamiento de texto cero precalculado y modulación visual horneada en 26 pasos de tiempo, lo que simplifica la inferencia y elimina la necesidad de un codificador de texto en tiempo de ejecución. El transformer ocupa 7,39 GiB en disco y el repositorio completo pesa 8,1 GB.

Es relevante ahora porque ofrece una alternativa de código abierto (licencia MIT para el transformer y el pipeline) con latencias muy bajas en GPU de datacenter: en una H100 80 GB procesa una imagen de 1024 × 1024 en 0,172 s a ×1 (compilado) y 4,04 s a ×4, con un pico de VRAM de 9,35 GiB. Además, el autor publica variantes cuantizadas (GGUF Q8_0, INT8 ConvRot, W4A8 ConvRot) y un nodo para ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con condicionamiento de texto cero precalculado y modulacion visual para 26 timesteps |
| Parametros totales | 3.958.950.976 (aprox. 3,96 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de imagen) |
| Tipos de cuantizacion | BF16 (original), GGUF Q8_0, INT8 ConvRot, W4A8 ConvRot |
| Idiomas soportados | no disponible (modelo de imagen; el condicionamiento de texto es cero) |
| Licencia | MIT (transformer y pipeline); VAE incluido bajo Apache-2.0 de FLUX.1-schnell |
| Formato de pesos | safetensors (BF16); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión para superresolución de imágenes. La innovación principal es que el condicionamiento de texto se ha precalculado como "texto cero" y la modulación visual está horneada para 26 pasos de tiempo, de modo que el pipeline de inferencia no necesita un codificador de texto ni un scheduler de texto en tiempo de ejecución. El transformer en BF16 ocupa 7,39 GiB en disco, y el bundle completo se integra en Diffusers mediante `KandinskyImageSRPipeline`.

El pipeline soporta tres escalas (×1, ×2, ×4) con un parámetro `creativity` de 0 a 8 (nivel 4 por defecto) y valores de `t` por escala: 0,05 para ×1 (rango 0,005–0,118), 0,15 para ×2 (rango 0,07–0,30) y 0,244 para ×4 (rango 0,17–0,38). El VAE incluido proviene de la release `black-forest-labs/FLUX.1-schnell` bajo licencia Apache-2.0. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Superresolución de imágenes con factores ×1 (mejora a resolución nativa), ×2 y ×4.
- Mejora de detalle y nitidez en imágenes de entrada mediante difusión.
- Control de "creatividad" (0–8) para ajustar el grado de modificación respecto a la entrada.
- Procesamiento por tiles con solapamiento (25% en las mediciones publicadas) para imágenes grandes.
- Integración con Diffusers mediante `KandinskyImageSRPipeline`.
- Integración con ComfyUI mediante nodo oficial (`kandinsky-imagesr`).
- Soporte de cuantización para despliegue en hardware más limitado (GGUF Q8_0, INT8, W4A8).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modo ×1 con `t = 0,05` mejora la nitidez sin alterar la estructura, adecuado para archivos y digitalizaciones.
- Reescalado ×2 de imágenes para impresión o visualización en pantallas de alta densidad: 2,86 s eager / 1,46 s compilado en H100 para 1024 × 1024.
- Reescalado ×4 de material gráfico para producción editorial: 7,96 s eager / 4,04 s compilado en H100, con pico de 9,35 GiB de VRAM.
- Preparación de assets para pipelines de generación de imágenes: aumentar la resolución de salidas de modelos generativos antes de su uso en composición.
- Mejora de capturas y renders en flujos de trabajo con ComfyUI: el nodo oficial permite encadenar el modelo con otros nodos de generación y postproceso.
- Procesamiento por lotes en servidores con GPU de datacenter: la variante compilada con FlashAttention-3 reduce a la mitad el tiempo de inferencia, adecuada para APIs de mejora de imagen.
- Despliegue en hardware con VRAM limitada mediante las variantes cuantizadas INT8 y W4A8, o GGUF Q8_0 para entornos con llama.cpp-like runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, LPIPS) en la información disponible. Los únicos datos de rendimiento publicados son tiempos de inferencia en H100 80 GB con entrada de 1024 × 1024, solapamiento del 25% y un tile por llamada:

| Escala | Eager | Compilado |
|---|---:|---:|
| ×1 | 0,327 s | 0,172 s |
| ×2 | 2,86 s | 1,46 s |
| ×4 | 7,96 s | 4,04 s |

Mediciones con `t = 0,025` en ×1 y creatividad 4 en ×2 y ×4. La columna compilada usa bloques DiT compilados, decodificador VAE compilado y FlashAttention-3. El tiempo excluye la exportación a PNG. El pico de VRAM en la ejecución compilada ×4 fue de 9,35 GiB. Para ×4 de 2048 × 2048 a 8192 × 8192, una ejecución compilada BF16 tardó 19,56 s en una H100 y 11,88 s en dos H100.

## Requisitos de hardware

- VRAM estimada: 9,35 GiB de pico en PyTorch para ×4 compilado con entrada 1024 × 1024; el transformer BF16 ocupa 7,39 GiB en disco.
- GPU recomendadas: H100 80 GB (mediciones oficiales); A100 80 GB y GPUs con al menos 12–16 GiB de VRAM para BF16 sin compilar.
- GPU de consumo: cabe en RTX 4090 (24 GiB) y probablemente en RTX 4080/4070 Ti (16 GiB) para BF16; las variantes INT8 y W4A8 reducen aún más los requisitos, aunque no se publican cifras exactas.
- Opciones de despliegue: Diffusers (`KandinskyImageSRPipeline`), ComfyUI (nodo `kandinsky-imagesr`), GGUF Q8_0, INT8 ConvRot y W4A8 ConvRot.
- Latencia y throughput: ver tabla de benchmarks; la compilación con FlashAttention-3 reduce aproximadamente a la mitad el tiempo respecto a eager.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para enfrentar este modelo con alternativas de superresolución como Real-ESRGAN, SwinIR o StableSR. Los datos disponibles solo permiten comparar parámetros y licencia de forma limitada:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kandinsky ImageSR 2.0 | 3,96 mil millones | no aplica | MIT (VAE Apache-2.0) | Hugging Face, ComfyUI, GGUF, INT8, W4A8 |
| Alternativas de superresolucion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo; al ser un modelo de imagen, puede amplificar sesgos presentes en los datos de entrenamiento (no documentados).
- Riesgo de alucinación visual: el modo de difusión puede inventar detalles no presentes en la imagen original, especialmente con valores altos de `creativity`.
- El condicionamiento de texto es cero, por lo que no se puede guiar la superresolución con prompts de texto.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- La licencia MIT aplica al transformer y al pipeline, pero el VAE incluido es Apache-2.0 de FLUX.1-schnell; conviene revisar ambas licencias en uso comercial.
- El repositorio indicado en la información (`Mfaal/Kandinsky-ImageSR-2.0`) tiene 0 descargas y 0 likes, y la model card referencia el repositorio oficial `kandinskylab/Kandinsky-ImageSR-2.0`; verificar el origen de los pesos antes de usarlos en producción.
- No se publican datos sobre el dataset de entrenamiento, número de tokens ni proceso de alineación, lo que dificulta evaluar la robustez en dominios específicos.

## Enlaces

- Hugging Face (repo indicado): https://huggingface.co/Mfaal/Kandinsky-ImageSR-2.0
- Hugging Face (repo oficial referenciado en la model card): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Variante W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Guia de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Sitio de KandinskyLab: https://kandinskylab.ai/
- Video superresolucion relacionada (Kandinsky 6.0 VSR): https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de video superresolucion: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- GitHub de video superresolucion: https://github.com/kandinskylab/kandinsky-video-sr
