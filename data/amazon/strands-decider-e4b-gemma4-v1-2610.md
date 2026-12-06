# amazon/strands-decider-E4B-gemma4-v1-2610

## Resumen

strands-decider-E4B-gemma4-v1-2610 es un adaptador LoRA publicado por Amazon sobre el modelo base google/gemma-4-E4B-it, orientado a la clasificación de texto y a la emisión de decisiones tipadas ("typed decisions") con calibración. No se trata de un modelo generativo de propósito general, sino de un cabezal de decisión entrenado con PEFT que reutiliza los pesos de Gemma 4 E4B y añade un adaptador de bajo rango para tareas de clasificación y selección entre opciones discretas. El repositorio ocupa 0,5 GB, lo que confirma que solo se distribuyen los pesos del adaptador y no el modelo completo.

La relevancia del modelo reside en su enfoque: en lugar de generar texto libre, el modelo decide entre un conjunto cerrado de etiquetas o acciones, lo que facilita su integración en pipelines de agentes y sistemas de enrutamiento. El entrenamiento cubre un espectro amplio de dominios (noticias, banca, intenciones de usuario, moderación de comentarios, NLI, QA biomédica, revisión de código, análisis de vulnerabilidades y calidad de generación), lo que sugiere un uso como componente de decisión reutilizable en arquitecturas multiagente.

