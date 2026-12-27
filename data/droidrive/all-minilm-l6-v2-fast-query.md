# Droidrive/all-MiniLM-L6-v2-fast-query

## Resumen

Droidrive/all-MiniLM-L6-v2-fast-query es un modelo de codificacion de frases derivado de sentence-transformers/all-MiniLM-L6-v2, disenado especificamente para codificar consultas (queries) en ingles en pipelines de busqueda semantica sobre indices de articulos ya construidos. El autor, Droidrive, reduce el encoder original de seis capas a cuatro bloques (0, 1, 3 y 5), los reentrena para aproximar los embeddings del modelo original y exporta el grafo a ONNX con cuantizacion dinamica QUInt8.

El modelo genera vectores de 384 dimensiones que deben compararse por producto escalar contra un indice de articulos construido con el all-MiniLM-L6-v2 original. En las pruebas del autor sobre una CPU x86-64 con AVX2 y un hilo, el tiempo mediano para codificar una pregunta y rankear 1.988 articulos baja de 6,183 ms a 4,554 ms (mejora del 26,4%), con una reduccion media de calidad de 0,003318 en nDCG@10 binario sobre 910 preguntas de MIRACL.

Es relevante para desarrolladores que mantienen indices de busqueda semantica en produccion y quieren reducir la latencia por consulta sin reconstruir el indice ni cambiar el espacio vectorial de los documentos. No es un modelo de generacion de texto: es exclusivamente un encoder de consultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) de 4 capas, derivado de all-MiniLM-L6-v2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens de entrada (254 tokens de contenido mas CLS y SEP) |
| Tipos de cuantizacion | QUInt8 dinamica en el grafo ONNX exportado |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 (pesos modificados); MIT para codigo y documentacion originales |
| Formato de pesos | ONNX (model.onnx) |
| Dimension del embedding | 384 |
| Libreria | onnxruntime |
| Tamano del grafo | 19.223.598 bytes |
| Modelo base | sentence-transformers/all-MiniLM-L6-v2 (revision 1110a243fdf4706b3f48f1d95db1a4f5529b4d41) |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo parte de all-MiniLM-L6-v2 (un BERT de 6 capas con embeddings de 384 dimensiones) y conserva el tokenizer y la capa de embeddings originales. Se seleccionaron los bloques 0, 1, 3 y 5 del modelo base y se inicializaron como un encoder de cuatro capas, que se entreno para reproducir los embeddings del modelo original. Tres capas no alcanzaron el umbral diagnostico del autor, por lo que se eligio el grafo de cuatro capas en la epoca 18 sobre 320 preguntas de desarrollo. Finalmente, el grafo exportado se convirtio a QUInt8 dinamico.

Los datos de entrenamiento fueron 8.982 preguntas generadas y 105.706 extractos cortos de MLDR English train (articulos de Wikipedia en ingles). La evaluacion se realizo con 910 preguntas en ingles de MIRACL train y su corpus asociado, midiendo nDCG@10 binario a nivel de articulo sobre un conjunto fijo de 1.988 articulos. El autor advierte que el rendimiento en el corpus completo, en juicios directos a nivel de articulo, en otras maquinas y con trafico por lotes no se ha medido.

## Capacidades

- Codificacion de consultas en ingles a vectores de 384 dimensiones normalizados.
- Busqueda semantica por similitud coseno (producto escalar sobre vectores normalizados) contra indices construidos con all-MiniLM-L6-v2.
- Procesamiento de una unica pregunta sin prefijo, con hasta 254 tokens de contenido.
- Inferencia en CPU mediante ONNX Runtime con un hilo (intra_op_num_threads e inter_op_num_threads a 1).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica de articulos en produccion: el modelo codifica la pregunta del usuario y se compara por producto escalar contra un indice de embeddings ya existente, reduciendo la latencia por consulta un 26,4% respecto al encoder AVX2 original en el entorno medido por el autor.
- Sistemas de preguntas y respuestas sobre documentacion tecnica: al mantener el mismo espacio vectorial que all-MiniLM-L6-v2, se puede sustituir solo el encoder de consultas sin reindexar los documentos.
- Busqueda en portales de noticias o wikis internas: el indice de 1.988 articulos y el ranking completo se resuelven en 4,554 ms medianos en una CPU x86-64 con AVX2, adecuado para servicios con requisitos de latencia estrictos.
- Recuperacion en entornos sin GPU: el grafo ONNX de 19,2 MB cabe en memoria y se ejecuta con ONNX Runtime en CPU, lo que permite desplegar el encoder en servidores modestos.
- Filtrado previo en pipelines RAG: como primera etapa de recuperacion de bajo coste antes de un reranker mas pesado, aprovechando la ventana de 254 tokens para preguntas cortas.
- Sistemas de busqueda con trafico mixto por lotes: el autor advierte que en lotes mixtos las coordenadas pueden variar hasta 0,022784 respecto a entradas individuales, por lo que conviene validar el agrupamiento antes de desplegar.
- Evaluacion comparativa de motores de recuperacion: el modelo y su codigo de benchmark permiten medir nDCG@10 y latencia en un conjunto controlado de preguntas.

