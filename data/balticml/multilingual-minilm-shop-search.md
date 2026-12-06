# balticml/multilingual-minilm-shop-search

## Resumen

multilingual-minilm-shop-search es un modelo de embeddings de frases desarrollado por balticml, un proyecto que publica demos y recursos de aprendizaje automatico. Parte de sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 y se ha afinado para una tarea concreta: medir la similitud entre la consulta de un comprador y el nombre de un producto de un catalogo de comercio electronico. El resultado es un vector unitario de 384 dimensiones cuyo producto escalar indica la calidad del emparejamiento.

El modelo resuelve el problema de la busqueda semantica multilingue en tiendas: en lugar de depender de coincidencias exactas de palabras (BM25), codifica consultas y productos en un espacio comun para lenguas como ingles, polaco, aleman, frances y espanol. Se ha entrenado con 24.280 consultas sinteticas generadas por un LLM local (gpt-oss-20b) a partir de los nombres de 3.529 productos de un mayorista de regalos del Reino Unido.

Su relevancia practica esta en el formato: se distribuye como ONNX con cuantizacion int8 de solo pesos (46,7 MB) y tokenizador podado a 63.536 piezas, pensado para ejecutarse en el navegador mediante transformers.js. Incluye el mean pooling y la normalizacion dentro del grafo, de modo que la salida `sentence_embedding` ya es un vector unitario listo para usar. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM-L12, 12 capas) con mean pooling y normalizacion integrados en el grafo ONNX |
| Parametros totales | no disponible (modelo base MiniLM-L12; export int8 de 46,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 solo pesos (weight-only int8) |
| Idiomas soportados | en, pl, de, fr, es (tokenizador limitado a escrituras latina, griega y cirilica) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (export para transformers.js); repo de 0,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de paraphrase-multilingual-MiniLM-L12-v2: un encoder transformer de 12 capas con atencion bidireccional, orientado a generar embeddings de frases. El ajuste fino es contrastivo con negativos en lote (in-batch negatives), sobre pares consulta-producto. La exportacion anade mean pooling y normalizacion L2 dentro del grafo ONNX, de forma que la salida es directamente un vector unitario de 384 valores.

Los datos de entrenamiento no provienen de registros de busqueda reales. Un LLM local (gpt-oss-20b) genero siete consultas por cada producto a partir de su nombre: el producto en otras palabras, su finalidad, una ocasion adecuada y una consulta en cada uno de los idiomas polaco, aleman, frances y espanol; se conservaron 24.280 consultas y se descartaron las que copiaban el nombre. Ademas, el mismo LLM genero 699 preguntas sobre 88 pasajes de balticml.eu, que el modelo aprende junto con el catalogo (cuatro veces por epoca), de modo que tambien responde preguntas sobre el sitio. La ejecucion y la epoca (4 de 12) se seleccionaron sobre las consultas de un decimo de nombres y pasajes reservados. El catalogo de origen es UCI Online Retail II (CC BY 4.0).

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones, normalizados a norma unitaria.
- Busqueda semantica consulta-producto en ingles, polaco, aleman, frances y espanol.
- Similitud por producto escalar entre consultas y nombres de producto.
- Respuesta a preguntas sobre pasajes: en la demo, un pasaje correcto entre los tres mostrados para 25 de 32 preguntas reservadas.
- Ejecucion en navegador mediante transformers.js y ONNX Runtime Web.
- No requiere prefijos: consultas y nombres se introducen tal cual.
- No soporta tool calling, agentes ni generacion de texto; es exclusivamente un extractor de caracteristicas.

## Casos de uso

- Busqueda semantica en tienda online: el modelo codifica la consulta del comprador y el nombre de cada producto, y ordena el catalogo por producto escalar. Adecuado porque el entrenamiento contrastivo alinea consultas coloquiales ("gift for someone who loves baking") con nombres cortos de producto.
- Busqueda multilingue en un catalogo unico: una tienda con nombres en ingles puede atender consultas en polaco, aleman, frances o espanol sin traducir, ya que todas las lenguas comparten el mismo espacio vectorial.
- Busqueda en el navegador sin servidor: con 46,7 MB en int8 y transformers.js, el indice y la inferencia pueden ejecutarse en el cliente, reduciendo latencia y coste de infraestructura.
- Recomendacion por similitud: calcular vecinos mas cercanos entre productos para mostrar articulos relacionados a partir de sus embeddings.
- Preguntas sobre documentacion: el modelo tambien se entreno con pasajes del sitio de balticml, por lo que sirve para recuperar pasajes relevantes en un sistema de preguntas y respuestas basado en recuperacion.
- Filtrado y deduplicacion de catalogo: agrupar productos con nombres equivalentes o detectar duplicados midiendo la similitud entre embeddings.
- Punto de partida para otra tienda: afinar el modelo sobre el catalogo propio con la misma receta de consultas sinteticas y entrenamiento contrastivo.

## Benchmarks y rendimiento

Hit@10 sobre 80 consultas cotidianas juzgadas a mano, cada una en cinco idiomas (porcentaje de consultas con al menos un producto relevante entre los diez primeros):

| Modelo | en | pl | de | fr | es |
|---|---|---|---|---|---|
| Este modelo (int8, tal como se ejecuta en el navegador) | 97,5 | 90,0 | 83,8 | 88,8 | 86,2 |
| paraphrase-multilingual-MiniLM-L12-v2 publicado (PyTorch) | 88,8 | 76,2 | 72,5 | 76,2 | 71,2 |
| Busqueda por palabras clave (BM25 sobre nombres de producto) | 81,2 | 7,5 | 3,8 | 21,2 | 10,0 |

El autor advierte que las consultas de prueba y sus juicios provienen de la misma persona que redacto el prompt de las consultas de entrenamiento, por lo que estos resultados son cotas superiores. La precision y las tablas por tipo de consulta estan en el README del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB; el export int8 ocupa 46,7 MB y el tokenizador 2,5 MB.
- GPU: no necesita GPU dedicada; funciona en CPU. Cabe en cualquier GPU consumer, incluida una GTX 1050 o una RTX 4090, aunque no es necesario.
- Cabe en GPU consumer y en dispositivos de gama baja; el objetivo declarado es el navegador.
- Opciones de despliegue: transformers.js con ONNX Runtime Web en el navegador; ONNX Runtime en servidor; el modelo base en PyTorch con sentence-transformers si se necesita la version sin cuantizar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| multilingual-minilm-shop-search | no disponible (MiniLM-L12, int8 46,7 MB) | no disponible | en, pl, de, fr, es | apache-2.0 | ONNX int8 |
| paraphrase-multilingual-MiniLM-L12-v2 | no disponible (MiniLM-L12) | no disponible | multilingue amplio | apache-2.0 | PyTorch, safetensors |
| BM25 (referencia no neuronal) | no aplica | no aplica | depende del analizador | no aplica | indice invertido |

Frente a su modelo base, este ajuste mejora el hit@10 entre 9 y 15 puntos en las cinco lenguas medidas, a costa de especializarse en un catalogo concreto de nombres cortos en ingles. Frente a BM25, la ventaja es enorme en lenguas distintas del ingles, donde la busqueda por palabras clave cae por debajo del 25 por ciento. No se dispone de datos de otros modelos de embeddings de comercio electronico en la informacion proporcionada.

## Limitaciones y advertencias

- Esta ajustado a un unico catalogo de nombres de producto cortos en ingles; para otra tienda es un punto de partida, no un modelo terminado.
- Solo se han medido cinco lenguas; el comportamiento en otras no esta validado.
- El tokenizador se podo eliminando vocabulario fuera de las escrituras latina, griega y cirilica; esos caracteres caen en tokens desconocidos.
- Los resultados de los benchmarks son cotas superiores por el sesgo de origen de las consultas de evaluacion.
- Riesgo de alucinacion: no aplica a la generacion de texto porque el modelo no genera; el riesgo equivalente es recuperar productos irrelevantes con similitud alta.
- Las consultas de entrenamiento son sinteticas, generadas por un LLM, no provienen de trafico real.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del catalogo UCI Online Retail II (CC BY 4.0) si se redistribuyen datos derivados.
- No soporta tool calling ni razonamiento multi-paso; su unica funcion es producir embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balticml/multilingual-minilm-shop-search
- Demo de busqueda semantica: https://balticml.eu/demos/semantic-search/
- Codigo, datos y benchmark: https://github.com/balticml/semantic-search
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Dataset de origen: UCI Online Retail II (CC BY 4.0)
