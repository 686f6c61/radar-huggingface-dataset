# Lucasgitguy-co/LvW-Embed-ONNX

## Resumen
LvW-Embed-ONNX es la exportación a formato ONNX de LvW-Embed, un modelo de embeddings multimodales derivado de google/embeddinggemma-2 al que se le ha reentrenado el codificador visual para que lea el texto presente en imágenes. Lo desarrolla Lucasgitguy-co y su objetivo es mejorar la recuperación de imágenes que contienen texto (páginas escaneadas, capturas de pantalla, diapositivas, carteles) manteniendo intactos los embeddings de texto y audio del modelo base. De este modo, un índice de texto construido con EmbeddingGemma 2 sigue siendo válido y los vectores de imagen caen en el mismo espacio de 768 dimensiones.

La relevancia del modelo está en su enfoque de recuperación visual de documentos (visual document retrieval) y OCR semántico: permite buscar por palabras que aparecen dentro de una imagen sin necesidad de un pipeline OCR separado. El autor documenta de forma transparente que la puerta de calidad fijada antes del entrenamiento no se superó, con mejoras notables en párrafos y páginas completas pero una caída en ViDoRe DocVQA e InfoVQA.

El repositorio incluye pesos ONNX en fp32, fp16, 8 bits y 4 bits, con un tamaño total de 6,3 GB, y está pensado para su uso con transformers.js (aunque el autor solo probó ONNX Runtime en Python). La licencia es Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de texto/audio de EmbeddingGemma 2 + codificador visual reentrenado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, 8 bits (quantized), 4 bits (q4, q4f16) |
| Idiomas soportados | multilingue (17 idiomas en los conjuntos OCR de evaluación) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con ficheros `_data` externos); el modelo base también en safetensors, GGUF y OpenVINO |

## Arquitectura y entrenamiento
El modelo parte de EmbeddingGemma 2 y sustituye únicamente el codificador visual, que se reentrena para leer texto dentro de imágenes. Los pesos de texto y audio se copian sin modificar, por lo que los embeddings de texto son idénticos a los del modelo base y los vectores de imagen comparten el mismo espacio de 768 dimensiones. El codificador visual se entrenó con dos profesores: Granite Embedding 748M vision r2 (multivector, fuerte en documentos) para texto renderizado y páginas, y Mistral Multimodal Embed 1B para fotografías con texto.

Los datos de entrenamiento proceden de wikimedia/wikipedia, google/docci y lmms-lab-encoder/TextCaps, con renders sintéticos en 17 idiomas usando fuentes DejaVu y Liberation sobre artículos de Wikipedia no vistos en evaluación. El modelo opera con presupuestos de tokens visuales (soft tokens por imagen) de 280 y 560. El autor documenta explícitamente que la puerta de calidad fijada antes del entrenamiento no se superó.

## Capacidades
- Generación de embeddings multimodales de texto, imagen y audio en un espacio compartido de 768 dimensiones.
- Recuperación visual de documentos: búsqueda de palabras dentro de imágenes (páginas escaneadas, capturas, diapositivas, carteles).
- OCR semántico sin pipeline OCR separado: la consulta de texto recupera directamente la imagen que lo contiene.
- Similitud de frases (sentence-similarity) y extracción de características de imagen (image-feature-extraction).
- Recuperación de documentos (document-retrieval) y recuperación visual de documentos (visual-document-retrieval).
- Soporte multilingüe en las tareas de OCR evaluadas (17 idiomas, incluidos chino, japonés y coreano).
- Compatibilidad de código con onnx-community/embeddinggemma-2-ONNX cambiando el nombre del repositorio.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso
- Búsqueda en archivos escaneados: indexar PDFs escaneados y recuperar la página que contiene una frase concreta usando los embeddings de imagen del modelo, sin necesidad de OCR previo.
- Gestión documental empresarial: buscar en capturas de pantalla, diapositivas y facturas digitalizadas por el texto que aparece en ellas, aprovechando el presupuesto de 560 tokens visuales para páginas completas.
- Recuperación en aplicaciones web con transformers.js: desplegar el modelo en el navegador o en Node.js para búsqueda semántica de imágenes en el cliente, dado el formato ONNX y las variantes cuantizadas de 4 y 8 bits.
- Sistemas de atención al cliente con base de conocimiento visual: recuperar la captura o el manual escaneado relevante ante una consulta de texto, manteniendo el índice de texto existente de EmbeddingGemma 2.
- Moderación y catalogación de contenido: agrupar imágenes por similitud semántica y por el texto que contienen (carteles, señalética, documentos) usando la similitud de frases y la extracción de características.
- Búsqueda multimodal en comercio electrónico: recuperar fichas o imágenes de producto a partir de descripciones textuales, con vectores de imagen y texto en el mismo espacio.
- Indexación de material académico: recuperar figuras, tablas y páginas de artículos científicos por su contenido textual, con las variantes de 8 bits para equilibrar precisión y coste.

## Benchmarks y rendimiento
Resultados del autor, medidos en un Apple M4 con el mismo código para ambos modelos. 280 y 560 son los presupuestos de tokens visuales. Los conjuntos OCR son 400 renders reservados en 17 idiomas; ViDoRe usa los subconjuntos de test v1 con nDCG@5.

