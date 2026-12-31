# Droidrive/bge-base-en-v1.5-fast-query

## Resumen

`Droidrive/bge-base-en-v1.5-fast-query` es una variante acelerada para consultas del modelo de embeddings `BAAI/bge-base-en-v1.5` de BAAI. Lo desarrolla Droidrive Inc. y se publica como grafo ONNX de 6 capas del transformer original de 12 capas, destinado solo a codificar consultas en inglés en un índice ya construido con el modelo original.

El problema que resuelve es el coste de codificar la consulta en un pipeline de recuperación densa: manteniendo los mismos vectores de documento (vectores CLS normalizados de 768 dimensiones), el modelo reduce el tiempo mediano de ranking un 45,6 % respecto a la versión ONNX oficial en un hilo de CPU, con una caída media de nDCG@10 del 1,2 %.

Es relevante porque permite reutilizar índices existentes de BGE-base sin reindexar, cambiando solo el encoder de consultas. El repositorio ocupa 0,3 GB, se distribuye en FP32 y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), subconjunto de 6 capas de un BGE-base de 12 capas |
| Parametros totales | No disponible en la informacion proporcionada (derivado de BGE-base-en-v1.5, 109 M parametros en el modelo original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens, incluyendo tokens especiales e instruccion de consulta |
| Tipos de cuantizacion | FP32 (grafo ONNX) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`), tokenizer BERT y configuracion del modelo |

## Arquitectura y entrenamiento

El modelo copia los bloques 0, 2, 4, 7, 9 y 11 de `BAAI/bge-base-en-v1.5` (revision `a5beb1e3e68b9ab74eb54cfd186867f64f240e1a`), conserva el tokenizer y la matriz de embeddings y entrena esas seis capas para aproximar los vectores de consulta producidos por el modelo original completo. El grafo ONNX resultante procede de 18 epocas y 42.372 actualizaciones.

El entrenamiento utilizo 8.982 preguntas en ingles generadas y 105.706 extractos breves de articulos derivados de Wikipedia procedentes del split de entrenamiento de `Shitao/MLDR`; se excluyeron 1.018 preguntas diagnosticas y sus articulos. La salida es el vector CLS normalizado de 768 dimensiones, comparable por producto escalar con los vectores de documento generados por el modelo original. No se menciona el uso de RLHF o DPO.

En una evaluacion sobre 640 preguntas inglesas del split de entrenamiento de MIRACL (6.575 juicios de relevancia sobre 6.340 pasajes distintos), el codificador de 6 capas en ONNX obtiene un nDCG@10 medio de 0,809751 frente a 0,819573 del ONNX oficial.

## Capacidades

- Generacion de embeddings de frase y consulta para similitud semantica y recuperacion densa.
- Extraccion de caracteristicas (`feature-extraction`) mediante el vector CLS de 768 dimensiones.
- Codificacion de consultas en ingles con prefijo de instruccion tipo BGE ("Represent this sentence for searching relevant passages: ...").
- Inferencia con `onnxruntime` en CPU, con latencia medida en un hilo x86-64.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un encoder de texto.

## Casos de uso

- Busqueda semantica sobre indices BGE-base existentes: se sustituye unicamente el encoder de consultas por este grafo ONNX y se mantienen los vectores de documento ya calculados, reduciendo el tiempo mediano de ranking un 45,6 % en la prueba del autor.
- Sistemas de recuperacion en CPU sin GPU: el modelo esta pensado para ejecutarse con `CPUExecutionProvider` en un hilo, adecuado para entornos con recursos limitados donde el encoder de 12 capas es demasiado lento.
- RAG de baja latencia sobre corpus en ingles: la codificacion de consulta en la prueba tardo 29,200 ms de mediana frente a 53,741 ms del ONNX oficial, lo que reduce el componente de consulta del pipeline.
- Autocompletado y busqueda interactiva: al necesitar solo una pasada de 6 capas sobre una consulta corta, encaja en aplicaciones que codifican consultas en cada pulsacion o cada turno.
- Clasificacion y deduplicacion de consultas en servidores de CPU: los embeddings normalizados permiten agrupar consultas similares sin GPU.
- Evaluacion offline de motores de recuperacion: permite experimentar con cambios en el ranking sobre conjuntos de preguntas etiquetadas sin coste de reindexar documentos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 640 preguntas en ingles de MIRACL (split de entrenamiento) y tiempos sobre las primeras 128 preguntas, en un hilo de CPU Linux x86-64:

| Encoder de consulta | Mediana hasta ranking (ms) | p95 (ms) | nDCG@10 medio |
|---|---:|---:|---:|
| 12 capas original, Transformers | 90,320 | 107,155 | 0,819573 |
| ONNX del publicador | 53,851 | 64,727 | 0,819573 |
| ONNX cuantizado de Qdrant | 185,752 | 211,966 | 0,818998 |
| 6 capas antes del entrenamiento, Transformers | 47,386 | 56,071 | 0,728606 |
| 6 capas entrenadas, ONNX | 29,314 | 35,282 | 0,809751 |

La caida media de nDCG@10 frente al ONNX oficial es de 0,009821, con intervalo de confianza del 95 % emparejado de -0,017854 a -0,002141. La ratio de medianas entre el ONNX oficial y este modelo es 1,837 (intervalo 1,773 a 1,853). Solo en codificacion de consulta, las medianas son 53,741 ms y 29,200 ms respectivamente.

## Requisitos de hardware

- VRAM estimada no aplicable en la configuracion recomendada: el modelo esta disenado para CPU con `CPUExecutionProvider`.
- Ejecucion en GPU: no disponible en la informacion proporcionada; el grafo es ONNX y podria ejecutarse con proveedores CUDA de onnxruntime, pero no hay mediciones.
- GPU recomendadas: no disponible. Cabe en CPU y, por su tamano (repositorio de 0,3 GB), cabria en cualquier GPU consumer, aunque no se han publicado pruebas.
- Despliegue: onnxruntime (libreria declarada), con dependencias Python 3.12, `numpy==2.4.6`, `onnxruntime==1.19.2`, `transformers==4.45.2`, `tokenizers==0.20.3` y `huggingface-hub==0.36.2`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 29,314 ms hasta ranking y p95 de 35,282 ms en un hilo de CPU para las primeras 128 consultas medidas.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Capas | Contexto | nDCG@10 medio | Mediana hasta ranking | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Droidrive/bge-base-en-v1.5-fast-query | 6 | 512 tokens | 0,809751 | 29,314 ms | MIT | Hugging Face, ONNX |
| BAAI/bge-base-en-v1.5 (ONNX oficial) | 12 | 512 tokens | 0,819573 | 53,851 ms | MIT | Hugging Face, ONNX |
| BGE-base-en-v1.5 en Transformers | 12 | 512 tokens | 0,819573 | 90,320 ms | MIT | Hugging Face, PyTorch |
| BGE-base-en-v1.5 ONNX cuantizado de Qdrant | 12 | 512 tokens | 0,818998 | 185,752 ms | MIT (linea base BGE) | Qdrant, ONNX |

## Limitaciones y advertencias

- El modelo esta especializado solo en codificar consultas en ingles; no debe usarse para generar vectores de documento ni para otros idiomas.
- Los vectores de documento deben haberse construido con `BAAI/bge-base-en-v1.5` y estar normalizados (CLS de 768 dimensiones); para anadir o reconstruir documentos hay que mantener el modelo original de 12 capas.
- La caida de calidad es pequena pero estadisticamente significativa: el limite superior del intervalo de confianza de la diferencia esta por debajo de cero.
- La evaluacion se realizo sobre preguntas y pasajes derivados de Wikipedia/MIRACL; no hay mediciones sobre corpus completos, construccion de indices, latencia de red, otras maquinas ni otros dominios.
- La ventana de contexto es de 512 tokens incluyendo tokens especiales e instruccion de consulta, por lo que pasajes largos deben truncarse.
- No se han medido sesgos ni tasas de alucinacion; al tratarse de un encoder no genera texto, pero los rankings heredan los sesgos del modelo base y de los datos de entrenamiento.
- El paquete excluye el modelo de documentos, los textos de entrenamiento, las preguntas y juicios de MIRACL y el indice de documentos.
- El aviso de licencia upstream de FlagEmbedding se incluye en el repositorio; el modelo se publica bajo MIT.

## Enlaces

- Hugging Face: https://huggingface.co/Droidrive/bge-base-en-v1.5-fast-query
- Codigo en GitHub: https://github.com/droidrive/research/tree/main/bge-base-en-v1.5-fast-query
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Dataset de entrenamiento: https://huggingface.co/datasets/Shitao/MLDR
