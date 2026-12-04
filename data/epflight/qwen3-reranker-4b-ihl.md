# EPFLiGHT/Qwen3-Reranker-4B-IHL

## Resumen

Qwen3-Reranker-4B-IHL es un modelo de reranking especializado en derecho internacional humanitario (DIH), desarrollado por el laboratorio LiGHT de la EPFL. Se trata de un ajuste fino de Qwen3-Reranker-4B sobre pares pregunta-pasaje extraidos de tratados, comentarios del CICR, reglas consuetudinarias y trabajos preparatorios, con el objetivo de mejorar la precision en la parte alta del ranking dentro de pipelines de generacion aumentada por recuperacion (RAG).

El modelo resuelve un problema concreto: los rerankers genericos no capturan la terminologia juridica especializada del DIH, lo que degrada la calidad de las respuestas en asistentes legales. Con la misma arquitectura y coste computacional que su modelo base, mejora el Hit@5 de 0,337 a 0,390 en un benchmark de 11.059 preguntas y eleva el nDCG@5 de 0,743 a 0,786 en 64 preguntas reales redactadas por juristas del CICR.

Con 4.021.784.576 parametros, licencia Apache 2.0 y un formato de entrada identico al de Qwen3-Reranker, es un reemplazo directo en pipelines existentes como mmore. Su relevancia actual radica en que demuestra que el ajuste fino domain-specific sobre rerankers grandes ofrece ganancias medibles sin incrementar el coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), basada en Qwen3-Reranker-4B |
| Parametros totales | 4.021.784.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de uso trunca a 1024 tokens (reranker_max_length: 1024) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, probablemente bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-ranking |
| Tamano del repositorio | 8,8 GB |
| Modelo base | Qwen/Qwen3-Reranker-4B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura decoder-only de la familia Qwen3 y la formulacion de reranking de Qwen3-Reranker: se puntua un par (pregunta, pasaje) como la probabilidad del token "yes" tras un prompt de sistema que instruye al modelo a juzgar si el documento satisface la consulta. La salida se calcula mediante log-softmax restringido a los tokens "yes" y "no", lo que permite obtener una puntuacion calibrada por pasaje. El prompt incluye etiquetas think vacias antes de la respuesta, siguiendo el formato nativo del modelo base.

El ajuste fino se realizo sobre 116.240 pares pregunta-pasaje correspondientes a 28.513 preguntas. Estas se generaron con gpt-oss-120b a partir de 15.080 secciones de documentos de DIH y se conservaron solo cuando un critico LLM las califico como plausibles para un usuario del CICR (puntuacion de 3/5 o superior). La evaluacion se separa en un conjunto de test de 1.601 preguntas cuyas respuestas solo aparecen en documentos excluidos del entrenamiento, lo que permite medir generalizacion sobre material no visto. No se detalla en la informacion disponible si se aplicaron etapas de RLHF o DPO adicionales.

## Capacidades

- Reranking de pasajes para recuperacion de informacion: puntua pares (pregunta, pasaje) y devuelve una probabilidad de relevancia.
- Especializacion en derecho internacional humanitario: tratados, comentarios del CICR, reglas consuetudinarias, posiciones del CICR y travaux preparatoires.
- Integracion como segunda etapa en pipelines RAG: recibe los 50 candidatos de un retriever de primera etapa y selecciona los 5 mejores.
- Compatibilidad drop-in con Qwen3-Reranker: mismo formato de entrada y misma instruccion de sistema.
- Soporte de instruccion personalizada: el prompt incluye un campo Instruct que guia el juicio de relevancia.
- Capacidad multilingue limitada al ingles segun la model card.
- No esta orientado a generacion de texto libre, tool calling ni razonamiento multi-paso; su funcion es exclusivamente de scoring.

## Casos de uso

- Asistencia legal en DIH: un bufete o una organizacion humanitaria puede desplegar un asistente que recupere y rerankee pasajes de tratados y comentarios del CICR antes de que un LLM genere la respuesta, reduciendo citas erroneas en consultas sobre proteccion de civiles o conduccion de hostilidades.
- Sistemas RAG sobre corpus juridicos especializados: el modelo se coloca tras un retriever denso (por ejemplo Qwen3-Embedding-4B) o hibrido con SPLADE, y filtra los 50 candidatos a los 5 mas relevantes, mejorando la precision del contexto entregado al LLM.
- Analisis de jurisprudencia y doctrina: investigadores pueden usar el reranker para localizar las secciones mas pertinentes de comentarios y trabajos preparatorios al estudiar la interpretacion de una norma concreta.
- Formacion y docencia en derecho humanitario: un sistema de preguntas y respuestas puede apoyarse en el reranker para devolver fragmentos exactos de fuentes primarias, facilitando la verificacion por parte del estudiante.
- Due diligence en ONG y organismos internacionales: filtrado de grandes volumenes de documentos para identificar disposiciones aplicables a un conflicto armado concreto antes de la revision humana.
- Evaluacion de sistemas de recuperacion: el modelo sirve como componente de referencia para medir la calidad de pipelines RAG en dominios juridicos, comparando Hit@5 y nDCG@5 frente a alternativas genericas.
- Despliegue en mmore: configuracion directa mediante YAML con reranker_type qwen3, rerank_candidates 50 y k 5, sin cambios en el codigo del pipeline.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo con su base Qwen3-Reranker-4B. El benchmark consta de 11.059 preguntas generadas por LLM con el span de respuesta exacto, sobre un pool de 250.731 pasajes; el conjunto de test son 1.601 preguntas cuyas respuestas solo aparecen en documentos excluidos del entrenamiento. Las preguntas reales son 64 redactadas por juristas del CICR y evaluadas con nDCG@5 mediante juicio de gpt-oss-120b.

