# DylanCouzon/constella-nano

## Resumen

constella-nano es un codificador de consultas (query encoder) en ingles para busqueda semantica, desarrollado por DylanCouzon y asociado a la familia Constella de Qdrant. Su funcion es transformar consultas de usuario en vectores normalizados de 1024 dimensiones que viven en el mismo espacio vectorial que los documentos codificados por el modelo `Qdrant/stella-en-400M-v5-doc-onnx`, de modo que la similitud coseno entre ambos permita recuperar documentos relevantes.

Tecnicamente parte del backbone de `BAAI/bge-small-en-v1.5` (un transformer BERT de aproximadamente 34,5 millones de parametros) y le anade una proyeccion lineal aprendida que combina caracteristicas extraidas de las capas 12, 8 y 4 del backbone para mapearlas al espacio de 1024 dimensiones de Stella. El modelo se entrena contra embeddings de consulta congelados de `NovaSearch/stella_en_400M_v5`, lo que permite usar un codificador de consultas muy pequeno (0,3 GB de repositorio) junto a un codificador de documentos mucho mayor sin reindexar la coleccion.

Su relevancia practica radica en la asimetria del coste: la codificacion de documentos se hace una vez y puede permitirse un modelo grande, mientras que la codificacion de consultas ocurre en cada peticion y exige baja latencia. constella-nano y su hermano `constella-zero` son intercambiables en tiempo de consulta sobre el mismo indice documental. Se publica como research preview, con evaluacion limitada a seis conjuntos de datos y soporte nativo en FastEmbed disponible solo desde una rama de vista previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (backbone `BAAI/bge-small-en-v1.5`) con tres capas en derivacion (12, 8 y 4) y proyeccion lineal aprendida |
| Parametros totales | 34.540.672 segun la model card (34.392.832 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens maximos de entrada |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en ONNX en fp32; el grafo ONNX devuelve embeddings de token en fp32) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors (libreria FastEmbed) |
| Dimension de salida | 1024 (vector normalizado L2, fp32) |
| Prefijo de consulta | Ninguno |
| Pooling | Mean pooling con mascara de atencion y normalizacion L2 aplicados por FastEmbed |
| Modelo de documentos asociado | `Qdrant/stella-en-400M-v5-doc-onnx` |

## Arquitectura y entrenamiento

constella-nano es un dual encoder asimetrico: el lado de documentos lo cubre un modelo grande de 400M de parametros (`stella-en-400M-v5-doc-onnx`) y el lado de consultas lo cubre este modelo de ~34,5M. Sobre el backbone bge-small se toman las representaciones de las capas 12, 8 y 4, se combinan y se proyectan mediante una capa lineal aprendida hasta las 1024 dimensiones del espacio documental de Stella. El entrenamiento se realiza contra embeddings de consulta congelados de `NovaSearch/stella_en_400M_v5`, es decir, se destila el comportamiento del codificador de consultas de Stella en un modelo mucho mas pequeno.

El modelo no emplea prefijo de consulta (a diferencia de otros encoders BGE), trunca las entradas por la derecha a 512 tokens y aplica padding dinamico al maximo de cada lote. El grafo ONNX devuelve embeddings por token y es FastEmbed quien realiza el mean pooling con mascara de atencion y la normalizacion L2. La model card advierte explicitamente de que no se debe usar el modelo de documentos como codificador de consultas sin prompt. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de consulta en ingles para busqueda semantica y recuperacion de informacion.
- Produccion de vectores normalizados de 1024 dimensiones compatibles con similitud coseno en cualquier base de datos vectorial (Qdrant, o cualquier otra que soporte cosine similarity).
- Recuperacion asimetrica: consultas cortas codificadas por un modelo pequeno contra documentos largos codificados por un modelo grande.
- Intercambio en tiempo de consulta con `constella-zero` sobre el mismo indice documental, sin reindexar.
- Procesamiento por lotes con padding dinamico y truncado a 512 tokens.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es exclusivamente un modelo de extraccion de caracteristicas (feature-extraction).
- No es multilingue: solo ingles.

## Casos de uso

- Busqueda semantica en produccion con baja latencia: al codificar solo la consulta en cada peticion con un modelo de 34,5M de parametros, el coste por consulta es minimo frente a recodificar documentos, y la coleccion se construye una sola vez con el modelo de documentos de 400M.
- Motores de busqueda hibrida (BM25 + vectorial): los resultados de nDCG@10 frente a BM25 en los seis datasets reportados (por ejemplo 0,787 frente a 0,610 en TREC-COVID) justifican usar constella-nano como rama densa de un pipeline hibrido.
- Sistemas RAG sobre documentacion tecnica en ingles: el modelo indexa fragmentos con el encoder de documentos y codifica las preguntas del usuario con constella-nano, manteniendo la coherencia del espacio vectorial de 1024 dimensiones.
- Despliegue en entornos con recursos limitados (edge, contenedores pequenos, CPU): el repositorio ocupa 0,3 GB y el modelo puede ejecutarse en CPU con FastEmbed y ONNX Runtime, sin necesidad de GPU.
- Migracion progresiva de calidad frente a coste: al poder cambiar entre `constella-nano` y `constella-zero` cambiando solo el nombre del modelo en tiempo de consulta, se puede usar nano para consultas de alta calidad y zero para cargas masivas o de baja prioridad sobre el mismo indice.
- Clasificacion y agrupamiento de documentos por similitud: los embeddings normalizados de 1024 dimensiones sirven para deduplicacion, clustering y busqueda de vecinos mas cercanos en pipelines de analisis de corpus en ingles.
- Evaluacion comparativa de recuperadores: el modelo sirve como linea base ligera en experimentos de BEIR o en pruebas internas de calidad de recuperacion, dado su tamano reducido y su licencia MIT.

