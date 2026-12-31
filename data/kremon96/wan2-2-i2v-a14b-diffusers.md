# Kremon96/Wan2.2-I2V-A14B-Diffusers

## Resumen
Wan2.2-I2V-A14B-Diffusers es el checkpoint en formato Diffusers del modelo de generación de vídeo a partir de imagen (image-to-video) Wan2.2 I2V-A14B, desarrollado por Wan-AI. El repositorio publicado por el usuario Kremon96 replica los pesos oficiales de Wan-AI en el formato de pipeline `WanImageToVideoPipeline`, lo que permite consumirlo directamente con la librería Diffusers sin conversiones manuales.

Se trata de un modelo de difusión de vídeo basado en arquitectura Mixture-of-Experts (MoE), con 14.288.901.184 parámetros totales según los metadatos del Hub. Genera clips de vídeo de 480P y 720P a partir de una imagen inicial y un texto de condicionamiento, con entrenamiento multilingüe en inglés y chino y publicación bajo licencia Apache 2.0.

Su relevancia radica en que Wan2.2 introduce MoE en modelos de difusión de vídeo: separa el proceso de denoising entre expertos especializados según el timestep, lo que amplía la capacidad del modelo manteniendo el coste computacional, y en que sus pesos están disponibles abiertamente con licencia permisiva, algo poco habitual en generación de vídeo de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo con arquitectura Mixture-of-Experts (MoE) |
| Parametros totales | 14.288.901.184 según metadatos del Hub |
| Parametros activos | no disponible (los metadatos no desglosan parámetros activos por experto) |
| Longitud de contexto | no disponible (modelo de difusión de vídeo, no autoregresivo) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors sin cuantizar) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, compatible con Diffusers (`WanImageToVideoPipeline`) |

## Arquitectura y entrenamiento
Wan2.2 emplea un proceso de difusión de vídeo con una arquitectura MoE que separa el denoising entre timesteps en expertos especializados y de alta capacidad. Según la model card, esto amplía la capacidad global del modelo manteniendo el mismo coste computacional. La variante A14B está orientada a generación image-to-video y soporta resoluciones de 480P y 720P.

El entrenamiento de Wan2.2 amplía de forma significativa los datos respecto a Wan2.1: +65.6 % de imágenes y +83.2 % de vídeos. Incorpora datos con anotaciones estéticas detalladas (iluminación, composición, contraste, tono de color) para un control cinematográfico más preciso. La model card no detalla el número de tokens ni el pipeline exacto de alineación (RLHF/DPO), por lo que esos datos no están disponibles. El checkpoint de este repositorio mantiene el pipeline `WanImageToVideoPipeline` de Diffusers, que el autor original integró en Diffusers el 28 de julio de 2025.

## Capacidades
- Generación de vídeo image-to-video: anima una imagen de entrada a partir de una descripción textual.
- Resoluciones de 480P y 720P.
- Mayor estabilidad en la síntesis de vídeo, con menos movimientos de cámara no realistas que Wan2.1 según la model card.
- Mejor soporte para escenas estilizadas y diversas.
- Control estético cinematográfico mediante datos etiquetados (iluminación, composición, contraste, tono).
- Soporte multilingüe de condicionamiento en inglés (en) y chino (zh).
- Integración con Diffusers y ComfyUI.
- No dispone de tool calling ni razonamiento agéntico: no es un LLM, es un modelo de difusión de vídeo.

