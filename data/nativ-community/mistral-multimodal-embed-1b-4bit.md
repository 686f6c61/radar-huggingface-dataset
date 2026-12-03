# nativ-community/Mistral-Multimodal-Embed-1B-4bit

## Resumen

Mistral-Multimodal-Embed-1B-4bit es una conversión nativa a MLX del modelo Mistral-Multimodal-Embed-1B (también conocido como Clipstral) de Mistral AI, publicada por la comunidad nativ-community. Se trata de un encoder contrastivo que proyecta texto, imágenes y vídeo a un espacio compartido de 1.024 dimensiones, pensado exclusivamente para generar embeddings y no para generar texto. El modelo base resuelve el problema de la búsqueda y recuperación multimodal multilingüe con un único espacio vectorial.

La relevancia de esta versión concreta reside en su cuantización a 4 bits (afín, group size 64) y su implementación nativa para Apple Silicon mediante MLX, lo que reduce el peso de los pesos a 1,361 GB y elimina la dependencia de PyTorch o de código remoto. Con 1.241.620.225 parámetros totales, es un modelo compacto que cabe en memoria unificada de equipos Mac modernos.

La arquitectura combina un transformer de texto con dos torres visuales (imagen y vídeo) que permanecen en BF16, mientras que solo la tabla de embeddings de texto y las capas lineales del transformer de texto están cuantizadas. El contexto, los idiomas exactos y los benchmarks de recuperación no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer contrastivo multimodal (encoder de texto + torres visuales de imagen y vídeo con encoder temporal de 4 capas y 3D RoPE) |
| Parámetros totales | 1.241.620.225 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit afín, group size 64 (solo tabla de embeddings de texto y capas lineales del transformer de texto; torres visuales, normalizaciones y proyecciones finales en BF16; logit_scale en FP32) |
| Idiomas soportados | multilingüe (la model card cita inglés, francés, polaco y chino en las pruebas de conversión; lista completa no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.361 GB, 1.360.919.124 bytes) |

## Arquitectura y entrenamiento

El modelo base es un encoder contrastivo multimodal de Mistral AI que alinea texto, imágenes y vídeo en un espacio compartido de 1.024 dimensiones. La rama de texto es un transformer cuyas capas lineales y tabla de embeddings han sido cuantizadas en esta conversión; el pooling de texto utiliza el primer token EOS, por lo que deben conservarse los tokens BOS/EOS del tokenizer. Las dos torres visuales (imagen y vídeo) se mantienen en BF16, igual que las normalizaciones y las proyecciones finales de texto e imagen, mientras que `logit_scale` permanece en FP32.

Para vídeo, el modelo incorpora un encoder temporal aprendido de 4 capas con 3D RoPE que agrega 16 fotogramas muestreados uniformemente por clip. El preprocesado de imagen preserva la relación de aspecto, redimensiona el lado largo a 448 píxeles por defecto y redondea cada dimensión a múltiplo de 28, usando el resize flotante `INTER_AREA` de OpenCV. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card solo documenta el proceso de conversión y validación numérica.

La conversión se realizó directamente desde el checkpoint BF16 original (revisión `4d0e936674cff0439f1727058fcf98fc15066090`) mediante `mlx_vlm convert`, sin recuantizar desde otro quant. Se verificaron 319 tensores no cuantizados para comprobar valores y dtypes exactos tras el mapeo de layout de convoluciones.

## Capacidades

