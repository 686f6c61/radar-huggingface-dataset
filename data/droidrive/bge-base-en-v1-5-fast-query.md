# Droidrive/bge-base-en-v1.5-fast-query

## Resumen

Droidrive/bge-base-en-v1.5-fast-query es una variante optimizada para consultas en inglés del modelo de embeddings BAAI/bge-base-en-v1.5, publicada por Droidrive en formato ONNX. El modelo conserva el tokenizador y la capa de embeddings originales, pero reduce el codificador de 12 a 6 capas del transformer BERT, lo que acelera la codificación de consultas manteniendo la compatibilidad con índices de documentos ya construidos con el modelo base.

La propuesta es pragmática: en lugar de reindexar toda la colección documental, se sustituye únicamente el codificador de consultas por un grafo ONNX de 6 capas entrenado para aproximar los vectores de consulta del modelo original. Según la model card, el tiempo mediano de ranking de pasajes se reduce un 45,6% respecto a la versión ONNX oficial, con una pérdida media de nDCG@10 del 1,2%.

Es relevante para sistemas de búsqueda semántica y RAG en producción donde la latencia de la fase de consulta es crítica y el coste de reindexar documentos es prohibitivo. El paquete ocupa 0,3 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) truncado a 6 capas para consultas; modelo base de 12 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (incluyendo tokens especiales e instrucción de consulta) |
| Tipos de cuantizacion | FP32 (grafo ONNX en punto flotante de 32 bits) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx) |

## Arquitectura y entrenamiento

El modelo deriva de BAAI/bge-base-en-v1.5 (revisión a5beb1e3e68b9ab74eb54cfd186867f64f240e1a), un transformer BERT de 12 capas que produce embeddings de 768 dimensiones mediante el token CLS. Droidrive copia los bloques 0, 2, 4, 7, 9 y 11 del modelo original, mantiene el tokenizador y la matriz de embeddings, y entrena esas 6 capas para que los vectores de consulta resultantes coincidan con los del codificador original de 12 capas.

El entrenamiento utilizó 8.982 preguntas en inglés generadas y 105.706 extractos cortos de artículos derivados de Wikipedia procedentes del split de entrenamiento de Shitao/MLDR. Se excluyeron 1.018 preguntas de diagnóstico y sus artículos. El grafo final proviene de 18 épocas y 42.372 actualizaciones. La innovación técnica es la asimetría: el codificador de documentos sigue siendo el modelo original de 12 capas, mientras que solo el codificador de consultas se comprime a 6 capas, lo que permite reutilizar índices existentes sin reindexar.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de pasajes (feature-extraction).
- Codificación de consultas en inglés con instrucción de prefijo ("Represent this sentence for searching relevant passages: ...").
- Compatibilidad directa con vectores de documento de 768 dimensiones generados por BAAI/bge-base-en-v1.5 y normalizados en el token CLS.
- Ranking de pasajes por producto escalar decreciente entre el vector de consulta y los vectores de documento.
- Ejecución en CPU mediante ONNX Runtime con un solo hilo (intra_op_num_threads = inter_op_num_threads = 1).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente un codificador de embeddings.

## Casos de uso

- Búsqueda semántica sobre índices existentes: si ya se dispone de un índice construido con BAAI/bge-base-en-v1.5 (vectores CLS de 768 dimensiones normalizados), este modelo permite sustituir solo el codificador de consultas y reducir la latencia mediana de ranking un 45,6% sin reindexar.
- RAG de baja latencia en CPU: en pipelines de recuperación aumentada por generación desplegados en servidores sin GPU, el grafo ONNX de 6 capas reduce el coste de codificar cada consulta antes de recuperar contexto para el LLM.
- Sistemas de preguntas y respuestas sobre corpus en inglés: el modelo está entrenado con preguntas en inglés y extractos de Wikipedia, por lo que encaja en QA extractivo sobre documentación técnica o enciclopédica en ese idioma.
- Ranking de candidatos en motores de búsqueda híbridos: se puede usar como etapa de re-ranking de consultas en inglés combinada con recuperación léxica (BM25) previa, aprovechando la compatibilidad de vectores con el modelo base.
- Prototipado y evaluación de recuperación: el paquete de 0,3 GB y la ejecución en CPU con ONNX Runtime facilitan pruebas locales de sistemas de recuperación sin infraestructura GPU.
- Servicio de embeddings en microservicios: al ser un grafo ONNX de una sola consulta a la vez y con dependencias mínimas (onnxruntime, transformers, tokenizers, numpy, huggingface-hub), se integra en contenedores ligeros para codificar consultas de usuario en tiempo real.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 640 preguntas en inglés del split de entrenamiento de MIRACL (6.575 juicios de relevancia sobre 6.340 pasajes distintos; tiempos medidos en las primeras 128 preguntas, un hilo de CPU Linux x86-64):

