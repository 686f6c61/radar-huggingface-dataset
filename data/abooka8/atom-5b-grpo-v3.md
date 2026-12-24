# abooka8/ATOM-5B-GRPO-v3

## Resumen

ATOM-5B-GRPO-v3 es un modelo de lenguaje bilingue (ingles y ruso) publicado por el usuario abooka8 en Hugging Face, obtenido tras un post-entrenamiento sobre el modelo base Qwen/Qwen3.5-4B. El autor declara 4.539.265.536 parametros unicos, por lo que se encuadra en la clase de modelos de hasta 5B de parametros. El pipeline declarado es text-generation y la libreria transformers, con pesos en safetensors y una variante en GGUF. La ficha tambien lo etiqueta como image-text-to-text, aunque la model card describe el modelo como de generacion de texto y no detalla capacidades de vision.

El modelo se presenta como un resultado de aprendizaje por refuerzo con verificador (RLVR) mediante GRPO, orientado a razonamiento "solver-free": es decir, evaluado sin solvers programaticos ni enrutado de herramientas en tiempo de inferencia. El autor publica una evaluacion propia en 740 tareas con una puntuacion global de 617/740 (83,38%), con un desglose por tareas (matematicas, codigo, SQL, logica, documentos y herramientas) y pruebas de significacion McNemar frente al modelo base y frente a otros modelos de la misma clase.

Su relevancia para evaluar reside en la documentacion detallada del proceso de post-entrenamiento y de las comparativas con el modelo base y con variantes propias anteriores (SFT-v1 a SFT-v4, RLVR-v2), ademas de una licencia Apache 2.0 que permite uso comercial. No obstante, el modelo es muy reciente (creado el 2026-12-24), con 0 descargas y 0 likes en el momento de redactar esta ficha, y todas las metricas proceden del propio autor y de conjuntos de evaluacion definidos por el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (tags: transformers, qwen3_5, qwen3.5); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 parametros unicos declarados por el autor (clase <=5B); tamano de repo 16,3 GB |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en detalle; existe variante GGUF (tag y formato declarados), sin especificar niveles Q |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B como modelo base. Los tags y la model card indican un post-entrenamiento en dos fases al estilo de los trabajos previos del autor: ajuste supervisado (variantes SFT-v1 a SFT-v4 mencionadas en la tabla comparativa) y aprendizaje por refuerzo con verificador (RLVR) mediante GRPO, que aparece tanto en el nombre del modelo como en la comparativa (ATOM-5B-RLVR-v2, ATOM-5B-GRPO-v3). No se detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplico DPO o RLHF adicional, por lo que esos datos figuran como no disponibles.

La innovacion metodologica destacada por el autor es la evaluacion "solver-free": todas las puntuaciones se miden sin solvers programaticos y sin enrutado de herramientas en tiempo de inferencia, sobre conjuntos congelados de evaluacion. El autor distingue dos modos de generacion, "Off" y "Think512", y reporta que en su suite el modo "Off" es superior al modo con razonamiento extendido (TLThink512): 617/740 frente a 209/300 en HARD-EXT-300 para el modo Think512. Tambien publica pruebas exactas de McNemar de dos colas para cuantificar las mejoras, la mas destacada frente al base en las 740 tareas (+32 aciertos, p = 1,015e-04). Estos datos provienen exclusivamente del autor y no han sido replicados de forma independiente en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en ingles y ruso, con mejoras de exactitud documentadas en matematicas, codigo, SQL y logica frente al modelo base.
- Resolucion de problemas matematicos y razonamiento de varios pasos sin uso de solvers externos (modo solver-free).
- Generacion de codigo Python y consultas SQL; el desglose V1-Dev-240 reporta 40/40 en python y 35/40 en SQL.
- Uso de herramientas (tools): el conjunto V1-Dev-240 incluye una tarea de tools con 40/40 aciertos; ademas, los tags sugieren compatibilidad con endpoints.
- Comprension de documentos: 40/40 en la tarea de documents del conjunto V1-Dev-240.
- Conversacion multi-turno (tag conversational).
- Capacidades de vision o image-text-to-text declaradas en los tags del pipeline, aunque la model card se centra en text-generation y no detalla dicha capacidad.
- Modos de inferencia con y sin razonamiento extendido (etiquetas think en el sentido habitual de los modelos Qwen; el autor reporta resultados para las variantes "Off" y "Think512").

## Casos de uso

- Asistente tecnico bilingue (ingles-ruso): el modelo puede gestionar conversaciones tecnicas en ambos idiomas, dado que su post-entrenamiento cubre explicitamente ruso, incluido un conjunto RU-HARD con 84/100 aciertos reportados.
- Generacion y revision de codigo Python en pipelines de desarrollo: los 40/40 declarados en la tarea de python lo hacen adecuado como generador asistido en entornos de integracion, con revision humana obligatoria.
- Redaccion y depuracion de consultas SQL: el 87,5% declarado en tareas de SQL lo convierte en util para generar o revisar consultas en tareas de analitica de datos, siempre con validacion posterior.
- Evaluacion de razonamiento de varios pasos en entornos de investigacion: el diseno "solver-free" con conjuntos congelados permite comparar el modelo con el base en condiciones controladas.
- Automatizacion con uso de herramientas: la puntuacion de 40/40 en la tarea de tools del conjunto V1-Dev-240 sugiere que puede integrarse en flujos de llamada a funciones en aplicaciones de agentes, con verificacion de las acciones.
- Agentes de proposito general para tareas de documentos: el 40/40 en documents permite usarlo en extraccion o resumen de documentacion tecnica, en ingles y ruso.
- Inferencia en entornos con recursos limitados: al ser un modelo de clase 4,5B con licencia Apache 2.0 y formato GGUF disponible, puede ejecutarse en hardware de consumo, lo que lo hace apto para prototipos y entornos sin acceso a GPUs de centro de datos.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor (evaluacion solver-free sobre conjuntos definidos por el mismo).

