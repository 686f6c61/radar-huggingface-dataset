# amazon/strands-decider-E2B-gemma4-v1-2610

## Resumen

strands-decider-E2B-gemma4-v1-2610 es un adaptador LoRA (PEFT) publicado por Amazon sobre el modelo base google/gemma-4-E2B-it, orientado a la toma de decisiones tipada ("typed decisions") y a la clasificacion con calibracion, no a la generacion libre de texto. El modelo se distribuye con la libreria strands-decider y la etiqueta de pipeline text-classification: su funcion es emitir decisiones estructuradas y etiquetas sobre entradas de texto, con un enfasis declarado en la calibracion de esas decisiones.

El adaptador se ha entrenado sobre una mezcla amplia de datasets de clasificacion, QA, revision de codigo, analisis de sentimiento, deteccion de spam, identificacion de idioma y comprension lectora (ag_news, banking77, clinc_oos, dbpedia_14, civil_comments, HelpSteer2, commitpackft, CodeContests, entre otros). El repositorio ocupa 0,3 GB, lo que es coherente con un adaptador LoRA y no con un modelo completo.

Es relevante ahora porque propone un patron distinto al del LLM generativo: un modelo pequeno (la variante E2B del Gemma 4) especializado en producir decisiones clasificatorias calibradas, lo que resulta atractivo para enrutamiento, moderacion, triaje y verificacion dentro de pipelines de agentes. La informacion publica disponible es limitada: no se detallan idiomas soportados ni la composicion exacta del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer google/gemma-4-E2B-it |
| Parametros totales | no disponible (repo de 0,3 GB; adaptador, no pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado a 4096 tokens en JevBench) |
| Tipos de cuantizacion | no disponible (el adaptador se sirve en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA/PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Gemma 4 E2B en su variante instruct (google/gemma-4-E2B-it). No se publican detalles sobre el rango del adaptador, los modulos objetivo ni el numero de parametros entrenables. El pipeline declarado es text-classification, con etiquetas que enfatizan "decision-model", "calibration" y "typed-decisions", lo que sugiere que el adaptador reorienta las representaciones del modelo base hacia la produccion de etiquetas y decisiones estructuradas en lugar de texto libre.

El entrenamiento combina una veintena de datasets heterogeneos: clasificacion de noticias y topics (ag_news, dbpedia_14, yahoo_answers_topics), intenciones de chatbot (banking77, clinc_oos), moderacion y toxicidad (civil_comments), NLI y QA (glue, boolq, paws, PubMedQA, ruletaker, Boardgame-QA), preferencias (HelpSteer2), revision de codigo y bugs (commitpackft, codereviewer, juliet_test_suite_c_1_3, code_contests) y sentimiento (yelp_review_full, sst5, app_reviews). No se especifican el numero de tokens de entrenamiento, la mezcla exacta ni si hubo RLHF o DPO; la calibracion se menciona como objetivo pero no se documenta el metodo.

## Capacidades

- Clasificacion de texto y emision de decisiones tipadas sobre entradas cortas y medias.
- Clasificacion de intenciones y topics (banking77, clinc_oos, ag_news, dbpedia_14).
- Deteccion de spam y moderacion de comentarios (sms_spam, civil_comments).
- Analisis de sentimiento y puntuacion de resenas (yelp_review_full, sst5, app_reviews).
- Inferencia de lenguaje natural y respuesta a preguntas de comprension (glue, boolq, paws, PubMedQA).
- Razonamiento multi-hop acotado y deteccion de preguntas sin respuesta (hotpotqa, musique, ruletaker).
- Tareas de codigo: eleccion de CWE, deteccion de tipos de bug, correspondencia de docstrings, generacion de mensajes de commit y prediccion de salida de ejecucion.
- Evaluacion de adecuacion de respuestas (HelpSteer2).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso generativo: no disponible (el modelo emite decisiones, no cadenas de accion).
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el adaptador clasifica la intencion del usuario (dominio banking77/clinc_oos) y permite derivar la peticion al flujo o herramienta correctos antes de invocar un LLM generativo.
- Moderacion de comentarios en plataformas UGC: entrenado con civil_comments, puede etiquetar toxicidad y categorias de abuso en pre-filtrado de bajo coste, dejando la revision fina a un modelo mayor.
- Triaje de tickets de soporte: clasificacion de categoria y sentimiento (yelp_review_full, sst5, app_reviews) para priorizar colas y detectar clientes insatisfechos.
- Revision automatizada de pull requests: las tareas de codigo (cwe_choice, exception_type, docstring_match, commit_message) permiten anotar cambios con categorias de riesgo o mensajes de commit sugeridos dentro de un pipeline de CI/CD.
- Verificacion de respuestas en pipelines RAG: con las evaluaciones de adecuacion (HelpSteer2) y de respuesta a preguntas (boolq, hotpotqa), el modelo puede actuar como juez binario o categorico de si una respuesta esta soportada por el contexto.
- Filtrado de preguntas sin respuesta: los resultados en musique answerable/unanswerable indican utilidad para decidir si una consulta debe responderse o derivarse, evitando alucinaciones en el sistema final.
- Deteccion de spam en formularios y mensajes cortos: el entrenamiento con sms_spam lo hace adecuado para un primer filtro en registros y mensajeria.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Evaluacion | Metrica | Valor | n |
|---|---|---|---|
| JevBench public, servido a 4096 | accuracy | 0,7792 | 231 |
| Held-out short tasks | accuracy | 0,652 | 6000 |
| Boardgame | accuracy | 0,793 | 900 |
| ContractNLI | accuracy | 0,856 | 1026 |
| HotpotQA (held out) | accuracy | 0,734 | 959 |
| MuSiQue | accuracy | 0,913 | 1199 |
| MuSiQue, answerable | accuracy | 0,918 | 599 |
| MuSiQue, unanswerable | accuracy | 0,908 | 600 |
| Adequacy HS2 | accuracy | 0,739 | 234 |
| Gen: adequacy | accuracy | 0,785 | 302 |
| Code: bug_swapped_operands | accuracy | 0,775 | 89 |
| Code: bug_variable_misuse | accuracy | 0,708 | 89 |
| Code: bug_wrong_binary_operator | accuracy | 0,674 | 89 |
| Code: commit_message | accuracy | 0,978 | 89 |
| Code: correct_solution | accuracy | 0,281 | 89 |
| Code: cwe_choice | accuracy | 0,899 | 89 |
| Code: docstring_match | accuracy | 0,966 | 89 |
| Code: exception_type | accuracy | 0,843 | 89 |
| Code: exec_input | accuracy | 0,746 | 142 |
| Code: exec_output | accuracy | 0,716 | 662 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El repositorio contiene solo el adaptador (0,3 GB); la inferencia requiere cargar el modelo base google/gemma-4-E2B-it completo, cuyos requisitos de VRAM dependen de su tamano, no disponible en la informacion proporcionada.
- Al tratarse de una variante E2B (eficiente), es previsible que quepa en GPU de consumo, pero no se confirma en la documentacion disponible.
- GPU recomendadas: no disponible.
- Despliegue: la libreria declarada es strands-decider; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores de decision o clasificadores basados en Gemma 4 E2B), ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- El rendimiento en tareas de codigo es muy desigual: 0,281 en correct_solution frente a 0,978 en commit_message; no debe usarse como verificador de correccion de codigo.
- La accuracy en tareas cortas held-out (0,652) es notablemente inferior a la de tareas especificas, lo que sugiere sensibilidad al dominio y al formato de entrada.
- No se documentan idiomas soportados; no hay garantia de comportamiento en castellano.
- No se detalla el metodo de calibracion pese a ser una caracteristica declarada; conviene validar la calibracion en el dominio propio antes de usarla para umbrales.
- Riesgo de alucinacion: al ser un modelo de clasificacion, el riesgo se traslada a falsos positivos y negativos en las etiquetas, no a texto inventado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma tiene sus propios terminos de uso que deben respetarse.
- No se especifican limitaciones de contexto; la evaluacion a 4096 tokens no implica que el modelo base soporte mas o menos.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/strands-decider-E2B-gemma4-v1-2610
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales relevantes.
