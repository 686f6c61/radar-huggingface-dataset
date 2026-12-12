# mikaw976/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusión de vídeo desarrollado por Wan-AI (equipo vinculado a Alibaba) que unifica generación texto-a-vídeo e imagen-a-vídeo en un único modelo de 5.000 millones de parámetros. Se distribuye en este repositorio como un espejo comunitario (mikaw976) de los pesos oficiales, con licencia Apache 2.0 y soporte para las librerías `diffusers` y `wan2.2`. Resuelve el problema de generar vídeo en alta definición (720P a 24 fps) en hardware de consumo, un escenario tradicionalmente reservado a clústeres multi-GPU.

La innovación central es su VAE de alta compresión (ratio 16×16×4), que reduce drásticamente el coste computacional del proceso de difusión y permite ejecutar el modelo en una única GPU de consumo como la RTX 4090. El modelo forma parte de la familia Wan2.2, que introduce arquitecturas Mixture-of-Experts (MoE) en los modelos mayores (A14B); esta variante de 5B no es MoE sino un modelo denso optimizado para eficiencia.

Es relevante ahora porque combina resolución 720P, 24 fps y viabilidad en GPU de consumo en un único checkpoint de código abierto, lo que lo sitúa entre los modelos de vídeo abiertos más rápidos en esa combinación de resolución y tasa de fotogramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo (transformer de difusión) con VAE de alta compresión 16×16×4 |
| Parametros totales | 5B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (no aplica; generación de vídeo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Resolucion de salida | 720P |
| Tasa de fotogramas | 24 fps |
| Modalidades de entrada | texto, imagen (text-to-video e image-to-video) |
| Tamano del repo | 34,2 GB |

## Arquitectura y entrenamiento

Wan2.2-TI2V-5B es un modelo de difusión para vídeo construido sobre un transformer de difusión y un VAE propio de Wan2.2 con ratio de compresión 16×16×4. Esa compresión espaciotemporal agresiva reduce el número de tokens latentes que el transformer debe procesar, lo que explica que un modelo de 5B pueda generar 720P a 24 fps en una sola GPU de consumo. A diferencia de las variantes A14B de la familia, que emplean Mixture-of-Experts separando el proceso de denoising por tramos de timesteps, esta variante 5B es un modelo denso.

Según la model card, la familia Wan2.2 se entrenó con un 65,6 % más de imágenes y un 83,2 % más de vídeos que Wan2.1, e incorpora datos estéticos curados con etiquetas detalladas de iluminación, composición, contraste y tono de color para permitir un control estilístico cinematográfico. No se especifica en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) a 720P y 24 fps.
- Generación de vídeo a partir de una imagen (image-to-video) a 720P y 24 fps.
- Generación de movimiento complejo, con mejora de generalización en movimiento, semántica y estética respecto a Wan2.1.
- Control estético cinematográfico mediante datos etiquetados (iluminación, composición, contraste, tono de color).
- Soporte multilingüe de prompts en inglés y chino.
- Integración con ComfyUI y Diffusers.
- Inferencia multi-GPU disponible en el código oficial.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni visión más allá de la imagen de entrada para I2V.

## Casos de uso

- Generación de clips publicitarios: el modelo produce vídeo 720P a 24 fps a partir de un prompt de texto, adecuado para prototipado rápido de anuncios y storyboards antes de la producción final.
- Animación de imágenes fijas (image-to-video): convertir fotografías o ilustraciones en clips con movimiento, útil para redes sociales, presentaciones y contenido editorial.
- Previsualización cinematográfica: el control estético etiquetado (iluminación, composición, tono) permite explorar variantes visuales de una escena de forma controlada.
- Prototipado en estudios pequeños: al caber en una RTX 4090, un estudio sin clúster puede iterar sobre conceptos de vídeo localmente sin costes de nube.
- Generación de material para investigación en difusión de vídeo: el checkpoint Apache 2.0 permite experimentar con el VAE de compresión 16×16×4 y con pipelines text-image-to-video.
- Contenido educativo y divulgativo: creación de animaciones explicativas breves a partir de descripciones textuales o de diagramas estáticos.
- Automatización de contenido para e-commerce: generar vídeos de producto a partir de una imagen del artículo y un prompt descriptivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 34,2 GB en safetensors, por lo que el checkpoint completo en precisión de entrenamiento no cabe en GPUs de consumo, y se requiere cuantización o carga por etapas para 24 GB.
- GPU recomendadas: la model card indica que el modelo puede ejecutarse en una GPU de consumo como la RTX 4090; para el resto de gamas no se especifica.
- Cabe en GPU de consumo: sí, según el autor, en RTX 4090 (24 GB) con las optimizaciones del pipeline oficial.
- Opciones de despliegue: repositorio oficial Wan2.2 (inferencia multi-GPU), ComfyUI, Diffusers, y descarga vía `huggingface-cli` o `modelscope`.
- Latencia y throughput: no disponible; la model card lo describe como uno de los modelos 720P@24fps más rápidos disponibles, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / fps | Arquitectura | Licencia | Ejecutable en GPU de consumo |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | 720P / 24 fps | Difusion densa, VAE 16×16×4 | Apache 2.0 | Si (RTX 4090) |
| Wan2.2-T2V-A14B | 14B (MoE) | 480P y 720P | Difusion MoE | Apache 2.0 | No indicado |
| Wan2.2-I2V-A14B | 14B (MoE) | 480P y 720P | Difusion MoE | Apache 2.0 | No indicado |
| Wan2.1 | no disponible | no disponible | Difusion | Apache 2.0 | no disponible |

La comparativa se limita a la propia familia Wan porque la información disponible no incluye datos de benchmarks ni especificaciones de modelos competidores de otros desarrolladores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos web y estéticos curados, es probable que herede sesgos de representación, pero no se detallan.
- Riesgo de alucinación: en generación de vídeo, puede producir artefactos, incoherencias temporales o movimientos físicamente implausibles; no se cuantifica en la información disponible.
- Limitaciones de idioma: los prompts solo están soportados en inglés y chino según los metadatos del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del repositorio oficial de Wan-AI, ya que este repo es un espejo comunitario con 0 descargas y 0 likes y podría no estar sincronizado con el original.
- Caveat de producción: el checkpoint completo (34,2 GB) no cabe en GPUs de consumo sin cuantización o carga por etapas; el rendimiento real depende de las optimizaciones del pipeline oficial.
- Repositorio de terceros: al ser un espejo de mikaw976, la integridad y actualización de los pesos no están garantizadas por el autor original.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/mikaw976/Wan2.2-TI2V-5B
- Repositorio oficial en Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- GitHub oficial: https://github.com/Wan-Video/Wan2.2
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- ModelScope: https://modelscope.cn/models/Wan-AI/Wan2.2-TI2V-5B
- Sitio web oficial: https://wan.video
- Blog: https://wan.video/welcome
- Discord: https://discord.gg/AKNgpMK4Yj
