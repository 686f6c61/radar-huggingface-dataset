# DewTechAI/Wan2.2-I2V-A14B

## Resumen

Wan2.2-I2V-A14B es un modelo de difusión vídeo generativo de tipo image-to-video desarrollado por Wan-AI (el repositorio indexado es un espejo de la organización DewTechAI). Resuelve el problema de animar una imagen fija de entrada generando secuencias de vídeo coherentes a 480P y 720P, con especial énfasis en estabilidad de movimiento y reducción de movimientos de cámara irreales.

Es la variante image-to-video de la familia Wan2.2, que introduce una arquitectura Mixture-of-Experts (MoE) en modelos de difusión de vídeo: el proceso de denoising se separa entre expertos especializados por rango de timesteps, aumentando la capacidad total manteniendo el coste computacional de inferencia. Está entrenado con un 65,6 % más de imágenes y un 83,2 % más de vídeos que Wan2.1, e incluye datos estéticos anotados (iluminación, composición, contraste, tono de color) para control de estilo cinematográfico.

Su relevancia actual radica en que es uno de los pocos modelos image-to-video de calidad 720P disponibles con licencia Apache 2.0 y pesos abiertos, con integración oficial en Diffusers y ComfyUI y código de inferencia multi-GPU en el repositorio GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo con Mixture-of-Experts (MoE) por timesteps |
| Parametros totales | A14B (la denominación indica ~14.000 millones de parámetros activos; total MoE no detallado) |
| Parametros activos | Etiqueta A14B; número exacto de expertos y activación no disponible |
| Longitud de contexto | No aplica (modelo de difusión; ventana equivalente = número de frames y resolución, no disponible) |
| Tipos de cuantizacion | No disponible en la model card; compatibilidad con cuantización de Diffusers/ComfyUI no confirmada |
| Idiomas soportados | Inglés (en) y chino (zh) en las instrucciones de texto |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato de Diffusers), tamaño de repo 126,2 GB |

## Arquitectura y entrenamiento

Wan2.2-I2V-A14B es un modelo de difusión de vídeo que aplica Mixture-of-Experts al proceso de denoising: distintos expertos especializados cubren rangos de timesteps, de modo que la capacidad total del modelo crece sin que el coste computacional de inferencia crezca proporcionalmente (etiqueta A14B). La model card no detalla la arquitectura del VAE para esta variante I2V (la innovación del VAE con ratio de compresión 16×16×4 corresponde al modelo TI2V-5B), ni el detalle de backbone (DiT vs. U-Net) o el número de expertos.

El entrenamiento amplía de forma significativa los datos respecto a Wan2.1 (+65,6 % imágenes, +83,2 % vídeos) e incorpora datos estéticos anotados con etiquetas de iluminación, composición, contraste y tono de color, lo que permite un control de estilo cinematográfico más preciso. La model card no indica el número total de tokens ni si se emplearon técnicas de RLHF, DPO o recompensas estéticas. Sí menciona que la arquitectura MoE reduce movimientos de cámara no realistas y mejora el soporte de escenas estilizadas. Soportes oficiales: diffusers, ComfyUI y código de inferencia multi-GPU en el repositorio GitHub Wan-Video/Wan2.2 (requiere torch ≥ 2.4.0 y flash_attn).

## Capacidades

- Generación image-to-video (I2V) a resoluciones de 480P y 720P.
- Control de movimiento y estabilidad de cámara mejorados respecto a Wan2.1 gracias a la arquitectura MoE.
- Control de estética cinematográfica mediante datos anotados (iluminación, composición, contraste, tono de color).
- Soporte de prompts en inglés y chino.
- Manejo de escenas estilizadas y diversos dominios visuales.
- Integración con Diffusers (pipeline de image-to-video) y ComfyUI.
- Inferencia multi-GPU soportada por el código oficial.
- No se documentan capacidades de generación de texto, tool calling, función de agente, audio ni visión (el modelo consume imagen, no interpreta texto conversacional).

## Casos de uso

- Animación de producto/e-commerce: a partir de una foto de producto, generar vídeos de 480P/720P con movimiento de cámara controlado y estética consistente para fichas de tienda; el control estético anotado facilita mantener un estilo de marca uniforme.
- Storyboards y previsualización cinematográfica: convertir keyframes de un guion en clips animados de 720P con cámara estable, útil para directores que necesitan previsualizar planos antes de rodar.
- Publicidad y redes sociales: crear clips cortos a partir de imágenes fijas con prompts en inglés o chino para adaptar creatividades a mercados internacionales.
- Efectos de movimiento para ilustraciones y concept art: animar personajes o escenas fijas en pipelines de animación, donde el MoE reduce los artefactos de movimiento.
- Generación de material para entrenamiento sintético de vídeo: producir datasets de vídeo I2V etiquetados con estética controlada para entrenar modelos de percepción o de generación.
- Pipelines de creación de contenido en producción: integración via Diffusers en servicios backend con inferencia multi-GPU para batch de varios shots por imagen; ComfyUI para flujos de artistas.
- Reconstrucción/animación de archivo fotográfico: dotar de movimiento a fotografías antiguas o fijas con prompts de escena en inglés/chino, con control de movimiento de cámara para evitar resultados irreales.

