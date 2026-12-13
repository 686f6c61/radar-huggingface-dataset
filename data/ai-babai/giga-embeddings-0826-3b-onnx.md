# ai-babai/giga-embeddings-0826-3b-onnx

## Resumen

Giga Embeddings 3B 0826 ONNX es una distribucion cuantizada y optimizada del modelo de embeddings `ai-sage/Giga-Embeddings-instruct-3B-0826`, publicada por el usuario `ai-babai`. El modelo original es un encoder de frases basado en la arquitectura Qwen3 bidireccional (`qwen3_bidirec`), con 3.150.605.312 parametros, orientado a busqueda semantica y recuperacion de informacion (retrieval) en ruso e ingles. Genera embeddings densos de 2.048 dimensiones.

El aporte de esta version no es el modelo en si, sino el empaquetado: grafos ONNX con pesos externos, perfiles de cuantizacion que van desde FP32 (12.604 MB) hasta variantes ternarias PTQ1_0 (698 MB en CUDA), y compatibilidad con FastEmbed mediante su API de modelos personalizados. Esto permite desplegar un encoder de 3B en CPU y GPU de consumo con perdidas de calidad de recuperacion minimas: el perfil Mixed Q4/PTQ1_0 ocupa 1.469 MB en CUDA y mantiene un nDCG@10 de 0,89942 frente al 0,90699 del FP32 en el conjunto RuBQ.

Es relevante porque cubre un hueco practico: los modelos de embeddings de gran tamano suelen quedar fuera del alcance de infraestructura sin GPU dedicada, y este empaquetado ofrece perfiles intermedios (Q8, Q4, ternario) con metricas publicadas para elegir el compromiso tamano/calidad. La licencia MIT y el soporte de ruso lo hacen especialmente atractivo para pipelines RAG en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (Qwen3 bidireccional, `qwen3_bidirec`) |
| Parametros totales | 3.150.605.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card trunca a 512 tokens en los tests) |
| Tipos de cuantizacion | FP32, Q8, Q4 + PTQ1_0, Mixed Q4/PTQ1_0, Lite PTQ1_0 (ternario) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo + pesos externos `.data`), GGUF, safetensors (modelo base) |
| Dimension del embedding | 2.048 |
| Pooling | Media (mean) con normalizacion |
| Libreria de inferencia | onnxruntime, fastembed |
| Tamano del repo | 24,5 GB |

## Arquitectura y entrenamiento

El modelo base es un encoder de frases derivado de Qwen3 con atencion bidireccional, disenado para producir representaciones de frases y pasajes. La model card de esta distribucion no detalla el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO); esa informacion corresponderia a la model card de `ai-sage/Giga-Embeddings-instruct-3B-0826`, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta version reside en la cuantizacion. El perfil "Lite" aplica pesos ternarios (PTQ1_0) al vocabulario y a las 252 proyecciones del modelo; el perfil "Mixed" los aplica al vocabulario y a 42 proyecciones; el perfil "Q4 + PTQ1_0" los reserva solo para el vocabulario. La cuantizacion PTQ1_0 nativa requiere una compilacion especial de ONNX Runtime. El modelo usa instrucciones de tarea (prefijo `Instruct:`) aplicadas unicamente a las consultas, no a los documentos, y emplea pooling de media con normalizacion posterior.

## Capacidades

- Generacion de embeddings de frases y pasajes de 2.048 dimensiones para busqueda semantica y recuperacion.
- Recuperacion de informacion (retrieval) en ruso e ingles, con soporte explicito de instrucciones de tarea en las consultas.
- Calculo de similitud semantica entre consulta y documento mediante producto escalar de vectores normalizados.
- Compatibilidad con FastEmbed mediante `TextEmbedding.add_custom_model`, con perfiles FP32 y Q8.
- Inferencia en CPU y CUDA a traves de ONNX Runtime, con grafos y pesos empaquetados por perfil.
- Soporte de cuantizacion ternaria (PTQ1_0) para despliegues de muy bajo presupuesto de memoria.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso

- Busqueda semantica en ruso sobre corpus documentales: el modelo genera embeddings de consulta y pasaje que permiten ordenar resultados por relevancia; su nDCG@10 de 0,89942 en RuBQ con el perfil Mixed Q4/PTQ1_0 lo hace viable en produccion con menos de 1,5 GB de memoria.
- Pipeline RAG en CPU sin GPU: con el perfil Q8 o Mixed Q4/PTQ1_0 y ONNX Runtime, se puede indexar y consultar documentacion en un servidor sin acelerador, manteniendo calidad de recuperacion cercana al FP32.
- Deduplicacion y agrupamiento de documentos: los embeddings de 2.048 dimensiones permiten calcular similitud entre pasajes y agrupar contenido redundante en corpus bilingues ruso/ingles.
- Motor de busqueda interna para soporte tecnico: se indexan articulos de ayuda y se recuperan los mas relevantes para cada consulta del usuario, aplicando la instruccion de tarea solo a la consulta.
- Filtrado previo en sistemas de moderacion o clasificacion: la similitud entre un texto entrante y un conjunto de textos de referencia permite descartar o priorizar casos antes de un modelo generativo.
- Despliegue en GPU de consumo: el perfil Lite PTQ1_0 ocupa 698 MB en CUDA, lo que permite ejecutar el encoder en tarjetas con poca VRAM para tareas de retrieval de baja latencia.
- Evaluacion comparativa de recuperacion: los perfiles publicados con sus metricas permiten medir el impacto de la cuantizacion en un pipeline concreto antes de fijar la configuracion definitiva.

