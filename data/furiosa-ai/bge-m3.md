# furiosa-ai/bge-m3

## Resumen

`furiosa-ai/bge-m3` es un checkpoint en BF16 del modelo de embeddings de texto `BAAI/bge-m3`, convertido por FuriosaAI a un formato compatible con Transformers y empaquetado junto con un Furiosa Executable Bundle (FXB) para ejecutarse en el acelerador FuriosaAI RNGD mediante la libreria Furiosa-LLM. No es un modelo nuevo: es una redistribucion optimizada del encoder XLM-RoBERTa de BAAI, con 567.754.752 parametros, que expone embeddings densos de 1.024 dimensiones con pooling CLS.

El modelo resuelve tareas de recuperacion de informacion, busqueda semantica y similitud entre frases en entornos multilingues. Su relevancia actual radica en que permite desplegar el conocido bge-m3 sobre hardware especifico de inferencia (RNGD) con un servidor compatible con la API de OpenAI (`/v1/embeddings`), lo que facilita integrarlo en pipelines de RAG existentes sin reescribir el codigo cliente.

La ficha se centra en la version distribuida por FuriosaAI; las capacidades, el entrenamiento y los benchmarks del modelo subyacente corresponden al modelo original de BAAI, cuya informacion detallada no esta incluida en la model card de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder denso), clase `XLMRobertaModel` |
| Parametros totales | 567.754.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (sin esquema de cuantizacion de menor bit) |
| Idiomas soportados | no disponible en la model card (el modelo base BAAI/bge-m3 es multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con Transformers) y FXB (Furiosa Executable Bundle) |
| Dimension de embedding | 1.024 (pooling CLS, salida L2-normalizada) |
| Motor de inferencia soportado | Furiosa-LLM |
| Hardware soportado | FuriosaAI RNGD (tensor-parallel de 8 PEs = 1 tarjeta RNGD) |
| Tamano del repositorio | 1,4 GB |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer XLM-RoBERTa denso (`XLMRobertaModel`). La model card de FuriosaAI no describe el proceso de entrenamiento, los datos utilizados ni si hubo fases de ajuste con RLHF o DPO; esa informacion pertenece al modelo original `BAAI/bge-m3` y no se detalla en esta ficha. Lo que si se especifica es que el modelo original unifica tres modos de recuperacion: densa, lexica dispersa (sparse) y multi-vector; sin embargo, la implementacion de Furiosa-LLM solo expone los embeddings densos de 1.024 dimensiones con pooling CLS.

La innovacion tecnica de esta distribucion no esta en el modelo sino en el despliegue: FuriosaAI convierte los pesos a BF16 en formato compatible con Transformers y genera un FXB ejecutable en RNGD, con una estrategia de paralelismo de tensor de 8 PEs que se mapea a una unica tarjeta RNGD. El modelo no requiere prefijo de instruccion para las consultas, y los vectores de salida estan normalizados L2, de modo que el producto escalar entre dos embeddings equivale a su similitud coseno.

## Capacidades

