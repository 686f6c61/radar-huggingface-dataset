# claaat/USER2-small-onnx-int8

## Resumen
USER2-small-onnx-int8 es una version cuantizada a int8 en formato ONNX del modelo de embeddings deepvk/USER2-small, publicado por el usuario claaat. Convierte textos en vectores de 384 dimensiones para busqueda semantica, recuperacion de informacion y generacion aumentada por recuperacion (RAG) en ruso. Su objetivo es permitir la inferencia en CPU sin GPU, reduciendo el peso del modelo de 138 MB a 41 MB (3,4 veces menos) con una perdida minima de calidad: segun la model card, conserva el 99,7 % y el 99,9 % de la calidad de recuperacion del original en dos pruebas en ruso.

El modelo se apoya en la arquitectura ModernBERT, aunque la informacion disponible no detalla el numero de capas, la dimension oculta ni el numero de cabezas. La ficha oficial tampoco indica los parametros totales. Con un contexto de 512 tokens (el ejemplo de uso aplica truncamiento a 512), esta pensado para indexar fragmentos de documentos y consultas cortas en entornos de produccion con recursos limitados. Su licencia Apache 2.0 y la compatibilidad con Sentence Transformers, FastEmbed, LangChain y transformers.js lo hacen directamente desplegable en servicios de recuperacion en Python o JavaScript, sin codigo remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder; detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncamiento aplicado en el ejemplo de uso) |
| Tipos de cuantizacion | int8 (ONNX quantized) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_quantized.onnx, archivo de 41 MB) |
| Dimension del embedding | 384 |
| Pooling | media de tokens con normalizacion L2 |
| Tamano en disco | 41 MB (original en 138 MB) |
| Prefijos de tarea | `search_query: ` y `search_document: ` |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento
Se trata de un encoder tipo ModernBERT (clasificado en las etiquetas del repositorio como modernbert) orientado a extraccion de caracteristicas y similitud de frases. El modelo original deepvk/USER2-small fue desarrollado por deepvk y esta pensado para representaciones semanticas en ruso. La version aqui descrita no ha sido reentrenada: claaat genero el archivo ONNX a partir de los pesos de los autores y aplico cuantizacion int8, manteniendo la licencia Apache 2.0.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni detalles de RLHF/DPO. Como innovacion practica destaca la optimizacion para CPU: segun el autor, el modelo es entre 1,1 y 1,2 veces mas rapido que el archivo ONNX completo en un solo CPU con 12 hilos, y entre 1,3 y 1,6 veces mas rapido con 4 nucleos. Se menciona tambien una comparativa con la cuantizacion int8 de onnx-community (35 MB), que en la primera prueba del autor conservo solo entre el 97,1 % y el 98,3 % de la calidad.

## Capacidades
- Generacion de embeddings de 384 dimensiones para similitud de frases y busqueda semantica.
- Recuperacion de documentos y consultas con prefijos de tarea obligatorios (`search_query:` y `search_document:`).
- Busqueda por significado en textos en ruso.
- Soporte para pipelines RAG (generacion aumentada por recuperacion).
- Ejecucion en CPU sin GPU mediante ONNX Runtime, con una implementacion sin PyTorch (onnxruntime, tokenizers, huggingface_hub y numpy).
- Compatibilidad con Sentence Transformers 5.x con backend ONNX, FastEmbed, LangChain y transformers.js (dtype "q8").
- Pooling de media con normalizacion L2 integrado en el flujo de uso.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso
- Busqueda semantica en catalogo de documentos en ruso: indexar fragmentos con el prefijo `search_document:` y consultar con `search_query:`; los vectores de 384 dimensiones pueden almacenarse en un indice vectorial y resolverse en CPU sin GPU.
- RAG para chatbots de atencion al cliente: recuperar los pasajes mas similares a la pregunta del usuario antes de pasarlos a un modelo generador; los 512 tokens de contexto por fragmento encajan con troceado estandar de manuales y FAQs.
- Deduplicacion y agrupacion de tickets de soporte: calcular similitud entre consultas para agrupar incidencias repetidas o detectar duplicados en bases de conocimiento.
- Recomendacion de contenido similar: comparar embeddings de articulos, noticias o descripciones de producto para sugerir elementos relacionados en ruso.
- Clasificacion por vecino mas cercano: usar los embeddings como entrada para un clasificador ligero (k-NN o regresion logistica) en moderacion o etiquetado de textos.
- Procesamiento en el navegador: integrar el modelo con transformers.js en una aplicacion web en JavaScript para busqueda local sin servidor, al ser un ONNX int8 de 41 MB.
- Modulo de recuperacion en servicios sin GPU: despliegue en contenedores CPU con FastEmbed o ONNX Runtime, reduciendo coste de infraestructura frente a un modelo en GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible. Los unicos datos de rendimiento son los aportados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Retencion de calidad (prueba rusa 1) | 99,7 % frente al original |
| Retencion de calidad (prueba rusa 2) | 99,9 % frente al original |
| Velocidad frente a ONNX completo (1 CPU, 12 hilos) | 1,1 a 1,2 veces mas rapido |
| Velocidad frente a ONNX completo (4 nucleos) | 1,3 a 1,6 veces mas rapido |
| Tamano frente al original | 3,4 veces menor (41 MB frente a 138 MB) |
| Comparativa con int8 de onnx-community (35 MB) | 97,1 % a 98,3 % de calidad en la primera prueba del autor |

