# amazon/strands-decider-12B-gemma4-v1-2610

## Resumen

strands-decider-12B-gemma4-v1-2610 es un adaptador LoRA/PEFT publicado por Amazon sobre el modelo base google/gemma-4-12B-it, orientado a la toma de decisiones tipadas (typed decisions) y a la clasificación de texto con calibración explícita. No se trata de un modelo generativo de propósito general, sino de un cabezal de decisión que recibe una tarea y un contexto y devuelve una etiqueta estructurada dentro de un conjunto predefinido de decisiones. El repositorio ocupa 0,8 GB, coherente con un adaptador de bajo rango sobre un modelo de 12B de parámetros, no con un checkpoint completo.

La relevancia del modelo reside en su enfoque: en lugar de pedir al LLM que genere texto libre y parsear la salida, el adaptador se entrena para emitir decisiones tipadas sobre conjuntos de datos heterogéneos que cubren clasificación de noticias, intenciones de banca, spam, moderación de comentarios, NLI, QA multi-salto, revisión de código y detección de bugs. La model card declara resultados en un benchmark propio ("JevBench public, served at 4096") con una accuracy de 0,8658 sobre 231 casos, y en un conjunto de evaluaciones internas de Amazon con tamaños de muestra que van de 89 a 6000 ejemplos.

La librería declarada es strands-decider, lo que sugiere integración con el ecosistema Strands de Amazon para agentes. La licencia es Apache 2.0 y el pipeline declarado es text-classification, aunque el modelo base es un modelo de lenguaje de 12B, por lo que su uso típico será como componente de decisión dentro de pipelines de agentes y no como generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base google/gemma-4-12B-it) con adaptador LoRA/PEFT para decisiones tipadas |
| Parametros totales | 12B (modelo base); el adaptador ocupa 0,8 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración de servicio declarada en JevBench: "served at 4096"); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA/PEFT sobre google/gemma-4-12B-it, un transformer decoder-only de 12B de parámetros. El adaptador se entrena para producir decisiones tipadas (typed decisions) en lugar de texto libre, lo que implica un esquema de salida restringido a un conjunto de etiquetas por tarea. La model card etiqueta el modelo con "calibration" y "classification", lo que indica que el entrenamiento incluye objetivos de calibración de probabilidades, aunque no se detalla la función de pérdida ni el procedimiento exacto.

El conjunto de datos de entrenamiento combina 25 datasets públicos que cubren clasificación de noticias (ag_news, dbpedia_14, yahoo_answers_topics), intenciones conversacionales (banking77, clinc_oos), detección de spam (sms_spam), moderación (civil_comments), NLI y paráfrasis (glue, boolq, paws), verificación factual (vitaminc), QA biomédica (PubMedQA), reseñas (yelp_review_full, sst5, app_reviews), formalidad (pavlick-formality-scores), razonamiento lógico (ruletaker, Boardgame-QA), preferencias (HelpSteer2), código (cubert_ETHPy150Open, commitpackft, codereviewer, juliet_test_suite_c_1_3, code_contests). No se especifica el número total de tokens de entrenamiento, la composición exacta por tarea ni si hubo RLHF o DPO. La presencia de HelpSteer2 sugiere algún uso de datos de preferencias, pero no se confirma el método.

## Capacidades

- Clasificación de texto multi-tarea sobre conjuntos de etiquetas predefinidos: noticias, intenciones, spam, moderación, NLI, QA y revisión de código.
- Emisión de decisiones tipadas (typed decisions) con calibración de confianza, apta para umbrales y enrutamiento.
- Razonamiento multi-salto para QA (evaluado en hotpotqa y musique, incluidos casos answerable y unanswerable).
- Detección de bugs y revisión de código: operandos intercambiados, uso incorrecto de variables, operadores binarios erróneos, elección de CWE, tipo de excepción, coincidencia de docstring, mensaje de commit.
- Verificación de contratos y NLI (contractnli, boolq, paws).
- Razonamiento sobre juegos de mesa (Boardgame-QA).
- Evaluación de adecuación de respuestas (HelpSteer2, "adequacy").
- No se declaran capacidades de tool calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles en la model card.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el adaptador clasifica la intención del usuario sobre conjuntos tipo banking77 o clinc_oos, con etiquetas tipadas y calibración para derivar a un humano cuando la confianza es baja.
- Moderación de comentarios en plataformas: entrenado con civil_comments, puede etiquetar toxicidad y categorías asociadas antes de publicar, con umbrales ajustables gracias al objetivo de calibración.
- Filtrado de spam en mensajes cortos: el dataset sms_spam y las tareas cortas held-out (accuracy 0,708 sobre 6000 ejemplos) lo hacen adecuado para clasificación binaria de bajo coste en pasarelas de mensajería.
- Revisión automática de pull requests: las evaluaciones de código (commit_message 0,989, cwe_choice 0,955, docstring_match 0,955, exception_type 0,876) permiten integrarlo en CI/CD para etiquetar commits y señalar patrones de bug antes del merge.
- Verificación de contratos y cláusulas: con contractnli (0,876) y NLI, se puede usar para comprobar si una cláusula implica o contradice una política, dentro de un pipeline de revisión documental.
- QA sobre documentación técnica con recuperación previa: los resultados en hotpotqa (0,911) y musique (0,936; 0,947 answerable, 0,925 unanswerable) indican que puede decidir si el contexto recuperado responde a la pregunta, útil como filtro de abstención en sistemas RAG.
- Clasificación de reseñas y feedback de producto: con yelp_review_full, sst5 y app_reviews, se puede etiquetar sentimiento y temática para paneles de voz del cliente.
- Verificación factual en pipelines editoriales: vitaminc permite comprobar el respaldo de una afirmación contra evidencia, con decisión tipada (support, refute, not enough info).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index. Todos con `verified: false`.

