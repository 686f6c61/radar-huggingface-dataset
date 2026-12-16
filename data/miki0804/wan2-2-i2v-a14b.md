# miki0804/Wan2.2-I2V-A14B

## Resumen

Wan2.2-I2V-A14B es un modelo de difusión para generación de vídeo a partir de imagen (image-to-video) desarrollado por el equipo Wan (Wan-AI, vinculado a Alibaba). Esta ficha corresponde a una réplica subida por el usuario miki0804 del checkpoint oficial, con arquitectura Mixture-of-Experts (MoE) aplicada por primera vez a un modelo de difusión de vídeo a gran escala. El modelo separa el proceso de eliminación de ruido (denoising) en distintos rangos de timestep, asignando expertos especializados que amplían la capacidad total sin incrementar el coste computacional de inferencia.

El modelo está pensado para animar imágenes fijas en clips de vídeo de 480P y 720P con movimiento más estable y menos derivas irreales de cámara que su predecesor Wan2.1. Se entrenó con un volumen de datos significativamente mayor (+65,6 % de imágenes y +83,2 % de vídeos respecto a Wan2.1) y con datos estéticos etiquetados (iluminación, composición, contraste, tono de color) para permitir un control más preciso del estilo cinematográfico. La licencia Apache 2.0 y su integración en Diffusers y ComfyUI lo convierten en una de las opciones abiertas más relevantes para pipelines de generación de vídeo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo con arquitectura Mixture-of-Experts (MoE) |
| Parametros totales | 14B (denominación A14B) |
| Parametros activos | no disponible (la model card no detalla el reparto exacto de expertos activos por timestep) |
| Longitud de contexto | no disponible (no aplica en el sentido de ventana de tokens; el contexto es la imagen de entrada y el número de frames generados) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors; no se documentan variantes cuantizadas oficiales) |
| Idiomas soportados | en, zh (prompts de texto en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería wan2.2 / Diffusers) |

## Arquitectura y entrenamiento

Wan2.2-I2V-A14B es un modelo de difusión para vídeo que incorpora una arquitectura Mixture-of-Experts (MoE). La innovación principal consiste en dividir el proceso de denoising a lo largo de los timesteps y asignar a cada rango expertos especializados y más potentes, lo que aumenta la capacidad total del modelo manteniendo el mismo coste computacional por paso de inferencia. El modelo está diseñado para generar vídeo a partir de una imagen de entrada en resoluciones de 480P y 720P, con síntesis más estable y menor tendencia a movimientos de cámara irreales que Wan2.1.

El entrenamiento amplía el corpus de Wan2.1 con un 65,6 % más de imágenes y un 83,2 % más de vídeos, e incorpora datos estéticos cuidadosamente seleccionados con etiquetas detalladas de iluminación, composición, contraste y tono de color. La model card no especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco detalla innovaciones adicionales como decodificación especulativa o atención lineal. El modelo se distribuye con código de inferencia multi-GPU e integración oficial en Diffusers y ComfyUI.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) en resoluciones de 480P y 720P.
- Control de estilo cinematográfico mediante prompts y datos estéticos etiquetados (iluminación, composición, contraste, tono de color).
- Generación de movimiento complejo con mayor generalización en movimiento, semántica y estética respecto a Wan2.1.
- Reducción de movimientos de cámara irreales y mayor estabilidad en la síntesis de vídeo.
- Soporte de escenas estilizadas diversas.
- Prompts en inglés y chino.
- Integración con Diffusers, ComfyUI y código de inferencia multi-GPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento (thinking mode), al tratarse de un modelo generativo de vídeo y no de un LLM.

## Casos de uso