- Generacion de embeddings densos de texto de 1.024 dimensiones con pooling CLS y normalizacion L2.
- Similitud semantica entre frases y busqueda semantica sobre corpus de documentos.
- Recuperacion de informacion (retrieval) para pipelines de RAG.
- Exposicion mediante endpoint `/v1/embeddings` compatible con la API de OpenAI.
- Uso offline mediante la API Python de Furiosa-LLM (`LLM(...).embed(...)`).
- Capacidad multilingue heredada del modelo base BAAI/bge-m3 (la lista concreta de idiomas no esta disponible en esta model card).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en corpus documentales: indexar documentos como vectores de 1.024 dimensiones y recuperar los mas similares a una consulta mediante similitud coseno, aprovechando que los embeddings ya salen normalizados L2.
- Pipeline de RAG en produccion: sustituir el endpoint de embeddings de un proveedor externo por el servidor compatible con OpenAI de Furiosa-LLM sin cambiar el codigo cliente, manteniendo el mismo contrato de API.
- Deduplicacion y agrupacion de documentos: calcular similitud coseno entre pares de textos para detectar duplicados o clusters tematicos en grandes volumenes de contenido.
- Clasificacion zero-shot por similitud: comparar la representacion de una consulta con descripciones de categorias predefinidas y asignar la mas cercana, sin entrenamiento adicional.
- Sistemas de recomendacion basados en contenido: representar articulos, productos o perfiles como vectores y recomendar elementos proximos en el espacio de embeddings.
- Moderacion y filtrado semantico: comparar entradas de usuario contra una lista de patrones o ejemplos problematicos representados como embeddings para priorizar revisiones.
- Evaluacion de calidad de respuestas: medir la similitud entre una respuesta generada y una referencia para detectar desviaciones en sistemas de generacion aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de FuriosaAI no incluye metricas de evaluacion (MTEB, MMLU, retrieval nDCG u otras) ni datos de latencia o throughput para la ejecucion en RNGD.

## Requisitos de hardware

- El modelo esta empaquetado y optimizado exclusivamente para FuriosaAI RNGD mediante Furiosa-LLM; no se documenta soporte para GPU convencionales en esta distribucion.
- Estrategia de paralelismo: tensor-parallel de 8 PEs, que corresponde a una unica tarjeta RNGD (8 PEs por tarjeta).
- Pesos en BF16 sin cuantizacion de menor bit; el tamano del repositorio es de 1,4 GB, aunque la VRAM efectiva en RNGD no se detalla en la model card.
- Despliegue mediante `furiosa-llm serve furiosa-ai/bge-m3`, que levanta un servidor en el puerto 8000 por defecto con endpoint `/v1/embeddings`.
- Uso offline mediante la API Python de Furiosa-LLM, que selecciona automaticamente un FXB compatible.
- Latencia y throughput estimados: no disponibles.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no documentada para esta distribucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furiosa-ai/bge-m3 | 567.754.752 | no disponible | 1.024 | MIT | Hugging Face, requiere Furiosa-LLM y RNGD |
| BAAI/bge-m3 (upstream) | no disponible en esta ficha | no disponible | 1.024 | MIT | Hugging Face, ejecutable con sentence-transformers y Transformers |
| Otros modelos de embeddings comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia principal frente al modelo original es el entorno de ejecucion: `BAAI/bge-m3` se puede usar con sentence-transformers en CPU o GPU, mientras que esta version esta orientada a RNGD con Furiosa-LLM. No se dispone de datos de rendimiento comparativo entre ambas.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- La model card de FuriosaAI solo expone embeddings densos con pooling CLS; no se documenta la exposicion de los modos sparse o multi-vector que si ofrece el modelo original BAAI/bge-m3.
- La longitud maxima de contexto no esta indicada en la informacion disponible, por lo que no se puede garantizar el comportamiento con documentos largos.
- La lista concreta de idiomas soportados no esta disponible en esta model card; la cobertura multilingue se hereda del modelo base pero no se detalla.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud semantica puede producir falsos positivos en recuperacion si el corpus contiene textos muy proximos en el espacio de embeddings.
- La licencia MIT permite uso comercial, pero el despliegue depende de Furiosa-LLM y de hardware RNGD, lo que limita la portabilidad a otros entornos.
- No hay benchmarks publicados para esta distribucion; cualquier decision de produccion deberia validarse con una evaluacion propia sobre el dominio objetivo.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el comportamiento del modelo base, pueden existir sesgos linguisticos y culturales propios de los datos de entrenamiento de BAAI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furiosa-ai/bge-m3
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Documentacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Furiosa-LLM Server (`furiosa-llm serve`): https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
- Instalacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Web de FuriosaAI: https://furiosa.ai
- Licencia MIT: https://opensource.org/license/mit
