# LeonardoP/e5-small-ptbr-qa

## Resumen

e5-small-ptbr-qa es un modelo de embeddings de frases (sentence-transformers) derivado de intfloat/multilingual-e5-small, afinado por el usuario LeonardoP para recuperacion de respuestas a preguntas en portugues de Brasil. Su proposito es ordenar pasajes candidatos en pipelines de RAG, FAQ y atencion al cliente con la velocidad de un modelo small (41,2 millones de parametros) pero con un vocabulario reducido especificamente al portugues.

La version 1.1 reduce el repositorio a unos 82 MB (frente a los 470 MB de la version 1.0) recortando el vocabulario de 250.002 a 50.996 piezas y almacenando los pesos en media precision. El modelo mantiene 384 dimensiones de embedding y una longitud maxima de 512 tokens, y se distribuye bajo licencia MIT.

Su relevancia actual radica en que ofrece una alternativa ligera y economicamente eficiente para RAG en portugues, con mejoras medibles en dominios conversacionales (FAQ, atencion al cliente) respecto al modelo base, aunque sin ganancias en colecciones traducidas del ingles como mMARCO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base de multilingual-e5-small) |
| Parametros totales | 41.222.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | pesos en media precision (fp16/bf16); compatible con cuantizacion posterior via librerias estandar |
| Idiomas soportados | portugues (pt); en v1.1 el vocabulario esta recortado al portugues |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimensiones de embedding | 384 |
| Tamano del repositorio | 0,6 GB (descarga v1.1: ~82 MB) |
| Libreria | sentence-transformers |
| Modelo base | intfloat/multilingual-e5-small |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 41,2 millones de parametros heredado de multilingual-e5-small, con embeddings de 384 dimensiones y ventana de 512 tokens. Se entrena con 60.000 pares pregunta-respuesta extraidos de la parte en portugues del dataset MQA (paginas de FAQ y question answering comunitario). Para cada pregunta se anaden siete respuestas adicionales recuperadas por similitud con e5-small, y bge-reranker-v2-m3 puntua las ocho candidatas. El modelo aprende a reproducir ese orden mediante divergencia KL y a discriminar respuestas dentro de un batch mediante entropia cruzada, durante dos epocas con batches de 32 preguntas (~75 minutos en una RTX 3060).

La innovacion principal de la version 1.1 es el recorte de vocabulario: se conservan 50.996 de las 250.002 piezas (las que aparecen en respuestas web en portugues y Wikipedia) y se almacenan los pesos en media precision, manteniendo el calculo en precision completa. Esto reduce el tamano de 470 MB a 82 MB sin degradacion apreciable (nDCG@10 medio en desarrollo: 0,6333 en v1.0 frente a 0,6336 en v1.1). El autor indica que el modelo se creo con Claude Code.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion (retrieval).
- Soporte de prefijos `query: ` y `passage: ` mediante `encode_query` y `encode_document` de sentence-transformers; en otras librerias deben anadirse manualmente, promediar los vectores de tokens y normalizar.
- Recuperacion orientada a RAG, FAQ y bases de conocimiento en portugues.
- Optimizado para preguntas formuladas con palabras propias del usuario (lenguaje conversacional).
- Capacidad de combinarse con busqueda por palabras clave (BM25 en portugues, p. ej. brseek) para dominios legales, fiscales o con terminos exactos.
- Solo portugues: en v1.1 la mayoria de palabras de otros idiomas y todos los demas alfabetos se fragmentan en piezas pequenas o desconocidas.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento; es un modelo puramente de embeddings.

## Casos de uso

- Atencion al cliente automatizada: indexar pasajes de ~200 palabras de la base de conocimiento y recuperar la respuesta mas relevante para cada consulta del usuario, puntuando cada documento por su mejor pasaje. El modelo rinde especialmente bien en este escenario por su entrenamiento con datos de FAQ conversacional.
- RAG sobre documentacion interna: generar embeddings de manuales y politicas en portugues y usar el modelo como recuperador inicial antes de pasar los candidatos a un LLM generador. Su tamano de 82 MB permite desplegarlo en cualquier servidor.
- Busqueda en FAQs corporativas: sustituir e5-small por este modelo para mejorar el nDCG@10 en colecciones de preguntas frecuentes (0,882 frente a 0,798 en WebFAQ portugues).
- Recuperacion en ambito legal o fiscal: combinar el modelo con busqueda por palabras clave (BM25) para consultas con terminologia exacta, donde la combinacion mejora el nDCG@10 (0,665 en decisiones del Tribunal de Cuentas frente a 0,624 del modelo solo).
- Sistemas de soporte medico en portugues: recuperar pasajes relevantes de guias y protocolos para preguntas de pacientes (nDCG@10 de 0,687 en la coleccion de desarrollo medica frente a 0,492 de e5-small).
- Motores de busqueda semantica ligeros: desplegar en entornos con recursos limitados (contenedores, edge) gracias a los 41,2 millones de parametros y 82 MB de descarga, usando text-embeddings-inference o sentence-transformers.
- Deduplicacion y agrupacion de preguntas: calcular embeddings de consultas recibidas para detectar duplicados o agrupar temas en un centro de ayuda.

## Benchmarks y rendimiento

Resultados en nDCG@10 (mayor es mejor), medidos con pasajes de ~200 palabras y puntuacion por mejor pasaje. "+ keywords" anade la puntuacion de brseek (BM25 para portugues).

