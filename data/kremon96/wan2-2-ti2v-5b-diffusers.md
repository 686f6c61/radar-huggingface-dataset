# Kremon96/Wan2.2-TI2V-5B-Diffusers

## Resumen

Wan2.2-TI2V-5B-Diffusers es una réplica en formato Diffusers del modelo Wan2.2-TI2V-5B, un modelo de difusión de vídeo desarrollado por Wan-AI (Alibaba) que genera vídeo a partir de texto o de una imagen de entrada. Esta versión concreta del repositorio ha sido subida por el usuario Kremon96 y empaqueta los pesos en formato safetensors listos para la librería `diffusers` mediante la clase `WanPipeline`.

El modelo resuelve el problema de la generación de vídeo de alta definición (720p a 24 fps) en hardware de consumo: con aproximadamente 5.000 millones de parámetros y un VAE de alta compresión (16×16×4), Wan2.2-TI2V-5B está diseñado para ejecutarse en una única GPU de gama de consumo como la RTX 4090, algo inusual en modelos de vídeo de esta calidad. Soporta tanto text-to-video como image-to-video en un mismo checkpoint.

Es relevante ahora porque representa una alternativa open source (licencia Apache 2.0) a modelos de vídeo propietarios, con integración oficial en Diffusers y ComfyUI, y porque el modelo Wan2.2 introduce arquitectura MoE en difusión de vídeo (en sus variantes A14B) y una mejora sustancial en datos de entrenamiento respecto a Wan2.1 (+65,6 % imágenes y +83,2 % vídeos). Este repositorio en concreto tiene 0 descargas y 0 likes en el momento de la consulta, y ocupa 34,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo (text-to-video / image-to-video) con VAE de compresión 16×16×4 |
| Parametros totales | 4.999.787.712 (~5B) |
| Parametros activos | No disponible (la variante TI2V-5B no es MoE; el MoE aplica a A14B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería: diffusers) |

## Arquitectura y entrenamiento

Se trata de un modelo de difusión para vídeo construido sobre la familia Wan2.2, con un VAE avanzado que logra una ratio de compresión de 16×16×4, lo que reduce drásticamente el coste computacional de la generación a 720p y permite ejecutarlo en una sola GPU de consumo. El modelo unifica text-to-video e image-to-video en un mismo checkpoint (TI2V). Esta variante de 5B no emplea Mixture-of-Experts; la innovación MoE (separación del proceso de denoising en expertos especializados por intervalos de timestep para aumentar la capacidad manteniendo el coste) se aplica a las variantes A14B y 14B de la familia.

El entrenamiento de Wan2.2 se realizó con un dataset significativamente mayor que Wan2.1: +65,6 % de imágenes y +83,2 % de vídeos, con datos estéticos curados y etiquetados (iluminación, composición, contraste, tono de color) para permitir un estilo cinematográfico más controlable. La model card no detalla el número exacto de tokens ni si se usó RLHF o DPO; el detalle técnico completo está en el informe técnico (arXiv:2503.20314). El repositorio se publicó en el Hub el 31 de diciembre de 2026 y no incluye información sobre el proceso de conversión a Diffusers.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una imagen (image-to-video), unificada en el mismo checkpoint TI2V.
- Resolución 720p a 24 fps, uno de los modelos 720p@24fps más rápidos disponibles según el autor.
- Generación de movimiento complejo, semántica y estética mejoradas respecto a Wan2.1.
- Control de estética cinematográfica (iluminación, composición, contraste, tono) mediante datos etiquetados.
- Integración con Diffusers (`WanPipeline`) y ComfyUI.
- Soporte multilingüe de prompts en inglés y chino.
- No se documenta soporte de tool calling, agentes, visión sobre entrada de texto ni modo de razonamiento.

## Casos de uso

