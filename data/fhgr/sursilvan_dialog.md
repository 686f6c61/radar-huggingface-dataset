# fhgr/sursilvan_dialog

## Resumen

Sursilvan Dialog es un modelo de lenguaje conversacional desarrollado en 2026 por la Universidad de Ciencias Aplicadas de los Grisones (FHGR) dentro del proyecto IdiomVoice. Está construido sobre Mistral-Nemo-Instruct-2407, un transformer decoder-only de 12.247.782.400 parámetros, y ha sido adaptado específicamente al romanche sursilvano (romontsch sursilvan), un idioma minoritario hablado principalmente en la región de Surselva, en el cantón suizo de los Grisones.

El objetivo principal es facilitar conversaciones naturales y contextualmente apropiadas en sursilvano, cubriendo tanto diálogos cotidianos como temas culturales regionales: tradiciones, costumbres, celebraciones, historia y vida diaria en Surselva. La adaptación se realizó mediante un enfoque en dos etapas: preentrenamiento continuado (CPT) sobre un corpus romanche de aproximadamente 72 millones de tokens y ajuste fino supervisado (SFT) con ajuste completo de parámetros.

El modelo es relevante porque aborda un caso extremo de idioma de bajos recursos (low-resource), demostrando una metodología reproducible de adaptación lingüística sobre un modelo base de código abierto, con el objetivo de contribuir a la representación digital, preservación y promoción del romanche.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 12.247.782.400 (aproximadamente 12 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Romanche sursilvano (rm); el modelo base soporta multitud de idiomas |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Nemo-Instruct-2407, un transformer decoder-only de 12 mil millones de parámetros. La adaptación al sursilvano se realizó en dos fases. La primera, preentrenamiento continuado (CPT), utilizó un corpus romanche de aproximadamente 72 millones de tokens durante 2 épocas, con el objetivo de mejorar la familiaridad con el vocabulario sursilvano, estructuras gramaticales y sintácticas, expresiones idiomáticas, convenciones lingüísticas y terminología regional y cultural. El checkpoint intermedio de esta fase está previsto que se publique por separado en Hugging Face.

La segunda fase, ajuste fino supervisado (SFT), se ejecutó durante 2 épocas con ajuste completo de parámetros (no LoRA ni QLoRA), combinando datos conversacionales, educativos, orientados a traducción, basados en personas y de seguimiento general de instrucciones. Entre los conjuntos de datos empleados figuran rtr_profils_01, rtr_profils_02 y rtr_profils_03 (entrevistas de radio RTR), pledari_translaziuns (traducción), dialoges_lehrmittel (materiales educativos), persona_dialogues_extended (diálogos de persona ampliados) y oasst_ro_conversations_filtered (conversaciones de OpenAssistant traducidas mediante ALAS, el sistema de traducción automática neuronal desarrollado por la Universidad de Zúrich junto con Lia Rumantscha). Esta inclusión de datos generales busca mitigar el olvido catastrófico derivado del CPT sobre un corpus lingüístico estrecho.

## Capacidades

- Generación de texto conversacional en romanche sursilvano, con foco en diálogos cotidianos y temas culturales regionales.
- Diálogo multiturno e instrucciones en sursilvano.
- Expresión de conocimiento general en sursilvano, gracias a la incorporación de datos traducidos de OpenAssistant.
- Conocimiento de temas culturales y regionales de Surselva (tradiciones, costumbres, celebraciones, historia, vida diaria).
- Capacidad de traducción orientada, derivada del conjunto pledari_translaziuns.
- Capacidad de seguimiento de instrucciones heredada del modelo base y reforzada en la fase de SFT.
- Soporte de tool calling / function calling: no disponible (no se documenta en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta específicamente).
- Capacidades multilingües: el modelo base es multilingüe, pero la adaptación se centra en sursilvano; no se documenta el alcance multilingüe tras el ajuste.

## Casos de uso

- Asistente conversacional en sursilvano para la administración pública y servicios regionales de los Grisones: el modelo puede mantener conversaciones multiturno en la lengua local, atendiendo consultas ciudadanas sobre trámites y servicios en Surselva.
- Preservación y promoción del patrimonio cultural: puede responder preguntas sobre tradiciones, celebraciones, historia y costumbres de Surselva, sirviendo como herramienta educativa y divulgativa en museos, escuelas y medios regionales.
- Educación y materiales didácticos: el modelo puede generar explicaciones y diálogos de apoyo en sursilvano para estudiantes y docentes, aprovechando los datos de dialoges_lehrmittel empleados en el SFT.
- Traducción asistida alemán-romanche: aunque no es un traductor dedicado, el conjunto pledari_translaziuns y la base multilingüe de Mistral-Nemo permiten asistir en tareas de traducción y revisión lingüística en contextos administrativos y editoriales.
- Atención al cliente y soporte en medios locales: medios como RTR o entidades regionales pueden desplegar el modelo para responder consultas en sursilvano, aprovechando su entrenamiento con transcripciones de entrevistas radiofónicas.
- Investigación en procesamiento de lenguas de bajos recursos: el modelo y su checkpoint intermedio de CPT sirven como referencia metodológica para adaptar modelos base a idiomas con corpus limitados, permitiendo estudiar el equilibrio entre adaptación lingüística y olvido catastrófico.
- Chatbots culturales para turismo: un asistente que explique rutas, festividades y costumbres de la región de Surselva en la lengua local, mejorando la experiencia de visitantes y residentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 12.247.782.400 parámetros, la inferencia en precisión completa (fp16/bf16) requiere aproximadamente 24-25 GB de VRAM, y en cuantización de 8 bits o 4 bits se reduce sustancialmente (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPU profesionales como A100 (40/80 GB), H100 o L40S, y en consumer de gama alta como RTX 4090 (24 GB) en cuantizaciones reducidas.
- Cabe en consumer GPU: sí, en cuantizaciones de 8 bits o 4 bits en GPUs con 16-24 GB de VRAM (estimación orientativa, no confirmada).
- Opciones de despliegue: el modelo declara compatibilidad con transformers, text-generation-inference y endpoints compatibles; no se documentan explícitamente vLLM, llama.cpp u Ollama, aunque al estar en formato safetensors y basarse en Mistral-Nemo, son opciones plausibles no confirmadas por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo que permitan una comparativa cuantitativa. A continuación se compara a nivel estructural con alternativas de la misma categoría (modelos base de ~12 mil millones de parámetros y modelos adaptados a idiomas de bajos recursos):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sursilvan Dialog (fhgr) | 12.247.782.400 | No disponible | other | Hugging Face (fhgr/sursilvan_dialog) | Adaptado a romanche sursilvano mediante CPT + SFT |
| Mistral-Nemo-Instruct-2407 (base) | 12 mil millones | No disponible en la información proporcionada | Licencia de Mistral (no especificada aquí) | Hugging Face | Modelo base multilingüe; no especializado en romanche |
| Otros modelos adaptados a idiomas de bajos recursos | Variable | Variable | Variable | Variable | No disponible en la información proporcionada |

La comparativa cuantitativa de rendimiento no está disponible porque el autor no ha publicado resultados de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al derivar de Mistral-Nemo y de datos traducidos automáticamente (ALAS), pueden heredarse sesgos del modelo base y errores de traducción.
- Riesgo de alucinación: presente, como en todo modelo generativo; el corpus de CPT es relativamente pequeño (aproximadamente 72 millones de tokens), lo que puede aumentar el riesgo en temas fuera del dominio romanche.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo está especializado en sursilvano y su rendimiento en otros idiomas tras el ajuste no está evaluado.
- Olvido catastrófico: el propio autor advierte de que el CPT extenso sobre un corpus estrecho puede degradar conocimiento general, razonamiento y seguimiento de instrucciones del modelo base; la eficacia de la mitigación mediante datos de OpenAssistant traducidos "requiere evaluación empírica adicional".
- Restricciones de licencia: la licencia es "other"; no se detallan los términos en la información proporcionada, por lo que debe revisarse la licencia completa antes de cualquier uso comercial.
- Caveats para producción: no hay benchmarks publicados que avalen el rendimiento; el tamaño del repositorio (196.0 GB) sugiere la presencia de múltiples checkpoints o artefactos, lo que debe considerarse en el despliegue; el modelo base impone sus propias condiciones de uso.
- Calidad de los datos de SFT: parte de los datos provienen de traducción automática (ALAS), lo que puede introducir artefactos lingüísticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fhgr/sursilvan_dialog
- Proyecto IdiomVoice: https://www.fhgr.ch/idiomvoice
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Datasets citados: fhgr/PROFILS, fhgr/oasst_ro, fhgr/idiomvoice_personas_dialogues_sur (en Hugging Face, bajo el espacio de nombres fhgr)
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