**Conjunto de test final (1.000 preguntas cada uno, pesos congelados):**

| Coleccion | e5-small | e5-small-ptbr-qa | e5-small + keywords | e5-small-ptbr-qa + keywords |
|---|---|---|---|---|
| WebFAQ portugues (30.000 respuestas) | 0,798 | **0,882** | 0,820 | 0,853 |
| mMARCO portugues (51.023 pasajes) | **0,857** | 0,856 | 0,811 | 0,836 |

**Colecciones de desarrollo (numeros optimistas, usadas para elegir el entrenamiento):**

| Coleccion | e5-small | e5-small-ptbr-qa | e5-small + keywords | e5-small-ptbr-qa + keywords |
|---|---|---|---|---|
| FAQ del Banco Central | 0,587 | **0,660** | 0,601 | 0,631 |
| Preguntas medicas | 0,492 | **0,687** | 0,640 | 0,684 |
| Decisiones del Tribunal de Cuentas | 0,491 | 0,624 | 0,618 | **0,665** |
| Preguntas fiscales | 0,330 | 0,377 | **0,450** | 0,444 |
| FAQ universitaria (FaQuAD) | 0,827 | 0,818 | **0,927** | 0,925 |

**Comparativa de versiones (nDCG@10, modelo solo):**

| Metrica | v1.0 (470 MB) | v1.1 (82 MB) |
|---|---|---|
| Media de cinco colecciones de desarrollo | 0,6333 | 0,6336 |
| WebFAQ portugues | 0,8824 | 0,8824 |
| mMARCO portugues | 0,8559 | 0,8555 |

## Requisitos de hardware

- Inferencia en CPU es viable: 41,2 millones de parametros y ~82 MB de pesos permiten ejecutar el modelo en portatiles sin GPU.
- VRAM estimada en GPU: menos de 1 GB para inferencia con batches moderados en fp16/bf16.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4090, GTX 1660, etc. El autor lo entreno en una RTX 3060.
- GPU de datacenter (A100, H100) solo justificadas para indexacion masiva a gran escala.
- Opciones de despliegue: sentence-transformers (referencia), text-embeddings-inference (el repo es compatible con endpoints), y cualquier runtime que cargue safetensors (ONNX, etc.).
- Latencia y throughput: no se han publicado mediciones explicitas; el autor indica que el entrenamiento (dos epocas sobre 60.000 preguntas) tardo ~75 minutos en una RTX 3060, lo que da una idea del coste de computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Rendimiento (nDCG@10, WebFAQ pt) | Licencia | Tamano de descarga |
|---|---|---|---|---|---|---|
| e5-small-ptbr-qa | 41,2 M | 512 tokens | 384 | 0,882 | MIT | ~82 MB (v1.1) |
| intfloat/multilingual-e5-small | 41,2 M | 512 tokens | 384 | 0,798 | MIT | ~470 MB |
| e5-small-ptbr-qa v1.0 | 41,2 M | 512 tokens | 384 | 0,882 | MIT | ~470 MB |
| bge-reranker-v2-m3 (usado como profesor) | no disponible | no disponible | no disponible | no disponible (es reranker, no embedding) | Apache 2.0 | no disponible |

El modelo no se ha comparado con modelos de embedding mas grandes segun la documentacion disponible. Frente a e5-small, la mejora se concentra en WebFAQ portugues (+0,084 nDCG@10) y en colecciones de desarrollo conversacionales, mientras que en mMARCO el rendimiento es practicamente identico.

## Limitaciones y advertencias

- Solo portugues: en v1.1 la mayoria de palabras de otros idiomas y todos los demas alfabetos se fragmentan en piezas pequenas o desconocidas.
- No mezclar vectores de v1.0 y v1.1 en el mismo indice: los textos con piezas raras o extranjeras se dividen de forma distinta. Para usar la version antigua, cargar con `revision="v1.0"`.
- Al cambiar de e5-small a este modelo hay que regenerar los embeddings de todos los documentos.
- Debilidad frente a pasajes parecidos: en 31 preguntas informales disenadas con un pasaje incorrecto que repite las palabras del usuario, el modelo eligio el pasaje correcto solo en 3 casos (e5-small en 2, e5-base en 3).
- Sin ganancia en mMARCO (traducido del ingles): si los datos se parecen a busqueda web traducida, no hay motivo para cambiar.
- WebFAQ favorece al modelo porque se parece al estilo de los datos de entrenamiento.
- Anadir palabras clave no siempre mejora: ayuda en leyes, impuestos y terminos exactos, pero perjudica en ambas colecciones finales.
- Un reranker sobre los primeros resultados sigue siendo mas preciso, aunque mas lento.
- No comparado con modelos de embedding mas grandes.
- Riesgo de alucinacion no aplica directamente (es un modelo de embeddings, no generativo), pero la recuperacion puede devolver pasajes incorrectos ante preguntas ambiguas o pasajes con solapamiento lexico.
- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible.
- Licencia MIT: permite uso comercial sin restricciones relevantes; el modelo base tambien es MIT y el profesor Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonardoP/e5-small-ptbr-qa
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de entrenamiento (MQA): https://huggingface.co/datasets/clips/mqa
- Reranker profesor: https://huggingface.co/BAAI/bge-reranker-v2-m3
- BM25 para portugues (brseek): https://github.com/LeonardoPizzoquero/brseek
- Paper del modelo base (Multilingual E5 Text Embeddings): https://arxiv.org/abs/2402.05672
