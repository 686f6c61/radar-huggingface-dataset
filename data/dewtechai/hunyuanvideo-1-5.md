# DewTechAI/HunyuanVideo-1.5

## Resumen

HunyuanVideo-1.5 es un modelo de generación de vídeo a partir de texto (text-to-video) e imagen (image-to-video) desarrollado por Tencent Hunyuan. Con 8.3B parámetros, se posiciona como un modelo "ligero" dentro de la categoría de vídeo generativo, con el objetivo explícito de reducir la barrera de acceso al permitir inferencia fluida en GPU de consumo. Esta ficha corresponde a la réplica publicada por el usuario DewTechAI en Hugging Face bajo el identificador `DewTechAI/HunyuanVideo-1.5`, que redistribuye los pesos del modelo original de Tencent.

El modelo se distribuye en formato safetensors con integración en la librería diffusers y soporte para ComfyUI, LightX2V y una colección oficial de Diffusers. Incluye variantes de destilación por pasos para I2V en 480p que reducen el tiempo de generación extremo a extremo en un 75% en RTX 4090, permitiendo generar vídeo en menos de 75 segundos en una sola GPU de consumo.

Su relevancia actual radica en la combinación de tamaño reducido (8.3B frente a modelos de vídeo de decenas de miles de millones de parámetros), soporte de cuantización FP8 GEMM, técnicas de caché de inferencia (deepcache, teacache, taylorcache) y la publicación del código de entrenamiento y scripts de LoRA tuning, lo que facilita el fine-tuning por parte de la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de vídeo (transformer de difusión; detalles completos no disponibles en la información proporcionada) |
| Parámetros totales | 8.3B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 GEMM (inferencia); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | tencent-hunyuan-community (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

HunyuanVideo-1.5 es un modelo de difusión para vídeo con 8.3B parámetros que genera vídeo a partir de texto (T2V) e imagen (I2V). La model card no detalla la arquitectura interna exacta (tipo de backbone, número de capas, mecanismo de atención), por lo que esos datos se consideran no disponibles. Se distribuye con variantes específicas: modelo base, modelo I2V 480p con destilación por pasos (generación en 8 o 12 pasos recomendados, con opción de 4 pasos a menor calidad), y soporte de inferencia con caché (deepcache, teacache, taylorcache) para acelerar la generación.

El entrenamiento utiliza el optimizador Muon, que Tencent ha publicado como código abierto junto con el script `train.py`, que soporta entrenamiento distribuido, FSDP, context parallel y gradient checkpointing. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El repositorio ofrece scripts de LoRA tuning y la documentación indica que el modelo debe fine-tunearse con el optimizador Muon.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación rápida mediante modelo destilado por pasos (8, 12 o 4 pasos) para I2V 480p.
- Aceleración por caché de inferencia (deepcache, teacache, taylorcache).
- Inferencia con precisión FP8 (FP8 GEMM).
- Integración con diffusers, ComfyUI y LightX2V.
- Soporte de fine-tuning con LoRA y entrenamiento completo con el optimizador Muon.
- Soporte de prompts en inglés y chino.

## Casos de uso

- Generación de vídeo publicitario y de redes sociales: el modelo produce clips a partir de prompts de texto o imágenes de referencia, y su tamaño de 8.3B permite desplegarlo en infraestructura de una sola GPU de consumo, adecuado para equipos creativos con presupuesto limitado.
- Prototipado rápido de vídeo en estudio: con la variante I2V destilada por pasos, se pueden generar vídeos en menos de 75 segundos en una RTX 4090, lo que permite iterar sobre guiones visuales y storyboards con tiempos de espera bajos.
- Animación de imágenes fijas para productos: el modo image-to-video permite convertir fotografías de producto en clips animados para catálogos o fichas de comercio electrónico.
- Integración en flujos de trabajo con ComfyUI: los artistas y técnicos pueden encadenar el modelo en grafos de nodos con otras herramientas de imagen, aplicando optimizaciones de ingeniería incluidas.
- Fine-tuning con LoRA para estilos o dominios específicos: los scripts de LoRA tuning y el optimizador Muon publicados permiten adaptar el modelo a estilos visuales propios o a dominios concretos con recursos moderados.
- Investigación en generación de vídeo: al ser un modelo de 8.3B con código de entrenamiento abierto y soporte de context parallel y FSDP, es una base práctica para experimentar con métodos de destilación, caché y optimización de inferencia.
- Despliegue acelerado en producción con FP8: el soporte de FP8 GEMM reduce los requisitos de memoria y acelera la inferencia, útil para servicios de generación de vídeo bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo tiene 8.3B parámetros y la model card afirma que "se ejecuta con fluidez en GPU de consumo".
- La variante I2V 480p destilada por pasos genera vídeo en menos de 75 segundos en una sola RTX 4090, con una reducción del 75% en el tiempo extremo a extremo.
- Soporte de FP8 GEMM para reducir el uso de memoria y acelerar la inferencia.
- No se detallan cifras exactas de VRAM por cuantización en la información disponible.
- Opciones de despliegue documentadas: diffusers, ComfyUI, LightX2V y el código de inferencia propio (`generate.py`).
- Latencia y throughput: no disponibles salvo el dato de los 75 segundos en RTX 4090 para la variante destilada I2V 480p.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HunyuanVideo-1.5 | 8.3B | No disponible | No disponible | tencent-hunyuan-community | Hugging Face, diffusers, ComfyUI |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se ha proporcionado información sobre modelos comparables en la documentación disponible, por lo que no es posible establecer una comparativa técnica con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia es `tencent-hunyuan-community` con la etiqueta `extra_gated_eu_disallowed: true`, lo que indica restricciones de acceso para usuarios de la Unión Europea; debe revisarse el texto completo de la licencia antes de cualquier uso comercial.
- El repositorio `DewTechAI/HunyuanVideo-1.5` es una réplica no oficial (0 descargas, 0 likes); para producción se recomienda usar el repositorio oficial `tencent/HunyuanVideo-1.5`.
- El tamaño del repositorio es de 371.8 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables.
- Solo se declaran idiomas inglés y chino; el rendimiento con prompts en castellano no está garantizado.
- No hay datos publicados de benchmarks en la información disponible, por lo que no se puede verificar el rendimiento relativo frente a otros modelos de vídeo.
- Los modelos de difusión de vídeo pueden generar artefactos, incoherencias temporales y contenido no deseado; se recomienda revisión humana en aplicaciones de producción.
- No se especifican sesgos conocidos ni tasas de alucinación en la documentación disponible.
- Riesgo de alucinación: no disponible como métrica; en generación de vídeo, el equivalente es la generación de contenido visual incoherente o no fiel al prompt.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DewTechAI/HunyuanVideo-1.5
- Repositorio oficial en Hugging Face: https://huggingface.co/tencent/HunyuanVideo-1.5
- Sitio oficial: https://hunyuan.tencent.com/video/zh?tabIndex=0
- GitHub del proyecto: https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5
- Licencia: https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/master/LICENSE
- Paper (arXiv): https://arxiv.org/pdf/2511.18870
- Prompt Handbook: https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/main/assets/HunyuanVideo_1_5_Prompt_Handbook_EN.md
- Colección Diffusers: https://huggingface.co/collections/hunyuanvideo-community/hunyuanvideo-15
- Guía ComfyUI: https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/main/ComfyUI/README.md
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- LightX2V: https://github.com/ModelTC/LightX2V
- Plugin de comunidad para ComfyUI: https://github.com/yuanyuan-spec/comfyui_hunyuanvideo_1.5_plugin
- X (Twitter) de Tencent Hunyuan: https://x.com/TencentHunyuan
- Discord: https://discord.gg/ehjWMqF5wY
- Tusi: https://tusi.cn/models/933574988890423836
- TensorArt: https://tensor.art/models/933574988890423836
