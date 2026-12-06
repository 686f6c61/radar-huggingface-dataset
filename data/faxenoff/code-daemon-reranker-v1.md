# faxenoff/code-daemon-reranker-v1

## Resumen

code-daemon-reranker-v1 es un cross-encoder de reordenamiento (reranker) especializado en busqueda de codigo a partir de consultas en lenguaje natural. Lo desarrolla el autor independiente faxenoff como componente del sistema Code-Daemon, un recuperador hibrido que combina embeddings, BM25 y un grafo de codigo. El modelo recibe un par (consulta, candidato) y devuelve un unico logit de relevancia que permite reordenar la lista de candidatos producida por la primera etapa de recuperacion.

El modelo parte del encoder multilingue hotchpotch/mMiniLMv2-L12-H384 (destilado de XLM-RoBERTa Large, 12 capas y 384 dimensiones ocultas) y anade una cabeza de ranking `[CLS]` inicializada de cero. Con 117.641.089 parametros, se entrena con un objetivo listwise sobre consultas de comportamiento generadas por un LLM y sobre los propios pools de candidatos que produce el retriever de Code-Daemon, de modo que aprende a corregir los errores concretos de esa primera etapa en lugar de los de un retriever generico.

La relevancia practica es doble: demuestra que un reranker de ~117M puede mejorar de forma medible un pipeline de busqueda de codigo (+0.040 nDCG@10 sobre el retriever solo, +0.010 sobre un ranker publico del mismo tamano) y distribuye artefactos compilados para TensorRT, OpenVINO y Core ML, lo que facilita el despliegue en produccion con latencias de decenas de milisegundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (cross-encoder), 12 capas x 384 dimensiones ocultas, cabeza de clasificacion `[CLS]` |
| Parametros totales | 117.641.089 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens por par (consulta completa, cola del documento truncada) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (TensorRT, OpenVINO, Core ML); INT8 en OpenVINO no soportado (fallo de acceso en iGPU Intel) |
| Idiomas soportados | codigo y multilingue (vocabulario XLM-R de 250k tokens) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, TensorRT engine, OpenVINO IR (xml/bin), Core ML |

## Arquitectura y entrenamiento

El modelo es un transformer encoder bidireccional de tipo cross-encoder: procesa conjuntamente consulta y documento y produce un unico logit de relevancia por par. La entrada es de dos tensores (`input_ids` y `attention_mask`, sin `token_type_ids`), lo que simplifica la integracion en runtimes de inferencia. El backbone es mMiniLMv2-L12-H384, un modelo enmascarado de lenguaje multilingue destilado de XLM-RoBERTa Large, sobre el que se anade una cabeza de ranking `[CLS]` recien inicializada.

El entrenamiento usa un objetivo listwise con un positivo frente a hasta 16 negativos. Los datos combinan consultas de comportamiento escritas por un LLM por entidad de codigo, con la restriccion de no poder usar los identificadores de la entidad (por ejemplo, "compare two hash hierarchies and return list of changed paths" en lugar de `diffMerkleTrees`), y los pools de candidatos que devuelve el retriever de Code-Daemon para esas consultas, tomando los negativos de la banda de incertidumbre del pool. Los repositorios de entrenamiento son de codigo abierto y disjuntos del conjunto de evaluacion. El checkpoint se selecciono replicando offline los pools de los repositorios de evaluacion. Cabe senalar que los pesos se reemplazaron el 2026-10-12: la revision anterior, inicializada desde un ranker derivado de MS MARCO, obtenia 0.006 nDCG@10 mas en la misma evaluacion, y la anterior a esa, un fine-tune sobre pares publicos, quedaba por debajo de su propia base sin ajustar.

## Capacidades

- Reordenamiento de candidatos en busqueda de codigo a partir de consultas en lenguaje natural, devolviendo un logit de relevancia por par.
- Procesamiento de documentos en el formato que usa Code-Daemon: cabecera de fichero mas entidades hermanas de la entidad coincidente, con marcador `>>>` sobre el candidato.
- Manejo de pares (consulta, fragmento de codigo) convencionales, aunque el modelo no se ajusto especificamente sobre esa forma.
- Capacidad multilingue heredada del vocabulario XLM-R de 250k tokens, aplicable tanto a consultas como a codigo.
- Inferencia por lotes: los artefactos OpenVINO y Core ML se distribuyen con batch 16 x secuencia 256; Core ML incluye ademas variantes de secuencia 64 y 128 para pares cortos.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni agentes: es exclusivamente un modelo de ranking.

## Casos de uso

- Busqueda de codigo en editores e IDEs: reordenar los 20 mejores candidatos de un indice de embeddings o BM25 para que la entidad relevante aparezca en las primeras posiciones; el modelo esta entrenado sobre pools reales de un retriever hibrido, por lo que corrige errores tipicos de esa primera etapa.
- Asistentes de documentacion de repositorios: dada una pregunta en lenguaje natural ("como se comparan dos jerarquias de hash"), localizar el fichero o funcion que la responde y presentarlo con contexto de cabecera de fichero.
- Navegacion de bases de codigo grandes en herramientas internas: integrar el reranker tras un grafo de codigo para priorizar entidades cercanas al termino buscado, con latencia de unos 55 ms para recuperacion mas 20 pares en una RTX 5060 con TensorRT FP16.
- Sistemas de soporte a desarrolladores: enlazar incidencias o tickets en lenguaje natural con el codigo responsable, reordenando los candidatos de un buscador existente sin cambiar la infraestructura de indexacion.
- Evaluacion y mejora de pipelines de retrieval: usar el modelo como segunda etapa medible en experimentos offline, replicando pools de candidatos y comparando nDCG@10 o MRR@10 frente al retriever solo.
- Despliegue en entornos con aceleracion heterogenea: los engines TensorRT por arquitectura de GPU (sm_75, sm_80, sm_86, sm_89, sm_90, sm_120) y las variantes OpenVINO para CPU e iGPU permiten servir el reranker en estaciones de trabajo sin recompilar.
- Aplicaciones en dispositivo Apple: la build Core ML con secuencias de 64, 128 y 256 tokens permite reordenar resultados localmente en macOS con latencias bajas para pares cortos.

