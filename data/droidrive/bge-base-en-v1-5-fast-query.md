# Droidrive/bge-base-en-v1.5-fast-query

## Resumen

Droidrive/bge-base-en-v1.5-fast-query es una variante optimizada para consultas (query encoder) del modelo de embeddings BAAI/bge-base-en-v1.5, desarrollada por Droidrive Inc. y publicada en formato ONNX para ejecución con onnxruntime. El modelo reduce el encoder de 12 capas a 6 capas seleccionadas (bloques 0, 2, 4, 7, 9 y 11) del modelo original, manteniendo el tokenizer y las embeddings, y las reentrena para aproximar los vectores de consulta originales. El objetivo es acelerar la codificación de consultas en inglés en pipelines de búsqueda semántica que ya tienen un índice construido con el modelo original.

La relevancia práctica es concreta: en las pruebas del autor sobre 640 preguntas de MIRACL (con 6.575 juicios de relevancia), el tiempo mediano hasta el ranking descendió un 45,6% respecto a la versión ONNX oficial, con una caída media de nDCG@10 de 0,009821 (aproximadamente un 1,2%). El paquete pesa 0,3 GB y contiene únicamente el grafo de consulta modificado, configuración, tokenizer y licencia; no incluye el modelo de documentos original ni el índice.