## Casos de uso
- Animación de fotografías para marketing: a partir de una imagen del producto, el modelo genera un clip de 480P o 720P con movimiento controlado por prompt, útil para vídeos publicitarios cortos sin rodaje.
- Prototipado de escenas cinematográficas: directores de arte pueden animar un keyframe estilizado y revisar el movimiento antes de producir la escena real, aprovechando las etiquetas estéticas de iluminación y composición.
- Generación de vídeo para videojuegos y previsualización de assets: convertir concept art estático en clips animados para pipelines de previsualización o cines de fondo.
- Creación de contenido para redes sociales: animar una imagen de portada o ilusión óptica para producir clips verticales u horizontales bajo demanda con prompt en inglés o chino.
- Investigación en generación de vídeo: el checkpoint en Diffusers permite experimentar con el pipeline `WanImageToVideoPipeline`, comparar configuración MoE y reproducir los resultados del informe técnico.
- Educación y demostraciones interactivas: animar diagramas o ilustraciones para explicar procesos, con movimiento controlado y soporte bilingüe en inglés y chino.
- Integración en aplicaciones mediante ComfyUI: flujos de trabajo en nodos para equipos que prefieran un entorno visual sin programar el pipeline de difusión directamente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma "TOP performance among all open-sourced and closed-sourced models" en verbos propios, pero no incluye tablas de métricas numéricas comparables; no se deben tomar esas afirmaciones como resultados verificables.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de pesos (14.288.901.184 parámetros y 126,2 GB de repo, con varios componentes), se requiere una GPU de alta capacidad. Los pesos en safetensors sin cuantizar no caben en GPU de consumo estándar.
- GPU recomendadas: la model card menciona Multi-GPU Inference code para A14B y también indica que el modelo TI2V-5B (no listado en el repo) puede correr en consumer GPUs como la 4090; para I2V-A14B no especifica una GPU concreta.
- Cabe en consumer GPU: no para A14B según la información disponible; el 5B sí (no en este repo).
- Opciones de despliegue: Diffusers (`WanImageToVideoPipeline`), ComfyUI, inferencia multi-GPU con el código oficial del repositorio GitHub; el repo usa safetensors y torch >= 2.4.0.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / Resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B (este) | 14,29 B MoE | 480P / 720P | no disponible | Apache 2.0 | Hugging Face (Wan-AI y este espejo) |
| Wan2.1 I2V | no disponible en la información | no disponible | no disponible | no disponible | GitHub Wan-Video/Wan2.1 |
| Wan2.2-TI2V-5B | 5 B (según la card) | 720P @ 24 fps | no disponible | Apache 2.0 (según la card) | Hugging Face / ModelScope |
| Wan2.2-T2V-A14B | 14 B MoE | 480P / 720P | no disponible | Apache 2.0 | Hugging Face / ModelScope |

No hay en la información proporcionada resultados numéricos de benchmarks que permitan una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias
- Es un modelo de difusión de vídeo, no un modelo de lenguaje: no soporta generación de texto, razonamiento, código ni tool calling.
- Riesgo de alucinación visual y de movimientos irreales, aunque la model card afirma reducirlos respecto a Wan2.1; no se aportan métricas que lo cuantifiquen.
- La model card no detalla los sesgos del conjunto de entrenamiento ni las limitaciones de idioma más allá de en y zh.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y los términos de los datasets de entrenamiento no detallados.
- El repositorio es un espejo del usuario Kremon96 (0 descargas, 0 likes, creado el mismo día), no el repositorio oficial de Wan-AI: conviene usar los checkpoints oficiales de Wan-AI para producción.
- El tamaño completo del repo es de 126,2 GB, lo que exige espacio en disco y ancho de banda considerables.
- No hay datos de latencia, throughput ni VRAM mínima para el A14B; el despliegue en producción debe dimensionarse experimentalmente.
- La model card cita componentes adicionales (VAE `Wan2.2-VAE` para el 5B) que no se detallan para el A14B; verificar compatibilidad de componentes al cargar el pipeline.

## Enlaces
- Repositorio Hugging Face de este checkpoint: https://huggingface.co/Kremon96/Wan2.2-I2V-A14B-Diffusers
- Repositorio oficial en Hugging Face (Wan-AI): https://huggingface.co/Wan-AI/
- Checkpoint oficial I2V-A14B en Diffusers: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Checkpoint oficial I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Checkpoint I2V-A14B en ModelScope: https://modelscope.cn/models/Wan-AI/Wan2.2-I2V-A14B
- Checkpoint T2V-A14B en Diffusers: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
- Checkpoint TI2V-5B en Diffusers: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Repositorio GitHub: https://github.com/Wan-Video/Wan2.2
- Repositorio GitHub de Wan2.1: https://github.com/Wan-Video/Wan2.1
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- Sitio del proyecto: https://wan.video
- Blog de Wan: https://wan.video/welcome
- Documentación de ComfyUI (EN): https://docs.comfy.org/tutorials/video/wan/wan2_2
- Documentación de ComfyUI (CN): https://docs.comfy.org/zh-CN/tutorials/video/wan/wan2_2
- Discord comunitario: https://discord.gg/AKNgpMK4Yj
