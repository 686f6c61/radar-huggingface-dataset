# adilsazeez/minilm-insuranceqa-policyqa

## Resumen

minilm-insuranceqa-policyqa es un modelo de embeddings de frases (sentence transformer) obtenido por fine-tuning de sentence-transformers/all-MiniLM-L6-v2 sobre el conjunto de datos InsuranceQA V2. Lo desarrolla adilsazeez en el marco de un proyecto de curso (CS584) del Stevens Institute of Technology. Su propósito no es generar texto, sino producir representaciones vectoriales densas para recuperación de respuestas en el dominio de seguros: dada una pregunta de un cliente, el modelo debe situar en el espacio vectorial la respuesta correcta entre un corpus de 27.413 respuestas candidatas.

El modelo parte de una arquitectura BERT de tipo MiniLM con 22.713.216 parámetros y una ventana de contexto de 512 tokens, heredada del modelo base. El ajuste fino es ligero (3 épocas, batch de 64, learning rate 2e-5) y está orientado exclusivamente al inglés. Su relevancia es acotada: se trata de un artefacto de investigación docente, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin documentación más allá de la model card.

No es un modelo generativo ni un asistente conversacional: es un componente de un pipeline RAG (retrieval-augmented generation) o de búsqueda semántica. Cualquier evaluación de sus capacidades debe entenderse en ese marco restringido de similitud semántica y recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM), derivado de all-MiniLM-L6-v2 |
| Parametros totales | 22.713.216 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada del modelo base MiniLM-L6) |
| Tipos de cuantizacion | no disponible (compatible con cuantizacion estándar de sentence-transformers/ONNX, sin variantes publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension de embedding | 384 (por herencia de MiniLM-L6-v2) |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity / feature-extraction |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional basado en BERT, concretamente la variante MiniLM de 6 capas y 384 dimensiones ocultas que constituye all-MiniLM-L6-v2. No incorpora mecanismos de atención lineal, decodificación especulativa ni componentes SSM o híbridos. Produce un vector de 384 dimensiones por secuencia de entrada, normalizable para similitud coseno.

El entrenamiento consistió en un fine-tuning supervisado con pares (pregunta, respuesta correcta) del split de entrenamiento de InsuranceQA V2, durante 3 épocas con batch size 64 y learning rate 2e-5. Según la model card, la configuración se seleccionó sobre el split de validación maximizando MRR y usando Hit@20 como criterio de desempate, y el split de test se evaluó únicamente después de fijar esa elección. No se documenta el uso de RLHF, DPO, destilación adicional ni aumentación de datos; tampoco se especifica el número total de tokens de entrenamiento ni la composición detallada del corpus más allá de InsuranceQA V2.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación densa.
- Ranking de respuestas candidatas frente a una pregunta de entrada (retrieval en un corpus cerrado).
- Búsqueda semántica sobre documentación de pólizas y preguntas frecuentes de seguros en inglés.
- Extracción de características (feature-extraction) para clasificación o clustering aguas abajo.
- Integración en pipelines de sentence-transformers, así como en Text Embeddings Inference (TEI) y endpoints compatibles.
- Capacidad multilingüe: limitada al inglés; no se declara soporte de otros idiomas.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Recuperación de respuestas en un chatbot de atención al cliente de seguros: el modelo indexa un corpus de respuestas de pólizas y devuelve las más similares a la consulta del usuario; con Hit@10 de 0,750 sobre InsuranceQA V2, es adecuado cuando se re-rankean los 10-20 primeros candidatos y se deja la respuesta final a un modelo generativo.
- Búsqueda semántica en bases de conocimiento internas de aseguradoras: permite localizar la cláusula o respuesta relevante a partir de una pregunta en lenguaje natural, sin depender de coincidencia exacta de palabras clave.
- Componente de recuperación en un pipeline RAG: el embedding generado alimenta un índice vectorial (FAISS, Qdrant, pgvector) y los documentos recuperados se pasan a un LLM para la respuesta final.
- Deduplicación y clustering de preguntas frecuentes: agrupando embeddings de preguntas similares se pueden consolidar FAQs redundantes en un portal de seguros.
- Clasificación y enrutado de tickets de soporte: los embeddings sirven como entrada a un clasificador que asigna cada consulta a la cola o al producto correspondiente.
- Evaluación de similitud entre pares pregunta-respuesta en control de calidad de contenidos: útil para detectar respuestas duplicadas o inconsistentes en una base de conocimiento.
- Prototipado académico de sistemas de retrieval en dominios especializados: sirve como referencia de fine-tuning ligero sobre MiniLM para experimentos docentes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 2.000 preguntas del split de test de InsuranceQA V2, cada una rankeada contra las 27.413 respuestas del corpus:

| Metrica | Valor |
|---|---:|
| Hit@1 | 0,389 |
| Hit@5 | 0,656 |
| Hit@10 | 0,750 |
| Hit@20 | 0,831 |
| MRR@100 | 0,512 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas generativas, ya que el modelo no es generativo. Tampoco se aportan comparaciones directas con el modelo base sin fine-tuning ni con otros retrievers sobre el mismo corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en precisión completa (22,7 M de parámetros en fp32); en torno a 0,1-0,2 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o RTX 4090 puede servir múltiples instancias en paralelo. En CPU, la inferencia es viable para cargas moderadas.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 o incluso una iGPU con suficiente memoria compartida.
- Opciones de despliegue: sentence-transformers (Python), Text Embeddings Inference (TEI), ONNX Runtime, y exportación a formatos compatibles con FAISS o índices vectoriales externos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Enfoque |
|---|---|---|---|---|---|
| minilm-insuranceqa-policyqa | 22,7 M | 512 | 384 | no disponible | Retrieval especializado en seguros (fine-tuning) |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 512 | 384 | Apache 2.0 | Embeddings generalistas |
| BAAI/bge-small-en-v1.5 | ~33 M | 512 | 384 | MIT | Embeddings generalistas con buen rendimiento en retrieval |
| intfloat/e5-small-v2 | ~33 M | 512 | 384 | MIT | Embeddings generalistas optimizados para retrieval |

La comparación de rendimiento con estas alternativas sobre InsuranceQA V2 no está disponible en la información proporcionada. El modelo se distingue únicamente por su especialización en el dominio, a costa de perder generalidad y de carecer de licencia declarada.

## Limitaciones y advertencias

- Modelo de investigación docente: cero descargas y cero likes en el momento de la consulta, sin mantenimiento ni validación externa.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el modelo base es Apache 2.0, pero el fine-tuning no especifica términos.
- Especializado exclusivamente en inglés; no soporta consultas en castellano ni en otros idiomas.
- Dominio restringido a seguros (InsuranceQA V2): el rendimiento fuera de ese dominio no está evaluado y probablemente degrade de forma notable.
- Ventana de contexto de 512 tokens: insuficiente para documentos largos de pólizas sin troceado previo.
- Riesgo de recuperación incorrecta: con Hit@1 de 0,389, más de la mitad de las consultas no sitúan la respuesta correcta en primera posición; en producción conviene re-rankear o usar un LLM generativo sobre los candidatos recuperados.
- No es un modelo generativo: no produce respuestas, solo vectores; cualquier uso conversacional requiere un componente adicional.
- No se documentan sesgos específicos, pero el corpus InsuranceQA V2 puede reflejar sesgos del dominio asegurador estadounidense y de su terminología.
- Riesgo de alucinación no aplica directamente al modelo, pero sí al sistema completo que lo use si el LLM generativo no se ancla a los documentos recuperados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adilsazeez/minilm-insuranceqa-policyqa
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Libreria sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- Dataset InsuranceQA V2: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio del proyecto CS584: no disponible en la información proporcionada