## Benchmarks y rendimiento

Calidad de recuperacion en RuBQ (192 consultas, 4.096 documentos) y tamano por perfil, segun la model card:

| Perfil | MB CPU / CUDA | nDCG@10 (RuBQ) |
|---|---:|---:|
| FP32 | 12.604 | 0,90699 |
| Q8 | 4.302 | 0,90714 |
| Q4 + PTQ1_0 | 1.629 / 1.616 | 0,90005 |
| Mixed Q4 / PTQ1_0 | 1.504 / 1.469 | 0,89942 |
| Lite PTQ1_0 | 840 / 698 | 0,80510 |

Resultados de FastEmbed en CPU (subconjuntos congelados, 64 consultas y 512 documentos por dataset, truncado a 512 tokens, Intel Xeon Gold 6342 con ocho hilos):

| Perfil | RuBQ nDCG@10 | SciFact nDCG@10 | Latencia p50 / p95 (ms) |
|---|---:|---:|---:|
| BF16 | 0,9968 | 0,8927 | no disponible |
| FP32 | 0,9968 | 0,8932 | 408 / 483 |
| Q8 | 0,9968 | 0,8924 | 4.934 / 5.959 |

La model card advierte que los perfiles Q4 compactos se refinaron tras la primera evaluacion, por lo que las cifras pueden variar respecto a versiones anteriores.

## Requisitos de hardware

- VRAM estimada: entre 698 MB (Lite PTQ1_0) y 1.616 MB (Q4 + PTQ1_0) en CUDA; 1.469 MB para Mixed Q4/PTQ1_0; 4.302 MB para Q8; 12.604 MB para FP32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para perfiles Q4 o ternarios; 6 GB o mas para Q8; 16 GB o mas para FP32.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores con los perfiles cuantizados.
- Despliegue: ONNX Runtime (CPU y CUDA), FastEmbed 0.9.1 o superior. La cuantizacion PTQ1_0 nativa requiere una compilacion especial de ONNX Runtime.
- Latencia en CPU: 408 ms p50 y 483 ms p95 para una consulta de 41 tokens con FP32 en Intel Xeon Gold 6342 con ocho hilos; Q8 es mucho mas lento en ese entorno (4.934 ms p50), segun la tabla publicada.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Formato |
|---|---:|---:|---|---|---|
| Giga Embeddings 3B 0826 ONNX (esta ficha) | 3,15 B | 2.048 | no disponible | MIT | ONNX, GGUF |
| Giga Embeddings 3B 0826 (base) | 3,15 B | 2.048 | no disponible | MIT | safetensors |
| Giga Embeddings 480M ONNX (mismo autor) | no disponible | no disponible | no disponible | MIT | ONNX |
| Yuanbao Reranker 6B (coleccion del autor) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card indica que el perfil 480M Q4 + INT8 supero al 3B Lite en las mismas consultas de RuBQ con un presupuesto de 700 MB, lo que convierte a esa variante en la alternativa practica cuando la memoria es la restriccion principal. No se dispone de datos de benchmarks frente a otros modelos de embeddings de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no generativo: solo produce embeddings; no responde preguntas ni ejecuta herramientas.
- Idiomas limitados a ruso e ingles; el rendimiento en otras lenguas no esta documentado.
- La longitud de contexto no se especifica; los tests publicados truncan a 512 tokens, por lo que el comportamiento con textos mas largos no esta validado.
- La cuantizacion ternaria reduce la calidad de recuperacion de forma apreciable: el perfil Lite pierde mas de nueve puntos de nDCG@10 en RuBQ respecto al FP32.
- La latencia de Q8 en CPU medida en la model card es muy superior a la de FP32 en el mismo entorno; conviene validar el perfil elegido con cargas reales.
- Es necesario reconstruir el indice al cambiar de perfil y usar el mismo perfil para indexar y consultar.
- La instruccion de tarea debe aplicarse solo a las consultas; aplicarla a los documentos altera los resultados.
- La cuantizacion PTQ1_0 nativa exige una compilacion especial de ONNX Runtime, lo que complica el despliegue estandar.
- Riesgo de alucinacion y sesgos: no aplica directamente al ser un encoder, pero los sesgos del corpus de entrenamiento del modelo base pueden reflejarse en la recuperacion.
- Licencia MIT: permite uso comercial, pero conviene revisar `THIRD_PARTY_NOTICES.md` del repositorio por dependencias de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-onnx
- Modelo base: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-3B-0826
- Variante 480M del mismo autor: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-onnx
- Coleccion Russian RAG on ONNX: https://huggingface.co/collections/ai-babai/russian-rag-on-onnx-giga-embeddings-and-yuanbao-reranker-6b1d555f7c5d0864f8d27dc2
- Guia del perfil Lite PTQ1_0: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-onnx/blob/main/variants/ptq1_0/README.md
- Guia del perfil Mixed Q4/PTQ1_0: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-onnx/blob/main/variants/mixed-q4-ptq1_0/README.md
- Guia del perfil Q4 + PTQ1_0: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-onnx/blob/main/variants/q4-ptq1_0-emb/README.md
- Dataset RuBQ: https://huggingface.co/datasets/ai-forever/rubq-retrieval
- Dataset SciFact: https://huggingface.co/datasets/mteb/scifact
- Paper referenciado (arXiv:2608.23806): https://arxiv.org/abs/2608.23806
