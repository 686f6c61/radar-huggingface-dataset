# Droidrive/all-MiniLM-L6-v2-fast-query

## Resumen

Droidrive/all-MiniLM-L6-v2-fast-query es una variante podada y cuantizada del codificador de frases sentence-transformers/all-MiniLM-L6-v2, publicada por Droidrive Inc. y distribuida como grafo ONNX para ONNX Runtime. El modelo reduce el encoder original de seis capas a cuatro (bloques 0, 1, 3 y 5), conserva el tokenizador y los embeddings de entrada del modelo original y exporta el resultado a QUInt8 dinámico, con el objetivo de acelerar la codificacion de consultas en un pipeline de recuperacion sobre un indice de articulos ya construido.

Su relevancia es acotada pero concreta: no es un modelo de proposito general, sino un encoder de consultas de 384 dimensiones pensado para sustituir solo la fase de codificacion de la pregunta en un sistema de busqueda existente, manteniendo el indice int4 y el encoder de seis capas original para indexar o reconstruir documentos. En la evaluacion del autor sobre 910 preguntas en ingles de MIRACL, el tiempo mediano para codificar una pregunta y rankear 1.988 articulos cae un 26,4 % (de 6,183 ms a 4,554 ms) con una perdida media de nDCG@10 binario de 0,0033.

El modelo tiene 384 dimensiones de salida, ventana de 256 tokens (254 de contenido mas CLS y SEP) y licencia Apache-2.0 en los pesos modificados, con el codigo y la documentacion propios bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT, encoder de 4 capas (bloques 0, 1, 3 y 5 del MiniLM-L6 original) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (254 de contenido mas CLS y SEP) |
| Tipos de cuantizacion | QUInt8 dinamico (grafo ONNX exportado) |
| Idiomas soportados | ingles (evaluado y entrenado con datos en ingles; no se declaran otros) |
| Licencia | Apache-2.0 (pesos modificados); MIT (codigo y documentacion propios) |
| Formato de pesos | ONNX (model.onnx, 19.223.598 bytes) con tokenizador BertTokenizerFast |

## Arquitectura y entrenamiento

El modelo parte de sentence-transformers/all-MiniLM-L6-v2 en la revision 1110a243fdf4706b3f48f1d95db1a4f5529b4d41. Se copiaron los bloques 0, 1, 3 y 5 junto con el tokenizador y los embeddings, se inicializaron esas cuatro capas desde el modelo de seis y se entrenaron para aproximar los embeddings del original. Tres capas no alcanzaron el umbral diagnostico fijado por el autor, y el grafo de cuatro capas se selecciono en la epoca 18 sobre 320 preguntas de desarrollo. Posteriormente el grafo exportado se convirtio a QUInt8 dinamico.

Los datos de entrenamiento fueron 8.982 preguntas generadas y 105.706 extractos cortos de MLDR English train (articulos en ingles procedentes de Wikipedia). La evaluacion uso preguntas y juicios de MIRACL train y su corpus. El pipeline de inferencia recomendado es: tokenizar sin prefijo, truncar a 256, ejecutar el grafo ONNX con CPUExecutionProvider, hacer mean pooling sobre `last_hidden_state` y normalizar L2 el vector resultante de 384 dimensiones. La puntuacion de cada ventana decodificada y normalizada se obtiene por producto escalar con ese vector, tomando el maximo por articulo y desempatando por ID de articulo en orden de bytes UTF-8. No hay RLHF, DPO ni fine-tuning instructivo: es un encoder de similitud, no un generador.

## Capacidades

- Codificacion de consultas en ingles a vectores densos de 384 dimensiones normalizados L2.
- Recuperacion semantica sobre indices de articulos o pasajes previamente construidos con el modelo original de seis capas.
- Ranking por producto escalar sobre ventanas de documento decodificadas y normalizadas.
- Ejecucion en CPU con ONNX Runtime 1.19.2, sin dependencia de GPU.
- Inferencia con un solo hilo (intra_op_num_threads e inter_op_num_threads a 1) como configuracion medida.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento.
- No es un modelo multilingue: el entrenamiento y la evaluacion son exclusivamente en ingles.

