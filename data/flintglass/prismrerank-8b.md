# flintglass/PrismRerank-8B

## Resumen

PrismRerank-8B es un modelo de reranking para pipelines de recuperación aumentada por generación (RAG) desarrollado por flintglass, construido mediante ajuste fino sobre Qwen/Qwen3-Reranker-8B. Su función es reordenar documentos candidatos devueltos por un recuperador de primera fase (retrieval), asignando una puntuación de relevancia a cada par consulta-documento. Se distribuye bajo licencia Apache-2.0 y está entrenado sin datos de MS MARCO, lo que el autor presenta como una garantía de procedencia comercial segura.

El modelo emplea una arquitectura transformer decoder-only de 8.188.548.096 parámetros (8,19 mil millones) y una ventana de contexto de 32K tokens, según declara el autor. El reranking se implementa como una tarea de clasificación binaria: el modelo recibe un prompt con instrucción, consulta y documento, y se calcula la probabilidad del token "yes" frente a "no" mediante softmax sobre los logits del último paso.

Su relevancia actual reside en que cubre un nicho concreto del stack RAG: rerankers multilingües con contexto largo y licencia permisiva para uso comercial. El autor reporta mejoras marginales pero consistentes sobre el modelo base en siete benchmarks zero-shot, y una suite simétrica de tres tamaños (0,6B, 4B y 8B) con la misma ventana de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-Reranker-8B) |
| Parametros totales | 8.188.548.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (declarado por el autor; el quickstart trunca a 8192) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 (repo separado); bfloat16 en safetensors |
| Idiomas soportados | Multilingüe; declarados: en, ar, bn, fi, id, ja, ko, ru, sw, te, th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Reranker-8B, un transformer decoder-only de la familia Qwen3, y se ajusta como clasificador de relevancia punto a punto. La inferencia aplica una plantilla de chat con instrucción de sistema, instrucción de tarea, consulta y documento, seguida de etiquetas think vacías antes de la respuesta. La puntuación se obtiene comparando los logits de los tokens "yes" y "no" al final de la secuencia, lo que evita generar texto completo y reduce el coste por par evaluado.

Según la model card, el entrenamiento utiliza un 0% de MS MARCO y combina corpus con licencias permisivas (Apache-2.0, MIT, CC-BY) junto con el dataset flintglass/PrismRetrieve-Hard-Corpus, que aporta negativos duros de tipo misma-entidad en contexto empresarial. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. El autor tampoco detalla innovaciones arquitectónicas propias más allá del ajuste fino y la estrategia de negativos duros.

## Capacidades

- Reranking de documentos: puntuación de relevancia consulta-documento mediante probabilidad del token "yes".
- Contexto largo: ventana declarada de 32K tokens, adecuada para pasajes extensos o documentos completos.
- Multilingüe: evaluación en 11 idiomas (Mr. TyDi) y etiquetas de idioma para en, ar, bn, fi, id, ja, ko, ru, sw, te y th.
- Instrucciones de tarea: acepta una instrucción de tarea configurable que condiciona el criterio de relevancia.
- Integración con transformers: compatible con AutoModelForCausalLM y AutoTokenizer, y con text-generation-inference según las etiquetas.
- Cuantización GGUF: disponible en Q4_K_M, Q5_K_M, Q6_K y Q8_0 para despliegue en CPU o GPU con llama.cpp.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Reranking en pipelines RAG empresariales: tras una recuperación densa o híbrida, el modelo reordena los candidatos con contexto de hasta 32K tokens, lo que permite evaluar pasajes largos sin truncar y mejorar la precisión del contexto entregado al generador.
- Búsqueda documental multilingüe: con soporte declarado para 11 idiomas, se puede usar para reordenar resultados en sistemas de búsqueda que atienden consultas en varios idiomas con un único modelo.
- Atención al cliente sobre base de conocimiento: el reranker selecciona los fragmentos más relevantes de manuales y FAQs antes de que un LLM genere la respuesta, reduciendo alucinaciones por contexto irrelevante.
- Búsqueda legal o financiera de precisión: el uso de negativos duros de misma entidad encaja con dominios donde documentos similares difieren en detalles críticos (fechas, cifras, partes contratantes).
- Evaluación de recuperación en CI: al ser Apache-2.0 y de tamaño medio, se puede integrar en pipelines de evaluación automatizada de sistemas de búsqueda sin coste de licencia.
- Despliegue en infraestructura propia con cuantización: las versiones GGUF permiten ejecutar el reranker en servidores sin GPU de gama alta o en CPU, manteniendo la ventana de contexto.
- Filtrado de candidatos en motores de recomendación de contenido textual: reordena artículos o documentos según una consulta o perfil de usuario expresado en lenguaje natural.

