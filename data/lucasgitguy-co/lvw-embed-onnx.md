# Lucasgitguy-co/LvW-Embed-ONNX

## Resumen

LvW-Embed-ONNX es la exportación a formato ONNX de LvW-Embed, un modelo de embeddings multimodales desarrollado por Lucasgitguy-co que parte de google/embeddinggemma-2 y sustituye su codificador visual por uno reentrenado para leer el texto contenido en imágenes. El objetivo es que búsquedas por palabras presentes en una página escaneada, una captura de pantalla, una diapositiva o un cartel encuentren esa imagen con mayor frecuencia. Los embeddings de texto y audio son idénticos a los de EmbeddingGemma 2, de modo que un índice de texto preexistente sigue siendo válido y los vectores de imagen caen en el mismo espacio de 768 dimensiones.

El codificador visual se entrenó destilando dos profesores: Granite Embedding 748M vision r2 (multi-vector, fuerte en documentos) para texto renderizado y páginas, y Mistral Multimodal Embed 1B para fotografías con texto. La model card declara que la puerta de release fijada antes del entrenamiento no se superó: la mejora media en OCR quedó justo por debajo del objetivo de +5 puntos y ViDoRe document QA empeoró con presupuesto de 560 tokens visuales.

Este repositorio concreto empaqueta los pesos en ONNX para su uso con transformers.js, con variantes fp32, fp16, 8-bit y 4-bit tanto del codificador visual como de los codificadores de texto y audio. Es relevante para quienes necesitan búsqueda visual-documental en el navegador o en entornos JavaScript sin infraestructura Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de embeddings (codificador de texto, audio y vision) basado en google/embeddinggemma-2 con codificador visual reentrenado |
| Parametros totales | no disponible (el repo pesa 6,3 GB en ONNX; los pesos base corresponden a EmbeddingGemma 2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, 8-bit (`quantized`), 4-bit (`q4`), 4-bit con fp16 (`q4f16`) |
| Idiomas soportados | multilingue (los tests OCR cubren 17 idiomas, incluidos chino, japones y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con ficheros `_data` externos); existe version safetensors en LvW-Embed y versiones OpenVINO y GGUF en repos separados |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de EmbeddingGemma 2 para texto y audio, cuyos pesos no se modificaron, y reemplaza únicamente el codificador visual. El nuevo codificador se entrenó mediante destilación de dos profesores: Granite Embedding 748M vision r2, con representación multi-vector y buen rendimiento en documentos, para texto renderizado y páginas completas, y Mistral Multimodal Embed 1B para fotografías que contienen texto. Los embeddings resultantes se alinean en el mismo espacio de 768 dimensiones que EmbeddingGemma 2.

Los datos de entrenamiento declarados incluyen wikimedia/wikipedia, google/docci y lmms-lab-encoder/TextCaps. Los conjuntos de evaluación OCR son 400 renders retenidos por conjunto, en 17 idiomas, generados con fuentes DejaVu y Liberation y artículos de Wikipedia no usados en entrenamiento. La consulta es el título del artículo (30 % de las veces) o un fragmento de 5 a 10 palabras del texto mostrado (10 a 20 caracteres en chino, japonés y coreano). No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Extracción de features para similitud semántica de frases y recuperación de documentos.
- Embeddings multimodales: texto, imagen y audio en un espacio compartido de 768 dimensiones.
- OCR implícito: recuperación de imágenes por el texto que contienen (líneas, párrafos y páginas completas).
- Recuperación visual-documental (ViDoRe) sobre documentos escaneados y maquetados.
- Recuperación texto-imagen e imagen-texto en dominios fotográfico y de leyendas (COCO, TextCaps, DOCCI).
- Soporte multilingüe, con evaluación específica en 17 idiomas incluyendo CJK.
- Compatible con transformers.js, lo que permite inferencia en JavaScript/Node y en navegador.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda en archivos escaneados: indexar páginas completas como vectores y recuperar la página que contiene una frase consultada; el modelo mejora el R@1 de páginas completas de 54 a 55,25 con 280 tokens y de 62,75 a 69,75 con 560 frente a EmbeddingGemma 2.
- Recuperación de capturas de pantalla y diapositivas: buscar por el texto visible en una captura y devolver la imagen correspondiente, útil en bases de conocimiento internas de soporte.
- Búsqueda en carteles y fotografía con texto: localizar fotos que contengan un rótulo o letrero concreto, apoyándose en el profesor Mistral Multimodal Embed 1B.
- Indexación de documentación técnica con OCR: combinar el índice de texto existente de EmbeddingGemma 2 (válido sin reindexar) con vectores de imagen para cubrir figuras y tablas escaneadas.
- Migración incremental de un índice de texto: al compartir el espacio de 768 dimensiones, se pueden añadir vectores de imagen a un índice ya poblado sin recalcular los embeddings de texto.
- Procesamiento de documentos en el navegador: desplegar la variante 8-bit o 4-bit con transformers.js para búsqueda local sin enviar imágenes a un servidor.
- Digitalización de archivos multilingües: recuperar contenido en 17 idiomas, incluidos chino, japonés y coreano, sobre renders con fuentes DejaVu y Liberation.

## Benchmarks y rendimiento

Resultados publicados en la model card, ejecutados en un Apple M4 con el mismo código para ambos modelos. 280 y 560 son los presupuestos de tokens visuales por imagen.

| Test | EmbeddingGemma 2 @280 | LvW-Embed @280 | EmbeddingGemma 2 @560 | LvW-Embed @560 |
|---|---:|---:|---:|---:|
| Single lines, query → image R@1 | 99,75 | 99,75 | 99,5 | 99,5 |
| Paragraphs, query → image R@1 | 83,75 | 93 | 85 | 92,75 |
| Full pages, query → image R@1 | 54 | 55,25 | 62,75 | 69,75 |
| Full pages, query → image R@5 | 82,25 | 87,75 | 87,5 | 93,5 |
| Full pages, image → its text R@1 | 91 | 95,25 | 95,75 | 95,75 |
| ViDoRe DocVQA nDCG@5 | 35,31 | 34,55 | 36,34 | 31,75 |
| ViDoRe InfoVQA nDCG@5 | 75,43 | 71,52 | 79,46 | 72,66 |
| ViDoRe ArxivQA nDCG@5 | 56,82 | 64,73 | 63,93 | 66,69 |
| ViDoRe TabFQuAD nDCG@5 | 85,49 | 89,02 | 88,25 | 87,05 |
| TextCaps val, text → image R@1 | 95,5 | 96,1 | no ejecutado | no ejecutado |
| TextCaps val, image → text R@1 | 94,9 | 95,9 | no ejecutado | no ejecutado |
| COCO 1k, text → image R@1 | 75,76 | 72,78 | no ejecutado | no ejecutado |
| COCO 1k, image → text R@1 | 87,8 | 89,6 | no ejecutado | no ejecutado |
| DOCCI 1k, text → image R@1 | 99,2 | 99 | no ejecutado | no ejecutado |
| DOCCI 1k, image → text R@1 | 98,6 | 98,8 | no ejecutado | no ejecutado |
| OCR mean, query → image R@1 | 79,17 | 82,67 | 82,42 | 87,33 |
| ViDoRe mean nDCG@5 | 63,26 | 64,95 | 67 | 64,54 |

Puerta de release fijada antes del entrenamiento: OCR q2i R@1 ≥ base + 5 con 280 tokens (82,67 frente a 84,17 requerido, falla); con 560 tokens (87,33 frente a 87,42 requerido, falla); ViDoRe nDCG@5 ≥ base con 280 (64,95 frente a 63,26, pasa); con 560 (64,54 frente a 67, falla).

## Requisitos de hardware

- VRAM estimada: el codificador visual en fp32 ocupa 640 MB, en fp16 320 MB, en 8-bit 224 MB y en 4-bit 152 MB (112 MB en q4f16). El codificador de texto en fp32 ocupa 1.034 MB, en fp16 517 MB, en 8-bit 299 MB y en 4-bit 166 MB (150 MB en q4f16). El codificador de audio añade 1.118 MB en fp32, 560 MB en fp16, 324 MB en 8-bit y 180 MB en 4-bit.
- GPU recomendadas: no disponible; el modelo se evaluó en Apple M4 y está pensado para transformers.js, por lo que el hardware objetivo es CPU, GPU integrada o GPU de consumo.
- Cabe en GPU de consumo: sí, especialmente las variantes 8-bit y 4-bit, que suman menos de 1 GB entre texto y visión.
- Opciones de despliegue: transformers.js (librería declarada), ONNX Runtime; existen repositorios GGUF (llama.cpp) y OpenVINO en el mismo perfil de autor.
- Latencia y throughput: no disponibles en la información proporcionada. Paridad de embeddings frente a safetensors medida en dos imágenes: fp32 1,0 / 1,0; fp16 0,99999 / 0,99998; 8-bit 0,9999 / 0,99996; 4-bit 0,984 / 0,994 (coseno mínimo del embedding final de imagen con presupuestos 280 / 1120).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Embed-ONNX | no disponible | no disponible | Embeddings multimodales con OCR reforzado | Apache 2.0 | ONNX, safetensors, GGUF, OpenVINO |
| google/embeddinggemma-2 | no disponible | no disponible | Embeddings multimodales base | no disponible en la informacion | safetensors, ONNX (onnx-community) |
| ibm-granite/granite-embedding-748m-vision-r2 | 748M | no disponible | Embeddings visuales multi-vector para documentos | no disponible en la informacion | safetensors |
| mistralai/Mistral-Multimodal-Embed-1B | 1B | no disponible | Embeddings multimodales | no disponible en la informacion | safetensors |

## Limitaciones y advertencias

- La puerta de release declarada por el autor no se superó: la mejora media en OCR queda por debajo del objetivo de +5 puntos y ViDoRe document QA cae con presupuesto de 560 tokens (DocVQA de 36,34 a 31,75; InfoVQA de 79,46 a 72,66).
- El rendimiento en recuperación texto-imagen sobre COCO empeora con 280 tokens (75,76 a 72,78 en R@1), por lo que no es adecuado como sustituto general de un modelo de recuperación fotográfica.
- La cuantización 4-bit degrada la precisión: coseno mínimo de 0,984 con presupuesto 280 frente a 1,0 en fp32. El autor recomienda fp32, fp16 u 8-bit para recuperación.
- Solo se modificó el codificador visual; los sesgos de texto y audio son los heredados de EmbeddingGemma 2 y no se documentan en esta ficha.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; su uso es exclusivamente de extracción de features.
- La evaluación OCR se limita a renders sintéticos con fuentes DejaVu y Liberation y artículos de Wikipedia; el comportamiento sobre escaneos reales con ruido, degradación o maquetación compleja no está medido.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de los modelos base y de los profesores de destilación.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados.

## Enlaces

- [LvW-Embed-ONNX en Hugging Face](https://huggingface.co/Lucasgitguy-co/LvW-Embed-ONNX)
- [LvW-Embed (safetensors, sentence-transformers)](https://huggingface.co/Lucasgitguy-co/LvW-Embed)
- [LvW-Embed-OpenVINO](https://huggingface.co/Lucasgitguy-co/LvW-Embed-OpenVINO)
- [LvW-Embed-GGUF](https://huggingface.co/Lucasgitguy-co/LvW-Embed-GGUF)
- [google/embeddinggemma-2](https://huggingface.co/google/embeddinggemma-2)
- [onnx-community/embeddinggemma-2-ONNX](https://huggingface.co/onnx-community/embeddinggemma-2-ONNX)
- [ibm-granite/granite-embedding-748m-vision-r2](https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2)
- [mistralai/Mistral-Multimodal-Embed-1B](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B)
