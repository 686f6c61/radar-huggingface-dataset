# Droidrive/bge-small-en-v1.5-fast-query

## Resumen

Droidrive/bge-small-en-v1.5-fast-query es un encoder de consultas en inglés derivado de BAAI/bge-small-en-v1.5, distribuido en formato ONNX y pensado para acelerar la fase de codificación de preguntas en un pipeline de búsqueda semántica. El autor (Droidrive Inc.) ha destilado el modelo original de 12 capas a una red de 6 capas que produce vectores CLS de 384 dimensiones, L2-normalizados, compatibles con un índice de documentos ya construido con el modelo base.

La propuesta es quirúrgica: no se reemplaza el encoder de documentos, sino solo el de consultas. Según la model card, en un host CPU con un único hilo el tiempo mediano desde la pregunta en bruto hasta el ranking de pasajes cayó de 15,974 ms a 8,506 ms (un 46,8 % menos), a costa de una caída media de nDCG@10 de 0,808552 a 0,806657 sobre 798 preguntas de MIRACL en inglés. El repo ocupa unos 0,1 GB y se publica bajo licencia MIT.

Su relevancia radica en que ejemplifica una técnica práctica de despliegue: destilación selectiva de capas para reducir latencia en el lado de la consulta sin reindexar la colección, algo útil en sistemas de recuperación con alto QPS y presupuesto de CPU limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), 6 capas (subconjunto de las 12 originales: bloques 0, 2, 4, 7, 9 y 11) |
| Parametros totales | No disponible (repo de 0,1 GB en ONNX; el modelo base BGE-small tiene ~33 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (incluye instrucción y tokens especiales) |
| Tipos de cuantizacion | No disponible (se distribuye un grafo ONNX; la model card menciona alternativas qint8 dinámica y Qdrant como comparación, no como variantes publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (Copyright 2026 Droidrive Inc.; incluye aviso MIT de FlagEmbedding) |
| Formato de pesos | ONNX (model.onnx) + tokenizer BERT; sin safetensors ni GGUF publicados |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 6 capas obtenido copiando los bloques 0, 2, 4, 7, 9 y 11 de BAAI/bge-small-en-v1.5 (revisión 5c38ec7c405ec4b44b94cc5a9bb96e735b38267a) y entrenándolos para reproducir los vectores de consulta del modelo original. La salida es el token CLS del último estado oculto, de 384 dimensiones, normalizado L2, de modo que es directamente compatible con los vectores de documento generados por el BGE original (que usa título + espacio + pasaje, sin instrucción).

El entrenamiento usó 8.982 preguntas generadas y 105.706 extractos cortos del split de entrenamiento en inglés de Shitao/MLDR (fuente: Wikipedia en inglés). La época 14 se seleccionó sobre datos de desarrollo antes del test independiente. El tokenizador es el del modelo BGE original (BertTokenizerFast). La instrucción de consulta recomendada es "Represent this sentence for searching relevant passages: " y debe mantenerse, junto con el espacio posterior, dentro del límite de 512 tokens. El grafo medido tiene SHA-256 c04e36d31867d06ea19c52c7ac67cb891e90ab866ec9fd3c291ee725c0177d25.

## Capacidades

- Extracción de características de texto (feature-extraction) para similitud de frases y búsqueda semántica.
- Codificación de consultas en inglés a vectores CLS de 384 dimensiones, L2-normalizados.
- Compatibilidad directa con índices de documentos construidos con BAAI/bge-small-en-v1.5 (producto escalar sobre vectores normalizados).
- Ejecución en CPU mediante ONNX Runtime (CPUExecutionProvider), con control de hilos intra/inter operación.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No tiene modo de pensamiento, visión, audio ni capacidades multimodales.
- Multilingüe: no; solo inglés.

## Casos de uso

- Búsqueda semántica de alta concurrencia sobre un índice BGE existente: se sustituye solo el encoder de consultas por este grafo de 6 capas, manteniendo los vectores de documento del BGE-small original, con una reducción mediana del 46,8 % en el tiempo de codificación y ranking por pregunta en CPU de un hilo.
- Sistemas RAG con presupuesto de CPU: en despliegues sin GPU, la fase de query encoding suele ser cuello de botella; este modelo reduce la latencia mediana de 15,974 ms a 8,506 ms por consulta en el entorno medido.
- Atención al cliente con FAQ indexadas: preguntas cortas en inglés se codifican y se comparan con pasajes previamente indexados mediante np.argsort(-(docs @ query), kind="stable"), sin reindexar la base de conocimiento.
- Motores de búsqueda documental interna (bibliotecas, manuales, bases de conocimiento): la ventana de 512 tokens cubre consultas con instrucción y términos especiales, suficiente para preguntas típicas de usuario.
- Evaluación offline de pipelines de recuperación: al ser un ONNX ligero (91.324.601 bytes frente a 134.037.628 del ONNX oficial), se puede empaquetar en contenedores pequeños para tests de regresión de ranking.
- Servicios edge o embebidos en Python 3.12 con onnxruntime 1.19.2 y numpy 2.4.6: el modelo cabe en 0,1 GB de repo y no requiere GPU, lo que facilita despliegues en máquinas modestas.

## Benchmarks y rendimiento

| Metrica | Este modelo (6 capas ONNX) | BGE-small-en-v1.5 ONNX oficial (12 capas) | Diferencia |
|---|---|---|---|
| Tiempo mediano por pregunta (1 hilo CPU) | 8,506 ms | 15,974 ms | −46,8 % (ratio 1,878; IC 95 % 1,842–1,900) |
| Percentil 95 del tiempo | 10,688 ms | 20,032 ms | −46,6 % |
| nDCG@10 medio (798 preguntas MIRACL en inglés) | 0,806657 | 0,808552 | −0,001896 (IC 95 % −0,008035 a +0,004212) |
| Tamano de ficheros de consulta | 91.324.601 bytes | 134.037.628 bytes | −31,9 % |

Condiciones de la medición: un host CPU, un hilo, tres calentamientos y cinco pasadas sobre 128 preguntas en inglés; excluye carga del modelo, construcción del índice y recuperación inicial de candidatos. Alternativas comparadas en la model card: Qdrant (46,780 ms medianos) y qint8 dinámica (19,247 ms medianos), ambas con puntuaciones medias de ranking ligeramente superiores a este grafo. No hay resultados de MMLU, HumanEval ni GSM8K: el modelo no es generativo.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecución en CPU con ONNX Runtime. El repo ocupa 0,1 GB y los ficheros de consulta medidos pesan 91.324.601 bytes.
- GPU recomendadas: no disponibles; la model card solo documenta CPUExecutionProvider. Al ser un encoder de 6 capas y ~33 M de parámetros (heredados del base), cabría en cualquier GPU consumer si se exportara a otro runtime, pero no hay datos publicados.
- Cabe en GPU consumer: sí, por tamaño, aunque no hay mediciones publicadas en GPU.
- Opciones de despliegue: onnxruntime (documentado), con numpy 2.4.6, transformers 4.45.2, tokenizers 0.20.3 y huggingface-hub 0.36.2 sobre Python 3.12. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un encoder ONNX).
- Latencia y throughput: mediana de 8,506 ms por pregunta y percentil 95 de 10,688 ms en el entorno medido (1 hilo CPU, 128 preguntas). Sin datos de throughput para otros hosts o idiomas.

## Comparativa con modelos similares

| Modelo | Parametros / capas | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Droidrive/bge-small-en-v1.5-fast-query | 6 capas (destilado de BGE-small) | 512 tokens | nDCG@10 0,806657 en MIRACL (798 preguntas) | MIT | ONNX en HF |
| BAAI/bge-small-en-v1.5 (ONNX oficial) | 12 capas, ~33 M | 512 tokens | nDCG@10 0,808552 en el mismo test | MIT | ONNX en HF |
| Alternativa Qdrant (mencionada en la card) | No disponible | No disponible | Puntuación media ligeramente superior; mediana 46,780 ms | No disponible | No disponible |
| Alternativa qint8 dinámica (mencionada en la card) | No disponible | No disponible | Puntuación media ligeramente superior; mediana 19,247 ms | No disponible | No disponible |

## Limitaciones y advertencias

- Solo inglés: no hay mediciones de velocidad ni calidad para otros idiomas.
- La calidad de ranking puede degradarse ligeramente (caída media de nDCG@10 de ~0,0019); los rangos individuales pueden cambiar.
- Debe usarse únicamente como encoder de consultas: si se añaden o modifican documentos hay que reindexar con el modelo original de 12 capas BAAI/bge-small-en-v1.5.
- La instrucción "Represent this sentence for searching relevant passages: " y el espacio posterior deben mantenerse; el límite de 512 tokens incluye instrucción y tokens especiales.
- Las mediciones cubren solo un pool pequeño por pregunta y excluyen carga de modelo, construcción de índice y recuperación inicial; el coste y la calidad de buscar en una colección completa quedan abiertos.
- No hay mediciones en otros hosts, GPU ni idiomas; un modelo relacionado de 10 capas probado sobre 800 preguntas distintas no permite concluir cuál de los dos estudiantes ordena mejor los mismos documentos.
- Riesgo de alucinación: no aplica directamente (no genera texto), pero sí riesgo de recuperación errónea por vectores de consulta aproximados.
- Licencia MIT: uso comercial permitido, con obligación de conservar los avisos de copyright (Droidrive Inc. y FlagEmbedding). Los datos de MIRACL y corpus asociados declaran Apache-2.0.
- El modelo no se ha publicado con pesos safetensors ni GGUF; la integración queda ligada a ONNX Runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Droidrive/bge-small-en-v1.5-fast-query
- Modelo base BGE-small-en-v1.5: https://huggingface.co/BAAI/bge-small-en-v1.5/tree/5c38ec7c405ec4b44b94cc5a9bb96e735b38267a
- Dataset MLDR: https://huggingface.co/datasets/Shitao/MLDR/tree/d67138e705d963e346253a80e59676ddb418810a
- Repositorio FlagEmbedding (referenciado en la licencia): no disponible como URL en la información proporcionada
