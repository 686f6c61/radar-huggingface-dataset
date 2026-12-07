# chrystian-yunus/multilingual-e5-base-jkn-id-v1

## Resumen

multilingual-e5-base-jkn-id-v1 es un modelo de embeddings de frases (sentence embeddings) obtenido mediante fine-tuning de intfloat/multilingual-e5-base, un transformer XLM-RoBERTa de 278 millones de parametros. Lo desarrolla el usuario chrystian-yunus y esta especializado en recuperacion de informacion sobre documentos normativos sanitarios de Indonesia, concretamente el reglamento Permenkes No. 16 de 2024 sobre el sistema de derivacion de servicios de salud. El modelo resuelve el problema de la busqueda semantica en un dominio muy especifico: emparejar consultas en indonesio coloquial con pasajes de texto legal.

El modelo parte de la familia E5 multilingue, disenada para tareas de recuperacion densa con prefijos de instruccion ("query:" y "passage:"). El fine-tuning se realizo con un conjunto de datos reducido de 687 ejemplos y la funcion de perdida MultipleNegativesRankingLoss, una tecnica habitual en sentence-transformers para entrenar con pares positivos y negativos en lote. El resultado es un encoder de 278 millones de parametros que genera vectores densos de 768 dimensiones, aptos para similitud coseno.

Su relevancia es acotada pero clara: demuestra como un modelo base multilingue puede adaptarse con muy pocos datos a un corpus normativo concreto, mejorando el emparejamiento semantico en un dominio tecnico y con vocabulario juridico-administrativo. Es un ejemplo de ajuste eficiente y de bajo coste para busqueda documental en una lengua de recursos limitados como el indonesio, y sirve como referencia para pipelines de RAG sobre normativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer XLM-RoBERTa (encoder), base de intfloat/multilingual-e5-base |
| Parametros totales | 278.043.648 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base E5; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32; compatible con cuantizacion posterior) |
| Idiomas soportados | no disponible de forma explicita; entrenado sobre corpus en indonesio (jkn/id) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension del embedding | no disponible en la model card (el modelo base E5 produce 768 dimensiones) |
| Funcion de perdida | MultipleNegativesRankingLoss |
| Tamano del dataset de entrenamiento | 687 ejemplos |
| Tamano del repositorio | 1.1 GB |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa de 12 capas y 278 millones de parametros, inicializado desde intfloat/multilingual-e5-base. La familia E5 emplea entrenamiento contrastivo con pares consulta-pasaje y prefijos explicitos ("query:" para la consulta y "passage:" para el documento), lo que permite una recuperacion densa sin necesidad de un reranker separado. El fine-tuning se realizo con la libreria sentence-transformers y la perdida MultipleNegativesRankingLoss, que trata los demas ejemplos del lote como negativos implicitos.

El conjunto de entrenamiento consta de 687 ejemplos, un volumen muy reducido que sugiere un ajuste de dominio especifico mas que un reentrenamiento general. Los ejemplos de la model card muestran pares consulta-pasaje sobre el reglamento Permenkes No. 16 de 2024, con consultas en indonesio coloquial y pasajes de texto legal estructurado por articulos y capitulos. No se documentan fases de RLHF ni DPO, ni detalles sobre la composicion completa del dataset, la longitud de contexto usada durante el entrenamiento o el numero de tokens procesados.

## Capacidades

- Generacion de embeddings densos de frases y pasajes para similitud semantica y recuperacion de informacion.
- Busqueda semantica consulta-pasaje en indonesio sobre textos normativos y administrativos.
- Extraccion de caracteristicas (feature-extraction) para pipelines de RAG y sistemas de preguntas y respuestas.
- Emparejamiento de lenguaje coloquial con terminologia juridica formal.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- Soporte multilingue potencial heredado del modelo base E5, aunque no verificado en la model card.
- No soporta tool calling, agentes, vision ni audio: es un encoder, no un modelo generativo.

## Casos de uso