## Benchmarks y rendimiento

Resultados reportados por el autor (zero-shot, NDCG@10 salvo indicación):

| Benchmark | Consultas | Qwen3-Reranker-8B (base) | PrismRerank-8B | Delta |
|---|---:|---:|---:|---:|
| BEIR SciFact | 300 | 0,7668 | 0,7722 | +0,54 pts |
| BEIR NFCorpus | 298 | 0,4217 | 0,4240 | +0,23 pts |
| BEIR FiQA | 500 | 0,3995 | 0,4078 | +0,83 pts |
| BEIR ArguAna | 500 | 0,6159 | 0,6397 | +2,38 pts |
| BEIR TREC-COVID | 50 | 0,8105 | 0,8276 | +1,71 pts |
| Mr. TyDi (11 idiomas) | 550 | 0,9940 | 0,9953 | +0,13 pts |
| LongDoc-8K | 300 | 0,9798 | 0,9838 | +0,40 pts |
| Media BEIR-5 zero-shot | 1.648 | 0,6029 | 0,6143 | +1,14 pts |
| Media All-7 zero-shot | 2.448 | 0,7126 | 0,7215 | +0,89 pts |
| OOD PrismRetrieve-Hard Top-1 / MRR@4 | 800 | 99,25% / 0,9962 | 100,00% / 1,0000 | +0,75 pts |

Estos datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente en la información disponible. El resultado perfecto en el conjunto OOD PrismRetrieve-Hard debe interpretarse con cautela, ya que el mismo dataset se usó en el entrenamiento según la propia model card.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16,4 GB solo para pesos, más memoria para activaciones y KV cache; en la práctica se recomienda al menos 24 GB para secuencias largas.
- VRAM con cuantización GGUF: Q8_0 en torno a 8-9 GB, Q6_K alrededor de 7 GB, Q5_K_M cerca de 6 GB y Q4_K_M aproximadamente 5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bfloat16 con contexto largo; RTX 4090 (24 GB) es viable en bfloat16 con lotes pequeños o con cuantización.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantización Q4/Q5, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 de 12 GB.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), llama.cpp y Ollama mediante los GGUF del repo flintglass/PrismRerank-8B-GGUF; vLLM no está confirmado en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PrismRerank-8B | 8,19B | 32K (declarado) | Apache-2.0 | Ajuste sin MS MARCO; suite 0,6B/4B/8B |
| Qwen3-Reranker-8B (base) | ~8B | 32K | Apache-2.0 | Modelo de partida; el autor reporta mejoras de +0,89 pts de media |
| PrismRerank-4B | ~4B | 32K (declarado) | Apache-2.0 | Versión menor de la misma suite, menor coste de inferencia |
| PrismRerank-0.6B | ~0,6B | 32K (declarado) | Apache-2.0 | Versión ligera para despliegue en CPU o GPUs pequeñas |

No se dispone en la información proporcionada de comparaciones con rerankers de otros desarrolladores (por ejemplo, de la familia BGE o Cohere Rerank), por lo que la comparativa se limita a los modelos de la misma suite y al modelo base.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; las mejoras sobre el modelo base son pequeñas (inferiores a 2,4 puntos en todos los casos).
- El resultado de 100% Top-1 en PrismRetrieve-Hard procede de un dataset que también se usó en el entrenamiento, por lo que no constituye una evaluación out-of-distribution limpia pese a la denominación del autor.
- No se documentan análisis de sesgos; al derivar de Qwen3, puede heredar sesgos del modelo base y de los corpus de entrenamiento.
- Riesgo de alucinación no aplica directamente a la tarea de clasificación binaria, pero el modelo puede asignar puntuaciones de relevancia erróneas en dominios alejados de los datos de entrenamiento.
- La ventana de 32K está declarada por el autor, pero el ejemplo de uso trunca a 8192 tokens; conviene validar el comportamiento real en contextos largos.
- La lista de idiomas soportados no incluye explícitamente el español, aunque la etiqueta "multilingual" y la evaluación en 11 idiomas sugieren cierta cobertura; no hay datos específicos de rendimiento en castellano.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la procedencia de todos los corpus de entrenamiento más allá de su declaración.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRerank-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-8B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismRerank-8B-GGUF
- Dataset de negativos duros: https://huggingface.co/datasets/flintglass/PrismRetrieve-Hard-Corpus
- Versión 0.6B: https://huggingface.co/flintglass/PrismRerank-0.6B
- Versión 4B: https://huggingface.co/flintglass/PrismRerank-4B
- Colección del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
