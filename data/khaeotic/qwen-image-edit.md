# KHAEOTIC/Qwen-Image-Edit

## Resumen
Qwen-Image-Edit es el modelo de edición de imágenes derivado de Qwen-Image, desarrollado por el equipo Qwen (Alibaba). Construido sobre una base de 20.000 millones de parámetros (20B), extiende las capacidades de renderizado de texto de Qwen-Image a tareas de edición de imágenes, realizando cambios precisos sobre una imagen de entrada. Resuelve tanto edición de apariencia de bajo nivel (añadir, eliminar o modificar elementos manteniendo intactas las demás regiones) como edición semántica de alto nivel (creación de IP, rotación de objetos, transferencia de estilo).

La arquitectura alimenta la imagen de entrada simultáneamente a un Qwen2.5-VL (control semántico visual) y a un codificador VAE (control de apariencia visual), lo que le permite controlar tanto el significado como la apariencia del resultado. Destaca especialmente por la edición precisa de texto bilingüe (inglés y chino), añadiendo, eliminando o modificando texto en imágenes preservando fuente, tamaño y estilo originales. El modelo se distribuye bajo licencia Apache 2.0 en formato diffusers/safetensors, con un repositorio de 57,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para edicion de imagen (image-to-image), construido sobre Qwen-Image 20B; doble condicionamiento via Qwen2.5-VL (semantica) y VAE (apariencia) |
| Parametros totales | 20.430.401.088 (~20,4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria diffusers, pipeline QwenImageEditPipeline) |

## Arquitectura y entrenamiento
Qwen-Image-Edit se construye sobre la base de Qwen-Image (20B), un modelo de difusion para generacion de imagen. Para tareas de edicion, la imagen de entrada se introduce por dos vias: un codificador VAE, que captura la apariencia visual (pixeles y estructura), y Qwen2.5-VL, que aporta control semantico visual. Esta doble entrada permite la edicion tanto de apariencia (cambios localizados que mantienen el resto de la imagen sin cambios) como semantica (cambios globales que preservan la consistencia de concepto).

La arquitectura hereda la capacidad de renderizado de texto de Qwen-Image, orientada a edicion de texto bilingue preservando fuente, tamano y estilo. El pipeline de inferencia expone parametros como true_cfg_scale (4,0 en el ejemplo de la model card), negative_prompt y num_inference_steps (50 en el ejemplo). Los detalles concretos de datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada; el informe tecnico enlazado (Tech Report en PDF) es la referencia indicada para esos detalles.

## Capacidades
- Edicion de apariencia: anadir, eliminar o modificar elementos manteniendo intactas el resto de regiones de la imagen.
- Edicion semantica: creacion de contenido de propiedad intelectual (IP), sintesis de nuevas vistas (rotacion de objetos a 90 y 180 grados) y transferencia de estilo (por ejemplo, estilos artisticos tipo Studio Ghibli sobre retratos).
- Edicion precisa de texto bilingue (chino e ingles) en imagenes, conservando fuente, tamano y estilo originales.
- Consistencia de personaje, demostrada en la model card con la mascota Capibara.
- Soporte de prompts negativos y control de escala de guia (true_cfg_scale) en el pipeline de diffusers.
- Generacion a partir de imagen de entrada (pipeline image-to-image).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision-LLM o modo de razonamiento; es un modelo de difusion, no un LLM.

## Casos de uso
- Edicion de producto en comercio electronico: modificar color, etiquetas o textos sobre fotos de producto manteniendo uniformidad; la edicion de apariencia permite cambios localizados sin redecorar el catalogo.
- Creacion de material de marketing e IP: generar variaciones de mascotas o personajes manteniendo consistencia de concepto, como ilustra la model card con Capibara y paquetes de emojis tematicos MBTI.
- Localizacion de imagenes bilingues: traducir o sustituir texto en carteles, capturas y graficos en chino e ingles preservando estilo tipografico.
- Sinergia de nuevas vistas para catalogos 3D o diseno: rotar objetos 90 o 180 grados para mostrar la parte trasera sin capturar nuevas fotos.
- Transferencia de estilo para avatares y redes sociales: convertir retratos a estilos artisticos concretos manteniendo identidad.
- Postproduccion y retoque en pipelines creativos: anadir o eliminar elementos en composiciones publicitarias cuidando que el resto de la imagen permanezca sin cambios.
- Integracion en aplicaciones y demos: usar el pipeline QwenImageEditPipeline de diffusers en servicios de edicion interactiva (la model card enlaza una demo en Hugging Face Spaces).

