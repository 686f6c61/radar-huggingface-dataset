# arnhemlabs/ms-marco-minilm-int8-weightonly

## Resumen

ms-marco-minilm-int8-weightonly es una cuantización int8 weight-only del cross-encoder `cross-encoder/ms-marco-MiniLM-L6-v2`, un reranker entrenado sobre la tarea MS MARCO Passage Ranking. Lo publica arnhemlabs como componente del motor de memoria Remanence, que lo carga en proceso para reordenar pasajes recuperados por un retriever de primera etapa. El modelo recibe un par (query, pasaje) tokenizado y devuelve un único logit de relevancia: cuanto mayor, más pertinente es el pasaje para la consulta.

La relevancia práctica de esta ficha es acotada pero concreta: no es un modelo generativo ni un LLM, sino una pieza de infraestructura de búsqueda. Su interés radica en que reduce el peso de los pesos a 8 bits manteniendo activaciones y cómputo en FP32, lo que abarata el despliegue en CPU vía ONNX Runtime sin reentrenar ni alterar el tokenizador original. El repositorio ocupa unos 0,1 GB y el único artefacto de modelo es un `model.onnx` de 59.497.949 bytes.

La arquitectura subyacente es un transformer MiniLM de 6 capas con alrededor de 22,7 millones de parámetros (dato no declarado en la model card, estimado a partir del modelo base). La licencia declarada es Apache-2.0, aunque conviene leer con atención la sección de advertencias sobre los términos del dataset MS MARCO.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (MiniLM, 6 capas) sobre modelo base `cross-encoder/ms-marco-MiniLM-L6-v2` |
| Parámetros totales | no disponible (el modelo base MiniLM-L6-v2 ronda los 22,7 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base admite secuencias de 512 tokens) |
| Tipos de cuantización | int8 weight-only (MatMulNBits, `bits=8`, `block_size=128`, simétrica); activaciones y cómputo en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` con pesos int8 embebidos) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en MiniLM de 6 capas. A diferencia de un bi-encoder, procesa conjuntamente la consulta y el pasaje en una sola pasada y produce un logit escalar de relevancia, lo que permite modelar interacciones token a token entre ambos. La entrada son tres tensores int64 de forma `[batch, sequence]`: `input_ids`, `attention_mask` y `token_type_ids`; la salida es un logit por par.

El entrenamiento original corresponde al modelo base `cross-encoder/ms-marco-MiniLM-L6-v2`, que según su model card se entrenó sobre MS MARCO Passage Ranking y declara `cross-encoder/ms-marco-MiniLM-L12-v2` como modelo base. Esta versión concreta no reentrena nada: aplica una cuantización post-entrenamiento con `MatMulNBitsQuantizer` de ONNX Runtime (8 bits, bloque de 128, simétrica), convirtiendo las matrices de las capas MatMul en `MatMulNBits` mientras las activaciones permanecen en FP32. El proceso está completamente fijado: revisión `c5ee24cb16019beea0893ab7796b1df96625c6b8` del origen, verificaciones SHA-256 de los ficheros de entrada, y un entorno con versiones pinneadas (`onnx==1.23.2`, `onnxruntime==1.31.1`, `numpy==2.5.4`, `onnx-ir==1.1.0`, `tokenizers==0.23.3`). El `tokenizer.json` es idéntico byte a byte al del origen.

## Capacidades

- Puntuación de relevancia query-pasaje: devuelve un logit por par, útil para reordenar resultados de un retriever de primera etapa.
- Reranking en pipelines de búsqueda y RAG: segunda etapa tras recuperación por BM25, embeddings o híbrida.
- Clasificación de pares de texto en sentido amplio (la pipeline declarada es `text-classification`).
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un modelo discriminativo, no generativo.
- Capacidades multilingües: no disponibles; el modelo base está orientado a inglés por el corpus MS MARCO.

## Casos de uso

- Reranking en sistemas RAG: tras recuperar los 50-100 pasajes más similares con un bi-encoder, el cross-encoder reordena y se conservan los 5-10 mejores para el prompt del LLM. La puntuación conjunta query-pasaje corrige falsos positivos típicos de la similitud vectorial.
- Búsqueda documental interna: en un buscador corporativo sobre Elasticsearch u OpenSearch, se usa como etapa de reordenación de los resultados de BM25, mejorando la precisión en las primeras posiciones sin reindexar el corpus.
- Motor de memoria para agentes (caso de uso original): el motor Remanence lo carga en proceso y lo activa opcionalmente para seleccionar los recuerdos más relevantes antes de inyectarlos en el contexto del agente.
- Filtrado de candidatos en pipelines de anotación: dado un conjunto de pares (pregunta, respuesta candidata), puntuar y descartar los que quedan por debajo de un umbral antes de una revisión humana.
- Deduplicación y near-duplicate detection: puntuar pares de pasajes para detectar contenidos redundantes en un corpus antes de indexar.
- Evaluación offline de retrievers: usar el logit como métrica proxy de relevancia para comparar configuraciones de recuperación sin anotación humana continua.
- Despliegue en entornos sin GPU: al ser ONNX int8 y CPU-friendly, encaja en funciones serverless o contenedores pequeños donde no hay acelerador disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad (MRR@10, nDCG@10, latencia) ni comparación con el modelo FP32 original.

## Requisitos de hardware

- VRAM: no aplica en el caso típico; el modelo está pensado para CPU. En GPU, el fichero ONNX ocupa ~59,5 MB, por lo que cabría en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: no hay recomendación publicada. Por tamaño, cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) puede ejecutarlo; el cuello de botella será el throughput de pares, no la memoria.
- CPU: es el entorno natural. El modelo base MiniLM-L6 es conocido por su bajo coste; la cuantización int8 reduce el ancho de banda de memoria de los pesos.
- Opciones de despliegue: ONNX Runtime (versión fijada 1.31.1), con posibles integraciones en servidores de inferencia compatibles con ONNX. No se distribuyen pesos en GGUF ni safetensors, por lo que llama.cpp, Ollama o vLLM no son aplicables directamente.
- Latencia y throughput: no disponibles en la información proporcionada.
- Verificación de integridad: el motor que lo consume comprueba SHA-256 de cada fichero al arrancar; conviene replicar esa verificación en cualquier despliegue propio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| arnhemlabs/ms-marco-minilm-int8-weightonly | ~22,7 M (base) | no disponible (base: 512) | ONNX int8 | Apache-2.0 | Esta ficha; cuantización weight-only |
| cross-encoder/ms-marco-MiniLM-L6-v2 | ~22,7 M | 512 | PyTorch / ONNX FP32 | Apache-2.0 | Modelo origen, sin cuantizar |
| cross-encoder/ms-marco-MiniLM-L12-v2 | ~33,4 M | 512 | PyTorch / ONNX | Apache-2.0 | Más capas, mayor coste y habitualmente mejor calidad |
| BAAI/bge-reranker-base | ~278 M | 512 | PyTorch / ONNX | MIT | Cross-encoder más grande, mayor precisión a mayor coste |

No se dispone de métricas comparativas publicadas para esta versión cuantizada; la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Es un modelo discriminativo: no genera texto, no razona de forma multi-paso y no soporta tool calling. No debe presentarse como un LLM.
- La cuantización int8 weight-only puede degradar ligeramente la calidad de ranking frente al FP32 original; la model card no publica la magnitud de esa degradación.
- Idioma: el modelo base está entrenado sobre MS MARCO en inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Longitud de contexto: la model card no la declara; el modelo base está limitado a 512 tokens, por lo que pasajes largos deben truncarse.
- Licencia del modelo: Apache-2.0, pero el modelo base se entrenó sobre MS MARCO, cuyos términos de Microsoft restringen el dataset a investigación no comercial. La model card reproduce esos términos y advierte de que el repositorio no contiene el dataset. Para uso comercial conviene revisar esta cadena con atención legal.
- El repositorio de origen no incluía fichero LICENSE; el autor añade el texto Apache-2.0 con una nota. Es una interpretación razonable, pero no una cesión explícita del titular original.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de puntuaciones de relevancia poco calibradas fuera de la distribución de MS MARCO.
- El modelo está pensado para cargarse dentro del motor Remanence; su uso fuera de ese contexto no está documentado por el autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/arnhemlabs/ms-marco-minilm-int8-weightonly
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Motor Remanence: https://arnhemlabs.com/remanence
- Términos del dataset MS MARCO: https://microsoft.github.io/msmarco/
