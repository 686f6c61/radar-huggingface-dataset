# claaat/granite-embedding-97m-multilingual-r2-onnx-int8

## Resumen

Granite Embedding 97M Multilingual r2 es un modelo de embeddings de texto desarrollado por IBM, disenado para convertir textos en vectores densos de 384 dimensiones que capturan su significado semantico. La version aqui documentada es una cuantizacion a int8 en formato ONNX publicada por el usuario claaat, pensada para ejecucion en CPU sin necesidad de GPU, lo que reduces el tamano del repositorio a 105 MB frente a los 390 MB del fichero ONNX completo.

El modelo base emplea una arquitectura modernbert (un transformer encoder actualizado) con aproximadamente 97 millones de parametros y una ventana de contexto de 1.024 tokens. Soporta 18 idiomas, entre ellos espanol, ingles, aleman, frances, chino, arabe, hindi, japones y coreano, y se orienta a tareas de busqueda semantica, recuperacion para RAG (retrieval-augmented generation) y similitud entre oraciones.

Su relevancia actual radica en que ofrece una opcion ligera y multilingue para indexacion vectorial en entornos sin GPU: se integra con Sentence Transformers, FastEmbed, LangChain, LlamaIndex y transformers.js, y segun el autor conserva el 99% de la calidad de busqueda del modelo original frente al 91% de otras cuantizaciones int8 probadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 97 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | int8 (ONNX) |
| Dimensiones del embedding | 384 |
| Idiomas soportados | 18: ar, bn, de, en, es, fa, fi, fr, hi, id, ja, ko, ru, sw, te, th, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX cuantizado (model_quantized.onnx), transformers.js, tokenizer.json |
| Tamano del repositorio | 0,1 GB (105 MB) |
| Modelo base | ibm-granite/granite-embedding-97m-multilingual-r2 |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo original de IBM, un transformer encoder con mejoras respecto a BERT clasico en eficiencia y longitud de contexto. Produce embeddings de 384 dimensiones mediante pooling sobre el primer token (CLS) seguido de normalizacion L2, tal como se aprecia en los ejemplos de inferencia con onnxruntime.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de datos paralelos multilingues o tecnicas de destilacion) no se especifican en la informacion disponible. La version publicada por claaat es una cuantizacion post-entrenamiento a int8 del fichero ONNX, que el autor indica que retiene el 99% de la calidad de busqueda original, frente al 91% de otras dos cuantizaciones int8 que probo.

## Capacidades

- Generacion de embeddings de texto de 384 dimensiones para busqueda semantica y similitud entre oraciones.
- Recuperacion de documentos para pipelines RAG (retrieval-augmented generation).
- Multilingue: 18 idiomas, incluidos espanol, ingles, chino, arabe, hindi, japones, coreano, aleman, frances, bengali, persa, finlandes, indonesio, ruso, suajili, tamil, tailandes y yoruba.
- Ejecucion en CPU sin GPU mediante ONNX Runtime, con el fichero cuantizado de 105 MB.
- Inferencia en Python (Sentence Transformers, FastEmbed, LangChain, LlamaIndex, onnxruntime puro) y en JavaScript (transformers.js).
- No requiere codigo remoto ni prefijos especiales antes del texto.
- No es un modelo generativo: no produce texto, solo vectores. No dispone de tool calling, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Busqueda semantica en produccion sin GPU: indexar documentos con el modelo en un servidor CPU y consultar por significado sin depender de infraestructura GPU, gracias al fichero int8 de 105 MB.
- RAG en aplicaciones empresariales multilingues: generar embeddings de 384 dimensiones para trocear y recuperar fragmentos de documentacion en espanol, ingles y otros 16 idiomas en pipelines de LengChain o LlamaIndex.
- Busqueda en aplicaciones web en el navegador: usar la exportacion transformers.js para ejecutar la busqueda semantica en cliente sin enviar datos a servidores externos.
- Clasificacion y agrupacion de tickets de soporte: calcular embeddings de tickets y agruparlos por similitud para enrutar incidencias a los equipos adecuados.
- Deduplicacion de contenido: comparar embeddings de articulos o entradas de base de conocimiento para detectar duplicados o contenido near-duplicate.
- Recomendacion por similitud: calcular la similitud coseno entre consultas y catalogo de articulos para recomendaciones basadas en contenido textual.
- Filtro de spam o moderacion en tiempo real: comparar mensajes contra embeddings de ejemplos etiquetados en entornos con CPU limitada.
- Recuperacion en aplicaciones de bajo consumo: desplegar en Raspberry Pi, contenedores pequenos o funciones serverless donde una GPU no es viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara que la cuantizacion int8 conserva el 99% de la calidad de busqueda del modelo original frente al 91% de otras dos cuantizaciones int8 probadas, pero no se proporcionan metricas numericas (MTEB, recall, nDCG) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo corre en CPU con ONNX Runtime.
- Memoria RAM estimada: unos 105 MB para los pesos int8 mas el overhead de ONNX Runtime y el tokenizador; entorno de 0,5-1 GB recomendado para lotes de inferencia.
- GPU: no requiere GPU; puede ejecutarse en cualquier CPU x86 o ARM con ONNX Runtime.
- Cabe en cualquier consumer GPU sin problema, pero su diseno es para CPU.
- Opciones de despliegue: ONNX Runtime (Python), transformers.js (JavaScript), Sentence Transformers con backend ONNX, FastEmbed, LangChain (HuggingFaceEmbeddings), LlamaIndex (HuggingFaceEmbedding).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claaat/granite-embedding-97m-multilingual-r2-onnx-int8 | 97M | 1.024 tokens | 384 | Apache 2.0 | Hugging Face (ONNX int8, 105 MB) |
| ibm-granite/granite-embedding-97m-multilingual-r2 | 97M | 1.024 tokens | 384 | Apache 2.0 | Hugging Face (modelo original ONNX 390 MB) |
| Otras cuantizaciones int8 mencionadas por el autor | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite comparar con otros modelos de embeddings multilingues (por ejemplo, modelos de la familia e5 o BGE) con datos concretos de rendimiento.

## Limitaciones y advertencias

- El modelo es solo un encoder de embeddings: no genera texto ni responde preguntas; debe combinarse con un generador o un sistema de recuperacion.
- Ventana de contexto limitada a 1.024 tokens: los documentos mas largos deben trocearse, lo que puede fragmentar el contexto semantico.
- Riesgo de alucinacion no aplica a generacion, pero la recuperacion puede fallar ante textos fuera de dominio o con vocabulario muy tecnico no cubierto en entrenamiento.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo multilingue entrenado con datos web, pueden existir sesgos de idioma y cultura.
- El ejemplo de similitud del autor muestra una diferencia de puntuacion considerable (0,971 frente a 0,78 y 0,737) que no debe interpretarse como calibracion universal entre dominios.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos de licencia; no se indican restricciones adicionales en la informacion disponible.
- Compatibilidad: Sentence Transformers 5.x y transformers menor que 4.58 según la model card; con Sentence Transformers 6 el backend ONNX no instala junto con su parte ONNX (a fecha de diciembre de 2026).
- Dependencia de ONNX Runtime: en produccion conviene fijar `ORT_DISABLE_TELEMETRY=1` si no se quiere recoger telemetria.

## Enlaces

- Hugging Face: https://huggingface.co/claaat/granite-embedding-97m-multilingual-r2-onnx-int8
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Paper referenciado en tags: arxiv:2605.13521 (no disponible enlace directo en la informacion proporcionada)