## Benchmarks y rendimiento

Resultados de recuperacion publicados en la model card (nDCG@10 con busqueda exacta). ArguAna y FiQA estan marcados porque el profesor Stella declara contacto de entrenamiento o evaluacion con esos datasets, por lo que deben interpretarse por separado de los otros cuatro.

| Sistema | NFCorpus | SCIDOCS | SciFact | TREC-COVID | ArguAna* | FiQA* |
|---|---:|---:|---:|---:|---:|---:|
| constella-nano | 0,363080 | 0,217710 | 0,721097 | 0,787116 | 0,623296 | 0,477765 |
| constella-zero | 0,3124 | 0,1677 | 0,6101 | 0,5490 | 0,5916 | 0,3728 |
| BM25 | 0,3180 | 0,1565 | 0,6791 | 0,6099 | 0,4878 | 0,2532 |
| Stella query encoder | 0,4134 | 0,2395 | 0,7796 | 0,8234 | 0,6369 | 0,5536 |

Pruebas de superioridad declaradas en la model card:

- Frente a `bge-small-en-v1.5`: supera el test predefinido de superioridad tanto en los cuatro datasets sin contacto declarado con Stella como en los seis, con diferencias medias de nDCG@10 de +0,017648 y +0,027449 respectivamente.
- Frente a LEAF asym: supera el test predefinido en los seis datasets con una diferencia media de nDCG@10 de +0,016181.

La model card indica que la evaluacion publicada se limita a estos resultados y que el benchmark completo de BEIR esta en curso. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 34,5M de parametros en fp32 el modelo ronda los 138 MB de pesos, y el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecutarse en CPU con ONNX Runtime y FastEmbed, por lo que cualquier GPU consumer (por ejemplo, RTX 4090) seria sobrada y no es el escenario objetivo.
- Cabe en GPU consumer: si, con amplio margen, aunque su diseno apunta a inferencia en CPU.
- Opciones de despliegue: FastEmbed (soporte nativo desde la rama de vista previa de Constella, con `pip install "fastembed>=0.9.0"`), ONNX Runtime; los vectores resultantes se usan con Qdrant o cualquier base de datos vectorial con similitud coseno.
- Latencia y throughput: la model card incluye una seccion de coste de codificacion de consultas (tiempo de carga, primera consulta, p50 en caliente, RSS pico) medida con batch size 1, cuatro hilos de CPU, cinco warmups y veinte consultas sinteticas de 20 palabras en tres procesos nuevos, pero los valores concretos no estan disponibles en la informacion proporcionada. Esas mediciones no incluyen la busqueda vectorial ni la latencia de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Idioma | Licencia | Notas |
|---|---|---|---|---:|---|---|
| constella-nano | ~34,5M | 512 tokens | 1024 | Ingles | MIT | Query encoder; requiere indice documental de Stella |
| constella-zero | No disponible | No disponible | 1024 | Ingles | No disponible | Query encoder mas rapido, mismo indice documental, menores puntuaciones de recuperacion |
| bge-small-en-v1.5 | ~33M | 512 tokens | 384 | Ingles | MIT | Modelo base de constella-nano; superado por nano en los seis datasets reportados |
| Stella query encoder (`NovaSearch/stella_en_400M_v5`) | ~400M | No disponible | 1024 | Ingles | No disponible | Profesor de nano; mejores nDCG@10 pero mucho mayor y mas costoso por consulta |
| LEAF asym | No disponible | No disponible | No disponible | Ingles | No disponible | Superado por nano con +0,016181 de nDCG@10 medio en seis datasets |

## Limitaciones y advertencias

- Solo soporta ingles; no es apto para consultas en castellano u otros idiomas.
- Ventana de contexto de 512 tokens con truncado por la derecha: las consultas o entradas mas largas pierden informacion.
- Estado de research preview: el soporte nativo en FastEmbed requiere la rama de vista previa de Constella, y la evaluacion publicada se limita a seis datasets; el benchmark completo de BEIR no estaba disponible en el momento de escribir la model card.
- Riesgo de sobreajuste en la evaluacion: Stella declara contacto de entrenamiento o evaluacion con ArguAna y FiQA, por lo que los resultados en esos dos datasets no son comparables directamente con los otros cuatro.
- Dependencia de un modelo de documentos concreto: los vectores solo son coherentes con documentos codificados por `Qdrant/stella-en-400M-v5-doc-onnx`; usar otro codificador de documentos invalidaria el espacio compartido.
- No debe usarse el modelo de documentos como codificador de consultas sin prompt; para consultas hay que usar constella-nano, constella-zero o la ruta con prompt de Stella.
- Al ser un modelo de extraccion de caracteristicas, no genera texto ni razona: no sirve para tareas generativas, agentes, tool calling ni respuesta a preguntas sin un componente adicional.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las licencias de los modelos base y del modelo de documentos asociado antes de un despliegue en produccion.
- No hay datos publicados sobre sesgos del modelo ni sobre su comportamiento fuera de los dominios de recuperacion evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DylanCouzon/constella-nano
- Modelo de documentos asociado: https://huggingface.co/Qdrant/stella-en-400M-v5-doc-onnx
- Query encoder alternativo: https://huggingface.co/Qdrant/constella-zero
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Profesor de embeddings de consulta: https://huggingface.co/NovaSearch/stella_en_400M_v5
- Banner del modelo: https://huggingface.co/Qdrant/constella-nano/resolve/main/assets/banner.png
