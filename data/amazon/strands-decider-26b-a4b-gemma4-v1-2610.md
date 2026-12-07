# amazon/strands-decider-26B-A4B-gemma4-v1-2610

## Resumen

`amazon/strands-decider-26B-A4B-gemma4-v1-2610` es un adaptador LoRA (PEFT) publicado por Amazon sobre el modelo base `google/gemma-4-26B-A4B-it`. No es un modelo generativo de propósito general, sino un "decision model" especializado en clasificación y decisiones tipadas (*typed decisions*), orientado a producir salidas estructuradas y calibradas en lugar de texto libre. La librería declarada es `strands-decider`, un stack propio del autor, y el pipeline de Hugging Face es `text-classification`.

El modelo base es un Gemma 4 con arquitectura Mixture-of-Experts de 26B parámetros totales y aproximadamente 4B activos por token (de ahí el sufijo A4B), lo que permite servir el sistema completo con un coste de cómputo por token muy inferior al de un denso de 26B. El adaptador se entrena sobre una mezcla amplia de datasets de clasificación clásica (AG News, Banking77, CLINC OOS, DBpedia, Yahoo Answers, SMS Spam, SST-5, Yelp, BoolQ, PAWS, VitaminC, PubMedQA), de razonamiento multi-hop (HotpotQA, MuSiQue, RuleTaker, Boardgame-QA), de preferencias (HelpSteer2) y de código y seguridad (CommitPackFT, CodeContests, Juliet Test Suite, ETH Py150).

La relevancia actual del modelo está en su enfoque: en lugar de pedir al LLM que responda con texto y parsear después, el adaptador convierte al modelo en un clasificador de decisiones con etiquetas tipadas y calibración. Esto encaja con patrones de agentes donde el LLM debe elegir entre acciones discretas (tool routing, triaje, verificación de contratos, detección de bugs) y donde la fiabilidad de la etiqueta importa más que la fluidez del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Gemma 4) con adaptador LoRA/PEFT |
| Parametros totales | 26B (modelo base); el adaptador LoRA ocupa 0,3 GB |
| Parametros activos | ~4B (sufijo A4B del modelo base) |
| Longitud de contexto | 4096 tokens (configuración de servicio declarada en JevBench) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Libreria | strands-decider |
| Pipeline | text-classification |
| Fecha de creacion | 2026-10-09 |
| Ultima actualizacion | 2026-11-18 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un transformer con capas Mixture-of-Experts donde solo una fracción de los expertos se activa por token (≈4B de 26B). El adaptador en sí es un LoRA (PEFT) que reorienta la cabeza del modelo hacia una tarea de clasificación con etiquetas tipadas, en lugar de la generación autoregresiva estándar. La librería `strands-decider` sugiere un runtime específico del autor para servir decisiones estructuradas con calibración.

El entrenamiento combina más de 25 datasets, agrupables en cuatro bloques: clasificación de texto clásica (AG News, Banking77, CLINC OOS, DBpedia, Yahoo Answers, SMS Spam, SST-5, Yelp, app reviews, language identification, formality), razonamiento y QA (BoolQ, PAWS, VitaminC, PubMedQA, HotpotQA, MuSiQue, RuleTaker, Boardgame-QA, ContractNLI), preferencias y calidad (HelpSteer2, civil_comments) y código/seguridad (CommitPackFT, CodeContests, Juliet Test Suite, ETH Py150, CodeReviewer). No se documenta el número exacto de tokens de entrenamiento, la composición porcentual ni si hubo RLHF/DPO; la presencia de HelpSteer2 sugiere algún uso de datos de preferencias, pero no se confirma la metodología.

La innovación declarada es el concepto de *typed decisions* con calibración: el modelo no devuelve texto libre, sino una decisión entre un conjunto cerrado de etiquetas, con la intención de que la confianza sea utilizable en producción (por ejemplo, para enrutar a revisión humana cuando la confianza es baja). No se detalla en la información disponible si la calibración es post-hoc (temperature scaling, isotonic) o aprendida durante el entrenamiento.

## Capacidades

- Clasificación de texto multi-dominio: noticias, intenciones de banca, consultas fuera de dominio, spam, reseñas, temas de Yahoo Answers y DBpedia.
- Decisiones tipadas (*typed decisions*) con etiquetas cerradas, pensadas para integrarse en pipelines como clasificador, no como generador.
- Razonamiento multi-hop sobre contexto: evaluación en HotpotQA (held out) y MuSiQue, incluyendo casos answerable y unanswerable.
- Verificación de contratos y NLI: evaluación en ContractNLI.
- Detección y clasificación de bugs en código: operandos intercambiados, uso incorrecto de variables, operadores binarios erróneos, tipo de excepción, CWE.
- Clasificación de mensajes de commit y correspondencia docstring-código.
- Evaluación de adecuación de respuestas generadas (adequacy sobre HelpSteer2).
- Razonamiento lógico y de juegos: RuleTaker y Boardgame-QA.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible como capacidad declarada; el modelo está orientado a clasificación, no a generación de llamadas.

## Casos de uso

