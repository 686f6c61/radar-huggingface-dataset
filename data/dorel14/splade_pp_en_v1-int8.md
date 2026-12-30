# dorel14/Splade_PP_en_v1-int8

## Resumen
Splade_PP_en_v1-int8 es una versión cuantizada a INT8 en formato ONNX del modelo de recuperación dispersa aprendida SPLADE++ v1 para inglés. Lo publica el usuario dorel14 y deriva del export FP32 de Qdrant (prithivida/Splade_PP_en_v1). Su propósito es reducir el coste de inferencia en CPU manteniendo la calidad de recuperación del modelo original.

El modelo transforma texto en vectores dispersos sobre el vocabulario (un peso por término), lo que permite indexar y recuperar documentos con estructuras de índice invertido clásicas, a diferencia de los embeddings densos. La cuantización dinámica de los pesos MatMul a INT8 reduce el tamaño de 532 MB a 206 MB y acelera la inferencia aproximadamente 2,5 veces en CPU con instrucciones VNNI.

Es relevante para desarrolladores que despliegan búsqueda semántica o híbrida en entornos sin GPU, ya que ofrece recuperación de calidad comparable a FP32 con menor huella de memoria y latencia. El repositorio ocupa 0,2 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) con cabeza de enmascaramiento de lenguaje; recuperación dispersa aprendida (SPLADE++) |
| Parametros totales | no disponible (modelo base BERT; tamaño del repo 0,2 GB en INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncación configurada en el tokenizador) |
| Tipos de cuantizacion | INT8 dinámica por canal en pesos MatMul (activaciones dinámicas); export ONNX |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura SPLADE++ v1: un encoder BERT que produce logits por token del vocabulario y los transforma en pesos dispersos mediante `log1p(max(logits, 0))` agregados con max pooling sobre la secuencia. El resultado es un vector disperso con un peso por término del vocabulario, adecuado para índices invertidos y búsqueda híbrida.

Esta copia no reentrena el modelo: parte del export FP32 de Qdrant en una revisión fijada y aplica cuantización dinámica INT8 con `onnxruntime.quantization.quantize_dynamic` (ONNX Runtime 1.31.0). El tokenizador y los ficheros de configuración se copian sin cambios. La receta de construcción es reproducible y produce ficheros idénticos byte a byte; `build_manifest.json` registra la revisión fuente, versiones de herramientas y SHA-256 de cada fichero.

Una particularidad técnica importante: el grafo usa `DynamicQuantizeLinear`, por lo que la escala INT8 de cada activación se calcula sobre el tensor de entrada completo. En un lote con padding, los pesos de un texto dependerían de los demás textos del lote; por eso se recomienda codificar un texto por ejecución si se necesita reproducibilidad.

## Capacidades
- Generación de representaciones dispersas (sparse embeddings) para recuperación de información en inglés.
- Búsqueda léxica-semántica mediante índices invertidos sobre pesos por término.
- Compatibilidad con pipelines de recuperación híbrida (sparse + dense).
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Integración con la librería libembedding-ng mediante `SparseTextEmbedding`.
- Uso directo con ONNX Runtime y el tokenizador incluido.
- No es un modelo generativo: no produce texto ni razonamiento conversacional.
- No dispone de tool calling, agentes ni capacidades multimodales.

## Casos de uso
- Búsqueda documental en servidores sin GPU: el modelo codifica consultas y documentos en vectores dispersos que se indexan con un motor invertido (por ejemplo, Lucene o Tantivy), aprovechando la aceleración INT8 en CPU.
- Recuperación híbrida en sistemas RAG: se combinan los pesos dispersos de SPLADE con embeddings densos para mejorar el recall en dominios técnicos donde los términos exactos importan.
- Motor de búsqueda interno para documentación corporativa: al codificar un texto por ejecución se garantiza reproducibilidad de vectores y se pueden reconstruir índices existentes con el mismo fichero.
- Clasificación y filtrado de documentos por relevancia: los pesos por término permiten inspeccionar qué términos activa el modelo, lo que facilita la depuración y la explicabilidad de resultados.
- Despliegue en contenedores con memoria limitada: el tamaño de 206 MB frente a 532 MB en FP32 reduce el consumo de RAM y el tiempo de carga en entornos edge o serverless.
- Evaluación y benchmarking de recuperación en inglés: útil para reproducir experimentos sobre BEIR (SciFact) con métricas nDCG@10, Recall@100 y MRR@10.
- Preprocesado en pipelines de análisis de texto: la salida de pesos por término puede alimentar sistemas de expansión de consultas o ponderación de términos.