## Casos de uso

- Busqueda semantica de baja latencia en un indice editorial: si ya se dispone de un indice int4 construido con all-MiniLM-L6-v2, este grafo sustituye solo el codificador de la pregunta y reduce el tiempo mediano de consulta a ranking completo de 6,183 ms a 4,554 ms sobre 1.988 articulos, manteniendo el encoder de seis capas para altas y reconstrucciones.
- Servicio de preguntas y respuestas sobre base documental: el vector de 384 dimensiones se compara por producto escalar contra ventanas normalizadas y se toma el maximo por articulo, lo que permite recuperar el pasaje relevante antes de pasar la pregunta a un LLM generador.
- Despliegue en servidores sin GPU: al ejecutarse con CPUExecutionProvider y un solo hilo, encaja en contenedores pequenos y en entornos con CPU x86-64 con AVX2, donde el grafo ocupa 19,2 MB.
- Filtrado previo en pipelines RAG: actua como primera etapa de recuperacion para reducir el numero de candidatos que se envian a un reranker o a un modelo generativo, con una perdida media de calidad de 0,0033 en nDCG@10 binario.
- Busqueda dentro de aplicaciones de escritorio o edge: el paquete de consulta completo, incluyendo codigo comun de benchmark, ocupa 20.025.551 bytes frente a 23.848.711 bytes del export AVX2 del publicador, lo que facilita su distribucion junto a un indice local.
- Evaluacion comparativa de codificadores podados: el modelo sirve como referencia reproducible para medir el compromiso entre latencia y calidad al recortar capas de un encoder de frases, con particiones de desarrollo y evaluacion documentadas.
- Clasificacion o clustering ligero de consultas: los embeddings normalizados de 384 dimensiones pueden alimentar un indice vectorial o un agrupamiento de preguntas frecuentes, siempre que el dominio sea ingles y las consultas sean cortas (hasta 254 tokens de contenido).

## Benchmarks y rendimiento

| Medida | Export AVX2 del publicador | Modelo de cuatro capas |
|---|---:|---:|
| Tiempo mediano (pared) | 6,183 ms | 4,554 ms |
| Percentil 95 | 8,405 ms | 6,227 ms |
| nDCG@10 binario medio en 910 preguntas | 0,916810 | 0,913492 |
| Tamano del paquete de consulta (con codigo comun de benchmark) | 23.848.711 bytes | 20.025.551 bytes |

La ratio de velocidad mediana fue de 1,358 con intervalo de confianza pareado al 95 % de 1,317 a 1,376. El cambio medio de calidad fue de -0,003318 con intervalo pareado de -0,007245 a +0,000583. Los limites preestablecidos por el autor admitian una caida media de hasta -0,010 y un extremo inferior de hasta -0,025. El articulo en primera posicion cambio en 70 de las 910 preguntas. Frente al grafo ONNX FP32 del publicador, la ratio de velocidad fue de 1,878 y la calidad media cayo 0,004941.

