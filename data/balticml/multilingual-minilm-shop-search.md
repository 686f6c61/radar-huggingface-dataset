# balticml/multilingual-minilm-shop-search

## Resumen
`multilingual-minilm-shop-search` es un modelo de embeddings de frases desarrollado por balticml, orientado a busqueda semantica en comercio electronico. Parte de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` y se ha afinado con un catalogo de 3.529 productos de un mayorista de regalos del Reino Unido, generando consultas sinteticas multilingues con un LLM local (gpt-oss-20b). El modelo convierte consultas de comprador y nombres de producto en vectores unitarios de 384 dimensiones cuyo producto escalar mide la relevancia.

Su interes practico reside en la exportacion a ONNX con pooling por media y normalizacion integrados en el grafo, cuantizacion int8 solo de pesos (46,7 MB) y un tokenizador podado a 63.536 piezas de los alfabetos latino, griego y cirilico (2,5 MB). Es ejecutable directamente en navegador mediante transformers.js y funciona sin prefijos de tarea: consultas y nombres se introducen tal cual. El modelo se emplea en la demo publica de balticml.eu y en el buscador de preguntas sobre su propio sitio web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM-L12, 12 capas) derivado de `paraphrase-multilingual-MiniLM-L12-v2` |
| Parametros totales | no disponible (pesos int8 de 46,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (adaptado a nombres de producto y consultas cortas) |
| Tipos de cuantizacion | int8 solo de pesos (weight-only) |
| Idiomas soportados | ingles (en), polaco (pl), aleman (de), frances (fr), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (libreria transformers.js) |

## Arquitectura y entrenamiento
El modelo conserva la arquitectura del encoder MiniLM-L12 de `paraphrase-multilingual-MiniLM-L12-v2` y anade pooling por media y normalizacion L2 dentro del grafo ONNX. La salida `sentence_embedding` es un vector unitario de 384 valores, de modo que el producto escalar entre la consulta y el nombre de producto equivale a la similitud coseno. El tokenizador se ha podado a 63.536 piezas restringidas a los scripts latino, griego y cirilico; los caracteres fuera de esos alfabetos caen a tokens desconocidos.

El entrenamiento se realizo sin registros de busqueda reales. Un LLM local (gpt-oss-20b) genero siete consultas por cada producto del catalogo a partir de su nombre: reformulaciones, uso previsto, ocasion adecuada y una version en cada uno de los idiomas polaco, aleman, frances y espanol. Se conservaron 24.280 consultas tras descartar las que copiaban literalmente el nombre. Ademas se generaron 699 preguntas sobre 88 pasajes de balticml.eu, que se incorporaron al entrenamiento con un peso de cuatro repeticiones, permitiendo que el mismo modelo responda preguntas sobre el sitio. El procedimiento fue contrastivo con negativos en lote (in-batch negatives); la ejecucion y la epoca final (4 de 12) se seleccionaron sobre las consultas de una decima parte de los nombres y pasajes reservados. El catalogo procede de UCI Online Retail II (licencia CC BY 4.0).

## Capacidades
- Generacion de embeddings de frases de 384 dimensiones normalizados a norma unitaria para similitud coseno.
- Busqueda semantica de producto a partir de consultas en lenguaje natural y nombres de producto.
- Acepta consultas y nombres sin prefijos ni plantillas de instruccion.
- Multilinguee en ingles, polaco, aleman, frances y espanol con el mismo espacio vectorial.
- Respuesta a preguntas sobre el contenido de balticml.eu (recuperacion de pasajes; en las 32 preguntas reservadas, un pasaje relevante entre los tres primeros en 25 casos).
- Ejecucion en navegador via transformers.js sobre ONNX int8.
- Extraccion de caracteristicas generica (pipeline `feature-extraction`).
- No dispone de generacion de texto, tool calling, capacidades de agente ni vision: es exclusivamente un encoder de embeddings.

## Casos de uso
- Busqueda semantica en tienda online multilingue: indexar los 3.529 nombres de producto como vectores de 384 dimensiones e interrogar el indice con consultas en cualquiera de los cinco idiomas, usando similitud coseno en lugar de coincidencia exacta de palabras clave.
- Sustitucion de BM25 en catalogo de comercio electronico: segun los resultados del autor, BM25 sobre nombres de producto obtiene hit@10 de 7,5 en polaco frente a 90,0 del modelo, por lo que la mejora en idiomas no ingleses es sustancial.
- Buscador embebido en navegador sin backend: el modelo int8 de 46,7 MB y el tokenizador de 2,5 MB permiten ejecutar la inferencia en el cliente con transformers.js, evitando enviar consultas a un servidor.
- Recuperacion de pasajes para un asistente de preguntas sobre documentacion (RAG ligero): las 699 preguntas generadas sobre 88 pasajes del sitio permiten reutilizarlo para recuperar fragmentos relevantes antes de la respuesta generada.
- Recomendacion por similitud de producto: calcular vecinos mas cercanos entre nombres de producto para mostrar articulos relacionados, con la misma infraestructura de embeddings.
- Normalizacion y agrupacion de catalogos: detectar duplicados o variantes de producto entre idiomas comparando vectores normalizados.
- Reclasificacion de consultas de usuario: mapear consultas libres a categorias de producto definidas previamente mediante similitud vectorial.

## Benchmarks y rendimiento
Hit@10 sobre 80 consultas juzgadas a mano, cada una en cinco idiomas (proporcion de consultas con al menos un producto relevante entre los diez primeros):

| Modelo | en | pl | de | fr | es |
|---|---|---|---|---|---|
| Este modelo (exportacion int8, como se ejecuta en navegador) | 97,5 | 90,0 | 83,8 | 88,8 | 86,2 |
| `paraphrase-multilingual-MiniLM-L12-v2` publicacion original (PyTorch) | 88,8 | 76,2 | 72,5 | 76,2 | 71,2 |
| Busqueda por palabras clave (BM25 sobre nombres de producto) | 81,2 | 7,5 | 3,8 | 21,2 | 10,0 |

El autor advierte de que las consultas de prueba y sus juicios provienen de la misma persona que redacto el prompt de las consultas de entrenamiento, por lo que estas cifras constituyen cotas superiores. La precision y las tablas desglosadas por tipo de consulta estan en el README del repositorio.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB para inferencia; los pesos int8 ocupan 46,7 MB y el tokenizador 2,5 MB.
- GPU recomendadas: ninguna especifica; el modelo esta pensado para CPU y para ejecucion en navegador. Funciona en cualquier GPU consumer (RTX 3050, RTX 4060, RTX 4090) y en GPU de servidor (A100, H100) sin aprovechar su capacidad.
- Cabe en cualquier GPU consumer, asi como en dispositivos moviles y en entornos sin GPU.
- Opciones de despliegue: transformers.js (via ONNX Runtime Web), ONNX Runtime en servidor, y como encoder dentro de pipelines de recuperacion desde Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| `balticml/multilingual-minilm-shop-search` | no disponible (46,7 MB int8) | no disponible | Apache 2.0 | ONNX, transformers.js | Afinado a un catalogo de 3.529 productos; hit@10 de 97,5 en ingles y 90,0 en polaco en el conjunto del autor |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | ~118 M (L12 MiniLM) | 128 tokens (en la practica: frases cortas) | Apache 2.0 | PyTorch, ONNX | Modelo base; hit@10 de 88,8 en ingles y 76,2 en polaco en el mismo conjunto |
| BM25 sobre nombres de producto | no aplica (indice invertido) | no aplica | — | biblioteca de recuperacion clasica | hit@10 de 81,2 en ingles y 7,5 en polaco |

## Limitaciones y advertencias
- Ajustado a un unico catalogo de nombres de producto cortos en ingles: para otra tienda es un punto de partida, no un modelo acabado, segun el propio autor.
- Solo se han medido cinco idiomas; el tokenizador ha eliminado el vocabulario fuera de los scripts latino, griego y cirilico y esas entradas caen a tokens desconocidos.
- Las cifras de hit@10 son cotas superiores: las consultas de evaluacion y sus juicios provienen de la misma persona que redacto el prompt de generacion de las consultas de entrenamiento.
- El entrenamiento utiliza consultas sinteticas generadas por un LLM, con sesgos y errores propios de ese proceso; no hay registros de busqueda reales.
- No es un modelo generativo: puede alucinar solo en el sentido de devolver productos poco relevantes al ordenar por similitud, no de generar texto.
- No requiere atribucion adicional de licencia (Apache 2.0) para uso comercial, pero el catalogo de origen (UCI Online Retail II) tiene licencia CC BY 4.0, lo que conviene revisar si se redistribuyen derivados.
- La longitud de contexto no esta documentada; asigne fragmentos cortos (nombres de producto, consultas y pasajes breves).
- El modelo tiene 12 descargas y 0 likes en Hugging Face: no existe validacion independiente por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/balticml/multilingual-minilm-shop-search
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Demo de busqueda semantica: https://balticml.eu/demos/semantic-search/
- Repositorio con codigo, datos y benchmark: https://github.com/balticml/semantic-search
- Dataset UCI Online Retail II: no disponible (referenciado en la model card sin URL)