- Animación de fotografías para marketing: a partir de una imagen de producto fija, el modelo genera un clip de vídeo con movimiento de cámara y elementos animados, útil para anuncios y contenido de redes sociales sin rodaje.
- Creación de contenido para vídeo corto: generación de clips de 480P o 720P a partir de imágenes clave para alimentar plataformas de vídeo vertical u horizontal.
- Prototipado de storyboards: convertir ilustraciones o frames de concepto en secuencias animadas para previsualizar escenas antes de la producción.
- Efectos visuales y postproducción: animar mattes o imágenes fijas de fondo para integrarlas en composiciones de VFX con control de iluminación y tono mediante prompts.
- Publicidad y e-commerce: generar vídeos de producto a partir de fotos de catálogo, con control de estilo cinematográfico para mantener coherencia de marca.
- Educación y divulgación: animar diagramas o ilustraciones científicas para explicar procesos de forma visual.
- Investigación en generación de vídeo: servir como modelo base abierto (Apache 2.0) para experimentación académica con arquitecturas MoE en difusión de vídeo.
- Integración en pipelines creativos con ComfyUI o Diffusers: automatizar la generación por lotes de clips a partir de carpetas de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo alcanza "TOP performance among all open-sourced and closed-sourced models" en generalización de movimiento, semántica y estética, pero no incluye tablas numéricas de benchmarks (FVD, VBench, MMLU u otros) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint oficial ocupa aproximadamente 126,2 GB en el repositorio (pesos en safetensors), lo que indica que la inferencia en precisión completa requiere hardware de gama alta; el modelo está pensado para inferencia multi-GPU según el código oficial.
- GPU recomendadas: no se detallan en la model card para el I2V-A14B. El modelo hermano TI2V-5B se describe como ejecutable en GPUs de consumo como la RTX 4090; el A14B, por su tamaño, está orientado a GPUs profesionales (A100, H100) y configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible para el I2V-A14B. No se documenta una variante cuantizada oficial que quepa en GPUs de consumo.
- Opciones de despliegue: código oficial de inferencia multi-GPU del repositorio Wan-Video/Wan2.2, integración en Diffusers y ComfyUI. No se documenta soporte oficial de llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B | 14B (MoE) | 480P y 720P | Difusión de vídeo MoE | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | 14B (MoE) | 480P y 720P | Difusión de vídeo MoE (texto a vídeo) | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-TI2V-5B | 5B | 720P a 24 fps | Difusión de vídeo con VAE de compresión 16×16×4 | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible en la información | no disponible | Difusión de vídeo (predecesor) | Apache 2.0 | GitHub, Hugging Face |

La comparativa se limita a la familia Wan, ya que la información proporcionada no incluye datos de modelos de terceros (por ejemplo, otros modelos abiertos de image-to-video). El I2V-A14B se diferencia del T2V-A14B en que parte de una imagen en lugar de texto, y del TI2V-5B en que este último es más pequeño y soporta tanto texto como imagen a vídeo con un VAE de alta compresión.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al entrenarse con datos web a gran escala, es previsible que herede sesgos de representación y estilo de dichos datos.
- Riesgo de alucinación: al ser un modelo generativo de vídeo, puede producir movimientos, objetos o transiciones no presentes en la imagen de entrada; la model card indica que el MoE reduce movimientos de cámara irreales, pero no los elimina.
- Limitaciones de contexto o idioma: los prompts solo están soportados en inglés y chino; no se documenta soporte de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del repositorio oficial Wan-AI para confirmar términos adicionales.
- Caveat importante para producción: esta ficha corresponde a una réplica subida por el usuario miki0804 (0 descargas, 1 like), no al repositorio oficial Wan-AI; para producción se recomienda usar el checkpoint oficial Wan-AI/Wan2.2-I2V-A14B y verificar la integridad de los pesos.
- Requisitos de hardware elevados: el tamaño del repositorio (126,2 GB) y la necesidad de inferencia multi-GPU limitan su despliegue en entornos con GPUs de consumo.
- No se documentan variantes cuantizadas oficiales ni latencias medidas, lo que dificulta la planificación de capacidad en producción.

## Enlaces

- Repositorio en Hugging Face (réplica): https://huggingface.co/miki0804/Wan2.2-I2V-A14B
- Checkpoint oficial I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Checkpoint oficial I2V-A14B (Diffusers): https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Checkpoint oficial T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Checkpoint oficial TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repositorio GitHub: https://github.com/Wan-Video/Wan2.2
- Organización en Hugging Face: https://huggingface.co/Wan-AI/
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- Blog: https://wan.video/welcome
- Sitio web: https://wan.video
- Documentación ComfyUI (EN): https://docs.comfy.org/tutorials/video/wan/wan2_2
- Documentación ComfyUI (CN): https://docs.comfy.org/zh-CN/tutorials/video/wan/wan2_2
- Discord: https://discord.gg/AKNgpMK4Yj
