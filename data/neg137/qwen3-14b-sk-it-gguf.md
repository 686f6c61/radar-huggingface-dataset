# neg137/Qwen3-14B-sk-it-GGUF

## Resumen
Qwen3-14B-sk-it-GGUF es la distribucion en formato GGUF del modelo Qwen3-14B-sk-it (v1), un ajuste fino por instrucciones (SFT) en eslovaco construido sobre slovak-nlp/Qwen3-14B-sk, a su vez derivado de Qwen3. Lo publica el usuario neg137 en Hugging Face con fecha de creacion 10 de diciembre de 2026 y actualizacion 27 de diciembre de 2026.

El modelo cubre conversacion multiturno, gramatica y ortografia eslovaca, conocimiento enciclopedico, comprension lectora y RAG, seguimiento estricto de instrucciones, programacion, matematicas y razonamiento paso a paso. El ajuste se realizo sobre 125.946 ejemplos de entrenamiento y 1.271 de validacion (127.217 conversaciones totales), en su mayoria en modo no-thinking.

Su relevancia actual reside en que ofrece una alternativa abierta y ligera (un unico archivo Q4_K_M de 9,0 GB) para desplegar un modelo de 14,8B parametros con buena competencia en eslovaco en entornos de consumo, con soporte directo en Ollama, llama.cpp y LM Studio y evaluacion publicada sobre el banco sk-bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 14,8B (informado en model card; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 nativo; ajustado con max_seq_length=8192 |
| Tipos de cuantizacion | GGUF Q4_K_M (9,0 GB); otras cuantizaciones GGUF no disponibles |
| Idiomas soportados | Eslovaco (principal), ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer causal denso de 14,8B parametros. El ajuste se realizo mediante SFT (el autor lo etiqueta como v1 experimental) sobre el checkpoint base slovak-nlp/Qwen3-14B-sk, con tecnicas de adaptacion LoRA mencionadas en las etiquetas del repositorio.

El conjunto de entrenamiento combina 125.946 conversaciones de entrenamiento y 1.271 de validacion (127.217 totales, 265,15 MB en JSONL) formateadas con la plantilla ChatML de Qwen3. La composicion es 95% conversaciones estandar no-thinking y 5% trazas de razonamiento con etiquetas think. El dataset mezcla recursos nativos eslovacos con datos traducidos y curados de fuentes abiertas, y cita TUKE-DeutscheTelekom/skquad como dataset de referencia. El modo thinking esta desactivado por defecto en la plantilla de chat integrada en el GGUF.

## Capacidades
- Generacion de texto en eslovaco e ingles con conversacion multiturno.
- Razonamiento paso a paso, matematicas y programacion (cubiertos en el conjunto SFT).
- Comprension lectora y soporte de flujos RAG sobre contexto eslovaco.
- Seguimiento estricto de instrucciones (tarea IFEval eslovaca presente en el entrenamiento y la evaluacion).
- Clasificacion de texto en eslovaco: analisis de sentimiento, NLI, deteccion de discurso de odio y toxicidad (evaluado en sk-bench).
- Conocimiento enciclopedico y de dominio general en eslovaco (MMLU traducido, examenes, tests de conducir).
- Modo thinking disponible mediante etiquetas think, desactivado por defecto en el GGUF.
- No se documenta soporte explicito de tool calling, function calling ni uso como agente en la informacion disponible.

## Casos de uso
- Atencion al cliente en eslovaco: el modelo gestiona conversaciones multiturno con hasta 8192 tokens de contexto practico, suficiente para historiales de soporte e integracion en Ollama mediante la plantilla de chat incluida.
- Clasificacion de resenas y moderacion de contenido: sus puntuaciones de 95,15% en sklep_sentiment y 79,38% en sklep_hate_speech lo hacen apto para filtrar comentarios y resenas en eslovaco.
- RAG sobre documentacion eslovaca: con 8192 tokens de ventana puede insertar fragmentos recuperados y responder preguntas; la puntuacion de 63,96% en sklep_qa y 89,56% en belebele respalda este uso.
- Asistencia de redaccion y correccion ortografica: la evaluacion de gramatica y morfologia (skj1, 68,00%) y el entrenamiento en gramatica eslovaca permiten usarlo como corrector en herramientas de escritura.
- Generacion de codigo en entornos locales: el entrenamiento incluye programacion y el formato GGUF permite ejecutarlo en llama.cpp dentro de flujos de desarrollo sin GPU de centro de datos.
- Tutoria educativa eslovaca: los resultados en tests educativos (scio 64,01%, slovak_tests_mqa 72,35%, driving_test 84,88%) lo hacen util para preparacion de examenes y preguntas tipo test.
- Despliegue en estaciones de trabajo con una sola GPU de 16 GB: el autor valido el modelo con Ollama sobre una NVIDIA Tesla T4, lo que facilita prototipado en infraestructura modesta.

## Benchmarks y rendimiento
Evaluacion sobre sk-bench con el checkpoint Q4_K_M, modo no-thinking, temperatura 0,0, num_ctx 8192 (16384 en tareas de contexto largo), sobre 1x NVIDIA Tesla T4 (16 GB). Cobertura: 216 de 269 tareas en 25 datasets (5 de 6 categorias; la categoria Generation queda omitida por datasets no disponibles).

| Categoria | Puntuacion media (%) |
|---|---|
| Media de 5 categorias | 62,36 |
| Knowledge & Reasoning | 71,20 |
| Reading & QA | 54,22 |
| Classification | 81,08 |
| Generation | no disponible |
| Instruction | 37,32 |
| Grammar & Morphology | 68,00 |

Detalle destacado por dataset:

| Dataset | Puntuacion (%) | Metrica |
|---|---|---|
| sklep_sentiment | 95,15 | avg_all |
| belebele | 89,56 | em_relaxed |
| movie_review | 89,94 | avg_all |
| arc | 86,83 | em_relaxed |
| driving_test | 84,88 | em_relaxed |
| slovakcopa | 83,00 | em_relaxed |
| sklep_rte | 81,48 | avg_all |
| sklep_hate_speech | 79,38 | avg_all |
| sklep_nli | 78,73 | avg_all |
| slovak_tests_mqa | 72,35 | em_relaxed |
| globalmmlu_lite | 69,50 | em_relaxed |
| mmlu (114 subtareas) | 67,31 | em_relaxed |
| truthfulqa | 66,77 | em_relaxed |
| sklep_qa | 63,96 | avg_all |
| scio | 64,01 | em_relaxed |
| skj1 | 68,00 | em_relaxed |
| ifeval_sk | 37,32 | media strict/loose |
| slovak_trivia | 53,82 | em_relaxed |
| e_tests_qa | 38,16 | avg_all |
| slovak_tests_qa | 26,97 | avg_all |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 9,0 GB para el archivo Q4_K_M; el autor valido el modelo en 1x NVIDIA Tesla T4 de 16 GB con Ollama.
- GPU recomendadas: NVIDIA Tesla T4 (16 GB) como configuracion minima validada; cualquier GPU con 10-12 GB o mas permite cargar el Q4_K_M completo.
- Uso en GPU de consumo: cabe en tarjetas de 12 GB o superiores (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090); en tarjetas de 8 GB seria necesario offloading parcial o cuantizaciones menores no publicadas.
- Opciones de despliegue: Ollama (hf.co/neg137/Qwen3-14B-sk-it-GGUF:Q4_K_M o Modelfile propio), llama.cpp (llama-cli -hf neg137/Qwen3-14B-sk-it-GGUF:Q4_K_M) y LM Studio.
- Ajustes recomendados: num_ctx 8192, temperatura 0,7, top_p 0,8 en uso generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neg137/Qwen3-14B-sk-it-GGUF | 14,8B | 40.960 nativo (8192 en SFT) | Ajuste SFT eslovaco, GGUF Q4_K_M | Apache 2.0 | Hugging Face (532 descargas, 0 likes) |
| slovak-nlp/Qwen3-14B-sk | 14,8B | no disponible | Base eslovaco sin SFT | no disponible | Hugging Face |
| Qwen3-14B original | 14,8B | 40.960 | Modelo generico multilingue | Apache 2.0 | Hugging Face |

No se dispone de benchmarks comparativos publicados de estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Es una version v1 experimental: el propio autor la describe como primer intento, sin garantias de calidad de produccion.
- El rendimiento en seguimiento estricto de instrucciones es bajo (37,32% en ifeval_sk), inferior a las demas categorias.
- Las tareas de comprension lectora eslovaca son debiles en algunos conjuntos (slovak_tests_qa 26,97%, e_tests_qa 38,16%).
- La evaluacion se realizo sobre el checkpoint Q4_K_M cuantizado; el autor indica que los resultados en bf16 podrian ser ligeramente superiores, pero no se publican.
- La categoria Generation de sk-bench no pudo evaluarse por datasets bloqueados o no disponibles, y Grammar & Morphology cubre solo skj1.
- Riesgo de alucinacion inherente a los modelos de 14,8B; no hay datos especificos de estudios de alucinacion.
- Cobertura linguistica limitada a eslovaco e ingles; el rendimiento fuera de estos idiomas no esta documentado.
- El modo thinking esta desactivado por defecto; no se documenta el rendimiento con thinking activado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base slovak-nlp/Qwen3-14B-sk.
- El recuento de parametros figura como no verificado en la ficha de Hugging Face.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/neg137/Qwen3-14B-sk-it-GGUF
- Modelo base: https://huggingface.co/slovak-nlp/Qwen3-14B-sk
- Suite de evaluacion sk-bench: https://github.com/slovak-nlp/sk-bench
- Dataset de referencia: https://huggingface.co/datasets/TUKE-DeutscheTelekom/skquad
- Actividad del autor: https://huggingface.co/neg137/activity/all
