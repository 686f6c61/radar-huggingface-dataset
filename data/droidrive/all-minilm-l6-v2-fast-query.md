# Droidrive/all-MiniLM-L6-v2-fast-query

## Resumen

`Droidrive/all-MiniLM-L6-v2-fast-query` es una variante optimizada para consultas de `sentence-transformers/all-MiniLM-L6-v2`, un modelo de extraccion de embeddings de frases basado en arquitectura BERT. Lo desarrolla Droidrive Inc. y su proposito es reducir la latencia de codificacion de preguntas en un sistema de recuperacion de articulos ya indexado con el modelo original de seis capas.

La innovacion principal es que el encoder de consultas se ha recortado a cuatro bloques (0, 1, 3 y 5 del modelo original), entrenados para aproximar los embeddings del modelo completo y exportados a ONNX con cuantizacion dinamica QUInt8. El modelo mantiene la misma salida de 384 dimensiones, por lo que es compatible con indices construidos con el modelo base sin necesidad de reconstruirlos.

Es relevante porque demuestra una estrategia practica de despliegue asimetrico en busqueda semantica: usar un encoder ligero para las consultas en linea y conservar el modelo original de seis capas para indexar o anadir documentos. En el entorno de prueba del autor (CPU x86-64 con AVX2, un hilo), la latencia mediana de ranking de 1.988 articulos paso de 6,183 ms a 4,554 ms, con una perdida media de nDCG@10 de 0,003318.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT transformer, 4 capas (bloques 0, 1, 3 y 5 del modelo base de 6 capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (254 tokens de contenido mas CLS y SEP) |
| Tipos de cuantizacion | QUInt8 dinamica (grafo ONNX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (pesos); MIT (codigo y documentacion originales) |
| Formato de pesos | ONNX (`model.onnx`, 19.223.598 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2` (revision `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`), del que conserva el tokenizer y la capa de embeddings. Se inicializaron cuatro bloques a partir de los seis originales y se entrenaron para reproducir los embeddings del modelo completo. De las variantes probadas, tres capas no alcanzaron el umbral de diagnostico fijado, por lo que se selecciono el grafo de cuatro capas en la epoca 18 sobre 320 preguntas de desarrollo.

El entrenamiento utilizo 8.982 preguntas generadas y 105.706 extractos cortos del split de entrenamiento en ingles de MLDR (cuyos articulos en ingles provienen de Wikipedia). El grafo exportado se convirtio a QUInt8 dinamico. La evaluacion se realizo con 910 preguntas en ingles reservadas de MIRACL train, con juicios humanos sobre pasajes, agregados a nivel de articulo sobre un corpus de 1.988 articulos. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo de embeddings.

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones para similitud semantica y recuperacion de informacion.
- Codificacion de consultas en ingles sin prefijo.
- Compatibilidad directa con indices construidos con `sentence-transformers/all-MiniLM-L6-v2` (mismo espacio de 384 dimensiones).
- Inferencia en CPU mediante ONNX Runtime con `CPUExecutionProvider`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica de articulos en produccion: el modelo codifica cada pregunta del usuario en menos tiempo que el encoder original (4,554 ms frente a 6,183 ms de mediana en el entorno de prueba) y el ranking se obtiene por producto escalar contra los vectores normalizados del indice existente.
- Sistemas de preguntas y respuestas sobre documentacion tecnica: al mantener el mismo espacio de embeddings que el modelo base, se puede sustituir solo el encoder de consultas sin reindexar el corpus.
- Recuperacion en motores de busqueda internos con latencia ajustada: la reduccion del 26,4% en tiempo mediano permite atender mas consultas por segundo en el mismo hardware CPU.
- Filtrado previo en pipelines RAG: el encoder ligero selecciona los articulos candidatos y un modelo generativo posterior elabora la respuesta.
- Clasificacion y agrupacion de consultas por similitud: los vectores normalizados permiten calcular similitud coseno entre preguntas para enrutamiento o deduplicacion.
- Despliegue en entornos con recursos limitados: el grafo ONNX ocupa 19.223.598 bytes y se ejecuta con un solo hilo de CPU, lo que facilita su integracion en servicios sin GPU.
- Evaluacion comparativa de calidad de recuperacion: el propio autor documenta un protocolo reproducible con nDCG@10 binario sobre 910 preguntas, util como referencia para validar cambios en el pipeline.

## Benchmarks y rendimiento

| Medida | Publicador AVX2 | Cuatro capas |
|---|---:|---:|
| Tiempo mediano (ms) | 6,183 | 4,554 |
| Percentil 95 (ms) | 8,405 | 6,227 |
| nDCG@10 binario medio (910 preguntas) | 0,916810 | 0,913492 |
| Tamano del paquete de consulta (bytes) | 23.848.711 | 20.025.551 |

La ratio de velocidad mediana fue de 1,358 con intervalo de confianza pareado del 95% de 1,317 a 1,376. El cambio medio de calidad fue de -0,003318 con intervalo pareado de -0,007245 a +0,000583. El primer articulo resultado cambio en 70 de las 910 preguntas. Frente al grafo ONNX FP32 del publicador, la ratio de velocidad fue de 1,878 y la calidad media cayo 0,004941.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para inferencia en CPU.
- GPU recomendadas: no disponible; la evaluacion se realizo exclusivamente en CPU.
- Cabe en CPU consumer: si, en un host Linux x86-64 con AVX2 y un solo hilo.
- Opciones de despliegue: ONNX Runtime 1.19.2 con `CPUExecutionProvider`; el autor no documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 4,554 ms y percentil 95 de 6,227 ms para codificar una pregunta y rankear 1.988 articulos en el entorno de prueba.
- Throughput: no disponible.
- Dependencias del ejemplo: Python 3.12, numpy 2.4.6, onnxruntime 1.19.2, transformers 4.45.2, tokenizers 0.20.3 y huggingface-hub 0.36.2.

## Comparativa con modelos similares

| Modelo | Capas | Contexto | Salida | Licencia | Estado |
|---|---|---|---|---|---|
| `Droidrive/all-MiniLM-L6-v2-fast-query` | 4 (recortadas) | 256 tokens | 384 dimensiones | Apache-2.0 | Disponible en Hugging Face |
| `sentence-transformers/all-MiniLM-L6-v2` | 6 | 256 tokens | 384 dimensiones | Apache-2.0 | Modelo base, disponible |
| Exportacion ONNX AVX2 del publicador | 6 | 256 tokens | 384 dimensiones | Apache-2.0 | Referencia de comparacion del autor |

La diferencia medible frente al modelo base es de 1,358 veces mas rapido en mediana con una perdida de nDCG@10 de 0,003318 en el conjunto de evaluacion del autor. No hay datos disponibles de otros modelos comparables.

## Limitaciones y advertencias

- Solo soporta ingles; no se han evaluado otros idiomas.
- El modelo esta disenado exclusivamente para codificar consultas; el autor recomienda mantener el encoder original de seis capas para indexar o reconstruir documentos.
- La evaluacion se limita a 910 preguntas de MIRACL train y a un corpus de 1.988 articulos; el rendimiento en el corpus completo, en juicios directos a nivel de articulo, en otras maquinas y con trafico por lotes no se ha medido.
- En un lote mixto ficticio, una coordenada cambio hasta 0,022784 respecto a la entrada individual; conviene probar el propio flujo de trabajo antes de agrupar preguntas.
- El primer resultado cambio en 70 de las 910 preguntas, lo que puede afectar a aplicaciones sensibles al orden exacto del ranking.
- La cuantizacion QUInt8 introduce una perdida adicional de calidad frente al grafo FP32 del publicador (0,004941 de nDCG@10).
- El ejemplo requiere una entrada sin relleno para que todas las posiciones cuenten; el truncado debe fijarse en 256 tokens.
- El paquete no incluye textos fuente, juicios, salidas individuales ni el indice, por lo que la reproducibilidad completa depende de los conjuntos de datos externos citados.
- Riesgo de alucinacion: no aplica directamente, al ser un modelo de embeddings; el riesgo se traslada al sistema generativo que consuma los resultados.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: pesos bajo Apache-2.0 y codigo y documentacion bajo MIT, ambos permisivos para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Droidrive/all-MiniLM-L6-v2-fast-query
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41
- Dataset MLDR: https://huggingface.co/datasets/Shitao/MLDR/tree/d67138e705d963e346253a80e59676ddb418810a
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl/tree/5be20db9509754dadad47689368639fcec739c00
- Corpus MIRACL: https://huggingface.co/datasets/miracl/miracl-corpus/tree/d921ec7e349ce0d28daf30b2da9da5ee698bef0d