La arquitectura subyacente es BERT base (12 capas en el original, 6 en esta variante), con vectores de 768 dimensiones obtenidos del token CLS normalizado. La licencia es MIT, con aviso de FlagEmbedding heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder), recortado a 6 capas (bloques 0, 2, 4, 7, 9 y 11 del original) |
| Parametros totales | no disponible (el modelo base BGE-base tiene 109M; esta variante tiene aproximadamente la mitad de capas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (incluidos tokens especiales e instrucción de consulta) |
| Tipos de cuantizacion | FP32 (grafo ONNX en precision completa); no se publican otras cuantizaciones en el repo |
| Idiomas soportados | Ingles (el modelo base es en-ingles; no se declaran otros idiomas) |
| Licencia | MIT (con aviso upstream de FlagEmbedding) |
| Formato de pesos | ONNX (model.onnx), con archivos de configuracion y tokenizer de Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-base-en-v1.5 (revision a5beb1e3e68b9ab74eb54cfd186867f64f240e1a) y conserva el tokenizer, la capa de embeddings y los bloques 0, 2, 4, 7, 9 y 11 del encoder original. Sobre esa poda estructural se entrenaron las 6 capas resultantes para que los vectores de consulta se aproximen a los del modelo de 12 capas. El grafo ONNX final proviene de 18 epocas y 42.372 actualizaciones.

Los datos de entrenamiento consisten en 8.982 preguntas generadas en ingles y 105.706 extractos cortos de articulos derivados de Wikipedia en el split de entrenamiento de Shitao/MLDR. Se excluyeron 1.018 preguntas de diagnostico y sus articulos para evitar fuga de evaluacion. La seleccion de la variante mas rapida se hizo sobre 512 preguntas de desarrollo, y la evaluacion final sobre 640 preguntas separadas del split de entrenamiento de MIRACL en ingles.

La innovacion tecnica principal es el uso de un encoder asimetrico de consulta: el indice de documentos se construye con el modelo original de 12 capas (vectores CLS normalizados de 768 dimensiones) y solo la consulta se codifica con este grafo de 6 capas, lo que permite reutilizar indices existentes sin reconstruirlos. El modelo esta pensado para ejecutarse en CPU con una sola hebra (intra_op_num_threads = inter_op_num_threads = 1) mediante CPUExecutionProvider de onnxruntime.

## Capacidades

- Generacion de embeddings de consulta en ingles para recuperacion semantica (retrieval denso), con vectores CLS normalizados de 768 dimensiones.
- Codificacion de una consulta cada vez con instruccion prefijada ("Represent this sentence for searching relevant passages: ...") y limite de 512 tokens.
- Ranking de pasajes por producto escalar decreciente entre el vector de consulta y vectores de documento precalculados con el modelo original.
- Ejecucion en CPU con onnxruntime, sin necesidad de GPU.
- Compatibilidad directa con indices construidos con BAAI/bge-base-en-v1.5 (no requiere reindexar documentos).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un encoder de recuperacion.
- Capacidades multilingues: no disponibles; el modelo esta orientado a consultas en ingles.

## Casos de uso

- Busqueda semantica sobre indices existentes de BGE-base: si ya se dispone de un indice de documentos construido con BAAI/bge-base-en-v1.5, este modelo codifica solo la consulta en aproximadamente la mitad del tiempo (mediana de 29,314 ms frente a 53,851 ms en ONNX oficial), sin tocar los vectores de documento.
- Atencion al cliente con FAQ y base de conocimiento: el modelo permite responder consultas de usuarios en ingles recuperando pasajes relevantes con latencia baja en CPU, adecuado para despliegues sin GPU donde el cuello de botella es la codificacion de la consulta.
- RAG en produccion con presupuesto de CPU: en pipelines de generacion aumentada por recuperacion donde la codificacion de la consulta es el paso critico, el recorte a 6 capas reduce el tiempo mediano hasta el ranking un 45,6% con una perdida de nDCG@10 del 1,2%.
- Busqueda en documentacion tecnica interna: para corpus en ingles indexados con BGE-base, el modelo sirve consultas de desarrolladores con el mismo formato de instruccion y limite de 512 tokens, manteniendo compatibilidad total con el indice.
- Sistemas de recuperacion de baja concurrencia en servidores modestos: al ejecutarse en una sola hebra de CPU con onnxruntime, encaja en contenedores sin GPU y con requisitos de memoria reducidos (paquete de 0,3 GB).
- Evaluacion comparativa de trade-offs velocidad-calidad: el autor publica el intervalo de confianza pareado de la diferencia de nDCG@10 (-0,017854 a -0,002141), lo que permite a un equipo decidir si el ahorro de latencia compensa la perdida de calidad en su propio dominio antes de adoptarlo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 640 preguntas en ingles del split de entrenamiento de MIRACL (6.575 juicios de relevancia, 6.340 pasajes distintos; tiempos medidos sobre las primeras 128 preguntas, 5 repeticiones rotando el orden, una hebra de CPU Linux x86-64):

| Encoder de consulta | Mediana hasta ranking (ms) | p95 (ms) | nDCG@10 medio |
|---|---:|---:|---:|
| 12 capas original, Transformers | 90,320 | 107,155 | 0,819573 |
| ONNX del publicador (BAAI) | 53,851 | 64,727 | 0,819573 |
| ONNX cuantizado de Qdrant | 185,752 | 211,966 | 0,818998 |
| 6 capas antes de entrenar, Transformers | 47,386 | 56,071 | 0,728606 |
| 6 capas entrenadas, ONNX (este modelo) | 29,314 | 35,282 | 0,809751 |

La diferencia media de nDCG@10 frente al ONNX del publicador es de -0,009821 (aproximadamente -1,2%), con intervalo de confianza pareado al 95% entre -0,017854 y -0,002141. El ratio de medianas (publicador / este modelo) es 1,837, con intervalo pareado del 95% de 1,773 a 1,853. Solo en codificacion de consulta, las medianas fueron 53,741 ms frente a 29,200 ms. No se midio recuperacion sobre el corpus completo, ni construccion de indice dentro de la peticion, ni latencia de red, ni otras maquinas o idiomas.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecucion en CPU con onnxruntime (CPUExecutionProvider).
- Memoria del paquete: 0,3 GB en disco; el grafo es FP32 y el modelo base tiene 109M de parametros, por lo que la huella en RAM es del orden de cientos de MB.
- GPU recomendadas: no se requieren ni se documentan; el autor no publica pruebas en GPU.
- Cabe en cualquier CPU consumer: el ejemplo oficial fija intra_op_num_threads = inter_op_num_threads = 1 y se ejecuta en una sola hebra.
- Opciones de despliegue: onnxruntime con CPUExecutionProvider (unico runtime documentado); el ejemplo usa huggingface_hub para descargar el snapshot, transformers (BertTokenizerFast) para el tokenizer y numpy para la normalizacion del vector CLS.
- Latencia y throughput: mediana de 29,314 ms por consulta hasta el ranking (p95 de 35,282 ms) en una hebra de CPU Linux x86-64, segun las pruebas del autor.
- Dependencias fijadas en el ejemplo: Python 3.12, numpy 2.4.6, onnxruntime 1.19.2, transformers 4.45.2, tokenizers 0.20.3, huggingface-hub 0.36.2.

## Comparativa con modelos similares

| Modelo | Capas / parametros | Contexto | nDCG@10 (MIRACL, 640 preguntas) | Mediana hasta ranking (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Droidrive/bge-base-en-v1.5-fast-query | 6 capas (de 12), ~mitad del base | 512 tokens | 0,809751 | 29,314 | MIT | ONNX en Hugging Face |
| BAAI/bge-base-en-v1.5 (ONNX oficial) | 12 capas, 109M | 512 tokens | 0,819573 | 53,851 | MIT | ONNX en Hugging Face |
| Qdrant ONNX cuantizado de BGE-base | 12 capas, cuantizado | 512 tokens | 0,818998 | 185,752 | MIT (upstream) | Paquete ONNX cuantizado |
| BAAI/bge-base-en-v1.5 (Transformers) | 12 capas, 109M | 512 tokens | 0,819573 | 90,320 | MIT | Pesos safetensors/PyTorch |

El autor senala que las tres alternativas publicas obtuvieron un nDCG@10 medio superior y que Qdrant ofrece ademas un paquete de consulta mas pequeno; el beneficio de este modelo es la latencia en CPU de una sola hebra.

## Limitaciones y advertencias

- Solo debe usarse para codificar consultas: el autor indica explicitamente que se mantenga el modelo original de 12 capas para anadir o reconstruir documentos del indice.
- Perdida de calidad medida: el nDCG@10 medio cae 0,009821 frente al ONNX oficial, con intervalo de confianza pareado al 95% completamente por debajo de cero (-0,017854 a -0,002141); el margen frente al umbral de perdida aceptada (0,010) es de solo 0,000179.
- El modelo esta orientado a consultas en ingles; no se declaran otros idiomas y no se midieron otros idiomas.
- No se midio recuperacion sobre el corpus completo, ni construccion de indice dentro de una peticion, ni latencia de red, ni otras maquinas; el autor recomienda verificar el coste de ranking con consultas propias antes de cambiar.
- El limite de 512 tokens incluye la instruccion de consulta y los tokens especiales, por lo que las consultas largas se truncan.
- Los vectores de documento deben ser compatibles: CLS normalizados de 768 dimensiones construidos con BAAI/bge-base-en-v1.5 y sin instruccion de consulta en el lado del pasaje.
- El paquete no incluye el modelo de documentos original, los textos de entrenamiento, las preguntas y juicios de MIRACL ni el indice de documentos.
- Riesgo de alucinacion: no aplica directamente (es un encoder de recuperacion, no un generador), pero la calidad de la respuesta final dependera del generador y de los pasajes recuperados.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al derivar de BGE-base y de articulos de Wikipedia, puede heredar sesgos del corpus de entrenamiento.
- Restricciones de licencia: MIT con aviso upstream de FlagEmbedding; se permite uso comercial, pero debe conservarse la licencia y el aviso de copyright (Copyright (c) 2026 Droidrive Inc.).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Droidrive/bge-base-en-v1.5-fast-query
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Dataset de entrenamiento citado: https://huggingface.co/datasets/Shitao/MLDR
- Repositorio FlagEmbedding (aviso upstream incluido en el paquete): no disponible como URL en la informacion proporcionada
- Paper o blog del autor: no disponible
- Demo: no disponible