| Codificador de consulta | Mediana hasta ranking (ms) | p95 (ms) | nDCG@10 medio |
|---|---:|---:|---:|
| 12 capas original, Transformers | 90,320 | 107,155 | 0,819573 |
| ONNX del publicador | 53,851 | 64,727 | 0,819573 |
| ONNX cuantizado de Qdrant | 185,752 | 211,966 | 0,818998 |
| 6 capas antes del entrenamiento, Transformers | 47,386 | 56,071 | 0,728606 |
| 6 capas entrenadas, ONNX (este modelo) | 29,314 | 35,282 | 0,809751 |

La caída media de nDCG@10 frente al ONNX del publicador fue de 0,009821 (aproximadamente un 1,2% de su puntuación), con intervalo de confianza pareado del 95% entre −0,017854 y −0,002141. La ratio de medianas (publicador / este modelo) fue de 1,837, con intervalo pareado del 95% de 1,773 a 1,853. Codificando solo la consulta, las medianas fueron 53,741 ms y 29,200 ms respectivamente. No se midió recuperación sobre el corpus completo, construcción de índice dentro de una petición, latencia de red, otras máquinas ni otros idiomas.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal; el grafo está pensado para ejecución en CPU con ONNX Runtime (CPUExecutionProvider).
- Tamaño del paquete: 0,3 GB en disco.
- GPU: no se documenta uso en GPU; el ejemplo oficial usa CPUExecutionProvider con un solo hilo.
- Cabe en cualquier CPU consumer moderna; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (versión probada 1.19.2) con Python 3.12 y las dependencias numpy 2.4.6, transformers 4.45.2, tokenizers 0.20.3 y huggingface-hub 0.36.2. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 29,314 ms (p95 de 35,282 ms) para codificar la consulta y rankear pasajes en un hilo de CPU Linux x86-64, según los datos de la model card. No se publica throughput para lotes.

## Comparativa con modelos similares

| Modelo | Capas del codificador de consulta | Contexto | nDCG@10 medio (MIRACL, 640 preguntas) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Droidrive/bge-base-en-v1.5-fast-query | 6 | 512 | 0,809751 | MIT | ONNX FP32 |
| BAAI/bge-base-en-v1.5 (ONNX del publicador) | 12 | 512 | 0,819573 | MIT | ONNX |
| Qdrant quantized ONNX (variante de bge-base) | no disponible | 512 | 0,818998 | no disponible | ONNX cuantizado |
| BAAI/bge-base-en-v1.5 (Transformers) | 12 | 512 | 0,819573 | MIT | safetensors |

## Limitaciones y advertencias

- Solo codifica consultas en inglés; no se ha evaluado en otros idiomas.
- La pérdida de calidad es real: el nDCG@10 medio cae un 1,2% frente al ONNX del publicador, y el intervalo de confianza del 95% de la diferencia queda completamente por debajo de cero. El margen frente al umbral de pérdida admitido (0,010) fue de solo 0,000179.
- No debe usarse para añadir o reconstruir documentos: la model card indica explícitamente que para indexar documentos hay que mantener el modelo original de 12 capas.
- El límite de 512 tokens incluye la instrucción de consulta en el lado de la consulta, lo que reduce el espacio disponible para el texto real.
- Está pensado para una consulta en inglés cada vez; no se documenta comportamiento con lotes ni con otras configuraciones de hilos.
- No se midió recuperación sobre el corpus completo, latencia de red ni rendimiento en otras máquinas; la model card recomienda medir el coste de ranking con consultas propias antes de cambiar.
- El paquete excluye el modelo de documentos original, el texto de entrenamiento, las preguntas y juicios de MIRACL y el índice documental.
- Riesgo de alucinación y sesgos: no aplica en el sentido de generación de texto, pero los sesgos del corpus de entrenamiento (Wikipedia y MLDR) pueden reflejarse en la recuperación de pasajes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Droidrive/bge-base-en-v1.5-fast-query
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Dataset de entrenamiento: https://huggingface.co/datasets/Shitao/MLDR
- Repositorio de referencia del modelo base (FlagEmbedding): https://github.com/FlagOpen/FlagEmbedding