Las condiciones de medida fueron: un host Linux x86-64 con CPU AVX2, un hilo por runtime, las primeras 64 preguntas en orden de hash fijo repetidas cinco veces con rotacion del orden de metodos tras el calentamiento, cronometrando desde la pregunta en bruto hasta el ranking completo de 1.988 articulos y excluyendo arranque y construccion de indice. La evaluacion de calidad uso 910 preguntas en ingles reservadas de MIRACL train, con relevancia a nivel de articulo derivada de pasajes juzgados como relevantes y el mismo conjunto de 1.988 articulos para todas las preguntas.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU con ONNX Runtime y el grafo pesa 19.223.598 bytes.
- GPU recomendadas: no disponibles ni necesarias para el caso de uso medido; el autor no publica resultados en GPU.
- CPU: se midio en un host Linux x86-64 con AVX2 y un solo hilo; no hay datos para ARM ni para CPU sin AVX2.
- Cabe en cualquier equipo convencional: el grafo de 19,2 MB y el tokenizador se cargan en memoria sin requisitos relevantes.
- Opciones de despliegue: ONNX Runtime 1.19.2 con CPUExecutionProvider; el ejemplo usa Transformers 4.45.2, NumPy 2.4.6, tokenizers 0.20.3 y huggingface-hub 0.36.2 sobre Python 3.12. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder ONNX.
- Latencia y throughput: mediana de 4,554 ms y percentil 95 de 6,227 ms para codificar una pregunta y rankear 1.988 articulos en un hilo; el throughput en lotes no esta medido.

## Comparativa con modelos similares

| Modelo | Capas | Dimension de salida | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Droidrive/all-MiniLM-L6-v2-fast-query | 4 | 384 | 256 tokens | Apache-2.0 (pesos) / MIT (codigo) | ONNX QUInt8 | Solo codificacion de consultas; requiere indice construido con el original |
| sentence-transformers/all-MiniLM-L6-v2 | 6 | 384 | 256 tokens | Apache-2.0 | PyTorch, ONNX, safetensors | Modelo base; sirve para indexar y consultar; el export AVX2 tarda 6,183 ms en el mismo test |
| Export ONNX FP32 del publicador | 6 | 384 | 256 tokens | Apache-2.0 | ONNX FP32 | Ratio de velocidad 1,878 frente al modelo de cuatro capas, con caida de calidad de 0,004941 |

No se dispone de datos publicados para otros encoders comparables en las mismas condiciones de prueba.

## Limitaciones y advertencias

- El modelo solo codifica consultas: no debe usarse para indexar ni reconstruir documentos, tarea para la que el autor indica explicitamente que se mantenga el encoder original de seis capas.
- La evaluacion se limita a 910 preguntas en ingles de MIRACL train con relevancia a nivel de articulo; el rendimiento en el corpus completo, con juicios directos sobre articulos, en otras maquinas y con trafico en lotes no esta medido.
- En un lote mixto ficticio, una coordenada del vector cambio hasta 0,022784 respecto a la entrada individual, por lo que conviene validar el propio flujo antes de cambiar la agrupacion de preguntas.
- El articulo en primera posicion cambio en 70 de las 910 preguntas evaluadas, lo que puede afectar a sistemas que dependan del primer resultado.
- El modelo requiere el mismo espacio documental y la misma disposicion de ventanas que el indice construido con el original; no es intercambiable con otros modelos aunque tambien produzcan 384 dimensiones.
- No hay soporte multilingue declarado; el entrenamiento y la evaluacion son en ingles.
- No se han publicado datos de sesgo, tasas de alucinacion (no aplica a un encoder) ni comportamiento fuera del dominio de recuperacion de articulos.
- La licencia Apache-2.0 cubre los pesos modificados y MIT el codigo y la documentacion propios; el texto de ambas se incluye en LICENSE y LICENSE-docs.txt del repositorio.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano de repo reportado es 0.0 GB, por lo que la adopcion y el soporte de la comunidad son inexistentes o no medibles.

## Enlaces

- Hugging Face: https://huggingface.co/Droidrive/all-MiniLM-L6-v2-fast-query
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41
- Dataset MLDR English train: https://huggingface.co/datasets/Shitao/MLDR/tree/d67138e705d963e346253a80e59676ddb418810a
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl/tree/5be20db9509754dadad47689368639fcec739c00
- Corpus MIRACL: https://huggingface.co/datasets/miracl/miracl-corpus/tree/d921ec7e349ce0d28daf30b2da9da5ee698bef0d
