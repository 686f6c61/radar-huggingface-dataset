# alphaedge-ai/granite-embedding-107m-deu-32768

## Resumen

`granite-embedding-107m-deu-32768` es un modelo de embeddings de frases (sentence-transformers) derivado de `ibm-granite/granite-embedding-107m-multilingual` de IBM, especializado en aleman mediante la tecnica de *trimming* de vocabulario. El autor del derivado es el usuario de Hugging Face `alphaedge-ai`. El modelo resuelve el problema del sobredimensionado de vocabularios multilingues en despliegues monolingues: al recortar el vocabulario de 250.002 a 32.768 tokens se eliminan los tokens poco frecuentes en aleman, reduciendo el numero de parametros de 106.994.304 a 23.576.448 (un 77,96% menos) y el footprint en memoria de forma proporcional.

La arquitectura subyacente es XLM-RoBERTa (tag `xlm-roberta` en el Hub), reentrenada por IBM para tareas de similitud semantica y recuperacion de informacion. La ventana de contexto es de 32.768 tokens, segun indica el propio nombre del modelo. Es relevante para equipos que despliegan busqueda semantica o RAG en aleman sobre hardware modesto: mantiene el comportamiento del modelo original en ese idioma con una fraccion del coste de almacenamiento y computo del embedding layer.

El modelo se publica bajo licencia Apache 2.0, esta integrado en la libreria sentence-transformers y es compatible con Text Embeddings Inference (TEI) y con endpoints de Hugging Face. Su adopcion es todavia muy baja (20 descargas, 0 likes en el momento de la consulta), por lo que conviene tratarlo como un artefacto reciente y validarlo contra el modelo original antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 23.576.448 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de sentence-transformers, no documentada en la model card) |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-embedding-107m-multilingual`, un encoder XLM-RoBERTa de IBM entrenado para generar embeddings densos de frases orientados a similitud semantica y recuperacion. Sobre esa base, el autor aplica la tecnica de *trimming* descrita en el blog de Hugging Face: se minan 200.000 textos alemanes del dataset `lbourdois/fineweb-2-trimming`, se identifican los tokens del vocabulario original poco o nada utilizados en ese corpus y se eliminan, junto con las filas correspondientes de la matriz de embeddings. El vocabulario resultante queda en 32.768 tokens (reduccion del 86,89%).

No se documenta en la model card ningun reentrenamiento adicional, ajuste fino, RLHF ni DPO tras el recorte: el modelo es esencialmente una version podada del original, con la expectativa de que el comportamiento en aleman se mantenga practicamente identico. La innovacion tecnica es, por tanto, la reduccion de vocabulario, no un cambio arquitectonico. No se especifican en la informacion disponible el numero de tokens de entrenamiento original, la composicion del dataset de IBM ni detalles de la funcion de perdida.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica (`encode_query` / `encode_document`).
- Recuperacion de informacion densa (dense retrieval) en aleman.
- Soporte de contexto largo: hasta 32.768 tokens por entrada.
- Busqueda semantica y ranking por similitud coseno.
- Uso como componente en pipelines RAG (retrieval-augmented generation).
- Capacidades multilingues limitadas: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del aleman no esta garantizado.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento (no es un modelo generativo).

## Casos de uso

- Busqueda semantica en aleman sobre corpus documentales: indexar chunks con `encode_document` y consultar con `encode_query`; el contexto de 32.768 tokens permite indexar pasajes largos sin trocear en exceso.
- RAG sobre documentacion interna en aleman: usar el modelo como retriever en un pipeline de generacion aumentada, reduciendo el coste de memoria frente al modelo multilingue original.
- Deduplicacion y clustering de textos alemanes: calcular embeddings y agrupar por similitud para consolidar tickets, articulos o registros duplicados.
- Clasificacion y enrutado por similitud: comparar la consulta del usuario con embeddings de intenciones predefinidas para dirigirla al flujo adecuado en un sistema de atencion al cliente en aleman.
- Motor de busqueda en aplicaciones con recursos limitados: el modelo de 23,5M de parametros cabe en CPU y en GPUs de gama baja, lo que permite desplegarlo en edge o en contenedores pequenos.
- Filtrado y moderacion de contenido: comparar mensajes contra embeddings de referencia de categorias sensibles para priorizar revision.
- Evaluacion de similitud entre pares de frases en aleman para control de calidad de traducciones o resumenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta las metricas de reduccion de tamano (vocabulario y parametros) y no incluye evaluaciones de MTEB, recuperacion ni similitud semantica.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ocupa aproximadamente 0,1 GB en safetensors (repo de 0,1 GB); en FP32 ronda los 90-95 MB de pesos, con overhead adicional de activaciones segun la longitud de secuencia.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes y secuencias de hasta 32.768 tokens conviene una A100, H100 o L40S; para cargas moderadas, una RTX 4090 o RTX 3090 es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (incluso 4-8 GB de VRAM) e incluso en CPU para volumenes bajos.
- Opciones de despliegue: sentence-transformers (referencia), Text Embeddings Inference (TEI), endpoints de Hugging Face, integracion en frameworks RAG como LangChain o LlamaIndex.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen fuertemente de la longitud de secuencia y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| granite-embedding-107m-deu-32768 | 23,6M | 32.768 | de | Apache 2.0 | Version podada del original |
| ibm-granite/granite-embedding-107m-multilingual | 107,0M | no disponible en la informacion | multilingue | Apache 2.0 | Modelo base, mayor footprint |
| Otros embeddings alemanes (p. ej. variantes de sentence-transformers) | no disponible | no disponible | de | variable | No se dispone de datos comparativos en la informacion |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible: no hay benchmarks publicados para este derivado ni datos en la informacion proporcionada sobre modelos competidores.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no alemanes; el rendimiento en otros idiomas puede degradarse notablemente respecto al modelo original.
- Al ser un podado sin reentrenamiento documentado, puede haber una ligera perdida de calidad frente al modelo base; la model card solo afirma que "deberia" comportarse de forma similar.
- Riesgo de alucinacion no aplica directamente (no es generativo), pero los embeddings pueden producir similitudes espurias en dominios muy especializados.
- Sesgos: hereda los sesgos del corpus de minado (FineWeb-2) y del modelo base de IBM; no se documenta ninguna mitigacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y del dataset de minado.
- Adopcion muy baja (20 descargas, 0 likes): no hay validacion comunitaria ni evidencia de robustez en produccion.
- No se documentan tipos de cuantizacion soportados ni resultados de evaluacion; validar contra el modelo original en el dominio concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-deu-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
