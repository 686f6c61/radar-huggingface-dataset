# dogapaksoyy/fundstelle-e5-small-gerlayqa

## Resumen

fundstelle-e5-small-gerlayqa es un modelo de embeddings de frases especializado en recuperación de normativa legal alemana. Lo desarrolla el usuario dogapaksoyy como parte del proyecto fundstelle y parte del modelo base `intfloat/multilingual-e5-small` (117,6 millones de parámetros, arquitectura BERT). Su tarea concreta es, dada una consulta legal formulada por un profano, identificar el precepto alemán (BGB, StGB o ZPO) que un abogado citaría para responderla.

El modelo se ha ajustado fino sobre 22.612 preguntas reales extraídas de un foro de asesoramiento legal en línea, cada una emparejada con la norma que citó el abogado que la respondió (conjunto de datos GerLayQA, Büttner y Habernal, 2024). Frente a alternativas genéricas como BM25 o el propio e5-small sin ajustar, mejora de forma notable la recuperación: pasa de un hit@10 del 17,3 % al 41,9 % sobre 1.000 preguntas reservadas.

Es relevante ahora porque demuestra que un modelo de 118 millones de parámetros, entrenado en unas tres horas sobre cuatro núcleos de CPU y con un conjunto de datos pequeño y específico, puede superar a recuperadores mucho mayores (bge-m3, 568 millones) en un dominio vertical concreto. Resulta útil para sistemas de asistencia legal que necesitan localizar la norma aplicable antes de generar una respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), ajustado como sentence-transformers |
| Parametros totales | 117.653.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 tokens (longitud máxima de entrenamiento); el modelo base admite hasta 512 |
| Tipos de cuantizacion | no disponible (repo con safetensors y ONNX; cuantizaciones GGUF no indicadas) |
| Idiomas soportados | alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 12 capas y 117,6 millones de parámetros, derivado de `intfloat/multilingual-e5-small`. Se emplea como modelo de embeddings de frases (sentence-transformers) con similitud coseno entre vectores de consulta y de pasaje. Requiere los prefijos propios de la familia e5: `query: ` para las preguntas y `passage: ` para el texto de la norma, formateado como `"<ley> <§> <título>: <texto>"`.

El ajuste se realizó sobre 22.612 preguntas de GerLayQA, tras eliminar las 200 de desarrollo y las 1.000 de test y las preguntas cuyas normas citadas ya no existen. Para cada pregunta se construyó una terna (pregunta, norma citada, negativo duro), donde el negativo duro es una norma que BM25 sitúa en su top 30 pero que el abogado no citó. Se usó MultipleNegativesRankingLoss, lote de 16, una época, tasa de aprendizaje 3e-5 y longitud máxima 192. Los embeddings de palabras permanecieron congelados (constituyen la mayor parte de los parámetros). El entrenamiento completo llevó unas tres horas sobre cuatro núcleos de CPU.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación (retrieval) en el dominio legal alemán.
- Recuperación de normas concretas de BGB, StGB y ZPO a partir de preguntas en lenguaje coloquial.
- Similitud semántica entre consultas y textos de preceptos legales.
- Soporte de los prefijos e5 (`query:` y `passage:`) para separar consultas y pasajes.
- Exportación a ONNX para despliegue en entornos de inferencia optimizados.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder de recuperación, no un modelo generativo.

## Casos de uso

