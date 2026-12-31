# DomLoyer/TREC_AP_88-90

## Resumen

TREC_AP_88-90 es un recurso de datos alojado en Hugging Face por el usuario DomLoyer, orientado a la evaluacion de sistemas de recuperacion de informacion y ranking. Se corresponde con la coleccion TREC Associated Press de los anos 1988 a 1990 (la coleccion AP del TREC) y se publica en el contexto de la metodologia SYS.CRED, tal como indican sus etiquetas. El repositorio ocupa 0,7 GB y su acceso esta restringido: requiere aceptar las condiciones en Hugging Face.

El recurso esta orientado a la evaluacion reproducible de pipelines de recuperacion y reranking sobre un corpus historico de noticias en ingles. Su relevancia actual radica en que permite comparar modelos de recuperacion densa, dispersa y hibrida, asi como rerankers neuronales, contra una referencia clasica ampliamente estudiada en la literatura de TREC.

No se dispone de informacion sobre la arquitectura interna ni sobre el proceso de construccion mas alla de la informacion de la ficha y de las etiquetas del repositorio. Conviene tratar los apartados siguientes con esa cautela: los campos no documentados se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (recurso de dataset, no un modelo de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | other (licencia personalizada; acceso condicionado) |
| Formato de pesos | no disponible |
| Tamano del repositorio | 0,7 GB |
| Acceso | restringido (gated), requiere aceptacion de condiciones |
| DOI | 10.57967/hf/8271 |
| Pipeline | no disponible |
| Dataset asociado | DomLoyer/trec-ap88-90-corpus |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no es un modelo entrenado, sino un recurso de datos para information retrieval y ranking. No se ha publicado informacion sobre el proceso de recopilacion, filtrado, tokenizacion o particionado del corpus en la informacion disponible.

Las etiquetas del repositorio identifican el ambito como TREC, information retrieval, ranking y la metodologia SYS.CRED, y apuntan a un corpus asociado denominado DomLoyer/trec-ap88-90-corpus. No hay documentacion adicional sobre esquema de campos, formato de ficheros ni volumen de documentos o consultas.

## Capacidades

- Coleccion de evaluacion para recuperacion de informacion en ingles sobre noticias de la agencia Associated Press de los anos 1988-1990.
- Soporte para tareas de ranking y evaluation con metricas estandar de TREC.
- Utilidad como referencia para comparar sistemas de recuperacion dispersa, densa e hibrida.
- Utilidad para evaluar rerankers neuronales sobre un conjunto historico.
- Despliegue como dataset en flujos de Hugging Face Datasets, sujeto a aceptacion de condiciones.
- Capacidades de generacion de texto, vision, audio, tool calling o agentes: no disponibles (no es un modelo generativo).

## Casos de uso

- Evaluacion de motores de busqueda propios: usar el corpus y las consultas para medir MAP, nDCG@10 o recall@100 de un indice invertido frente a la referencia TREC, aprovechando que la coleccion AP es un estandar conocido en la literatura.
- Benchmarking de modelos de recuperacion densa: generar embeddings de documentos con modelos tipo bi-encoder y comparar la precision frente a la linea base BM25 sobre el mismo conjunto de consultas.
- Validacion de rerankers neuronales: aplicar un cross-encoder sobre los top-100 recuperados inicialmente para medir la mejora en metricas de ranking antes de llevarlo a produccion.
- Investigacion academica en recuperacion de informacion: emplear el recurso como conjunto de referencia reproducible en articulos que evalúen nuevas tecnicas de fusion o de expansion de consultas.
- Auditoria de calidad de pipelines RAG: probar la etapa de recuperacion de un sistema RAG con datos con relevancia anotada y detectar recogida y precision deficientes.
- Comparacion de estrategias de cuantizacion y compresion de indices: medir el impacto de reducir dimensiones de embeddings sobre las metricas finales de recuperacion.
- Formacion en IR: material didactico para practicas de evaluacion con metricas estandar sobre una coleccion clasica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El recurso es un corpus de 0,7 GB; su carga en memoria depende del formato y del pipeline de indexado elegido.
- GPU recomendadas: no disponibles. Para procesar el corpus con modelos de embeddings o rerankers, se puede emplear desde una RTX 4090 (24 GB) hasta A100 o H100 segun el modelo que se aplique, pero ese dimensionamiento depende del modelo y no del recurso.
- Uso en GPU de consumo: el almacenamiento de los datos cabe en cualquier disco moderno; la inferencia de los modelos de recuperacion asociados es un problema independiente.
- Opciones de despliegue: carga mediante la libreria `datasets` de Hugging Face; indexado en motores como Pyserini, Lucene, Elasticsearch o Milvus/FAISS para las etapas densas.
- Latencia y throughput: no disponibles; dependen integramente del sistema de recuperacion evaluado.

## Comparativa con modelos similares

| Recurso | Tipo | Idioma | Tamano | Licencia | Acceso |
|---|---|---|---|---|---|
| DomLoyer/TREC_AP_88-90 | Dataset de evaluacion TREC | en | 0,7 GB | other | Restringido |
| Coleccion TREC AP original (NIST) | Dataset de evaluacion | en | no disponible en esta ficha | Licencia de NIST | Requiere solicitud |
| DomLoyer/trec-ap88-90-corpus | Corpus asociado | en | no disponible | no disponible | no disponible |

No se dispone de datos de parametros, contexto ni rendimiento comparado porque el recurso no es un modelo de lenguaje.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones en Hugging Face antes de descargar; no es posible su uso inmediato en pipelines automatizados sin gestionar el consentimiento.
- Licencia "other": los terminos concretos no estan detallados en la informacion compartida; debe revisarse el texto de la licencia antes de cualquier uso comercial o academico.
- Cobertura linguistica limitada al ingles y dominio restringido a noticias AP de 1988-1990; los resultados no son extrapolables a dominios modernos ni multilingues.
- Ausencia de documentacion sobre el esquema, la particion train/dev/test y las metricas de referencia; hay que verificar estos detalles dentro del repositorio.
- Cero descargas y cero likes en el momento de la consulta: senal de que la comunidad no ha validado el recurso y de que no existe soporte de terceros.
- No hay benchmarks publicados; cualquier afirmacion de calidad debe obtenerse mediante evaluacion propia.
- Al ser datos derivados de una coleccion TREC, pueden existir restricciones de redistribucion heredadas del corpus original.

## Enlaces

- Hugging Face del recurso: https://huggingface.co/DomLoyer/TREC_AP_88-90
- Corpus asociado: https://huggingface.co/datasets/DomLoyer/trec-ap88-90-corpus
- DOI: https://doi.org/10.57967/hf/8271
- TREC (NIST): https://trec.nist.gov/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