## Benchmarks y rendimiento

Comparativa del autor entre el export AVX2 del publicador y el grafo de cuatro capas, en una CPU Linux x86-64, un hilo, primeras 64 preguntas en orden hash fijo, cinco repeticiones:

| Medida | Publicador AVX2 | Cuatro capas |
|---|---:|---:|
| Tiempo mediano (ms) | 6,183 | 4,554 |
| Percentil 95 (ms) | 8,405 | 6,227 |
| nDCG@10 binario medio (910 preguntas) | 0,916810 | 0,913492 |
| Tamano del paquete de consulta (bytes) | 23.848.711 | 20.025.551 |

- Ratio de velocidad mediano: 1,358 (intervalo de confianza del 95% emparejado: 1,317 a 1,376).
- Cambio medio de calidad: -0,003318 (intervalo emparejado: -0,007245 a +0,000583).
- El articulo top cambio en 70 de las 910 preguntas.
- Frente al grafo ONNX FP32 del publicador, el ratio de velocidad fue 1,878 y la calidad media cayo 0,004941.

## Requisitos de hardware

- Inferencia en CPU: el grafo ONNX ocupa 19.223.598 bytes y se ejecuta con ONNX Runtime 1.19.2 con CPUExecutionProvider; el autor midio 4,554 ms medianos en una CPU x86-64 con AVX2 y un hilo.
- No requiere GPU; no se han publicado requisitos de VRAM ni pruebas en GPU.
- Cabe en cualquier consumer GPU si se despliega con ONNX Runtime en CUDA, aunque no hay datos de rendimiento en ese escenario.
- Despliegue: ONNX Runtime (probado con la version 1.19.2), Transformers 4.45.2, NumPy 2.4.6, tokenizers 0.20.3 y huggingface-hub 0.36.2; Python 3.12.
- Latencia: mediana de 4,554 ms y percentil 95 de 6,227 ms para codificar una pregunta y rankear 1.988 articulos en el entorno del autor.
- Throughput por lotes: no disponible; el autor advierte que el rendimiento con trafico por lotes no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Droidrive/all-MiniLM-L6-v2-fast-query | no disponible (4 capas) | 256 tokens | 0,913492 (910 preguntas MIRACL) | Apache-2.0 | Hugging Face, ONNX |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M (6 capas, dato del modelo base) | 256 tokens | 0,916810 (mismo benchmark, export AVX2) | Apache-2.0 | Hugging Face, ONNX, PyTorch |
| Export FP32 ONNX del publicador | no disponible | 256 tokens | 0,918433 aprox. (calidad media 0,004941 superior segun el autor) | Apache-2.0 | Hugging Face |

El modelo fast-query sacrifica aproximadamente 0,0033 puntos de nDCG@10 a cambio de un 26,4% menos de latencia mediana y un paquete un 16% mas pequeno respecto al export AVX2. Frente al FP32 ONNX del publicador, la ganancia de velocidad es de 1,878x con una perdida de 0,004941 en nDCG@10.

## Limitaciones y advertencias

- Solo soporta ingles; no se han evaluado otros idiomas.
- No es un modelo de generacion: no puede usarse para texto, codigo, razonamiento ni tool calling.
- El indice de documentos debe construirse con all-MiniLM-L6-v2 original (revision 1110a243fdf4706b3f48f1d95db1a4f5529b4d41); el autor recomienda mantener el encoder de seis capas para anadir o reconstruir documentos.
- El ranking requiere el mismo espacio de documentos y el mismo diseno de ventanas; usar otro modelo que tambien produzca 384 dimensiones no garantiza compatibilidad.
- En lotes mixtos, una coordenada puede variar hasta 0,022784 respecto a la entrada individual, por lo que hay que validar el agrupamiento de preguntas.
- El rendimiento en el corpus completo, en juicios directos a nivel de articulo, en otras maquinas y con trafico por lotes no se ha medido.
- La evaluacion se hizo con preguntas de MIRACL train y articulos de Wikipedia en ingles; el comportamiento en dominios distintos no esta documentado.
- Los pesos modificados usan Apache-2.0 y el codigo y la documentacion originales usan MIT; los textos fuente, juicios, salidas individuales y el indice quedan excluidos del paquete.
- El modelo tiene 47 descargas y 0 likes en Hugging Face, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Droidrive/all-MiniLM-L6-v2-fast-query
- Codigo en GitHub: https://github.com/droidrive/research/tree/main/all-MiniLM-L6-v2-fast-query
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41
- Dataset MLDR English train: https://huggingface.co/datasets/Shitao/MLDR/tree/d67138e705d963e346253a80e59676ddb418810a
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl/tree/5be20db9509754dadad47689368639fcec739c00
- Corpus MIRACL: https://huggingface.co/datasets/miracl/miracl-corpus/tree/d921ec7e349ce0d28daf30b2da9da5ee698bef0d
