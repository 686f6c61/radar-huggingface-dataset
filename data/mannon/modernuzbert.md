# Mannon/ModernUzBERT

## Resumen

ModernUzBERT es un modelo de embeddings de frases para uzbeko (escritura latina) basado en la arquitectura ModernBERT, desarrollado por Mannon (con autores como Khujayarov, Ochilov, Kholmatov y Jumanov en la publicacion asociada). Con aproximadamente 150 millones de parametros, 22 capas y 12 cabezas de atencion, transforma consultas y pasajes en vectores densos de 768 dimensiones, entrenados para busqueda semantica y recuperacion de informacion.

El modelo se entrena en dos fases: preentrenamiento con Masked Language Modeling desde cero sobre un corpus uzbeko de mas de 125 millones de palabras y mas de 10 millones de frases unicas, seguido de ajuste supervisado para recuperacion sobre 30.000 pares pregunta-respuesta del dominio de servicios publicos usando MultipleNegativesRankingLoss. Es relevante porque el uzbeko cuenta con pocos modelos de embeddings especializados, y este combina una arquitectura moderna (ModernBERT), un vocabulario BPE de 52.000 subpalabras y un rendimiento competitivo frente a alternativas generalistas como BGE-M3.

El modelo se distribuye en formato safetensors (0,6 GB) bajo licencia Apache 2.0, con integracion en sentence-transformers y compatibilidad con text-embeddings-inference y endpoints del Hub. Su ventana de contexto de arquitectura es de 8.192 tokens, aunque para recuperacion se trunca a 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder, 22 capas, 12 cabezas de atencion |
| Parametros totales | 150.267.648 (aproximadamente 150 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens de arquitectura; 512 tokens maximos en recuperacion (truncado) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de sentence-transformers y TEI) |
| Idiomas soportados | Uzbeko (uz, escritura latina) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del embedding | 768 |
| Pooling | Mean pooling |
| Funcion de similitud | Similitud coseno |
| Vocabulario del tokenizador | 52.000 subpalabras (BPE) |

## Arquitectura y entrenamiento

ModernUzBERT emplea un encoder ModernBERT de 22 capas y 12 cabezas de atencion, con un tokenizador BPE de 52.000 subpalabras. El entrenamiento consta de dos etapas: primero, preentrenamiento con Masked Language Modeling desde cero sobre un corpus uzbeko de 125.261.608 palabras, mas de 10 millones de frases unicas y 1.348.641 formas de palabra unicas; segundo, ajuste supervisado para recuperacion semantica sobre 30.000 pares pregunta-respuesta del dominio de servicios publicos, optimizado con la funcion de perdida MultipleNegativesRankingLoss.

El modelo produce representaciones de 768 dimensiones mediante mean pooling y se compara con similitud coseno. Aunque la arquitectura soporta una ventana de 8.192 tokens, la configuracion de recuperacion de este modelo trunca las entradas a 512 tokens. La model card no detalla innovaciones adicionales como decodificacion especulativa o atencion lineal; la contribucion principal es la adaptacion de ModernBERT al uzbeko con un corpus propio y un ajuste especifico para recuperacion en el dominio de servicios publicos.

## Capacidades

- Generacion de embeddings de frases y pasajes en uzbeko (escritura latina) para similitud semantica.
- Recuperacion de informacion (retrieval) y busqueda semantica sobre documentos en uzbeko.
- Extraccion de caracteristicas (feature-extraction) a partir de texto uzbeko.
- Agrupamiento (clustering) y clasificacion semantica mediante vectores de 768 dimensiones.
- Comparacion de similitud entre consultas y pasajes con similitud coseno.
- Integracion con sentence-transformers y compatibilidad con text-embeddings-inference y endpoints del Hub.
- No dispone de tool calling, capacidad de agentes, vision, audio ni modo de razonamiento: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en portales de servicios publicos: el modelo se ajusto sobre pares pregunta-respuesta de este dominio, por lo que puede indexar normativa y preguntas frecuentes en uzbeko y recuperar pasajes relevantes con Recall@10 de 0,94 segun la evaluacion del autor.
- Sistemas de preguntas y respuestas (RAG) para uzbeko: al generar embeddings normalizados de 768 dimensiones, se integra como recuperador en pipelines RAG donde el generador sea otro modelo; su coste de codificacion de 5,1 ms por consulta facilita respuestas de baja latencia.
- Atencion al cliente automatizada en uzbeko: permite emparejar consultas de usuarios con articulos de base de conocimiento en centros de contacto, aprovechando el ajuste en el dominio de servicios publicos.
- Deduplicacion y agrupamiento de documentos uzbekos: los embeddings permiten detectar textos duplicados o agrupar noticias y documentos por tematica mediante clustering.
- Clasificacion de textos y enrutamiento de solicitudes: los vectores pueden alimentar clasificadores ligeros para asignar consultas a departamentos o categorias en administraciones publicas.
- Filtrado de contenido y moderacion semantica en uzbeko: la similitud coseno permite comparar mensajes contra patrones o ejemplos etiquetados.
- Sistemas de recomendacion de contenido en uzbeko: la representacion vectorial de articulos y consultas permite ordenar resultados por relevancia semantica.

