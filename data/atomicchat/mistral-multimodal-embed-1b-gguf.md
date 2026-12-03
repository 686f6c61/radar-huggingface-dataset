# AtomicChat/Mistral-Multimodal-Embed-1B-GGUF

## Resumen

Mistral Multimodal Embed 1B, conocido comercialmente como Clipstral, es un modelo de embeddings multimodales desarrollado por Mistral AI que proyecta texto, imagenes y fragmentos de video a un espacio vectorial comun de 1.024 dimensiones. La similitud entre un vector de texto y uno de imagen o video se calcula mediante producto escalar, lo que permite tareas de recuperacion cruzada (text-to-image, image-to-text, text-to-video) sin necesidad de generar texto. El modelo integra en un unico checkpoint un codificador de texto, un codificador visual y un codificador temporal, empaquetados conjuntamente.

La version aqui descrita es una cuantizacion GGUF producida por AtomicChat sobre el checkpoint original de Mistral AI, con calibracion mediante importance matrix (imatrix) sobre los 293 tensores lineales de los tres codificadores. El objetivo de esta ficha es evaluar la utilidad de dicha cuantizacion para despliegue en CPU y entornos con recursos limitados, comparando la perdida de calidad de recuperacion frente al checkpoint BF16 de referencia.

El modelo cuenta con 1.241.620.225 parametros totales y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que ofrece recuperacion multimodal de calidad competitiva en un tamano de 1B, con variantes cuantizadas que van desde 467 MB (Q2_K) hasta 1.321 MB (Q8_0), lo que facilita su integracion en pipelines de busqueda semantica y sistemas RAG multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificadores de texto, vision y temporal empaquetados); arquitectura personalizada `mistral_contrastive` |
| Parametros totales | 1.241.620.225 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_0, Q3_K, Q2_K (GGUF); referencia BF16 en FP32 |
| Idiomas soportados | multilingue (sin listado explicito de idiomas en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el checkpoint original |

## Arquitectura y entrenamiento

Clipstral es un modelo de embeddings multimodales compuesto por tres codificadores empaquetados en un unico checkpoint: un codificador de texto, un codificador de vision y un codificador temporal para video. Cada modalidad se proyecta a un vector normalizado de 1.024 dimensiones, de modo que la relevancia entre una consulta textual y una imagen o clip se obtiene por producto escalar. La arquitectura interna sigue un esquema de transformer contrastivo (etiqueta `mistral_contrastive`), con 293 matrices lineales distribuidas entre los tres codificadores segun los datos de calibracion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La model card de la cuantizacion documenta el proceso de conversion: se calculo una importance matrix registrando el segundo momento diagonal de las entradas a las 293 matrices lineales, usando imagenes y captions de entrenamiento de Flickr30k y videos y captions de MSR-VTT (train_7k). En los presets compactos, la tabla de embeddings de tokens usa bloques Q4_0, ambas cabezas de proyeccion usan Q8_0 calibrado y los 124 tensores restantes se mantienen en FP32. La evaluacion se realizo sobre 1.000 imagenes de test de Flickr30k y 256 clips de test_1k de MSR-VTT, con hasta ocho fotogramas muestreados uniformemente por clip.

## Capacidades

- Generacion de embeddings de texto normalizados de 1.024 dimensiones para busqueda semantica y recuperacion.
- Generacion de embeddings de imagen para recuperacion text-to-image e image-to-text.
- Generacion de embeddings de video a partir de secuencias de fotogramas (hasta ocho fotogramas por clip en la evaluacion), con recuperacion text-to-video.
- Recuperacion multimodal cruzada mediante producto escalar entre vectores de distintas modalidades.
- Soporte multilingue en el codificador de texto (la model card muestra ejemplos en ingles y ruso).
- Extraccion de caracteristicas (`feature-extraction`) para pipelines de similitud y clustering.
- No soporta tool calling ni function calling: es un modelo de embeddings, no generativo.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Busqueda semantica de imagenes por descripcion textual: se indexan los embeddings de un catalogo de imagenes y se consulta con el embedding de una frase; el producto escalar devuelve las coincidencias mas probables. Adecuado por su R@1 de 82,22% en Flickr30k con Q8_0.
- Recuperacion de video por consulta de texto: se procesan clips en fotogramas, se generan embeddings temporales y se comparan con la consulta. Util para archivos audiovisuales y plataformas de contenido, con R@1 de 65,62% en MSR-VTT.
- Moderacion y clasificacion de contenido visual: comparar embeddings de imagenes contra un conjunto de referencias etiquetadas para detectar contenido similar a categorias conocidas.
- Sistemas RAG multimodales: combinar el embedding de texto del modelo con la recuperacion de imagenes o videos asociados a documentos, ampliando el contexto recuperado en asistentes documentales.
- Deduplicacion y clustering de imagenes: agrupar imagenes visualmente similares mediante similitud coseno de sus embeddings, util en gestion de activos digitales.
- Busqueda dentro de plataformas de e-commerce: recuperacion de productos por descripcion textual o por imagen de referencia, con despliegue en CPU gracias a las variantes Q4_0 (701 MB) y Q3_K (569 MB).
- Etiquetado automatico de clips: asignar descripciones candidatas a fragmentos de video comparando embeddings y seleccionando la de mayor similitud.

## Benchmarks y rendimiento

Resultados de recuperacion publicados en la model card de la cuantizacion (R@1):

| Modelo / cuantizacion | Tamano | Flickr30k text→image R@1 | MSR-VTT text→video R@1 |
|---|---:|---:|---:|
| Upstream BF16 (referencia) | — | 82,20% | 65,62% |
| Q8_0 (calibrado) | 1.321,5 MB | 82,22% | 65,62% |
| Q8_0 original sin calibrar | — | 82,22% | 65,23% |
| Q4_0 (calibrado) | 701,1 MB | 81,54% | 65,23% |
| Q4_0 original sin calibrar | — | 81,18% | 62,89% |
| Q3_K (calibrado) | 569,3 MB | 80,14% | 63,67% |
| Q2_K (calibrado) | 467,4 MB | 75,78% | 61,72% |

La calibracion con imatrix mejora la recuperacion frente a la cuantizacion sin calibrar, especialmente en Q4_0 para video (65,23% frente a 62,89%). Q8_0 mantiene practicamente el rendimiento del BF16; Q4_0 pierde 0,66 puntos en imagen y 0,39 en video; Q2_K degrada de forma notable (6,42 puntos en imagen y 3,90 en video). No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 467 MB (Q2_K), 569 MB (Q3_K), 701 MB (Q4_0), 1.321 MB (Q8_0) para los pesos; el loader incluido decodifica cada capa lineal a FP32 para su multiplicacion matricial, por lo que el pico de memoria es superior al tamano del fichero.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con al menos 2-4 GB de memoria libre puede alojar las variantes cuantizadas.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.), asi como en CPU.
- Opciones de despliegue: el autor proporciona un loader Python propio (`load_clipstral`) que usa memory-mapping del GGUF y decodifica capas a FP32; requiere `torch==2.9.1`, `torchvision==0.24.1`, `transformers==5.17.0`, `gguf==0.19.0`, `opencv-python-headless==4.11.0.86` y `numpy<2`. La inferencia con llama.cpp nativo y Atomic Chat esta marcada como no verificada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de embeddings multimodales (por ejemplo, CLIP o SigLIP) medidos en los mismos conjuntos de evaluacion. La comparacion disponible es interna, frente al checkpoint BF16 de referencia y frente a las cuantizaciones sin calibrar del mismo modelo (ver tabla de benchmarks).

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Multimodal Embed 1B (GGUF, esta ficha) | 1,24 B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Mistral Multimodal Embed 1B (BF16 original) | 1,24 B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Alternativas CLIP / SigLIP | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La inferencia con llama.cpp nativo y Atomic Chat no esta verificada; el unico camino validado es el loader Python incluido, que requiere dependencias muy especificas y versiones fijadas.
- El loader decodifica cada capa lineal a FP32, lo que incrementa el uso de memoria respecto al tamano del fichero GGUF.
- Q2_K degrada la calidad de recuperacion de forma significativa (75,78% frente a 82,20% en Flickr30k); no se recomienda para produccion con requisitos de precision.
- No se documenta la longitud de contexto del codificador de texto ni el listado completo de idiomas soportados; la evaluacion multilingue se limita a ejemplos puntuales.
- Riesgo de sesgo inherente a los datos de entrenamiento de Mistral AI, no documentado en la informacion disponible.
- Riesgo de falsos positivos en recuperacion cuando las descripciones son ambiguas o el contenido visual es generico; conviene umbralizar la similitud coseno.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y su codigo de inferencia original son de Mistral AI; verificar la atribucion requerida.
- El modelo no genera texto: no puede usarse para tareas generativas, razonamiento o agentes.
- La cuantizacion fue realizada por un tercero (AtomicChat) y no esta validada oficialmente por Mistral AI.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AtomicChat/Mistral-Multimodal-Embed-1B-GGUF
- Checkpoint original: https://huggingface.co/mistralai/mistral-multimodal-embed-1B/tree/4d0e936674cff0439f1727058fcf98fc15066090
- Model card original con ejemplos de imagen y video: https://huggingface.co/mistralai/mistral-multimodal-embed-1B/blob/4d0e936674cff0439f1727058fcf98fc15066090/README.md#quick-start
- Metricas de evaluacion: https://huggingface.co/AtomicChat/Mistral-Multimodal-Embed-1B-GGUF/blob/main/benchmarks/metrics.json
- Cobertura de capas de calibracion: https://huggingface.co/AtomicChat/Mistral-Multimodal-Embed-1B-GGUF/blob/main/calibration/coverage.json
- Importance matrix: https://huggingface.co/AtomicChat/Mistral-Multimodal-Embed-1B-GGUF/blob/main/calibration/imatrix.gguf
- Manifiesto SHA-256: https://huggingface.co/AtomicChat/Mistral-Multimodal-Embed-1B-GGUF/blob/main/benchmarks/manifest.json
- Dataset Flickr30k: https://huggingface.co/datasets/clip-benchmark/wds_flickr30k
- Dataset MSR-VTT: https://huggingface.co/datasets/VLM2Vec/MSR-VTT
- Licencia Apache 2.0: https://huggingface.co/AtomicChat/Mistral-Multimodal-Embed-1B-GGUF/blob/main/LICENSE