- Asistencia legal a ciudadanos: dado un problema descrito en lenguaje llano (por ejemplo, un despido de alquiler), el modelo devuelve los preceptos candidatos (BGB § 573) que un abogado consultaría, sirviendo como primer paso de un sistema de orientación legal.
- Búsqueda de jurisprudencia y normativa en un portal de consulta: indexar los 8.688 Absätze de los códigos y usar el modelo para recuperar los más relevantes ante cada consulta de un usuario.
- Enrutamiento de consultas en un despacho o servicio de asesoría: clasificar la consulta entrante hacia el área o el precepto correspondiente antes de que la revise un profesional.
- Recuperación aumentada (RAG) para un generador de respuestas legales: el modelo aporta los pasajes normativos que después un LLM utiliza para redactar la respuesta, con verificación de cada afirmación contra la norma citada (como hace el proyecto fundstelle).
- Construcción de conjuntos de datos y anotación asistida: sugerir normas candidatas a abogados que etiquetan consultas, reduciendo el esfuerzo de búsqueda manual.
- Investigación en recuperación de dominio jurídico: línea base reproducible para comparar estrategias de retrieval legal en alemán, gracias a su bajo coste de entrenamiento y despliegue.
- Despliegue en entornos con recursos limitados: al ser un modelo de 118 millones de parámetros y exportable a ONNX, puede ejecutarse en CPU o en GPU de gama baja dentro de un servicio de búsqueda.

## Benchmarks y rendimiento

Evaluación sobre 1.000 preguntas reservadas de GerLayQA (600 de BGB, 200 de StGB, 200 de ZPO) contra 8.688 Absätze de los códigos vigentes. hit@10 indica que una norma citada por el abogado aparece entre las 10 primeras normas distintas recuperadas.

| Recuperador | hit@1 | hit@10 | MRR |
|---|---|---|---|
| BM25 | 3,2 % | 13,0 % | 0,064 |
| multilingual-e5-small (base) | 4,6 % | 17,3 % | 0,086 |
| bge-m3 (568M) | 6,1 % | 23,3 % | 0,114 |
| este modelo | 14,7 % | 41,9 % | 0,230 |
| este modelo + votación de casos similares (fundstelle) | 25,6 % | 60,6 % | 0,373 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (117,6 millones de parámetros, unos 470 MB de pesos) y del orden de 120-250 MB en fp16 o int8; el repo ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; funciona igualmente en CPU, que es como se entrenó.
- Cabe en cualquier GPU de consumo (GTX 1060, RTX 3060, RTX 4090) e incluso en placas integradas con suficiente memoria.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), ONNX Runtime y servidores compatibles con endpoints de embeddings.
- Latencia y throughput: no disponibles de forma explícita; el entrenamiento en 4 núcleos de CPU en unas tres horas sugiere una inferencia ligera apta para CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | hit@10 (GerLayQA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fundstelle-e5-small-gerlayqa | 117,6 M | 192 tokens | 41,9 % | Apache 2.0 | Hugging Face |
| intfloat/multilingual-e5-small | 117,6 M | 512 tokens | 17,3 % | MIT (según modelo base) | Hugging Face |
| bge-m3 | 568 M | 8.192 tokens | 23,3 % | MIT | Hugging Face |
| BM25 (recuperador léxico) | no aplica | no aplica | 13,0 % | no aplica | implementación libre |

## Limitaciones y advertencias

- Solo cubre BGB, StGB y ZPO; no recupera normativa de otras áreas del derecho alemán.
- El rendimiento en ZPO es débil (21 % hit@10) por tener menos preguntas de entrenamiento.
- Las etiquetas de referencia son las normas que citó un único abogado, por lo que constituyen un límite inferior de lo relevante; el modelo puede recuperar normas correctas no etiquetadas.
- No es asesoramiento legal: sus salidas son candidatos a revisar por un profesional.
- Entrenado con longitud máxima de 192 tokens; los pasajes o consultas más largos pueden truncarse y perder información.
- Solo idioma alemán; no se ha validado su comportamiento en otras lenguas pese a derivar de un modelo multilingüe.
- Riesgo de sesgo heredado del foro de origen: las consultas y respuestas reflejan el sesgo de una comunidad concreta y de los abogados que participaron.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del conjunto de datos GerLayQA y del modelo base.
- No se han publicado datos de latencia, throughput ni robustez ante consultas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dogapaksoyy/fundstelle-e5-small-gerlayqa
- Proyecto fundstelle: https://github.com/dogapaksoy/fundstelle
- Conjunto de datos GerLayQA: https://huggingface.co/datasets/ViolaCamille/GerLayQA
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