- Generación de embeddings de texto en un espacio de 1.024 dimensiones, con normalización FP32.
- Generación de embeddings de imagen con preservación de relación de aspecto y resolución variable sin padding ni atención entre imágenes.
- Generación de embeddings de vídeo mediante encoder temporal de 4 capas y 3D RoPE sobre 16 fotogramas.
- Recuperación multimodal: texto-imagen, imagen-texto, texto-vídeo y vídeo-texto en un espacio vectorial compartido.
- Capacidad multilingüe (inglés, francés, polaco y chino verificados en las pruebas de conversión).
- Extracción de características crudas sin normalizar mediante `model.get_text_features(..., normalize=False)`.
- Servicio de embeddings vía API compatible con `/v1/embeddings` para peticiones de texto e imagen.
- No genera texto: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica de imágenes en catálogos: indexar un repositorio de imágenes con `image_embeds` y consultar con texto mediante similitud coseno en el espacio de 1.024 dimensiones, aprovechando la preservación de relación de aspecto para fotos de distintas proporciones.
- Recuperación de vídeo por descripción textual: muestrear 16 fotogramas por clip, generar `video_embeds` con el encoder temporal y comparar contra `text_embeds` para localizar clips relevantes en archivos audiovisuales.
- Moderación y etiquetado de contenido visual: calcular similitudes entre imágenes entrantes y un conjunto de referencia de categorías para clasificación zero-shot sin entrenamiento adicional.
- Sistemas de recomendación multimodal: combinar embeddings de texto e imagen de productos en un único índice vectorial para recomendaciones cruzadas entre descripción y fotografía.
- Deduplicación y clustering de medios: agrupar imágenes y vídeos similares por proximidad en el espacio de embeddings para limpiar datasets o detectar contenido duplicado.
- Búsqueda multilingüe en bases de datos visuales: consultar un archivo de imágenes en francés, polaco o chino y recuperar resultados coherentes gracias al espacio compartido multilingüe.
- Despliegue en portátiles Apple Silicon: ejecutar inferencia local de embeddings sin GPU dedicada ni PyTorch, útil para prototipos y herramientas de escritorio con MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de recuperación en la información disponible. La model card solo documenta comprobaciones numéricas de la conversión frente a la referencia FP32:

| Comprobación | Acuerdo mínimo con referencia |
|---|---|
| Similitud coseno de texto | 0,975910 |
| Similitud coseno de imagen | 0,996366 |
| Similitud coseno de vídeo | 0,999348 |
| Error absoluto en CPU FP32 | 1,8e-7 |

Estas cifras son verificaciones de conversión y smoke tests, no puntuaciones de benchmarks de retrieval.

## Requisitos de hardware

- Peso de los pesos: 1,361 GB en safetensors 4-bit, lo que permite cargar el modelo en memoria unificada modesta.
- Hardware objetivo: Apple Silicon con MLX (probado con MLX 0.32.5 y Transformers 5.23.0).
- Cabe en cualquier Mac con al menos 8 GB de memoria unificada, dado el tamaño del checkpoint.
- No requiere GPU NVIDIA ni PyTorch: la inferencia es nativa en MLX y el preprocesado usa NumPy/OpenCV.
- Despliegue mediante la implementación MLX-VLM del commit validado `87d5492e4711c2db754aa70dc11b05500a3487fb`; el soporte puede no estar aún en una release de PyPI.
- Servicio de embeddings vía `/v1/embeddings` para texto e imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-4bit (este) | 1,24 B | no disponible | texto, imagen, vídeo | Apache 2.0 | MLX (Apple Silicon) |
| mistralai/Mistral-Multimodal-Embed-1B (base BF16) | 1,24 B | no disponible | texto, imagen, vídeo | Apache 2.0 | PyTorch / referencia oficial |
| Otros encoders multimodales de ~1 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la diferencia principal es la precisión (BF16 frente a 4-bit) y el backend (PyTorch frente a MLX).

## Limitaciones y advertencias

- El modelo no genera texto; solo produce embeddings. No debe usarse para tareas generativas.
- La cuantización a 4 bits del texto puede alterar rankings en conjuntos de candidatos grandes; se recomienda comparar la calidad en los datos de recuperación propios.
- Las comprobaciones de la model card no validan texto largo, vídeo largo ni cargas de alta resolución.
- Los fotogramas de un mismo clip deben tener la misma forma procesada para el encoder de vídeo.
- Debe conservarse el token EOS del tokenizer, ya que el pooling de texto usa el primer EOS.
- La lista completa de idiomas soportados no está disponible; solo se verificaron inglés, francés, polaco y chino.
- El soporte MLX-VLM puede requerir instalar un commit concreto de GitHub y no estar en PyPI.
- Riesgo de sesgos y alucinaciones en recuperación: no hay documentación sobre sesgos del modelo base en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base de Mistral AI para condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/Mistral-Multimodal-Embed-1B-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Revisión del checkpoint fuente: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B/tree/4d0e936674cff0439f1727058fcf98fc15066090
- Implementación de referencia: https://github.com/mistralai/mistral-multimodal-embed
- Commit de conversión: https://github.com/Neywa-Labs/mlx-vlm/commit/26c376dd9691128e080f9cc77c6154ec2a069ab0
- Implementación MLX-VLM validada: https://github.com/Neywa-Labs/mlx-vlm.git (commit 87d5492e4711c2db754aa70dc11b05500a3487fb)
- Fichero de configuración de conversión: conversion.json (en el repositorio del modelo)
