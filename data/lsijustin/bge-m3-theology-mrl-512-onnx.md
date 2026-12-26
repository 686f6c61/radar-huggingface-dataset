# LSIJustin/bge-m3-theology-mrl-512-ONNX

## Resumen

bge-m3-theology-mrl-512-ONNX es un ajuste fino de BAAI/bge-m3 orientado a la generacion de representaciones vectoriales (embeddings) para textos teologicos, patristicos y escolasticos. Lo publica el usuario LSIJustin y forma parte de la biblioteca `catholic-mcp`, un sistema de recuperacion documental sobre un corpus de 212.677 pasajes y 7,95 millones de unidades. El modelo aplica Matryoshka Representation Learning con un esquema de dimensiones `1024 -> 512 -> 256` y se exporta como un modelo ONNX dinamico de 512 dimensiones con cuantizacion INT8, pooling por `CLS` y normalizacion L2.

La relevancia practica del modelo esta en el equilibrio entre coste de almacenamiento y calidad de recuperacion: frente a bge-m3 original en 1024 dimensiones, reduce el tamano de la base SQLite de 12,77 GB a 7,63 GB (-40,2%), baja el uso de codigos binarios en RAM de aproximadamente 1,02 GB a 0,51 GB (-50%) y mejora el MRR@20 global de 0,7007 a 0,7139 sobre 624 casos retenidos. Las mayores ganancias se dan en consultas multiidioma y terminologia teologica.

El modelo esta pensado para busqueda semantica hibrida en CPU, con una latencia p90 de 2.478 ms frente a los 5.659 ms del modelo base en el mismo escenario. Su ambito linguistico declarado cubre ingles, latin eclesiastico y griego politonico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder basado en XLM-RoBERTa (bge-m3), con Matryoshka Representation Learning y dimension efectiva de 512 (esquema 1024 -> 512 -> 256) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamico (exportacion ONNX) |
| Idiomas soportados | Ingles, latin eclesiastico y griego politonico (segun la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8 dinamico), pooling `CLS` y normalizacion L2 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del encoder multilingue BAAI/bge-m3, de la familia XLM-RoBERTa, entrenado con Matryoshka Representation Learning para permitir truncar las representaciones a 512 y 256 dimensiones manteniendo la utilidad de recuperacion. La exportacion final usa dimension 512, pooling sobre el token `CLS` y normalizacion L2, cuantizada a INT8 dinamico en ONNX.

Se ha especializado sobre contenidos de teologia, patristica y escolastica, incluyendo textos en latin eclesiastico y griego politonico. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni si se aplicaron tecnicas de destilacion sobre el modelo base. El modelo se evalua conjuntamente con `LSIJustin/mminilm-l12-theology-reranker-ONNX`, un re-ranker destilado que complementa la fase de recuperacion.

## Capacidades

- Generacion de embeddings de 512 dimensiones para busqueda semantica y recuperacion documental.
- Representaciones truncables a 256 dimensiones gracias a Matryoshka Representation Learning.
- Recuperacion multilingue en ingles, latin eclesiastico y griego politonico.
- Manejo de terminologia teologica y escolastica, citas textuales y preguntas formuladas en lenguaje natural.
- Buena respuesta en consultas interlinguisticas (preguntas en un idioma sobre pasajes en otro).
- Inferencia en CPU mediante ONNX con cuantizacion INT8 dinamica.
- Integracion con un pipeline de re-ranking destilado para mejorar la precision final.
- No dispone de generacion de texto, tool calling, agentes ni capacidades de vision o audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica sobre bibliotecas patristicas y escolasticas: el modelo permite indexar cientos de miles de pasajes y recuperar fragmentos relevantes para una consulta en ingles, latin o griego con una huella de almacenamiento reducida.
- Sistemas de preguntas y respuestas sobre corpus teologicos: combinado con el re-ranker destilado, alcanza un MRR@20 de 0,7139 en el conjunto de evaluacion, adecuado para asistentes de estudio.
- Recuperacion interlinguistica: un usuario pregunta en ingles sobre un pasaje en griego o latin; las consultas cross-language mejoran 5,14 puntos de MRR@20 respecto al modelo base.
- Busqueda de citas y transcripciones textuales: con un MRR@20 de 0,9694 en citas verbatim, sirve para localizar referencias exactas en textos clasicos.
- Despliegue en servidores sin GPU: la exportacion ONNX INT8 dinamico y la latencia p90 de 2.478 ms en CPU hacen viable la inferencia en entornos modestos.
- Indexacion economica de colecciones grandes: la reduccion del 40,2% en el tamano de la base y del 50% en codigos binarios en RAM permite ejecutar la biblioteca completa en menos infraestructura.
- Integracion en pipelines de busqueda hibrida (densa + dispersa): el modelo se puede usar como primer recuperador antes de un re-ranker.