- Prototipado creativo en GPU de consumo: generar clips 720p@24fps en una RTX 4090 sin infraestructura de centro de datos, gracias a los ~5B parámetros y al VAE 16×16×4.
- Marketing y redes sociales: producir vídeos cortos a partir de prompts de texto en inglés o chino, con control de estilo cinematográfico mediante las etiquetas estéticas del entrenamiento.
- Animación de imágenes fijas: usar la capacidad image-to-video para animar fotografías de producto, ilustraciones o fotogramas clave en pipelines de previsualización.
- Integración en flujos ComfyUI: encadenar el modelo con nodos de upscaling, edición o composición para estudios de postproducción.
- Investigación en difusión de vídeo: disponer de un checkpoint de 5B con licencia Apache 2.0 y formato diffusers para reproducir experimentos y comparar con Wan2.1 u otros modelos.
- Generación de material de previsualización en pipelines de cine o videojuegos: storyboards animados a 720p antes de la producción final.
- Servicios educativos y demos: ejemplos de text-to-video e image-to-video en notebooks con `diffusers` y `WanPipeline`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio concreto. La model card cita que Wan2.2 alcanza "TOP performance among all open-sourced and closed-sourced models" y remite al informe técnico (arXiv:2503.20314) para las métricas, pero no incluye tablas numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que el modelo de 5B puede ejecutarse en una GPU de consumo como la RTX 4090 (24 GB VRAM) a 720p@24fps.
- GPU recomendadas: RTX 4090 (gama de consumo); el repositorio no detalla recomendaciones para A100, H100 ni otras GPU de datacenter, aunque el tamaño de 5B las haría viables.
- Cabe en GPU de consumo: sí, según el autor, en una RTX 4090; no se especifican otras tarjetas de consumo (por ejemplo, 3090, 4080 o 16 GB).
- Opciones de despliegue: Diffusers (`WanPipeline`), ComfyUI; el repositorio oficial también ofrece código de inferencia en GitHub y descarga por `huggingface-cli` o `modelscope`.
- Latencia y throughput: no disponibles; el autor afirma que es "one of the fastest 720P@24fps models" sin cifras.
- Tamaño del repositorio: 34,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.2-TI2V-5B (este repo) | ~5B | 720p @ 24 fps | Apache 2.0 | Diffusers, safetensors, 0 descargas |
| Wan2.2-T2V-A14B | A14B (MoE) | 480p y 720p | Apache 2.0 | Hugging Face oficial, ModelScope |
| Wan2.2-I2V-A14B | A14B (MoE) | 480p y 720p | Apache 2.0 | Hugging Face oficial, ModelScope |
| Wan2.1 | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | GitHub oficial |

El repositorio de este análisis es una copia de la variante TI2V-5B; el autor original es Wan-AI. Frente a las variantes A14B (MoE, mayor capacidad, multi-GPU), esta versión de 5B prioriza ejecución en una sola GPU de consumo con resolución 720p.

## Limitaciones y advertencias

- Repositorio no oficial: subido por el usuario Kremon96 con 0 descargas y 0 likes; conviene verificar la integridad de los pesos frente al repo oficial Wan-AI/Wan2.2-TI2V-5B antes de uso en producción.
- Tamaño del repo de 34,2 GB: requiere espacio en disco y ancho de banda considerables.
- Idiomas limitados a inglés y chino para los prompts; el rendimiento en otros idiomas no está documentado.
- Sesgos no documentados: no se especifica la composición del dataset ni sesgos conocidos.
- Riesgo de alucinación visual y artefactos de generación: no se publican métricas de evaluación en la información disponible.
- Uso comercial permitido por la licencia Apache 2.0, pero la model card no añade condiciones específicas; revisar la licencia del repo oficial.
- La variante TI2V-5B no es MoE; no debe asumirse el rendimiento de las variantes A14B.
- No se documentan requisitos exactos de VRAM para cuantizaciones ni soporte de GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kremon96/Wan2.2-TI2V-5B-Diffusers
- Repo oficial Wan-AI TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repo oficial T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Repo oficial I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- GitHub: https://github.com/Wan-Video/Wan2.2
- Sitio web: https://wan.video
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Informe técnico: https://arxiv.org/abs/2503.20314
- Blog: https://wan.video/welcome
- Discord: https://discord.gg/AKNgpMK4Yj
