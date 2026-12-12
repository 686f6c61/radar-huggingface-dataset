# ai-babai/Yuanbao-Reranker-0.6B-ONNX

## Resumen

Yuanbao-Reranker-0.6B-ONNX es una conversion a formato ONNX y cuantizacion del modelo de reranking Yuanbao-Search/Yuanbao-Reranker-0.6B, publicada por el usuario ai-babai (Maksim Popkov). Se trata de un modelo cross-encoder de 0,6 mil millones de parametros disenado para reordenar pares consulta-pasaje despues de una fase de recuperacion inicial, es decir, para afinar los resultados de un sistema RAG o de busqueda. La version ONNX anade una cuantizacion ternaria propietaria (PTQ1_0) que reduce el peso del grafo y de los pesos a unos 352-360 MB, frente a los 567 MB de la variante Q4F16.

La relevancia de esta publicacion es doble. Por un lado, demuestra una tecnica de compresion agresiva (proyecciones lineales en Q4 y tabla de tokens ternaria tras una rotacion de Hadamard) que mantiene practicamente intacta la calidad de ranking: en la evaluacion sobre RuBQ, la variante Select obtiene un nDCG@10 de 0,83686 frente a 0,83890 de Q4F16, con un intervalo de confianza del 95% que cruza cero. Por otro, ofrece dos grafos ONNX (portable para CPU con ONNX Runtime 1.32.0 y nativo para CUDA con un build especifico) pensados para despliegue en produccion con huella de memoria reducida.

El modelo es experimental (la propia model card lo etiqueta como tal) y esta liberado bajo licencia Apache 2.0. No se publican datos sobre el modelo base mas alla de su identificador, por lo que las especificaciones de arquitectura y entrenamiento del reranker original no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder de reranking (arquitectura interna del modelo base no disponible) |
| Parametros totales | 0,6 mil millones (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 512 tokens en la evaluacion publicada (limite practico usado) |
| Tipos de cuantizacion | PTQ1_0 (ternaria, 2 bits empaquetados), Q4 en las 196 proyecciones lineales, tabla de 30.000 filas frecuentes en FP16; variante Q4F16 de referencia |
| Idiomas soportados | no disponible (la evaluacion publicada es en ruso sobre RuBQ) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo + pesos externos); existe edicion GGUF en ai-babai/Yuanbao-Reranker-0.6B-GGUF |

## Arquitectura y entrenamiento

El modelo base es un reranker cross-encoder: recibe un par consulta-documento y produce una puntuacion de relevancia no calibrada, donde una puntuacion mayor indica preferencia por ese documento para la consulta. La conversion ONNX mantiene la estructura del checkpoint BF16 original y solo modifica la representacion de la tabla de tokens (lookup). Concretamente, aplica una rotacion de Hadamard por bloques de anchura 256 y codifica tres niveles ternarios en campos de 2 bits, conservando las escalas originales. Las 196 proyecciones lineales del modelo se cuantizan a Q4.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO en el modelo base. La model card de la conversion solo documenta el proceso de cuantizacion y evaluacion, no el entrenamiento. La innovacion tecnica destacable es la combinacion de rotacion de Hadamard con cuantizacion ternaria empaquetada, que permite reducir el grafo a 352,46 MB (variante Select) frente a 567,06 MB de Q4F16, con un coste de calidad practicamente nulo en las metricas reportadas.

## Capacidades

- Reranking de pares consulta-pasaje: puntua la relevancia de cada documento para una consulta y devuelve las puntuaciones en el orden de entrada.
- Integracion en pipelines de recuperacion: pensado para ejecutarse despues de un retriever inicial (BM25, embeddings densos) para reordenar el top-k.
- Procesamiento por lotes: la evaluacion publicada usa lotes de 8 y 12 pares, con soporte para batch 32.
- Inferencia en CPU (grafo portable) y en GPU CUDA (grafo nativo).
- Soporte multilingue: no confirmado; la unica evaluacion publicada es en ruso (RuBQ) y en ingles (SciFact).
- No se documentan capacidades de generacion de texto, tool calling, agentes ni vision; es un modelo exclusivamente de ranking.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los 50-100 candidatos mas relevantes con un retriever vectorial, el modelo reordena el top-k antes de pasarlo al LLM generador, reduciendo el ruido en el contexto y mejorando la fidelidad de las respuestas.
- Busqueda empresarial interna: reordenar resultados de un buscador sobre documentacion corporativa, con despliegue en CPU gracias al grafo portable de 360 MB y sin necesidad de GPU dedicada.
- Filtrado de candidatos en sistemas de preguntas y respuestas: dado un conjunto de pasajes recuperados, seleccionar los mas relevantes para una consulta concreta antes de la fase de lectura o generacion.
- Moderacion y deduplicacion semantica: puntuar pares de textos para decidir si un contenido es relevante respecto a una consulta o politica, aprovechando la salida de scores no calibrados.
- Despliegue en edge o entornos con memoria limitada: la variante Select reduce el uso de VRAM a 876 MiB (frente a 1.388 MiB de Q4F16) en una RTX 4090, lo que permite ejecutarlo junto a otros componentes en GPUs de consumo.
- Evaluacion offline de sistemas de recuperacion: usar el reranker como juez de relevancia para medir nDCG@10 y MRR@10 en conjuntos de validacion propios, con latencia de unos 10 ms por lote de 8 pares de 128 tokens en RTX 4090.
- Servicio de ranking de baja latencia: con 9,34-9,62 segundos para procesar todos los pares de la evaluacion a batch 32, es adecuado para APIs de busqueda con requisitos de throughput moderados.