## Benchmarks y rendimiento

Resultados de recuperacion publicados en la model card (evaluacion del autor):

| Metrica | ModernUzBERT | UzRoBERTa | BGE-M3 |
|---|---|---|---|
| Recall@1 | 0,62 | 0,56 | 0,66 |
| Recall@3 | 0,84 | 0,73 | 0,80 |
| Recall@5 | 0,88 | 0,79 | 0,83 |
| Recall@10 | 0,94 | 0,86 | 0,87 |
| MRR@10 | 0,74 | 0,66 | 0,74 |

Tiempo medio de codificacion de consulta:

| Modelo | Tiempo medio por consulta (ms) |
|---|---|
| ModernUzBERT | 5,1 |
| UzRoBERTa | 5,9 |
| BGE-M3 | 13,5 |

ModernUzBERT supera a UzRoBERTa en todas las metricas de recuperacion y empata con BGE-M3 en MRR@10, con mejor Recall@3, Recall@5 y Recall@10 que BGE-M3, aunque BGE-M3 obtiene mejor Recall@1. Ademas, codifica consultas en 5,1 ms frente a los 13,5 ms de BGE-M3. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,6 GB de pesos; en FP16/BF16, alrededor de 0,3 GB, mas el overhead de activaciones y batch.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para cargas moderadas, dado su tamano de 150 millones de parametros.
- GPU recomendadas para alto throughput: A100, H100 o L40S para servir lotes grandes; RTX 4090 es suficiente para uso en produccion de baja/media escala.
- Opciones de despliegue: sentence-transformers (Python), text-embeddings-inference (TEI), endpoints del Hub de Hugging Face; tambien es posible exportar a ONNX para inferencia optimizada.
- Latencia estimada: 5,1 ms por consulta segun la evaluacion del autor; el throughput depende del hardware y del tamano de lote, no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall@10 | MRR@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ModernUzBERT | ~150 M | 8.192 (arquitectura); 512 en recuperacion | 0,94 | 0,74 | Apache 2.0 | Hugging Face (Mannon/ModernUzBERT) |
| UzRoBERTa | No disponible | No disponible | 0,86 | 0,66 | No disponible | No disponible |
| BGE-M3 | No disponible | No disponible | 0,87 | 0,74 | No disponible | No disponible |

ModernUzBERT esta especializado en uzbeko, mientras que BGE-M3 es un modelo multilingue generalista con mejor Recall@1 pero peor Recall@3-10 y mayor latencia de codificacion (13,5 ms frente a 5,1 ms). UzRoBERTa es la alternativa especifica para uzbeko con peor rendimiento en todas las metricas. Los datos de parametros, contexto y licencia de UzRoBERTa y BGE-M3 no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; el corpus de preentrenamiento y el ajuste en el dominio de servicios publicos pueden introducir sesgos de dominio.
- Riesgo de alucinacion: al ser un modelo de embeddings no genera texto, pero una recuperacion incorrecta puede propagar errores en pipelines RAG.
- Limitacion de contexto: aunque la arquitectura soporta 8.192 tokens, el modelo de recuperacion trunca las entradas a 512 tokens, por lo que documentos largos deben dividirse en fragmentos.
- Limitacion de idioma: entrenado exclusivamente en uzbeko (escritura latina); no se garantiza rendimiento en otros idiomas ni en uzbeko en escritura cirilica.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos de la licencia para redistribucion.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y la evaluacion proviene del propio autor; conviene validar el rendimiento en el dominio concreto antes de desplegarlo.
- El ajuste se realizo sobre 30.000 pares del dominio de servicios publicos, por lo que el rendimiento fuera de ese dominio puede ser inferior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mannon/ModernUzBERT
- Publicacion asociada (DOI): https://doi.org/10.62132/ijdt.v9i2.375
- Repositorio de sentence-transformers: https://github.com/UKPLab/sentence-transformers
- Documentacion de text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