## Benchmarks y rendimiento
Evaluación en BEIR SciFact (300 consultas, 1000 documentos, 512 tokens):

| Metrica | FP32 | INT8 (este modelo) |
|---|---:|---:|
| nDCG@10 | 0.8110 | 0.8136 |
| Recall@100 | 0.9660 | 0.9667 |
| MRR@10 | 0.7908 | 0.7947 |

Rendimiento en CPU (documentos por segundo sobre abstracts de SciFact, un texto por ejecución):

| CPU | FP32 | INT8 |
|---|---:|---:|
| Intel i7-1065G7, 4 hilos | 1.52 | 3.8 |

Las cifras corresponden a CPUs con instrucciones VNNI; sin VNNI (solo AVX2) la ganancia es menor. La similitud coseno media entre pesos INT8 y FP32 es 0.997.

## Requisitos de hardware
- VRAM: no aplica; el modelo está pensado para inferencia en CPU con ONNX Runtime.
- RAM estimada: alrededor de 200-400 MB para el modelo y el tokenizador en INT8.
- GPU: no requiere GPU; puede ejecutarse en cualquier CPU x86-64 con AVX2, y aprovecha VNNI para la aceleración completa.
- Cabe en cualquier equipo consumer, incluidos portátiles y dispositivos edge.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), libembedding-ng, o cualquier runtime compatible con ONNX.
- Throughput observado: 3,8 documentos por segundo en un Intel i7-1065G7 con 4 hilos (aproximadamente 2,5 veces el rendimiento FP32).
- Latencia: no disponible de forma explícita; se deriva del throughput anterior para textos de unas 200 palabras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| dorel14/Splade_PP_en_v1-int8 | no disponible (BERT base) | 512 | ONNX INT8 | Apache-2.0 | 206 MB, ~2,5x más rápido en CPU |
| Qdrant/Splade_PP_en_v1 | no disponible (BERT base) | 512 | ONNX FP32 | Apache-2.0 | 532 MB, referencia FP32 |
| prithivida/Splade_PP_en_v1 | no disponible (BERT base) | 512 | PyTorch | Apache-2.0 | Modelo original SPLADE++ v1 |

## Limitaciones y advertencias
- Solo soporta inglés; no está entrenado ni validado para otros idiomas.
- Los pesos por término cambian respecto a FP32 (coseno medio 0.997): hay que codificar documentos y consultas con el mismo fichero y reconstruir índices existentes.
- El grafo usa `DynamicQuantizeLinear`: en lotes con padding los vectores dependen de los demás textos; se debe codificar un texto por ejecución para reproducibilidad.
- La aceleración depende de instrucciones VNNI; en CPUs solo AVX2 la mejora es menor.
- No es un modelo generativo; no sirve para tareas de generación de texto, razonamiento o conversación.
- Riesgo de alucinación no aplica en el sentido generativo, pero la recuperación puede devolver documentos irrelevantes si la consulta está fuera del dominio de entrenamiento.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación de avisos; consultar `NOTICE` para los cambios respecto al modelo fuente.
- El repositorio tiene pocas descargas y likes (20 descargas, 1 like), por lo que la validación comunitaria es limitada.
- La fecha de creación indicada (2026-12-27) es futura respecto a la información habitual; conviene verificar la procedencia del artefacto.

## Enlaces
- Hugging Face: https://huggingface.co/dorel14/Splade_PP_en_v1-int8
- Modelo base: https://huggingface.co/prithivida/Splade_PP_en_v1
- Export FP32 de Qdrant: https://huggingface.co/Qdrant/Splade_PP_en_v1
- Receta de cuantización: https://github.com/dorel14/splade-pp-en-v1-int8
- Librería libembedding-ng: https://github.com/dorel14/libembedding-ng