## Benchmarks y rendimiento

Evaluacion publicada sobre RuBQ (3.656 pares, 150 consultas, prompt Horizon, limite de 512 tokens, RTX 4090):

| Perfil | MB | ΔVRAM (MiB) | 8 × 128 (ms) | nDCG@10 | MRR@10 |
|---|---:|---:|---:|---:|---:|
| Q4F16 | 567,06 | 1.388 | 10,51 | 0,83890 | 0,82990 |
| Select | 352,46 | 876 | 10,20 | 0,83686 | 0,82951 |

Comprobacion adicional (RuBQ / SciFact, 12 × 8, nDCG@10):

| Variante | RuBQ | SciFact |
|---|---:|---:|
| Native | 0,96042 | 0,91938 |
| Q4F16 | 0,96042 | 0,91638 |

Ambos modelos mantuvieron el mismo primer documento en 144 de 150 consultas de RuBQ y en las 24 consultas de la comprobacion adicional. El intervalo de confianza del 95% para la diferencia de nDCG@10 entre Select y Q4F16 va de -1,06 a +0,54 puntos porcentuales. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada: 876 MiB (Select) y 1.388 MiB (Q4F16) de memoria de dispositivo por encima del fondo, medidas en RTX 4090.
- RAM de proceso: 1.057 MiB (Q4F16) a 1.182 MiB (Select) en la ejecucion a batch 32.
- GPU recomendadas: RTX 4090 para la variante nativa con CUDA; cualquier GPU con soporte CUDA para el build nativo de ONNX Runtime.
- Cabe en GPU de consumo: si, con menos de 1,5 GB de VRAM adicional.
- Opciones de despliegue: ONNX Runtime 1.32.0 (CPU, grafo portable); ONNX Runtime build f10bb94f27 para Windows x64 con CUDA (grafo nativo); llama.cpp y QMD mediante la edicion GGUF.
- Latencia: 10,20 ms (Select) y 10,51 ms (Q4F16) por lote de 8 pares de 128 tokens, mediana de 30 llamadas en caliente.
- Throughput: 9,34 s (Select) y 9,62 s (Q4F16) para procesar todos los pares de la evaluacion a batch 32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (RuBQ) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Yuanbao-Reranker-0.6B-ONNX (Select) | 0,6 B | 512 | 0,83686 | Apache 2.0 | ONNX |
| Yuanbao-Reranker-0.6B-ONNX (Q4F16) | 0,6 B | 512 | 0,83890 | Apache 2.0 | ONNX |
| Yuanbao-Reranker-0.6B (base BF16) | 0,6 B | no disponible | no disponible | Apache 2.0 | safetensors (presumiblemente) |
| Yuanbao-Reranker-0.6B-GGUF | 0,6 B | no disponible | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks de otros rerankers comparables (por ejemplo, BGE-reranker o Cohere Rerank) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como tal; no se recomienda su uso en produccion sin validacion propia.
- Puntuaciones no calibradas: los scores de relevancia no son probabilidades y no deben interpretarse como umbrales absolutos entre consultas.
- Cobertura limitada de evaluacion: solo se publican resultados en ruso (RuBQ) y una comprobacion en ingles (SciFact); el rendimiento en otros idiomas no esta verificado.
- Limite de contexto de 512 tokens en la evaluacion: pasajes mas largos pueden truncarse y perder informacion relevante.
- Dependencia de un build no estandar de ONNX Runtime para la variante nativa: el grafo nativo requiere el commit f10bb94f27, no incluido en la version estable 1.32.0; el binario se distribuye por separado y las DLLs CUDA del artefacto CI no estan firmadas.
- Riesgo de inversion de orden en candidatos cercanos: la propia model card advierte que documentos con puntuaciones proximas pueden intercambiar posiciones.
- Sin datos de sesgo ni de alucinacion: al ser un modelo de ranking, no genera texto, pero puede amplificar sesgos presentes en los datos de entrenamiento del modelo base, que no se documentan.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribucion y las notas de terceros (THIRD_PARTY_NOTICES.md).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-ONNX
- Modelo base: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B
- Edicion GGUF: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-GGUF
- Dataset de evaluacion RuBQ: https://huggingface.co/datasets/mteb/RuBQReranking
- Build de ONNX Runtime usado: https://github.com/microsoft/onnxruntime/commit/f10bb94f27576067e79483470d63ffd8eaabc1df
- Artefacto CI de Windows CUDA: https://github.com/microsoft/onnxruntime/actions/runs/48862631119
- Licencia Apache 2.0: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-ONNX/blob/main/LICENSE