| Conjunto / metrica | ATOM-5B-GRPO-v3 (Off) | Qwen3.5-4B Base (Off) | ATOM-5B-SFT-v4 (Off) | Nanbeige4.3-3B-BF16 (B1536) |
|---|---:|---:|---:|---:|
| Total 740 tareas | 617/740 (83,38%) | 585/740 (79,1%) | 614/740 (83,0%) | no disponible |
| Public-500 | 385/500 (77,00%) | 378/500 (75,6%) | 381/500 (76,2%) | no disponible |
| V1-Dev-240 | 232/240 (96,7%) | 207/240 (86,2%) | 233/240 (97,1%) | no disponible |
| EXT-200 (GSM8K / MBPP) | 153/200 (97/56) | 153/200 (96/57) | 152/200 (97/55) | no disponible |
| HARD-EXT-300 (MATH / MMLU-Pro / RU-HARD) | 232/300 (77/71/84) | 225/300 (73/68/84) | 229/300 (76/69/84) | 192/300 (64,0%) |

Desglose por tarea del modelo en el conjunto V1-Dev-240:

| Tarea | Aciertos | Exactitud |
|---|---:|---:|
| documents | 40/40 | 100,0% |
| python | 40/40 | 100,0% |
| sql | 35/40 | 87,5% |
| logic | 39/40 | 97,5% |
| math | 38/40 | 95,0% |
| tools | 40/40 | 100,0% |

Significacion estadistica declarada por el autor (McNemar exacto, dos colas): frente a Qwen3.5-4B Base en las 740 tareas, +32 aciertos con p = 1,015e-04; en Public-500, +7 con p = 3,489e-01 (no significativo); en HARD-EXT-300 frente a Nanbeige4.3-3B-BF16 (B1536), +40 con p = 1,466e-05. La eficiencia de generacion en HARD-EXT-300 se reporta con una media de 539,0 tokens y 33 hits de limite de longitud. No se han publicado resultados de benchmarks en la informacion disponible que procedan de terceros independientes.

## Requisitos de hardware

- El modelo declara 4.539.265.536 parametros; el tamano del repositorio es de 16,3 GB, por lo que los pesos en precision completa ocupan aproximadamente ese espacio en disco.
- En cuantizacion de 4 bits, la estimacion tipica para un modelo de ~4,5B parametros ronda los 3 GB de VRAM, y en BF16 aproximadamente 9 GB; estas cifras son estimaciones generales, no datos publicados por el autor.
- Cabe en GPUs de consumo como RTX 4090 (24 GB) con holgura en BF16 y cuantizacion, y en tarjetas de 8 GB solo en cuantizacion baja, como GGUF de 4 bits, siempre como estimacion.
- Para despliegue en produccion se recomiendan A100, H100 o L40S si se necesita mayor concurrencia o batching, aunque no se proporcionan datos de throughput.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama mediante la variante GGUF disponible y servidores compatibles con endpoints. No se menciona soporte explicito para vLLM o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATOM-5B-GRPO-v3 | 4.539.265.536 | no disponible | 617/740 (83,4%) en suite propia | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4B (segun tag del base) | no disponible | 585/740 (79,1%) en la misma suite | no disponible en la ficha | Hugging Face |
| Nanbeige4.3-3B-BF16 | 3B (segun nombre) | no disponible | 192/300 (64,0%) en HARD-EXT-300 | no disponible en la ficha | citado en la comparativa del autor |
| ATOM-5B-SFT-v4 | misma clase | no disponible | 614/740 (83,0%) en la misma suite | Apache 2.0 (familia ATOM) | variante previa del mismo autor |

La comparativa se basa exclusivamente en los datos publicados por el autor de ATOM-5B-GRPO-v3; las cifras de los modelos comparados corresponden a la misma suite y podrian diferir en evaluaciones estandarizadas como MMLU o HumanEval publicadas por sus respectivos desarrolladores, datos que no estan disponibles en esta informacion.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la model card; al tratarse de un modelo bilingue ingles-ruso, el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de ~4,5B, puede generar contenido incorrecto o inventado, especialmente en matematicas y logica extendidas; su evaluacion es autocontenida y no verificada por terceros.
- Los resultados de benchmarks proceden del propio autor, sobre conjuntos definidos por el mismo y con 0 descargas y 0 likes en el momento de la ficha, lo que impide validacion independiente.
- Las pruebas de significacion muestran mejoras estadisticamente significativas en el total de 740 tareas frente al base, pero no en Public-500 (p = 0,349) ni en EXT-200; las mejoras en esos subconjuntos deben interpretarse con cautela.
- La variante con razonamiento extendido (etiquetas think, modo Think512) rinde peor en los conjuntos HARD-EXT-300 del autor (209/300 frente a 232/300 en modo Off), por lo que el modo recomendado para su suite es Off.
- La ficha declara image-text-to-text en los tags, pero la model card no documenta capacidades ni datos de vision; no debe asumirse multimodalidad sin verificacion.
- Licencia Apache 2.0, que permite uso comercial con atribucion y sin restricciones adicionales conocidas.
- Longitud de contexto no disponible: antes de usarlo en produccion con contextos largos conviene comprobarla en la documentacion del modelo base Qwen/Qwen3.5-4B.
- El recuento de parametros no ha sido verificado; no deben inferirse tamano de pesos ni VRAM solo a partir de esta cifra.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/abooka8/ATOM-5B-GRPO-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la busqueda web paper, blog, repositorio ni demo adicionales para este modelo.