## Benchmarks y rendimiento

Evaluacion sobre la biblioteca completa `catholic-mcp` v56: 212.677 pasajes, 7,95 millones de unidades y 624 casos retenidos. Se compara el modelo con bge-m3 original (1024 dimensiones) junto con el re-ranker original:

| Metrica | bge-m3 stock (1024d) + re-ranker stock | bge-m3-theology-mrl-512-ONNX + re-ranker destilado |
|---|---:|---:|
| Tamano de `library.sqlite` | 12,77 GB | 7,63 GB (-40,2%) |
| Codigos binarios en RAM | ~1,02 GB | ~0,51 GB (-50%) |
| MRR@20 global (624 casos) | 0,7007 | 0,7139 (+1,32 pts) |
| MRR@20 preguntas (234 casos) | 0,7673 | 0,7808 (+1,35 pts) |
| Preguntas cross-language (30) | 0,2193 | 0,2707 (+5,14 pts) |
| Mitad de traducciones recordadas (70) | 0,1777 | 0,2303 (+5,26 pts) |
| Terminologia teologica (21) | 0,5435 | 0,5989 (+5,54 pts) |
| Citas verbatim (120) | 0,9616 | 0,9694 (+0,78 pts) |
| Latencia p90 de busqueda automatica (CPU) | 5.659 ms | 2.478 ms (-56,2%) |
| MS-MARCO ingles moderno no visto (400) | 0,8612 | 0,8690 (+0,78 pts) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- El modelo es un encoder de embeddings en ONNX INT8 dinamico; el peso del repositorio ocupa 1,4 GB, por lo que la VRAM necesaria en GPU es modesta (del orden de 2 GB o menos en la practica) y la inferencia completa puede ejecutarse en CPU.
- GPU recomendadas: no disponible; cualquier GPU con al menos unos pocos GB de VRAM podria ejecutarlo, aunque la informacion proporcionada no especifica modelo de GPU.
- Cabe en GPU de consumo: si, con amplio margen si se dispone de soporte ONNX Runtime con proveedor CUDA, aunque la evaluacion publicada se realizo en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integrable en pipelines de recuperacion; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de embeddings.
- Rendimiento: latencia p90 de 2.478 ms en CPU en la busqueda automatica sobre la biblioteca completa; no se publican datos de throughput.

## Comparativa con modelos similares

| Modelo | Dimensiones | Tamaño / almacenamiento | MRR@20 global (mismo corpus) | Licencia | Notas |
|---|---|---|---|---:|---|
| bge-m3-theology-mrl-512-ONNX | 512 (truncable a 256) | SQLite 7,63 GB; codigos en RAM ~0,51 GB | 0,7139 | MIT | Fine-tune especializado, ONNX INT8 |
| BAAI/bge-m3 (stock) | 1024 | SQLite 12,77 GB; codigos en RAM ~1,02 GB | 0,7007 | MIT | Modelo base multilingue generalista |
| LSIJustin/mminilm-l12-theology-reranker-ONNX | no es de embeddings | no disponible | no disponible | no disponible | Re-ranker destilado usado en conjunto |
| Otros modelos teologicos de embeddings | no disponible | no disponible | no disponible | no disponible | No identificados en la informacion |

## Limitaciones y advertencias

- El ajuste fino esta restringido al dominio teologico (patristica y escolastica), por lo que puede perder rendimiento en dominios generales; la model card reporta una mejora de solo 0,78 puntos en MS-MARCO.
- Las metricas cross-language son bajas en terminos absolutos (0,2707), lo que indica margen de mejora en recuperacion interlinguistica.
- Los idiomas evaluados son ingles, latin eclesiastico y griego politonico; no se ha documentado el comportamiento en castellano ni en otras lenguas.
- Es un modelo de embeddings: no genera respuestas, no soporta tool calling ni funciones de agente, y cualquier sistema que lo use debe aportar el componente generativo.
- Los resultados publicados dependen del pipeline combinado con `mminilm-l12-theology-reranker-ONNX`; el rendimiento aislado del modelo no se detalla.
- Riesgo de sesgo derivado del corpus de entrenamiento teologico, no cuantificado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha y no consta validacion externa.
- Licencia MIT: permite uso comercial sin restricciones conocidas, pero el uso en produccion debe validarse con datos propios.
- La cuantizacion INT8 dinamica puede degradar ligeramente la precision frente a FL32; no se publican comparaciones directas entre precisiones.

## Enlaces

- Hugging Face: https://huggingface.co/LSIJustin/bge-m3-theology-mrl-512-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Re-ranker asociado mencionado en la model card: https://huggingface.co/LSIJustin/mminilm-l12-theology-reranker-ONNX
