# kandinskylab/Kandinsky-ImageSR-2.0

## Resumen

Kandinsky ImageSR 2.0 es un modelo de superresolución de imagen desarrollado por KandinskyLab. Se distribuye como un bundle de Diffusers que permite la mejora a resolución nativa (×1) y el reescalado ×2 y ×4 de imágenes. El modelo emplea un transformer DiT (Diffusion Transformer) en BF16 con acondicionamiento de texto cero precalculado y modulación visual para 26 pasos de difusión, lo que elimina la necesidad de un codificador de texto en tiempo de inferencia.

El modelo resuelve el problema del reescalado de imágenes con control sobre el nivel de "creatividad" (detalle sintetizado frente a fidelidad al original), parametrizado mediante el valor `t` y un nivel de creatividad de 0 a 8. Está pensado tanto para flujos de trabajo en ComfyUI como para integración programática vía Python con la librería `kandinsky_image_sr`.

Con 3.958.950.976 parámetros y un repositorio de 18,4 GB, el transformer ocupa 7,39 GiB en disco en BF16. La licencia MIT del transformer y del pipeline facilita su uso comercial, si bien el VAE incluido proviene de FLUX.1-schnell bajo Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con acondicionamiento de texto cero precalculado y modulación visual |
| Parámetros totales | 3.958.950.976 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | BF16 (principal), GGUF Q8_0, INT8 ConvRot, W4A8 ConvRot |
| Idiomas soportados | No disponible (modelo de imagen sin condicionamiento de texto) |
| Licencia | MIT (transformer y pipeline); VAE bajo Apache-2.0 (FLUX.1-schnell) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en un transformer de difusión (DiT) que opera sobre representaciones latentes de imagen. Una innovación destacable es la incorporación de acondicionamiento de texto cero precalculado y modulación visual para 26 pasos de difusión, lo que permite prescindir de un codificador de texto en inferencia y simplifica el despliegue. El transformer en BF16 ocupa 7,39 GiB en disco.

El pipeline admite tres escalas (×1, ×2, ×4) con valores por defecto de `t` de 0,05, 0,15 y 0,244 respectivamente, y rangos ajustables. El parámetro `creativity` (0 a 8, por defecto 4) controla el equilibrio entre fidelidad y síntesis de detalle. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Superresolución de imagen a resolución nativa (×1) con mejora de detalle.
- Reescalado ×2 y ×4 de imágenes.
- Control ajustable de creatividad (0 a 8) para modular la síntesis de detalle frente a la fidelidad.
- Procesamiento por tiles con solapamiento configurable (por ejemplo, 25% de overlap) para imágenes de gran tamaño.
- Integración con ComfyUI mediante nodo dedicado (`kandinsky-imagesr`).
- Inferencia programática vía `KandinskyImageSRPipeline` en Python.
- No soporta tool calling, agentes, ni capacidades multilingües de texto (es un modelo puramente de imagen).

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modo ×1 con creatividad ajustable permite recuperar detalle sin alterar en exceso la estructura original.
- Reescalado de imágenes para impresión: el modo ×4 permite ampliar imágenes de 2048 × 2048 a 8192 × 8192 en 19,56 s en una H100, adecuado para flujos de producción de artes gráficas.
- Mejora de imágenes generadas por otros modelos: integrable en pipelines de generación para aumentar la resolución final de salidas de difusión.
- Preparación de assets para videojuegos o contenido digital: el reescalado ×2 con creatividad controlada permite generar texturas de mayor resolución de forma consistente.
- Flujos de trabajo en ComfyUI: el nodo `kandinsky-imagesr` permite incorporar la superresolución como paso dentro de grafos de generación de imagen existentes.
- Procesamiento por lotes en servidores: con soporte de cuantización GGUF Q8_0, INT8 y W4A8, permite reducir requisitos de VRAM en despliegues con múltiples GPUs.
- Mejora de imágenes médicas o satelitales (con cautela): el procesamiento por tiles con solapamiento permite tratar imágenes de gran tamaño, aunque la naturaleza generativa exige validación experta.

## Benchmarks y rendimiento

Tiempos de inferencia en H100 80 GB con entrada de 1024 × 1024, 25% de solapamiento y un tile por llamada (`t = 0,025` en ×1, creatividad 4 en ×2 y ×4). Mediana de tres ejecuciones en caliente; excluye exportación PNG.

| Escala | Eager | Compilado |
|---|---:|---:|
| ×1 | 0,327 s | 0,172 s |
| ×2 | 2,86 s | 1,46 s |
| ×4 | 7,96 s | 4,04 s |

La ejecución compilada en ×4 alcanzó un pico de 9,35 GiB de VRAM en PyTorch. Para ×4 de 2048 × 2048 a 8192 × 8192, una ejecución compilada en BF16 tardó 19,56 s en una H100 y 11,88 s en dos H100. No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, LPIPS) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el transformer BF16 ocupa 7,39 GiB en disco; la ejecución compilada en ×4 alcanzó 9,35 GiB de pico en H100. Las variantes INT8 y W4A8 reducen los requisitos, aunque no se especifican cifras exactas.
- GPU recomendadas: H100 80 GB para producción de alta resolución; A100 como alternativa.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo en la información disponible, aunque el pico de 9,35 GiB sugiere que podría caber en GPUs con 12-16 GB o más, especialmente con cuantización.
- Opciones de despliegue: `KandinskyImageSRPipeline` (Python), ComfyUI (nodo `kandinsky-imagesr`), variantes GGUF Q8_0, INT8 ConvRot y W4A8 ConvRot.
- Latencia y throughput: ver tabla de benchmarks (0,172 s a 4,04 s según escala en H100 compilado).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparativa con alternativas de superresolución (como Real-ESRGAN, SwinIR o StableSR) no está disponible en los datos facilitados.

## Limitaciones y advertencias

- El modelo es generativo: el nivel de creatividad puede introducir detalle sintetizado no presente en la imagen original, con riesgo de artefactos o alteraciones en rostros, texto y estructuras finas.
- No dispone de condicionamiento de texto, por lo que no admite instrucciones semánticas durante el reescalado.
- Los requisitos de VRAM para imágenes grandes pueden ser elevados; el procesamiento por tiles es necesario para resoluciones altas.
- El VAE incluido proviene de FLUX.1-schnell bajo Apache-2.0, no bajo MIT; conviene revisar los términos de esa licencia para uso comercial.
- No se han publicado métricas de calidad objetiva (PSNR, SSIM) ni evaluaciones de sesgo en la información disponible.
- El uso en dominios críticos (imagen médica, forense, satelital) requiere validación experta debido a la naturaleza generativa del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Variante W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Guía de configuración ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Sitio web KandinskyLab: https://kandinskylab.ai/
- Modelo de superresolución de vídeo relacionado: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de superresolución de vídeo: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- GitHub de superresolución de vídeo: https://github.com/kandinskylab/kandinsky-video-sr