## Benchmarks y rendimiento

Evaluacion sobre diez repositorios no vistos en entrenamiento y 6.141 consultas en lenguaje natural, re-puntuando los pools de 20 candidatos por consulta del propio retriever de Code-Daemon y replicando offline la mezcla de ranking del sistema:

| Reranker | hit@1 | hit@5 | MRR@10 | nDCG@10 |
|---|--:|--:|--:|--:|
| Sin reranker (solo el retriever) | 0.159 | 0.405 | 0.254 | 0.299 |
| mmarco-mMiniLMv2-L12-H384-v1 (publico, sin ajustar) | 0.166 | 0.447 | 0.283 | 0.329 |
| code-daemon-reranker-v1 | 0.166 | 0.465 | 0.293 | 0.339 |

La mejora se concentra en la zona media de la lista (hit@3 a hit@5 y MRR@10) y apenas mueve el primer resultado. Los valores absolutos son bajos porque las consultas tienen un unico positivo a nivel de fichero y un fichero vecino relevante puntua como cero; la lectura correcta es la diferencia entre filas, no el nivel. Latencia medida: unos 55 ms de extremo a extremo para recuperacion mas 20 pares en una RTX 5060 con TensorRT FP16.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 117,6M parametros; en FP32 ocupa aproximadamente 470 MB de pesos y en FP16 unos 235 MB, a los que se suma el espacio de activaciones segun el batch (los artefactos distribuidos usan batch 16 x 256 tokens).
- GPU recomendadas: cualquier GPU moderna es suficiente. Los engines TensorRT cubren sm_75 (Turing), sm_80 (A100), sm_86 (RTX 30), sm_89 (RTX 40), sm_90 (H100/H200, solo Linux) y sm_120 (RTX 50).
- Cabe en GPU de consumo: si, en cualquier RTX 20/30/40/50 y en GPUs integradas Intel mediante OpenVINO FP16.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider o GPU), TensorRT 11.3 con engines precompilados por sistema operativo y arquitectura, OpenVINO 2026.4 (CPU e iGPU, FP16, batch 16 x 256), Core ML (batch 16, secuencias 64, 128 y 256) y `AutoModelForSequenceClassification` de Transformers con los safetensors.
- Limitaciones de aceleracion: OpenVINO INT8 provoca un fallo de acceso conocido en la iGPU Intel; usar FP16.
- Latencia y throughput: aproximadamente 55 ms para recuperacion mas 20 pares en RTX 5060 con TensorRT FP16; no se publican cifras de throughput para otros backends.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (misma evaluacion) | Licencia | Disponibilidad |
|---|---|--:|--:|---|---|
| code-daemon-reranker-v1 | 117,6M | 256 tokens por par | 0.339 | MIT | Hugging Face, con artefactos TensorRT, OpenVINO y Core ML |
| mmarco-mMiniLMv2-L12-H384-v1 | misma familia y anchura | 256 tokens por par | 0.329 | no disponible en la informacion | publico, sin ajuste a busqueda de codigo |
| hotchpotch/mMiniLMv2-L12-H384 (base sin cabeza de ranking) | misma familia y anchura | 256 tokens por par | no disponible | MIT | Hugging Face |

No se dispone de datos de otros rerankers de codigo en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El modelo esta ajustado a las formas de documento de Code-Daemon; los pares (consulta, fragmento de codigo) simples funcionan, pero no es el formato sobre el que se entreno, por lo que el rendimiento puede degradarse fuera de ese pipeline.
- La ganancia es modesta y se concentra en las posiciones 3 a 5 y en MRR@10; no mejora hit@1 respecto al ranker publico de la misma anchura.
- El score es un logit crudo: debe compararse dentro de una misma consulta y no contra un umbral fijo. Code-Daemon aplica `sigmoid(logit)` y lo mezcla con la puntuacion del retriever.
- Los pesos se reemplazaron el 2026-10-12 y los engines de revisiones anteriores ya no estan en el repositorio; hay que verificar la revision al integrar artefactos compilados.
- La evaluacion usa un unico positivo a nivel de fichero, lo que infravalora el rendimiento real en escenarios con varios ficheros relevantes.
- La ventana de 256 tokens por par trunca la cola del documento; fragmentos de codigo largos pueden perder la parte relevante.
- Riesgo de alucinacion no aplica en el sentido generativo (no produce texto), pero el ranking puede priorizar candidatos incorrectos en consultas ambiguas o fuera de la distribucion de entrenamiento.
- No se han publicado analisis de sesgos para este modelo; el vocabulario multilingue XLM-R puede comportarse de forma desigual entre idiomas.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar las condiciones del modelo base y de los artefactos derivados antes de redistribuirlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faxenoff/code-daemon-reranker-v1
- Modelo base: https://huggingface.co/hotchpotch/mMiniLMv2-L12-H384
- Sistema Code-Daemon: https://code-daemon.dev