| Test | EmbeddingGemma 2 @280 | LvW-Embed @280 | EmbeddingGemma 2 @560 | LvW-Embed @560 |
|---|---:|---:|---:|---:|
| Líneas sueltas, query → image R@1 | 99,75 | 99,75 | 99,5 | 99,5 |
| Párrafos, query → image R@1 | 83,75 | 93 | 85 | 92,75 |
| Páginas completas, query → image R@1 | 54 | 55,25 | 62,75 | 69,75 |
| Páginas completas, query → image R@5 | 82,25 | 87,75 | 87,5 | 93,5 |
| Páginas completas, image → su texto R@1 | 91 | 95,25 | 95,75 | 95,75 |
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
| OCR medio, query → image R@1 | 79,17 | 82,67 | 82,42 | 87,33 |
| ViDoRe medio nDCG@5 | 63,26 | 64,95 | 67 | 64,54 |

Puerta de calidad fijada antes del entrenamiento (no superada): OCR q2i R@1 ≥ base + 5 en 280 (82,67 frente a 84,17 requerido, falla) y en 560 (el README queda truncado en este punto).

Paridad ONNX frente al modelo safetensors, medida en dos imágenes (coseno mínimo del embedding final, presupuesto 280 / 1120): fp32 1,0 / 1,0; fp16 0,99999 / 0,99998; 8 bits 0,9999 / 0,99996; 4 bits 0,984 / 0,994. Los embeddings de texto coinciden exactamente (1,0).

## Requisitos de hardware
- Tamaño del repositorio completo: 6,3 GB. Cada variante se descarga por separado.
- Codificador visual: 640 MB en fp32, 320 MB en fp16, 224 MB en 8 bits y 112-152 MB en 4 bits.
- Codificador de texto (`model`): 1.034 MB en fp32, 517 MB en fp16, 299 MB en 8 bits y 150-166 MB en 4 bits.
- Codificador de audio: 1.118 MB en fp32, 560 MB en fp16, 324 MB en 8 bits y 162-180 MB en 4 bits (no probado por el autor).
- VRAM estimada: con fp16 cabe holgadamente en GPU de consumo de 8 GB o más; la variante de 4 bits (suma de codificadores en torno a 400-500 MB) cabe en GPUs integradas y en el navegador.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (RTX 4090, A100, H100) para lotes grandes; para uso en cliente, CPU o WebGPU.
- Despliegue: ONNX Runtime en Python (único entorno probado por el autor), transformers.js (formato previsto, no ejecutado por el autor), y variantes OpenVINO y GGUF publicadas en repositorios separados.
- Latencia y throughput: no disponibles. El autor reporta mediciones en Apple M4 pero no publica cifras de latencia ni throughput.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Embed-ONNX | no disponible | no disponible | Embeddings multimodales con OCR visual | Apache 2.0 | Hugging Face (ONNX, safetensors, GGUF, OpenVINO) |
| google/embeddinggemma-2 | no disponible | no disponible | Embeddings multimodales base | no disponible en la información | Hugging Face |
| ibm-granite/granite-embedding-748m-vision-r2 | 748M | no disponible | Embedding visual multivector para documentos | no disponible en la información | Hugging Face |
| mistralai/Mistral-Multimodal-Embed-1B | 1B | no disponible | Embedding multimodal para fotos con texto | no disponible en la información | Hugging Face |

Los tres modelos comparables se citan en la model card como base o profesores del entrenamiento; no se dispone de sus especificaciones completas ni de una comparativa de rendimiento independiente en la información proporcionada.

## Limitaciones y advertencias
- La puerta de calidad fijada antes del entrenamiento no se superó: la mejora media de OCR queda por debajo del objetivo de +5 y ViDoRe DocVQA empeora a presupuesto 560 (31,75 frente a 36,34 del base).
- ViDoRe InfoVQA también cae en ambos presupuestos (71,52 y 72,66 frente a 75,43 y 79,46 del base).
- COCO 1k text → image R@1 baja de 75,76 a 72,78, lo que sugiere un cierto deterioro en la recuperación de fotografías genéricas.
- La cuantización a 4 bits pierde precisión (coseno 0,984 en el presupuesto bajo); el autor recomienda fp32, fp16 u 8 bits para recuperación.
- El codificador de audio no fue probado por el autor, aunque se distribuye.
- transformers.js no fue ejecutado por el autor; solo se validó con ONNX Runtime en Python.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes; cualquier uso conversacional requiere combinarlo con un LLM.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos en la recuperación cuando el texto de la imagen es ambiguo o de baja resolución.
- Sesgos: no documentados en la información disponible; el entrenamiento con Wikipedia y datasets de imágenes puede heredar sesgos de composición y de representación lingüística.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/embeddinggemma-2, no detalladas en la información disponible.
- El README está truncado en la sección de la puerta de calidad, por lo que el resultado del criterio a 560 tokens no se puede confirmar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Embed-ONNX
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Versión safetensors: https://huggingface.co/Lucasgitguy-co/LvW-Embed
- Versión OpenVINO: https://huggingface.co/Lucasgitguy-co/LvW-Embed-OpenVINO
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Embed-GGUF
- Referencia ONNX del modelo base: https://huggingface.co/onnx-community/embeddinggemma-2-ONNX
- Profesor visual para documentos: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Profesor visual para fotos con texto: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
