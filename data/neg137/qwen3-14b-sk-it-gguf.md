# neg137/Qwen3-14B-sk-it-GGUF

## Resumen

Qwen3-14B-sk-it (v1) es un ajuste fino por instrucciones (SFT) en eslovaco construido sobre el modelo base slovak-nlp/Qwen3-14B-sk, que a su vez deriva de la familia Qwen3 de Alibaba. Lo desarrolla el usuario independiente neg137 y se distribuye en formato GGUF cuantizado a Q4_K_M, pensado para su uso directo en llama.cpp, Ollama y LM Studio. El objetivo es dotar a un modelo de 14.800 millones de parametros de capacidades de conversacion, conocimiento enciclopedico y comprension en eslovaco, un idioma con escasa representacion en los grandes modelos genericos.

El modelo parte de la arquitectura Qwen3ForCausalLM con 14.768.307.200 parametros y una longitud de contexto nativa de 40.960 tokens, aunque el ajuste fino se realizo con max_seq_length de 8192. Se entreno sobre 125.946 ejemplos de instrucciones en eslovaco (mas 1.271 de validacion) que cubren chat multi-turno, gramatica y ortografia, conocimiento enciclopedico, comprension lectora, seguimiento estricto de instrucciones, codigo, matematicas y razonamiento paso a paso.