## Benchmarks y rendimiento

La model card no incluye tablas de benchmarks (VBench, FVD, FID, UCF-101 u otros). Únicamente afirma de forma cualitativa "TOP performance among all open-sourced and closed-sourced models" en generalización de movimiento, semántica y estética, sin cifras que lo respalden en el documento.

Tabla de benchmarks: no disponible.

## Requisitos de hardware

- Tamaño de repo: 126,2 GB, por lo que la descarga de los pesos safetensors requiere espacio de disco considerable.
- El modelo A14B está documentado con código de inferencia multi-GPU; no se indica en la model card un requisito de VRAM concreto para esta variante.
- La model card sólo indica requisitos de consumer GPU para la variante TI2V-5B ("puede ejecutarse en tarjetas como la 4090"), no para I2V-A14B.
- Inferencia multi-GPU con torch ≥ 2.4.0 y flash_attn.
- Opciones de despliegue confirmadas: scripts oficiales del repositorio Wan2.2, Diffusers (pipeline de image-to-video), ComfyUI.
- Latencia y throughput estimados: no disponibles.
- Recomendaciones de GPU concretas (A100, H100, RTX 4090): no disponibles para esta variante en particular.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B | MoE, etiqueta A14B | 480P y 720P | Apache 2.0 | Hugging Face (este repo, espejo DewTechAI; oficial Wan-AI), ModelScope | I2V con MoE |
| Wan2.2-T2V-A14B | MoE, etiqueta A14B | 480P y 720P | Apache 2.0 | Hugging Face / ModelScope | Texto a vídeo |
| Wan2.2-TI2V-5B | 5B | 720P@24fps | Apache 2.0 | Hugging Face / ModelScope | T2V+I2V, VAE 16×16×4, cabe en RTX 4090 |
| Wan2.1 (I2V) | Mayormente 14B | 480P/720P | Apache 2.0 | Hugging Face | Generación anterior, sin MoE |
| CogVideoX | 2B/5B o mayor | hasta 720P | Apache 2.0 (versiones abiertas) | Hugging Face | Alternativa I2V/T2V, datos no verificados en esta búsqueda |

(La comparación se limita a miembros de la familia Wan2.2 porque la información proporcionada no aporta datos de benchmarks ni especificaciones de terceros.)

## Limitaciones y advertencias

- Sesgos: la model card no documenta sesgos conocidos, pero al entrenar con datos web y estéticos anotados puede heredar sesgos de representación de personas y culturas; no hay evaluación publicada.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar movimientos físicamente inconsistentes o detalles inventados, aunque la arquitectura MoE reduce movimientos de cámara irreales.
- Idioma: los prompts se limitan a inglés y chino; no se documenta soporte de castellano.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías de rendimiento; revisar los términos de los pesos y la atribución.
- Repositorio espejo: el repo DewTechAI/Wan2.2-I2V-A14B no es el oficial (Wan-AI); verificar hash e integridad de los pesos antes de usarlo en producción.
- Sin cuantizaciones oficiales documentadas: el despliegue en GPU de 24 GB o menos no está garantizado para la variante A14B; la model card sólo avala 4090 para TI2V-5B.
- Requisitos de inferencia: necesita torch ≥ 2.4.0 y flash_attn; la instalación de flash_attn puede fallar según el entorno.
- No se han publicado métricas cuantitativas de calidad en la documentación disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/DewTechAI/Wan2.2-I2V-A14B
- Hugging Face oficial Wan-AI (I2V-A14B): https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Hugging Face Diffusers I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- ModelScope I2V-A14B: https://modelscope.cn/models/Wan-AI/Wan2.2-I2V-A14B
- GitHub Wan2.2: https://github.com/Wan-Video/Wan2.2
- GitHub Wan2.1: https://github.com/Wan-Video/Wan2.1
- Informe técnico (arXiv 2503.20314): https://arxiv.org/abs/2503.20314
- Web oficial: https://wan.video
- Blog: https://wan.video/welcome
- Integración ComfyUI (EN): https://docs.comfy.org/tutorials/video/wan/wan2_2
- Integración ComfyUI (CN): https://docs.comfy.org/zh-CN/tutorials/video/wan/wan2_2
- Comunidad Discord: https://discord.gg/AKNgpMK4Yj
- Organización Hugging Face Wan-AI: https://huggingface.co/Wan-AI/
- Organización ModelScope Wan-AI: https://modelscope.cn/organization/Wan-AI