- Busqueda documental en normativa sanitaria: indexar articulos del Permenkes No. 16 de 2024 y recuperar los pasajes relevantes ante consultas en indonesio coloquial, gracias al ajuste de dominio con pares consulta-pasaje.
- Sistemas de preguntas y respuestas sobre reglamentos: usar los embeddings como etapa de recuperacion en un pipeline RAG que alimente a un modelo generativo con los fragmentos legales mas pertinentes.
- Asistencia a personal administrativo sanitario: permitir que un operador formule preguntas en lenguaje natural y obtenga el articulo exacto que regula el procedimiento de derivacion.
- Clasificacion y agrupacion de fragmentos normativos: generar embeddings de cada articulo para clustering tematico o deduplicacion de contenido legal.
- Motor de busqueda interno para portales institucionales: sustituir la busqueda por palabras clave por similitud semantica en un corpus pequeno y controlado.
- Evaluacion de pipelines de recuperacion: servir como referencia de fine-tuning de bajo coste (687 ejemplos) para comparar con el modelo base E5 sin ajustar.
- Prototipado rapido de RAG en indonesio: desplegar con sentence-transformers o text-embeddings-inference en una sola GPU pequena.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, dataset "Unknown"):

| Metrica | Valor |
|---|---|
| Cosine Accuracy@1 | 0,6203 |
| Cosine Accuracy@3 | 0,8734 |
| Cosine Accuracy@5 | 0,9494 |
| Cosine Accuracy@10 | 1,0000 |
| Cosine Precision@1 | 0,6203 |
| Cosine Precision@3 | 0,2911 |
| Cosine Precision@5 | 0,1899 |
| Cosine Precision@10 | 0,1000 |
| Cosine Recall@1 | 0,6203 |
| Cosine Recall@3 | 0,8734 |
| Cosine Recall@5 | 0,9494 |
| Cosine Recall@10 | 1,0000 |

No se han publicado comparaciones con otros modelos en la informacion disponible. Los valores de precision caen con k por construccion (precision@k se diluye al aumentar k), mientras que recall@10 alcanza 1,0 en el conjunto evaluado, lo que sugiere un conjunto de evaluacion pequeno.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB de pesos mas overhead de activaciones, en torno a 2-3 GB en total.
- VRAM estimada en FP16: alrededor de 0,6 GB de pesos; inferior a 2 GB con activaciones.
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequenos.
- GPU recomendadas para produccion: T4, L4, A10G o A100 si se necesita alto throughput; para un corpus pequeno basta una T4.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (etiqueta presente en el modelo), Hugging Face Inference Endpoints, ONNX Runtime y cuantizacion a int8.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 278M de parametros se espera un throughput alto en GPU, pero no hay cifras declaradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multilingual-e5-base-jkn-id-v1 | 278M | no disponible | Normativa sanitaria indonesia | no disponible | Hugging Face |
| intfloat/multilingual-e5-base | 278M | 512 tokens (modelo base E5) | Multilingue general | MIT (modelo base) | Hugging Face |
| intfloat/multilingual-e5-large | 560M | 512 tokens (modelo base E5) | Multilingue general | MIT (modelo base) | Hugging Face |

La comparativa con el modelo base es directa: este fine-tuning parte de multilingual-e5-base y anade especializacion en un corpus concreto a costa de posible perdida de generalidad. Frente a multilingual-e5-large, este modelo es mas ligero y rapido pero con menor capacidad general. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeno (687 ejemplos): riesgo de sobreajuste al dominio y de degradacion en consultas fuera del corpus normativo.
- Especializacion estrecha en el reglamento Permenkes No. 16 de 2024: su rendimiento en otros dominios o en indonesio general no esta verificado.
- Licencia no declarada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Idiomas soportados no declarados: aunque el modelo base es multilingue, el ajuste se hizo sobre indonesio y podria degradar otros idiomas.
- Benchmarks no verificados y sobre un dataset "Unknown": los valores de accuracy y recall deben tomarse con cautela.
- Longitud de contexto no declarada: la herencia del modelo base E5 limita a 512 tokens, insuficiente para articulos largos sin troceado.
- Riesgo de falsos positivos en similitud coseno con textos legales muy similares entre si.
- Modelo de embeddings, no generativo: no produce respuestas, solo vectores; requiere un componente generativo o de ranking adicional.
- Trazas de sesgo linguistico y de dominio juridico-administrativo indonesio no evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chrystian-yunus/multilingual-e5-base-jkn-id-v1
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Paper E5 (referencia arxiv:2212.03533 no citada en la card): no disponible en la informacion proporcionada
- Paper Sentence-BERT (arxiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper SimCSE / entrenamiento contrastivo (arxiv:2104.08821): no disponible en la informacion proporcionada
- Paper de referencia citado en los tags (arxiv:1807.03748): https://arxiv.org/abs/1807.03748
- Libreria sentence-transformers: https://www.sbert.net/
- Documentacion de text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