Su relevancia actual radica en que es una de las pocas iniciativas abiertas de ajuste instruccional en eslovaco sobre una base moderna, con licencia Apache 2.0 y evaluacion publicada sobre el banco sk-bench. No obstante, el propio autor lo presenta como un primer intento experimental, y los resultados en seguimiento estricto de instrucciones (37,32 % en ifeval_sk) reflejan margen de mejora considerable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 14.768.307.200 (14,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens nativos; ajuste fino con max_seq_length de 8192 |
| Tipos de cuantizacion | Q4_K_M incluida en el repositorio (8,4 GB); otras cuantizaciones llama.cpp no publicadas en este repo |
| Idiomas soportados | Eslovaco (principal), ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen3-14B-sk-it.Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer decoder-only denso de 14,8B parametros. Sobre el checkpoint base slovak-nlp/Qwen3-14B-sk se aplico un ajuste supervisado (SFT) mediante LoRA, segun indican las etiquetas del repositorio, con un conjunto de 125.946 ejemplos de instrucciones en eslovaco y 1.271 de validacion (127.217 en total). El dataset de referencia citado es TUKE-DeutscheTelekom/skquad. La composicion del entrenamiento cubre chat multi-turno, gramatica y ortografia eslovaca, conocimiento enciclopedico, comprension lectora y RAG, seguimiento estricto de instrucciones (IFEval), codigo, matematicas y razonamiento paso a paso.

Un detalle relevante del entrenamiento es que el 95 % del dataset SFT es de tipo no-thinking, y todas las evaluaciones se realizaron con el modo de razonamiento desactivado. Por ello el autor recomienda usar el modelo sin etiquetas think para chat, QA y seguimiento de instrucciones cotidianos, reservando el modo de razonamiento para experimentos de matematicas y logica. El contexto de entrenamiento se limito a 8192 tokens pese a que la ventana nativa es de 40.960.

## Capacidades

- Generacion de texto conversacional multi-turno en eslovaco, con soporte secundario de ingles.
- Conocimiento enciclopedico y razonamiento sobre temas eslovacos (arc, driving_test, slovakcopa, scio, pruebas financieras).
- Comprension lectora y respuesta a preguntas sobre contexto (belebele, sklep_qa, multi_wiki_qa), apta para flujos RAG.
- Clasificacion de texto: analisis de sentimiento, NLI, deteccion de discurso de odio y toxicidad.
- Gramatica y morfologia eslovaca (evaluado en skj1).
- Codigo y matematicas, segun la composicion declarada del dataset de entrenamiento.
- Razonamiento paso a paso, con modo thinking opcional aunque no recomendado por defecto.
- Seguimiento de instrucciones, con rendimiento limitado (ver benchmarks).
- No se documenta soporte de tool calling, function calling ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en eslovaco: el modelo puede mantener conversaciones multi-turno con hasta 8192 tokens de contexto en produccion (40.960 nativos), suficiente para historiales de chat e informacion de producto. Conviene desactivar el modo thinking para reducir latencia.
- Analisis de sentimiento y moderacion de contenido: sus mejores resultados estan en clasificacion (81,08 % de media, con 95,15 % en sklep_sentiment y 79,38 % en sklep_hate_speech), lo que lo hace adecuado para pipelines de filtrado de resenas y comentarios en eslovaco.
- Respuesta a preguntas sobre documentacion (RAG): con 54,22 % medio en lectura y QA y un 89,56 % en belebele, sirve para asistentes que responden sobre corpus internos en eslovaco, siempre con verificacion humana en dominios sensibles.
- Generacion asistida de texto administrativo o educativo en eslovaco: su conocimiento de gramatica y ortografia (68,00 % en skj1) permite redactar borradores y corregir textos, con revision posterior.
- Tutoria y preparacion de examenes: los resultados en pruebas tipo test (scio 64,01 %, slovak_tests_mqa 72,35 %, driving_test 84,88 %) lo hacen util para generar preguntas de practica y explicaciones.
- Despliegue local en hardware modesto: la cuantizacion Q4_K_M (8,4 GB) permite ejecutarlo en una unica GPU de 16 GB como la Tesla T4, segun la metodologia de evaluacion del autor, lo que habilita prototipos en estaciones de trabajo sin infraestructura dedicada.
- Experimentacion academica en PLN eslovaco: como checkpoint abierto Apache 2.0 con evaluacion reproducible en sk-bench, sirve de base para comparaciones y ajustes posteriores.

## Benchmarks y rendimiento

Evaluacion sobre sk-bench con el checkpoint Q4_K_M, inferencia en Ollama (temperature 0.0, num_ctx 8192/16384) sobre 1x NVIDIA Tesla T4 (16 GB), modo thinking desactivado, cubriendo 216 de 269 tareas en 25 datasets.

| Categoria | Puntuacion media (%) |
|---|---|
| Media de 5 categorias | 62,36 |
| Conocimiento y razonamiento | 71,20 |
| Lectura y QA | 54,22 |
| Clasificacion | 81,08 |
| Generacion | no evaluada (datasets no disponibles) |
| Instrucciones | 37,32 |
| Gramatica y morfologia | 68,00 |

Resultados destacados por dataset:

| Dataset | Puntuacion (%) |
|---|---|
| sklep_sentiment | 95,15 |
| belebele | 89,56 |
| movie_review | 89,94 |
| arc | 86,83 |
| driving_test | 84,88 |
| slovakcopa | 83,00 |
| sklep_rte | 81,48 |
| sklep_hate_speech | 79,38 |
| sklep_nli | 78,73 |
| slovak_tests_mqa | 72,35 |
| financial_exams | 71,74 |
| senti_sk | 72,83 |
| toxic_sk | 70,03 |
| globalmmlu_lite | 69,50 |
| skj1 | 68,00 |
| mmlu | 67,31 |
| truthfulqa | 66,77 |
| scio | 64,01 |
| sklep_qa | 63,96 |
| e_tests_mqa | 63,04 |
| slovak_trivia | 53,82 |
| multi_wiki_qa | 52,44 |
| e_tests_qa | 38,16 |
| ifeval_sk | 37,32 |
| slovak_tests_qa | 26,97 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible; las cifras anteriores corresponden exclusivamente a este checkpoint en sk-bench.

## Requisitos de hardware

- VRAM estimada: la cuantizacion Q4_K_M ocupa 8,4 GB de pesos; con contexto de 8192 tokens se recomienda al menos 12-14 GB de VRAM en total. El autor valido el modelo en una Tesla T4 de 16 GB.
- GPU recomendadas: NVIDIA Tesla T4 (16 GB) como minimo validado; RTX 4090 (24 GB), A100 (40/80 GB) y H100 para mayor contexto o precision. En bf16 completo, los 14,8B parametros requieren aproximadamente 30 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas para Q4_K_M con contexto moderado; en 8 GB seria necesario bajar a cuantizaciones menores (Q3 o Q2), no publicadas en este repositorio.
- Opciones de despliegue: Ollama (ollama run hf.co/neg137/Qwen3-14B-sk-it-GGUF:Q4_K_M --think=false), llama.cpp (llama-cli), LM Studio. No se documenta soporte para vLLM o TGI con este checkpoint GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor no reporta tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3-14B-sk-it (este) | 14,8B | 40.960 nativos / 8192 en ajuste | sk, en | Apache 2.0 | GGUF Q4_K_M | SFT eslovaco, media sk-bench 62,36 |
| slovak-nlp/Qwen3-14B-sk (base) | 14,8B | no disponible | sk, en | no disponible en esta ficha | safetensors | Base sin ajuste instruccional; sin benchmarks comparables en la informacion disponible |
| Qwen3-14B (original) | 14,8B | 32.768 nativos (ampliable) | multilingue, con eslovaco limitado | Apache 2.0 | safetensors, GGUF | Referencia generica; sin evaluacion publicada en sk-bench en esta informacion |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como primer intento (v1); no debe tratarse como un checkpoint maduro para produccion critica.
- Seguimiento estricto de instrucciones debil: 37,32 % en ifeval_sk, muy por debajo de lo esperable en modelos genericos, lo que limita su uso en agentes y pipelines con instrucciones complejas.
- Comprension lectora irregular: slovak_tests_qa (26,97 %) y e_tests_qa (38,16 %) indican dificultades con preguntas de examen complejas; conviene validar en el dominio concreto antes de desplegar.
- Modo thinking no recomendado: el 95 % del dataset SFT es no-thinking y las evaluaciones se hicieron con razonamiento desactivado; activar etiquetas think puede degradar la calidad del chat.
- Cobertura de evaluacion parcial: 216 de 269 tareas y ausencia de la categoria de generacion por datasets inaccesibles; los resultados no cubren todo sk-bench.
- Cuantizacion Q4_K_M: los resultados en bf16 podrian ser ligeramente superiores, pero no se publican cifras.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad mas alla de truthfulqa (66,77 %); en dominios especializados es preceptiva la verificacion humana.
- Idiomas: fuera de eslovaco e ingles el rendimiento no esta caracterizado; no se garantiza calidad en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3 conviene revisar las condiciones de la licencia original de la familia base.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al entrenarse sobre datos eslovacos y del modelo base, puede heredar sesgos de ambos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/neg137/Qwen3-14B-sk-it-GGUF
- Modelo base: https://huggingface.co/slovak-nlp/Qwen3-14B-sk
- Benchmark sk-bench: https://github.com/slovak-nlp/sk-bench
- Dataset citado: https://huggingface.co/datasets/TUKE-DeutscheTelekom/skquad
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