- Enrutado de intenciones en atención al cliente: el modelo clasifica el mensaje del usuario en una taxonomía cerrada (estilo Banking77 o CLINC OOS) y devuelve la intención con una etiqueta tipada, lo que permite derivar al agente o flujo correcto sin parsear texto libre.
- Triaje de tickets y moderación: usando los datos de civil_comments y SST-5, puede asignar categorías de toxicidad o sentimiento con una etiqueta discreta, adecuada para sistemas de moderación que necesitan una decisión accionable y no una explicación.
- Verificación de cláusulas contractuales: con la evaluación en ContractNLI, el modelo puede decidir si un fragmento de contrato implica, contradice o es neutral respecto a una hipótesis, útil en pipelines de revisión legal asistida.
- Detección de bugs en revisión de código: las evaluaciones en Juliet Test Suite y ETH Py150 sugieren uso como clasificador de patrones de bug concretos (operandos intercambiados, variable misuse, operador binario erróneo) dentro de un linter o CI.
- Clasificación de mensajes de commit: con un 0,989 de accuracy en el eval de commit_message, encaja en herramientas que etiquetan commits por tipo (feat, fix, chore) para changelogs automáticos.
- Filtro de answerability en RAG: las evaluaciones en MuSiQue answerable/unanswerable (0,917 y 0,928) permiten usar el modelo como decisor de si el contexto recuperado responde a la pregunta, antes de invocar al generador.
- Evaluación automática de respuestas: con adequacy sobre HelpSteer2, puede puntuar la adecuación de respuestas generadas por otro modelo en un pipeline de evaluación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index. Todos con `verified: false`, por lo que deben tratarse como cifras autoinformadas y no auditadas.

| Evaluacion | Metrica | Valor | n |
|---|---|---|---|
| JevBench public (servido a 4096) | accuracy | 0,8961 | 231 |
| Held-out short tasks | accuracy | 0,708 | 6000 |
| Boardgame | accuracy | 0,869 | 900 |
| ContractNLI | accuracy | 0,870 | 1026 |
| HotpotQA (held out) | accuracy | 0,897 | 959 |
| MuSiQue | accuracy | 0,922 | 1199 |
| MuSiQue, answerable | accuracy | 0,917 | 599 |
| MuSiQue, unanswerable | accuracy | 0,928 | 600 |
| Adequacy HS2 | accuracy | 0,808 | 234 |
| Gen: adequacy | accuracy | 0,911 | 302 |
| Code: bug swapped operands | accuracy | 0,921 | 89 |
| Code: bug variable misuse | accuracy | 0,854 | 89 |
| Code: bug wrong binary operator | accuracy | 0,775 | 89 |
| Code: commit message | accuracy | 0,989 | 89 |
| Code: correct solution | accuracy | 0,562 | 89 |
| Code: CWE choice | accuracy | 0,933 | 89 |
| Code: docstring match | accuracy | 0,955 | 89 |
| Code: exception type | accuracy | 0,899 | 89 |
| Code: exec input | accuracy | 0,796 | 142 |
| Code: exec output | accuracy | 0,834 | 662 |

No se han publicado resultados de benchmarks frente a modelos comparables (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son específicas de las tareas internas del autor y no son directamente comparables con benchmarks estándar de la industria.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB, pero requiere cargar el modelo base `google/gemma-4-26B-A4B-it` completo para inferencia.
- VRAM estimada: no disponible de forma oficial. Como referencia, un MoE de 26B en bf16 requiere del orden de 52 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits bajaría a ~26 GB y en 4 bits a ~13-15 GB, aunque estas cifras son estimaciones y no están confirmadas por el autor.
- GPU recomendadas: no especificadas. Por tamaño, un despliegue en bf16 encajaría en A100 80 GB o H100; en cuantización podría caber en una RTX 4090 (24 GB) o RTX 6000 Ada, sujeto a verificación.
- Cabe en GPU consumer: probablemente en cuantización de 4 bits en GPUs de 24 GB, pero no confirmado.
- Opciones de despliegue: la librería declarada es `strands-decider`, no vLLM, llama.cpp, Ollama ni TGI. No se documenta compatibilidad con esos runtimes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay modelos comparables directos publicados en la información disponible: se trata de un adaptador LoRA propietario sobre Gemma 4 con una librería de serving propia (`strands-decider`), y no se han publicado comparaciones con clasificadores como DeBERTa, ModernBERT o con otros adaptadores de decisión.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| strands-decider-26B-A4B-gemma4-v1-2610 | 26B totales / ~4B activos | 4096 | LoRA de clasificación/decisiones tipadas sobre Gemma 4 | Apache 2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Todos los benchmarks son autoinformados (`verified: false`) y medidos sobre tareas internas del autor (`hobson-internal`), lo que limita su comparabilidad y su valor predictivo fuera de ese dominio.
- El rendimiento en "held-out short tasks" cae a 0,708, notablemente por debajo del resto de evaluaciones, lo que sugiere degradación en entradas cortas o fuera de distribución.
- La tarea "code/correct_solution" obtiene solo 0,562, es decir, cerca del azar en una decisión binaria: el modelo no es fiable para juzgar la corrección de una solución de código.
- El modelo está diseñado para clasificación con etiquetas cerradas; no debe usarse como generador de texto libre ni como sustituto de un LLM conversacional.
- No se documentan sesgos conocidos, pero la mezcla de datasets incluye civil_comments y HelpSteer2, con los sesgos inherentes a esos corpus.
- Riesgo de alucinación: al ser un clasificador, el riesgo se manifiesta como etiquetas incorrectas con alta confianza, no como texto inventado; la calibración declarada no está verificada de forma independiente.
- Idiomas soportados: no disponible. El modelo base Gemma es multilingüe, pero el adaptador no declara cobertura idiomática.
- Licencia Apache 2.0, lo que permite uso comercial del adaptador, pero el modelo base Gemma 4 tiene su propia licencia que debe revisarse por separado.
- Dependencia de la librería `strands-decider`: no se documenta compatibilidad con vLLM, TGI, llama.cpp u Ollama, lo que puede complicar el despliegue en infraestructura estándar.
- Contexto limitado a 4096 tokens en la configuración de servicio declarada, insuficiente para documentos largos sin troceado.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/strands-decider-26B-A4B-gemma4-v1-2610
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web proporcionada.
