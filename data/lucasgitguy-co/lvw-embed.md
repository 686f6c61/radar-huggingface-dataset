# Lucasgitguy-co/LvW-Embed

## Resumen

LvW-Embed es un modelo de embeddings multimodales desarrollado por Lucasgitguy-co, un fine-tuning de EmbeddingGemma 2 de Google en el que se ha reentrenado exclusivamente el codificador visual para que lea el texto contenido en imágenes. El objetivo es que una búsqueda por palabras encuentre con más frecuencia la imagen que las contiene: páginas escaneadas, capturas de pantalla, diapositivas o carteles. Los pesos de texto y audio permanecen intactos, de modo que un índice de texto existente de EmbeddingGemma 2 sigue siendo válido y los vectores de imagen caen en el mismo espacio de 768 dimensiones.

El modelo parte de la arquitectura EmbeddingGemma 2 (aproximadamente 744 millones de parámetros según los safetensors publicados) y emplea destilación de dos profesores: Granite Embedding 748M vision r2 de IBM para texto renderizado y páginas, y Mistral Multimodal Embed 1B para fotografías con texto. La relevancia actual reside en que aborda el problema del retrieval visual de documentos, donde los embeddings de imagen genéricos rinden mal al buscar por contenido textual dentro de la imagen.

El autor declara que la puerta de release fijada antes del entrenamiento no se superó: la mejora media de OCR quedó justo por debajo del objetivo de +5 puntos y ViDoRe document QA empeoró con el presupuesto de 560 tokens visuales. Es, por tanto, un modelo con mejoras claras en algunos ejes y regresiones en otros, lo que conviene tener en cuenta antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (base EmbeddingGemma 2) con codificador visual reentrenado por destilación |
| Parametros totales | 744.371.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (presupuestos visuales de 280 y 560 soft tokens por imagen) |
| Tipos de cuantizacion | no disponible (se distribuyen formatos ONNX, OpenVINO y GGUF) |
| Idiomas soportados | multilingue (OCR evaluado en 17 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (sentence-transformers); variantes ONNX, OpenVINO y GGUF |

## Arquitectura y entrenamiento

El modelo es un embedding multimodal construido sobre EmbeddingGemma 2. El codificador de texto y el de audio no se modificaron: los pesos son idénticos bit a bit a los del modelo base, según la puerta de release. Solo se reentrenó el codificador visual, que se destiló a partir de dos profesores: Granite Embedding 748M vision r2 de IBM, orientado a documentos y texto renderizado, y Mistral Multimodal Embed 1B, orientado a fotografías con texto. La salida es un único vector de 768 dimensiones, truncable a 512, 256 o 128 mediante `truncate_dim`.

Los datos de entrenamiento incluyen wikimedia/wikipedia, google/docci y lmms-lab-encoder/TextCaps. La evaluación de OCR se realizó sobre 400 renders reservados por conjunto, en 17 idiomas, generados con fuentes DejaVu y Liberation y artículos de Wikipedia no vistos en entrenamiento. El modelo admite dos presupuestos de tokens visuales por imagen (soft tokens): 280 por defecto y 560 para páginas completas, configurable mediante `max_soft_tokens` en el procesador de imagen. Utiliza los mismos prompts que EmbeddingGemma 2 (`SearchQuery`, `Document` y otros definidos en `config_sentence_transformers.json`).

## Capacidades

- Generación de embeddings multimodales texto-imagen en un espacio compartido de 768 dimensiones.
- Búsqueda de texto dentro de imágenes (OCR semántico): localizar la imagen que contiene una palabra o frase.
- Retrieval visual de documentos: páginas escaneadas, capturas de pantalla, diapositivas y carteles.
- Similitud semántica de frases y recuperación de documentos textuales (pesos de texto idénticos al base).
- Embeddings de audio heredados de EmbeddingGemma 2.
- Soporte multilingüe, con OCR evaluado en 17 idiomas, incluidos chino, japonés y coreano.
- Truncado de dimensiones a 512, 256 o 128 para índices más ligeros.
- Compatible con `sentence-transformers` (versión 6.3 o superior) y `transformers` (5.27 o superior).
- Formatos de despliegue alternativos: ONNX, OpenVINO y GGUF.

## Casos de uso

- Búsqueda en archivos escaneados: indexar páginas de facturas, contratos o expedientes y recuperar la página que contiene un número de factura o una fecha, usando el presupuesto de 560 tokens visuales donde la mejora de full pages llega a 69,75 R@1 frente a 62,75 del base.
- Gestión documental empresarial: localizar diapositivas o capturas con un término concreto dentro de un repositorio de imágenes, aprovechando que los vectores de imagen caen en el mismo espacio que los de texto.
- Recuperación en aplicaciones de OCR: combinar la transcripción con el embedding visual para encontrar la imagen original de un fragmento de texto, con mejoras notables en párrafos (93 R@1 frente a 83,75 del base a 280 tokens).
- Búsqueda multimodal en bases de conocimiento: mantener un índice de texto existente de EmbeddingGemma 2 y añadir imágenes sin reindexar, ya que los pesos de texto son idénticos.
- Sistemas de atención al cliente con capturas: permitir que un usuario busque por texto una captura de pantalla o un recibo dentro de un histórico de imágenes.
- Indexación de carteles y señalética: recuperar imágenes de carteles o señales a partir de las palabras que contienen, útil en catálogos de patrimonio o inventarios visuales.
- Prototipado en local: las variantes ONNX, OpenVINO y GGUF permiten desplegar el modelo en entornos sin GPU dedicada o en dispositivos de borde.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados en un Apple M4 con el mismo código para ambos modelos. 280 y 560 son los presupuestos de tokens visuales por imagen. Los conjuntos de OCR son 400 renders reservados en 17 idiomas.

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
| OCR media, query → image R@1 | 79,17 | 82,67 | 82,42 | 87,33 |
| ViDoRe media nDCG@5 | 63,26 | 64,95 | 67 | 64,54 |

Puerta de release fijada antes del entrenamiento:

| Criterio | Resultado | Umbral | Estado |
|---|---:|---:|---|
| ocr_q2i_R@1 >= base + 5 (280) | 82,67 | 84,17 | fallo |
| ocr_q2i_R@1 >= base + 5 (560) | 87,33 | 87,42 | fallo |
| vidore_nDCG@5 >= base (280) | 64,95 | 63,26 | superado |
| vidore_nDCG@5 >= base (560) | 64,54 | 67 | fallo |
| coco_1k >= base - 1 (280) | 81,19 | 80,78 | superado |
| textcaps_val >= base (280) | 96 | 95,2 | superado |
| pesos de texto y audio idénticos al base | — | — | superado |

Comparación con los profesores, ejecutada una sola vez en una NVIDIA L40S con los ajustes por defecto de cada modelo (no comparable con la tabla anterior):

| Modelo (L40S) | OCR línea / párrafo / página q→i R@1 | ViDoRe media nDCG@5 | TextCaps t→i R@1 | COCO t→i R@1 | DOCCI t→i R@1 |
|---|---|---:|---:|---:|---:|
| EmbeddingGemma 2 @280 | 99,75 / 83,5 / 53,75 | 63,33 | 95,5 | 75,56 | 99,3 |
| Mistral Multimodal Embed 1B | 98,25 / 80,25 / 53 | 59,6 | 90,8 | 71,78 | 98,5 |
| Granite 748M vision r2, vector único | 92,75 / 68,25 / 49 | 68,06 | 76,9 | 40,56 | 55,9 |
| Granite 748M vision r2, multi-vector | 96 / 90,5 / 72,25 | 78,6 | 86,9 | 53,06 | 63,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 744 millones de parámetros, el peso en FP16 ronda 1,5 GB, pero el autor no publica cifras de VRAM.
- GPU recomendadas: el autor no especifica. La evaluación de los profesores se ejecutó en una NVIDIA L40S y la del modelo en un Apple M4.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño (aproximadamente 1,5 GB en FP16), aunque no se confirma en la información disponible.
- Opciones de despliegue: `sentence-transformers` (6.3 o superior) con `transformers` (5.27 o superior); variantes ONNX, OpenVINO y GGUF para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | OCR q→i R@1 (media) | ViDoRe media nDCG@5 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| LvW-Embed @560 | 744 M | no disponible | 87,33 | 64,54 | apache-2.0 | Hugging Face (safetensors, ONNX, OpenVINO, GGUF) |
| EmbeddingGemma 2 @560 | no disponible | no disponible | 82,42 | 67 | no disponible en la información | Hugging Face |
| Mistral Multimodal Embed 1B | 1 B | no disponible | no disponible (solo línea/párrafo/página en L40S) | 59,6 | no disponible en la información | Hugging Face |
| Granite 748M vision r2 (vector único) | 748 M | no disponible | no disponible (solo línea/párrafo/página en L40S) | 68,06 | no disponible en la información | Hugging Face |

En la comparación de profesores en L40S, Granite 748M vision r2 en modo multi-vector obtiene los mejores resultados de OCR de página (72,25 R@1) y ViDoRe (78,6 nDCG@5), pero su índice es mucho mayor al almacenar un vector por parche de imagen.

## Limitaciones y advertencias

- La puerta de release fijada antes del entrenamiento no se superó: la mejora media de OCR quedó por debajo del objetivo de +5 puntos en ambos presupuestos (82,67 frente a 84,17 a 280; 87,33 frente a 87,42 a 560).
- ViDoRe document QA empeora con el presupuesto de 560 tokens: DocVQA baja de 36,34 a 31,75 e InfoVQA de 79,46 a 72,66 respecto al base.
- COCO text → image R@1 baja de 75,76 a 72,78 a 280 tokens.
- El modelo no ha sido entrenado para mejorar la calidad de los embeddings de texto ni de audio; estos son idénticos al base y heredan sus sesgos y limitaciones.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de embeddings, el riesgo se traslada al retrieval (falsos positivos y negativos).
- Restricciones de licencia: apache-2.0, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base EmbeddingGemma 2.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que carece de validación comunitaria.
- La fecha de creación del repositorio (2026-12-09) y los resultados de evaluación deben tratarse con cautela; no hay publicaciones independientes que los verifiquen.
- El rendimiento depende del presupuesto de tokens visuales elegido: 280 para párrafos y fotos, 560 para páginas completas, escaneos, capturas y diapositivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Embed
- Variante ONNX: https://huggingface.co/Lucasgitguy-co/LvW-Embed-ONNX
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/LvW-Embed-OpenVINO
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Embed-GGUF
- Modelo base EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- Profesor Granite Embedding 748M vision r2: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Profesor Mistral Multimodal Embed 1B: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset google/docci: https://huggingface.co/datasets/google/docci
- Dataset lmms-lab-encoder/TextCaps: https://huggingface.co/datasets/lmms-lab-encoder/TextCaps