| Evaluacion | Qwen3-Reranker-4B | Qwen3-Reranker-4B-IHL | Delta |
|---|---:|---:|---:|
| Benchmark, todas, top 50 (Hit@5) | 0,337 | 0,390 | +0,053 |
| Benchmark, test, top 50 (Hit@5) | 0,400 | 0,431 | +0,031 |
| Benchmark, todas, union (Hit@5) | 0,360 | 0,417 | +0,057 |
| Benchmark, test, union (Hit@5) | 0,416 | 0,465 | +0,049 |
| Preguntas reales (nDCG@5) | 0,743 | 0,786 | +0,043 |

Los intervalos de confianza al 95% para el Hit@5 global son 0,371-0,408 (IHL) frente a 0,319-0,355 (base). Dentro de mmore (Qwen3-Embedding-4B + SPLADE, reciprocal rank fusion, 50 candidatos, k=5), el nDCG@5 en preguntas reales pasa de 0,744 a 0,779. El conjunto de preguntas reales es pequeno (intervalos de aproximadamente ±0,07) y esta juzgado por un LLM, por lo que el benchmark principal constituye la evidencia mas solida.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 12-16 GB para lotes pequenos.
- GPU recomendadas: H100 para el throughput reportado (0,86 s para puntuar 50 pasajes por pregunta); A100 40/80 GB para produccion; L40S o RTX 6000 Ada como alternativas de coste medio.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con bfloat16 y lotes moderados; en RTX 3090 (24 GB) tambien es viable. En GPUs de 16 GB requeriria cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: transformers con AutoModelForCausalLM, integracion nativa en mmore con reranker_type qwen3. No se confirma soporte de vLLM, TGI, llama.cpp u Ollama en la informacion proporcionada.
- Latencia y throughput: aproximadamente 0,86 s para puntuar 50 pasajes por pregunta en una H100, segun la model card.
- Longitud de entrada: el ejemplo de uso trunca a 1024 tokens (reranker_max_length: 1024), lo que limita el coste por par.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Hit@5 (IHL) |
|---|---|---:|---|---|---:|
| EPFLiGHT/Qwen3-Reranker-4B-IHL | 4,02 B | no disponible | DIH (ingles) | Apache 2.0 | 0,390 |
| Qwen/Qwen3-Reranker-4B | 4,02 B | no disponible | Generico | Apache 2.0 | 0,337 |
| EPFLiGHT/Qwen3-Reranker-0.6B-IHL | 0,6 B (aprox.) | no disponible | DIH (ingles) | Apache 2.0 | no disponible |
| Qwen3-Embedding-4B (retriever, no reranker) | 4 B (aprox.) | no disponible | Generico | Apache 2.0 | no aplica (primera etapa) |

La comparacion directa mas relevante es con el modelo base, sobre el que se observa una mejora consistente en las cinco metricas publicadas. La version de 0,6 B del mismo ajuste existe y se enlaza en la model card, pero no se proporcionan sus resultados numericos en la informacion disponible. Frente a rerankers genericos de otros proveedores no se ofrecen datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Dominio muy restringido: el ajuste fino esta orientado a DIH y puede degradar el rendimiento en consultas genericas fuera de ese ambito en comparacion con el modelo base.
- Riesgo de alucinacion en el juicio de relevancia: al ser un modelo generativo reutilizado como scorer, puede asignar probabilidades altas a pasajes superficialmente plausibles pero juridicamente incorrectos.
- Sesgo de dominio: las preguntas de entrenamiento fueron generadas por un LLM y filtradas por otro LLM, lo que puede introducir sesgos en la distribucion de consultas y en la nocion de plausibilidad para un usuario del CICR.
- El conjunto de evaluacion con preguntas reales es muy pequeno (64 preguntas, intervalos de ±0,07) y esta juzgado por un LLM, no por expertos humanos.
- La instruccion de sistema debe coincidir con la de entrenamiento ("Given a question on international humanitarian law, judge whether the passage helps answer it"); usar otra instruccion puede reducir el rendimiento.
- Longitud de entrada limitada a 1024 tokens en el ejemplo de uso; pasajes mas largos se truncan, lo que puede perder informacion relevante.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna sobre la exactitud juridica de las puntuaciones; no debe sustituir la revision de un profesional del derecho.
- El modelo no genera respuestas: cualquier uso en produccion requiere un LLM generador posterior y una capa de verificacion de fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EPFLiGHT/Qwen3-Reranker-4B-IHL
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Version de 0,6 B: https://huggingface.co/EPFLiGHT/Qwen3-Reranker-0.6B-IHL
- Repositorio mmore: https://github.com/EPFLiGHT/mmore
- Laboratorio LiGHT: https://www.light-laboratory.org/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