## Benchmarks y rendimiento
La model card afirma que Qwen-Image-Edit alcanza rendimiento de estado del arte (SOTA) en tareas de edicion de imagen en varios benchmarks publicos, pero no se han publicado aquí valores numericos concretos de benchmarks en la informacion disponible, por lo que no se presentan tablas comparativas con cifras.

## Requisitos de hardware
- VRAM estimada: el modelo tiene ~20,4B parametros. En bfloat16 la carga completa de pesos requiere aproximadamente 40,8 GB, a los que hay que sumar memoria para el VAE, el codificador de texto Qwen2.5-VL y los tensores de activacion de difusion. No se ofrecen cifras oficiales de VRAM en la informacion disponible.
- GPU recomendadas: por tamano, GPUs de centro de datos con 80 GB (A100, H100) son las mas seguras para inferencia en bfloat16; en consumidor puede requerir cuantizacion o descarga por chunks, no disponible en la informacion.
- Capacidad en GPU de consumo: no se documenta soporte cuantizado especifico; con ~20B parametros y sin cuantizacion disponible en la model card, no se garantiza su ejecucion en GPUs de consumo como RTX 4090 (24 GB) sin tecnicas adicionales no documentadas.
- Opciones de despliegue: diffusers con QwenImageEditPipeline (snippet oficial con carga en bfloat16 a CUDA). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el ejemplo oficial usa num_inference_steps=50 y true_cfg_scale=4,0.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables ni cifras por benchmark en la informacion disponible. A modo de marco de comparacion, el propio Qwen-Image (base 20B) del mismo equipo es la referencia directa, pero no se dispone aqui de sus especificaciones comparativas para elaborar la tabla.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-Edit (KHAEOTIC) | ~20,4B | No disponible | SOTA declarado en edicion de imagen (sin cifras) | Apache 2.0 | Hugging Face (repo KHAEOTIC) |
| Modelos comparables (edicion de imagen) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El idioma de edicion de texto soportado es chino e ingles; otros idiomas no estan documentados.
- Riesgo de alucinacion y de modificaciones indeseadas no cuantificado en la informacion disponible; en edicion de imagen conviene verificar que las regiones que deben permanecer intactas no cambian.
- No se proporcionan datos de sesgos ni de composicion del dataset de entrenamiento en la model card.
- Requisitos de VRAM altos (~20B parametros en bfloat16), sin documentacion de cuantizacion disponible para equipos de consumo.
- La licencia Apache 2.0 permite uso comercial, pero los pesos provienen de un repositorio de terceros (KHAEOTIC) reempaquetando un modelo de Qwen; conviene verificar la procedencia y el informe tecnico original.
- El repositorio presenta 0 descargas y 0 likes en los metadatos del Hub, por lo que no es un espejo oficial.
- No se documentan integraciones con motores de alta eficiencia (vLLM, TGI, Ollama) ni metricas de latencia.

## Enlaces
- Repositorio Hugging Face del modelo: https://huggingface.co/KHAEOTIC/Qwen-Image-Edit
- Repositorio oficial Qwen-Image-Edit: https://huggingface.co/Qwen/Qwen-Image-Edit
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-Edit
- Tech Report (PDF): https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen-Image/Qwen_Image.pdf
- Blog: https://qwenlm.github.io/blog/qwen-image-edit/
- Demo (Hugging Face Spaces): https://huggingface.co/spaces/Qwen/Qwen-Image-Edit
- Repositorio GitHub: https://github.com/QwenLM/Qwen-Image
- Qwen Chat: https://chat.qwen.ai/
- Discord: https://discord.gg/CV4E9rpNSD
- Articulo arXiv referenciado en tags: https://arxiv.org/abs/2508.02324