La licencia es Apache 2.0 y el pipeline declarado es text-classification. No se han publicado datos sobre idiomas soportados, número de parámetros del adaptador ni detalles del dataset de entrenamiento más allá de la lista de conjuntos de datos referenciados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder google/gemma-4-E4B-it |
| Parametros totales | no disponible (repo de 0,5 GB, solo adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (configuracion de servicio declarada en JevBench w4096) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | strands-decider |
| Modelo base | google/gemma-4-E4B-it |
| Tipo de relacion | adapter |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con PEFT sobre google/gemma-4-E4B-it, un transformer decoder de la familia Gemma 4 en su variante E4B. El adaptador se distribuye como safetensors y se carga junto con el modelo base; no se republican los pesos completos. La etiqueta "typed-decisions" y la inclusión de "calibration" entre los tags indican que el entrenamiento no se limita a una clasificación plana, sino que produce decisiones estructuradas con algún mecanismo de calibración de confianza, aunque la model card no detalla el método exacto.

El conjunto de datos de entrenamiento abarca 25 conjuntos públicos: clasificación de noticias (ag_news, dbpedia_14, yahoo_answers_topics), intenciones y banca (banking77, clinc_oos), detección de spam (sms_spam), moderación (civil_comments), NLI y pares de frases (glue, boolq, paws), verificación factual (vitaminc), QA biomédica (PubMedQA), reseñas (yelp_review_full, sst5, app_reviews), formalidad (pavlick-formality-scores), razonamiento lógico (ruletaker, Boardgame-QA), preferencias humanas (HelpSteer2), código (cubert_ETHPy150Open, commitpackft, codereviewer, juliet_test_suite_c_1_3, code_contests). No se especifican el número de tokens de entrenamiento, la composición exacta por tarea ni si hubo RLHF o DPO. La configuración de servicio a 4096 tokens sugiere que el adaptador se evaluó con esa ventana, no necesariamente que el modelo base no soporte más.

## Capacidades

- Clasificación de texto multi-dominio: noticias, intenciones, spam, moderación, reseñas y temas.
- Emisión de decisiones tipadas entre opciones discretas, adecuada para enrutamiento y selección de acciones.
- Calibración de confianza declarada en los tags del modelo.
- Razonamiento sobre pares de frases: NLI, paráfrasis, verificación factual y QA de opción múltiple.
- Razonamiento multi-salto sobre contextos: evaluado en HotpotQA y MuSiQue, incluyendo casos answerable y unanswerable.
- Análisis de código: detección de bugs (operandos intercambiados, uso incorrecto de variables, operadores binarios erróneos), elección de CWE, coincidencia de docstrings, tipo de excepción, entrada y salida de ejecución y generación de mensajes de commit.
- Evaluación de calidad de generación: adecuación sobre HelpSteer2.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el adaptador clasifica la consulta del usuario en categorías predefinidas (estilo banking77 o clinc_oos) y permite derivar la petición al flujo adecuado sin generar texto libre.
- Moderación de comentarios en plataformas: entrenado sobre civil_comments, puede etiquetar toxicidad y gravedad, integrándose como filtro previo a la publicación.
- Verificación de afirmaciones en pipelines de RAG: con soporte para VitaminC y BoolQA, el modelo decide si un pasaje respalda, refuta o no informa sobre una afirmación, lo que ayuda a filtrar respuestas antes de mostrarlas.
- Revisión automática de código en CI/CD: las evaluaciones sobre commitpackft y codereviewer permiten clasificar mensajes de commit, detectar tipos de bug y sugerir CWE, integrándose como paso de revisión estática asistida.
- Clasificación de tickets de soporte: con banking77 y app_reviews, el adaptador asigna categorías a incidencias y reseñas, habilitando métricas y enrutamiento automático.
- Control de calidad de generación: la evaluación de adecuación sobre HelpSteer2 permite usar el modelo como juez de respuestas generadas por otro modelo, comparando la salida con la referencia.
- Filtrado de spam y abuso en mensajería: entrenado con sms_spam y civil_comments, puede etiquetar mensajes entrantes antes de su procesamiento.
- Detección de respuestas no respondibles: las evaluaciones MuSiQue answerable/unanswerable indican capacidad para decidir cuándo un contexto no contiene la respuesta, útil en sistemas de QA extractiva.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Resultado | n |
|---|---|---|---|
| JevBench public, servido a 4096 | accuracy | 0,8095 | 231 |
| Held-out short tasks | accuracy | 0,684 | 6000 |
| Boardgame | accuracy | 0,844 | 900 |
| ContractNLI | accuracy | 0,872 | 1026 |
| HotpotQA (held out) | accuracy | 0,829 | 959 |
| MuSiQue | accuracy | 0,922 | 1199 |
| MuSiQue, answerable | accuracy | 0,922 | 599 |
| MuSiQue, unanswerable | accuracy | 0,923 | 600 |
| Adequacy HelpSteer2 ([4]) | accuracy | 0,786 | 234 |
| Gen:adequacy ([5]) | accuracy | 0,838 | 302 |
| code/bug_swapped_operands | accuracy | 0,843 | 89 |
| code/bug_variable_misuse | accuracy | 0,730 | 89 |
| code/bug_wrong_binary_operator | accuracy | 0,719 | 89 |
| code/commit_message | accuracy | 0,989 | 89 |
| code/correct_solution | accuracy | 0,371 | 89 |
| code/cwe_choice | accuracy | 0,933 | 89 |
| code/docstring_match | accuracy | 0,955 | 89 |
| code/exception_type | accuracy | 0,787 | 89 |
| code/exec_input | accuracy | 0,782 | 142 |
| code/exec_output | accuracy | 0,775 | 662 |

No se han publicado comparaciones con modelos alternativos en la información disponible. El resultado de 0,371 en code/correct_solution es notablemente bajo frente al resto de tareas de código.

## Requisitos de hardware

- El adaptador ocupa 0,5 GB; el modelo base google/gemma-4-E4B-it debe cargarse aparte, por lo que los requisitos de VRAM dependen del tamaño completo del base (no disponible en la información proporcionada).
- No se especifican GPUs recomendadas, VRAM estimada por cuantización ni latencia o throughput.
- Al ser un adaptador PEFT, es compatible con el ecosistema Hugging Face (transformers + peft) y con frameworks de servicio que soporten LoRA, como vLLM o TGI, aunque la librería declarada es strands-decider y no se documenta su integración con esos motores.
- No se confirma compatibilidad con llama.cpp, Ollama ni GGUF.
- No se dispone de estimaciones de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strands-decider-E4B-gemma4-v1-2610 | no disponible (adaptador LoRA) | 4096 (config. de servicio) | Clasificación y decisiones tipadas sobre Gemma 4 E4B | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | Modelo generativo instruct | Gemma (terminos propios) | Hugging Face |
| Clasificadores SetFit / DeBERTa fine-tuned | 100-400 M típicamente | 512 típicamente | Clasificación supervisada por tarea | Variable (MIT, Apache 2.0) | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada. La comparación con clasificadores pequeños es pertinente por tamaño y coste, pero el adaptador de Amazon cubre muchas más tareas con un único artefacto.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: requiere descargar y cargar google/gemma-4-E4B-it, cuyos términos de licencia (Gemma) pueden imponer restricciones adicionales al uso comercial aunque el adaptador sea Apache 2.0.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- El rendimiento en code/correct_solution (0,371) es bajo; no debe usarse como juez fiable de corrección de soluciones de código.
- El rendimiento en tareas cortas held-out (0,684) es sensiblemente inferior al de tareas específicas, lo que sugiere degradación fuera de distribución.
- No hay información sobre sesgos; los datasets de entrenamiento incluyen moderación de comentarios y preferencias humanas, fuentes habituales de sesgo.
- Riesgo de alucinación en la etiqueta asignada: al ser un clasificador, puede producir decisiones confiadas pero incorrectas, especialmente en entradas ambiguas o fuera de los dominios de entrenamiento.
- El contexto de servicio declarado es 4096 tokens; entradas más largas requerirían truncado o segmentación.
- No se documentan idiomas soportados; la mayoría de los datasets son en inglés, por lo que el rendimiento en castellano es incierto.
- La librería strands-decider es específica del autor; la integración con herramientas estándar no está documentada.
- No se detalla el método de calibración ni se ofrecen métricas de calibración (ECE, Brier), pese a figurar como tag.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/strands-decider-E4B-gemma4-v1-2610
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo (los resultados devueltos corresponden a páginas comerciales de Amazon.fr y Amazon.com, sin relación con el modelo).