| Dataset / evaluación | Métrica | Valor | Muestra |
|---|---|---|---|
| JevBench public, served at 4096 | accuracy | 0,8658 | 200/231 |
| eval: held-out short tasks | accuracy | 0,708 | n=6000 |
| eval: boardgame | accuracy | 0,891 | n=900 |
| eval: contractnli | accuracy | 0,876 | n=1026 |
| eval: hotpotqa (held out) | accuracy | 0,911 | n=959 |
| eval: musique | accuracy | 0,936 | n=1199 |
| eval: musique, answerable | accuracy | 0,947 | n=599 |
| eval: musique, unanswerable | accuracy | 0,925 | n=600 |
| eval: [4] adequacy_hs2 | accuracy | 0,795 | n=234 |
| eval: [5] gen:adequacy | accuracy | 0,884 | n=302 |
| eval: [6] code/bug_swapped_operands | accuracy | 0,910 | n=89 |
| eval: [6] code/bug_variable_misuse | accuracy | 0,831 | n=89 |
| eval: [6] code/bug_wrong_binary_operator | accuracy | 0,798 | n=89 |
| eval: [6] code/commit_message | accuracy | 0,989 | n=89 |
| eval: [6] code/correct_solution | accuracy | 0,539 | n=89 |
| eval: [6] code/cwe_choice | accuracy | 0,955 | n=89 |
| eval: [6] code/docstring_match | accuracy | 0,955 | n=89 |
| eval: [6] code/exception_type | accuracy | 0,876 | n=89 |
| eval: [6] code/exec_input | accuracy | 0,810 | n=142 |
| eval: [6] code/exec_output | accuracy | 0,863 | n=662 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La mayoría de las evaluaciones internas tienen muestras pequeñas (89 ejemplos en varias tareas de código), por lo que la incertidumbre estadística es alta.

## Requisitos de hardware

- El adaptador en sí ocupa 0,8 GB, pero requiere cargar el modelo base google/gemma-4-12B-it para inferencia.
- VRAM estimada para el base en precisión completa (bf16): aproximadamente 24 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 32-48 GB para servicio con contexto de 4096.
- Cuantización del base a 8 bits: aproximadamente 12-14 GB de VRAM; a 4 bits: aproximadamente 7-8 GB, lo que permitiría ejecución en GPUs de consumo como RTX 4080/4090 (16-24 GB). No se declaran cuantizaciones oficiales del adaptador ni del base en la información disponible.
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S; para desarrollo, RTX 4090 o RTX 3090 con el base cuantizado.
- Opciones de despliegue: la librería declarada es strands-decider, por lo que el despliegue esperado es a través del ecosistema Strands de Amazon. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI para este adaptador en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strands-decider-12B-gemma4-v1-2610 | 12B (base) + LoRA | 4096 (servicio declarado) | Decisiones tipadas y clasificación calibrada | apache-2.0 | Hugging Face, 57 descargas |
| google/gemma-4-12B-it (base) | 12B | no disponible | LLM generativo de propósito general | licencia Gemma (no confirmada en la información) | Hugging Face |
| Clasificadores SetFit / BERT fine-tuned | 0,1-0,3B | 512 típicamente | Clasificación por tarea | variable | Hugging Face |

No se dispone de datos de benchmarks comparables con alternativas en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El modelo es un adaptador de decisión, no un generador de texto libre: fuera del esquema de etiquetas para el que fue entrenado, su comportamiento no está caracterizado.
- Los benchmarks declarados no están verificados (`verified: false`) y muchos usan muestras pequeñas (n=89 en varias tareas de código), con intervalos de confianza amplios.
- El rendimiento en tareas cortas held-out (0,708 sobre 6000) es notablemente inferior al de las evaluaciones internas específicas, lo que sugiere sensibilidad al dominio y a la distribución de las tareas.
- `code/correct_solution` obtiene 0,539, apenas por encima del azar en una tarea binaria; no debe usarse como verificador de corrección de código en producción sin validación adicional.
- No se declaran idiomas soportados; el entrenamiento se apoya en datasets mayoritariamente en inglés, por lo que el rendimiento en castellano no está caracterizado.
- No se detalla el proceso de calibración ni se publican curvas de fiabilidad; la etiqueta "calibration" no garantiza probabilidades bien calibradas en dominios fuera de entrenamiento.
- Riesgo de alucinación: aunque el modelo emite etiquetas, la selección de etiqueta puede ser errónea en entradas ambiguas o adversariales; se recomienda umbral de abstención.
- Sesgos: los datasets de origen (civil_comments, HelpSteer2, yelp_review_full) introducen sesgos demográficos y de dominio no auditados en la model card.
- Licencia Apache 2.0 declarada, pero el modelo base Gemma puede tener términos adicionales de uso; conviene revisar la licencia del base antes de uso comercial.
- El repositorio tiene 57 descargas y 0 likes en el momento de la consulta, lo que indica baja validación por parte de la comunidad.
- No se declaran cuantizaciones oficiales ni soporte de motores de inferencia estándar (vLLM, TGI, llama.cpp) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/strands-decider-12B-gemma4-v1-2610
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web realizada.