Ejemplo de puntuaciones de similitud del propio autor (consulta "Como devolver una compra?" frente a tres textos en ruso): 0,831 para el texto sobre devoluciones en 30 dias, 0,643 para horarios de soporte y 0,584 para un texto no relacionado sobre pandas.

## Requisitos de hardware
- VRAM estimada: no aplica; el modelo esta disenado para ejecucion en CPU con ONNX Runtime (archivo int8 de 41 MB).
- GPU recomendadas: no son necesarias; cualquier GPU compatible con ONNX Runtime serviria, pero no se documenta soporte ni rendimiento en GPU.
- Consumer GPU: no procede; el caso de uso objetivo es CPU. Cabe en cualquier maquina, incluso en el navegador mediante transformers.js.
- Opciones de despliegue: Sentence Transformers 5.x con `backend="onnx"`, FastEmbed, LangChain (HuggingFaceEmbeddings con backend ONNX), ONNX Runtime puro con tokenizers y numpy, y transformers.js con `dtype: "q8"`.
- Latencia y throughput: no se publican valores absolutos; solo ratios relativos (1,1 a 1,6 veces mas rapido que el ONNX completo segun nucleos e hilos).
- Nota de compatibilidad: la model card indica que Sentence Transformers 6 no instala junto con su parte ONNX (diciembre de 2026) y recomienda la version 5.7 a 6 con transformers anterior a 4.58, o bien FastEmbed o el ejemplo en Python puro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| claaat/USER2-small-onnx-int8 | no disponible | 512 tokens | 384 | ONNX int8 (41 MB) | Apache 2.0 | Cuantizado para CPU, ruso |
| deepvk/USER2-small (original) | no disponible | no disponible | 384 | safetensors/transformers | Apache 2.0 | Modelo base, 138 MB |
| onnx-community (int8, referenciado) | no disponible | no disponible | no disponible | ONNX int8 (35 MB) | no disponible | 97,1 % a 98,3 % de calidad segun la prueba del autor |

No se dispone de datos de benchmarks comparativos con otros modelos de embeddings en ruso (por ejemplo, familia ruBERT o e5) en la informacion proporcionada.

## Limitaciones y advertencias
- Solo soporta ruso; el rendimiento en otros idiomas no esta documentado.
- Es un modelo de embeddings, no generativo: no produce texto ni responde preguntas directamente.
- Requiere usar los prefijos `search_query:` y `search_document:`; omitirlos degrada la recuperacion segun advierte la model card.
- Contexto limitado a 512 tokens: los documentos largos deben trocearse antes de indexar.
- La cuantizacion int8 introduce una perdida de calidad pequena pero medible (99,7 % y 99,9 % de retencion en las pruebas del autor); en dominios muy especificos conviene validar la recuperacion.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica al ser un encoder), pero al ser un modelo entrenado en ruso puede reflejar sesgos del corpus original, cuyo contenido no se detalla.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion es un tercero (claaat) y no se ofrece garantia de soporte.
- El repositorio muestra 0 descargas y 0 likes en la informacion disponible, por lo que no hay validacion externa de la comunidad.
- La model card advierte de una incompatibilidad de instalacion entre Sentence Transformers 6 y su componente ONNX (a diciembre de 2026).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/claaat/USER2-small-onnx-int8
- Modelo base: https://huggingface.co/deepvk/USER2-small
- Libreria Sentence Transformers: https://www.sentence-transformers.net
- Libreria FastEmbed: https://github.com/qdrant/fastembed
- Libreria LangChain HuggingFace: https://python.langchain.com/docs/integrations/text_embedding/huggingfacehub
- transformers.js: https://huggingface.co/docs/transformers.js
- ONNX Runtime: https://onnxruntime.ai
