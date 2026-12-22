# Ki-Seki/BBox-SigLIP

## Resumen

BBox-SigLIP es un modelo de recuperación de imágenes por texto y caja delimitadora (text-to-image retrieval con localización espacial) desarrollado por Ki-Seki. Se construye sobre SigLIP2 base (google/siglip2-base-patch16-naflex) y añade un pequeño codificador de cajas en el lado de la consulta: 1,5 millones de parámetros, aproximadamente el 0,4 % del total. El objetivo es responder a consultas del tipo "descripción textual + región de la imagen" manteniendo el índice vectorial estándar de galería (un vector por imagen), de modo que los índices de vecino más cercano habituales funcionan sin cambios.

La relevancia del modelo radica en que resuelve una limitación clásica de los modelos de visión-lenguaje tipo CLIP/SigLIP: la incapacidad de condicionar la búsqueda a una zona concreta del frame. Frente a aproximaciones como Sub-region Search, que almacena nueve vectores por imagen, BBox-SigLIP mantiene un único vector por imagen y aun así supera a ambas alternativas en el benchmark WhatWhereBench (0,600 nDCG@10 frente a 0,300 de SigLIP2 y 0,417 de Sub-region Search).

El modelo tiene 376.695.298 parámetros totales, un tamaño de repositorio de 1,5 GB, licencia Apache-2.0 y se distribuye en formato safetensors con código personalizado (trust_remote_code).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP2 base con codificador de cajas añadido en el lado de consulta (custom_code) |
| Parámetros totales | 376.695.298 |
| Parámetros activos | No aplica (no es MoE); el codificador de cajas añadido tiene ~1,5 M de parámetros |
| Longitud de contexto | No disponible (modelo de visión; ventana de parches configurable, max_num_patches=1024 en el ejemplo) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (consultas en inglés en los ejemplos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BBox-SigLIP parte de google/siglip2-base-patch16-naflex, un modelo SigLIP2 de tipo ViT base con patch size 16 y atención naflex (resolución variable). Sobre esa base se añade un codificador de cajas en el lado de la consulta, con 1,5 millones de parámetros (0,4 % del modelo), que permite condicionar la consulta textual a una región expresada como bounding box en milésimas del ancho y alto de la imagen (x1, y1, x2, y2).

Tanto el codificador de imágenes como el de consultas fueron ajustados finamente: la model card indica explícitamente que la galería debe codificarse con este modelo y no con SigLIP2 original, ya que los espacios de representación difieren. El entrenamiento y la evaluación están documentados en el repositorio github.com/Ki-Seki/bbox-siglip. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación clave es de eficiencia de índice: la galería almacena un único vector por imagen (como SigLIP), de modo que los índices de vecino más cercano existentes funcionan sin cambios, mientras que Sub-region Search requiere nueve vectores por imagen.

## Capacidades

- Recuperación text-to-image con localización espacial: consultas de descripción textual más bounding box.
- Recuperación image-to-image / feature extraction de imágenes completas (encode_images).
- Feature extraction de texto y de imagen mediante encode_queries y encode_images.
- Codificación de imágenes con resolución variable (naflex, max_num_patches configurable).
- Búsqueda por vecino más cercano sobre un índice de un vector por imagen.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión generativa ni audio.

## Casos de uso

- Búsqueda en catálogos de producto con localización: localizar productos por descripción y zona del frame (por ejemplo, "zapato rojo en la esquina inferior derecha") manteniendo un índice vectorial estándar de un vector por imagen.
- Moderación de contenido con región: detectar si un objeto descrito aparece en una zona concreta de la imagen, útil para revisión de anuncios o contenido generado por usuarios.
- Análisis de escenas de vídeo: extraer frames y consultar por objetos en regiones específicas para indexación y búsqueda en archivos audiovisuales.
- Sistemas de recomendación visual: recuperar imágenes de galería cuya región indicada coincide con la consulta del usuario, sin multiplicar el coste del índice.
- Anotación y verificación de datasets: comprobar si una descripción textual y su caja asociada son coherentes con la imagen, como filtro de calidad en pipelines de etiquetado.
- Búsqueda en archivos fotográficos personales o corporativos: consultas del tipo "perro tumbado en la hierba" restringidas a una zona del encuadre.
- Recuperación en e-commerce y marketplaces: búsqueda por atributos y ubicación del objeto dentro de la foto del vendedor.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre WhatWhereBench (nDCG@10):

| nDCG@10 | SigLIP2 base | Sub-region Search | BBox-SigLIP |
|---|---:|---:|---:|
| Media de seis galerías | 0,300 | 0,417 | 0,600 |
| Flickr30k validation | 0,297 | 0,428 | 0,589 |
| Flickr30k test | 0,272 | 0,398 | 0,601 |
| COCO validation | 0,280 | 0,410 | 0,590 |
| COCO test | 0,280 | 0,412 | 0,580 |
| Mix validation | 0,323 | 0,415 | 0,630 |
| Mix test | 0,344 | 0,436 | 0,608 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 376,7 M de parámetros en fp32 el peso ocupa aproximadamente 1,5 GB, y en fp16/bf16 alrededor de 0,75 GB, más memoria para activaciones de imagen (naflex con hasta 1024 parches).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs de consumo con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) para servir a escala.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libre en precisión reducida.
- Opciones de despliegue: transformers con trust_remote_code=True (único método documentado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / índice | Rendimiento (nDCG@10 medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BBox-SigLIP | 376,7 M (+1,5 M codificador de cajas) | 1 vector por imagen | 0,600 | Apache-2.0 | Hugging Face |
| SigLIP2 base (google/siglip2-base-patch16-naflex) | ~375 M | 1 vector por imagen | 0,300 | Apache-2.0 | Hugging Face |
| Sub-region Search | No disponible | 9 vectores por imagen | 0,417 | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos del modelo base SigLIP2 y de los datasets de entrenamiento.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de falsos positivos en recuperación cuando la descripción y la caja no son coherentes con la imagen.
- Limitaciones de contexto o idioma: los ejemplos de consulta están en inglés; no se documenta soporte multilingüe.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribución y cumplimiento de los términos de la licencia.
- Caveats para producción: es obligatorio usar encode_images de este modelo para indexar la galería (no SigLIP2), ya que ambos codificadores fueron ajustados finamente; requiere trust_remote_code=True, lo que implica ejecutar código personalizado del autor; las cajas se expresan en milésimas del ancho y alto de la imagen (x1, y1, x2, y2), por lo que hay que normalizar correctamente las coordenadas; el modelo tiene pocas descargas y likes (9 descargas, 0 likes), lo que indica escasa validación comunitaria; no se documentan cuantizaciones ni soporte en motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ki-Seki/BBox-SigLIP
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-naflex
- Dataset de evaluación: https://huggingface.co/datasets/Ki-Seki/WhatWhereBench
- Código, entrenamiento y evaluación: https://github.com/Ki-Seki/bbox-siglip
