# llm-semantic-router/Vela-1.0-Encoder-307M-Reranker

## Resumen

Vela-1.0-Encoder-307M-Reranker es un modelo reranker (clasificador de relevancia) basado en la arquitectura ModernBERT, desarrollado por el proyecto llm-semantic-router (vLLM Semantic Router). Su funcion es puntuar pares consulta-pasaje para reordenar resultados de recuperacion, seleccionar contexto en pipelines RAG y alimentar decisiones de enrutamiento semantico. Con 306.939.648 parametros y una ventana de contexto de 32.768 tokens, se posiciona como una pieza de infraestructura para sistemas de recuperacion de informacion mas que como un modelo generativo.

El modelo parte del encoder base vllm-sr/Vela-1.0-Encoder-307M y se ha afinado especificamente para la tarea de reranking. Incorpora soporte de representaciones Matryoshka, lo que permite truncar la dimensionalidad de las representaciones (hasta 768 dimensiones por defecto, con 22 capas) segun el compromiso entre coste y precision que requiera el despliegue. La model card declara cobertura multilingue en ingles, arabe, espanol, japones y chino.

Su relevancia actual radica en dos factores: por un lado, la ventana de 32K tokens permite reranking sobre pasajes largos o contextos extensos sin trocear agresivamente; por otro, se distribuye bajo licencia Apache 2.0 con pesos en safetensors y ONNX, lo que facilita su integracion en infraestructura de produccion propia. Las evaluaciones publicadas por el autor muestran mejoras sobre el reranker mmBERT de referencia en MIRACL (nDCG@10 de 87,11 frente a 80,47) y SciFact (91,21 frente a 85,51).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), con cabecera de clasificacion de relevancia |
| Parametros totales | 306.939.648 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (incluye consulta, pasaje y tokens especiales) |
| Tipos de cuantizacion | no disponible (la model card solo documenta ejecucion en FP32 para las evaluaciones) |
| Idiomas soportados | en, ar, es, ja, zh (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX; requiere `trust_remote_code=True` (custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de tipo ModernBERT con 22 capas y 768 dimensiones de representacion, sobre el que se anade una cabecera que produce una puntuacion escalar de relevancia por par consulta-pasaje. El modelo es un fine-tune del encoder vllm-sr/Vela-1.0-Encoder-307M, orientado a la tarea de reranking. La model card menciona soporte de representaciones Matryoshka, una tecnica que permite usar subconjuntos truncados de dimensiones manteniendo un rendimiento razonable, util para reducir coste de almacenamiento y latencia en busquedas vectoriales.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Las evaluaciones publicadas indican que el modelo se compara contra el reranker original mmBERT (vllm-sr/mmbert-rerank-32k-2d-matryoshka) sobre subconjuntos de desarrollo emparejados, con pools de candidatos identicos y entradas completas, usando 22 capas, 768 dimensiones y FP32. La model card incluye tareas de instruction retrieval de MTEB 2.20.12 (Core17, News21, Robust04), lo que sugiere que el entrenamiento contempla la sensibilidad a instrucciones en la consulta.

## Capacidades

- Reranking de pares consulta-pasaje: produce una puntuacion de relevancia por pasaje, con puntuaciones mayores indicando mayor relevancia.
- Recuperacion y RAG: reordenamiento de candidatos recuperados por un retriever de primera etapa y seleccion de contexto para el modelo generativo.
- Contexto largo: evaluacion y uso hasta 32.768 tokens, lo que permite puntuar pasajes extensos o documentos completos sin truncado agresivo.
- Multilingue: cobertura declarada de ingles, arabe, espanol, japones y chino; las evaluaciones MIRACL cubren precisamente esos cuatro idiomas no ingleses.
- Matryoshka: posibilidad de truncar la dimensionalidad de las representaciones para ajustar coste y precision.
- Sensibilidad a instrucciones: evaluado en tareas de instruction retrieval de MTEB, lo que indica capacidad de adaptar el criterio de relevancia a una instruccion dada.
- Integracion en routers semanticos: pensado para alimentar decisiones de enrutamiento y seleccion de contexto en el stack vLLM Semantic Router.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso; su salida es una puntuacion de relevancia.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion densa o hibrida, el modelo reordena los candidatos por relevancia antes de construir el prompt; con 32K tokens de contexto puede puntuar pasajes largos sin trocear.
- Seleccion de contexto en agentes: dado un historial o un conjunto de documentos candidatos, el modelo puntua que fragmentos deben entrar en la ventana del modelo generativo, reduciendo coste y ruido.
- Enrutamiento semantico de consultas: en un router de modelos o herramientas, las puntuaciones de relevancia permiten decidir que ruta, indice o coleccion atender mejor una consulta.
- Busqueda documental multilingue: con cobertura de en, ar, es, ja y zh, sirve para reordenar resultados en buscadores corporativos con corpus en varios idiomas.
- Verificacion de evidencia en QA sobre documentos largos: puntuar pares pregunta-fragmento para tareas tipo QASPER, donde la respuesta esta enterrada en papers extensos.
- Filtrado de candidatos en sistemas de recomendacion de contenido textual: puntuar articulos o entradas contra el perfil o la consulta del usuario antes de la presentacion final.
- Despliegue en CPU o GPU modestas: al ser un encoder de 307M, puede servirse con ONNX o text-embeddings-inference en hardware contenido, lo que lo hace apto para entornos con presupuesto limitado.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (puntuaciones x100, mayor es mejor), comparados con el reranker mmBERT original:

| Evaluacion | Metrica | mmBERT original | Vela |
|---|---|---:|---:|
| MIRACL (320 consultas, 4 idiomas) | nDCG@10 | 80,47 | 87,11 |
| Natural Questions (128 consultas) | nDCG@10 | 97,86 | 99,13 |
| SciFact (48 consultas, 5.183 documentos) | nDCG@10 | 85,51 | 91,21 |
| QASPER (64 consultas) | nDCG@10 | 56,73 | 62,86 |
| Contexto controlado 4K-32K (288 pares) | Pair accuracy | 55,21 | 62,50 |
| Subconjunto 32K (72 pares) | Pair accuracy | 56,94 | 56,94 |
| Subconjunto 32K posicion final (24 pares) | Pair accuracy | 54,17 | 54,17 |

Tareas seleccionadas de instruction retrieval de MTEB 2.20.12:

| Tarea | Metrica | mmBERT original | Vela |
|---|---|---:|---:|
| Core17InstructionRetrieval | p-MRR | 1,92 | 2,37 |
| News21InstructionRetrieval | p-MRR | 6,56 | 3,23 |
| Robust04InstructionRetrieval | p-MRR | -1,06 | 2,25 |

Advertencias del propio autor: los resultados corresponden a subconjuntos de desarrollo emparejados con pools de candidatos identicos y entradas completas, no a una puntuacion MTEB completa ni a un ranking. El conjunto de contexto prueba 24 consultas en cuatro longitudes y tres posiciones, y sus vistas no son ejemplos independientes. En News21 el modelo empeora frente a la referencia (3,23 frente a 6,56).

## Requisitos de hardware

- VRAM estimada: en FP32, los 306,9M de parametros ocupan aproximadamente 1,2 GB solo en pesos; con activaciones y overhead de inferencia conviene reservar entre 2 y 4 GB. En FP16/BF16 el peso baja a unos 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para lotes grandes o pasajes de 32K tokens, una A100 o H100 reduce la latencia de forma notable.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 8 GB o mas; tambien en CPU para cargas moderadas.
- Opciones de despliegue: transformers con `trust_remote_code=True`, ONNX Runtime (hay pesos ONNX en el repo), text-embeddings-inference (tag `text-embeddings-inference`), y despliegue en CPU con PyTorch. La model card indica usar builds de PyTorch con ROCm para GPUs AMD.
- Latencia y throughput: no disponible en la informacion proporcionada. Como referencia estructural, un encoder de 22 capas y 768 dimensiones es sensible al numero de tokens por par; los pares de 32K tokens son los mas costosos y conviene procesarlos en lotes pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Vela-1.0-Encoder-307M-Reranker | 307M | 32.768 | Apache 2.0 | Reranker ModernBERT multilingue con Matryoshka; mejor nDCG@10 en MIRACL, NQ, SciFact y QASPER que su referencia |
| mmBERT Reranker (vllm-sr/mmbert-rerank-32k-2d-matryoshka) | no disponible | 32K | no disponible | Referencia directa del autor; peor en la mayoria de tareas, mejor en News21InstructionRetrieval |
| BGE Reranker v2 (familia) | ~278M (variante base) | 512 tokens tipicamente | MIT (segun variante) | Reranker cross-encoder popular para RAG; contexto mucho menor, lo que limita pasajes largos |
| Cohere Rerank (API) | no disponible | no disponible | propietaria | Servicio gestionado; no comparable en despliegue local ni en licencia abierta |

La comparacion con BGE y Cohere se ofrece como referencia de categoria; no se dispone de resultados de benchmarks cruzados en la informacion proporcionada, por lo que no deben interpretarse como una comparacion directa de rendimiento.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni genera texto; solo produce puntuaciones de relevancia. Usarlo fuera de esa tarea dara resultados sin sentido.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de puntuaciones mal calibradas fuera de la distribucion de entrenamiento; conviene validar umbrales sobre datos propios.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible. Al entrenarse sobre corpus de recuperacion, puede heredar sesgos de esos datos.
- Cobertura idiomatica limitada a en, ar, es, ja y zh segun la model card; el rendimiento en otros idiomas no esta documentado.
- En contextos de 32K el modelo no mejora a la referencia en los subconjuntos publicados (56,94 frente a 56,94 y 54,17 frente a 54,17), y empeora en News21InstructionRetrieval; no asumir ganancias uniformes en todas las tareas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio del autor; auditar antes de desplegar en produccion.
- El repo ocupa 11,8 GB, lo que sugiere la presencia de multiples formatos (safetensors, ONNX); planificar el almacenamiento en consecuencia.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y de los datasets de entrenamiento si se redistribuye.
- La model card advierte que los resultados describen tareas y subconjuntos concretos, no una evaluacion MTEB completa; no presentarlos como ranking general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llm-semantic-router/Vela-1.0-Encoder-307M-Reranker
- Modelo base: https://huggingface.co/vllm-sr/Vela-1.0-Encoder-307M
- Reranker de referencia mmBERT: https://huggingface.co/vllm-sr/mmbert-rerank-32k-2d-matryoshka
- Coleccion Vela 1.0 Router Models: https://huggingface.co/collections/vllm-sr/vela-10-router-models-6aa555ba70cc6997d6d67798
- Documentacion de vLLM Semantic Router: https://vllm-sr.ai/
- Blog: https://vllm-sr.ai/blog/
- Repositorio GitHub: https://github.com/vllm-project/semantic-router
- Slack del proyecto: https://vllm-dev.slack.com/archives/C09CTGF8KCN
