# daescha/hashner-ru-pii

## Resumen

hashner-ru-pii es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de información personal identificable (PII) en ruso. Lo desarrolla el usuario daescha y se publica como un fine-tune del modelo multilingüe de spaCy `xx_ent_wiki_sm`, entrenado sobre texto de Wikipedia en ruso etiquetado previamente con GLiNER. El modelo se distribuye en el formato de exportación propio de la librería hashner, una herramienta escrita en Rust para la detección de PII.

El modelo resuelve un problema concreto: la detección de personas (PER), localizaciones (LOC) y organizaciones (ORG) en textos rusos con una precisión notablemente superior a la del modelo base de spaCy, especialmente en la categoría ORG, donde el modelo base obtiene un recall muy bajo (0,211) y este modelo lo eleva hasta 0,419. Es relevante para pipelines de anonimización y cumplimiento normativo en contextos de habla rusa.

Se trata de un modelo de tamaño reducido (el repositorio ocupa 0,0 GB y no se especifican parámetros), derivado de un modelo spaCy de propósito general, por lo que su ámbito es acotado: NER de tres tipos de entidad en un único idioma. No es un modelo generativo ni un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de spaCy `xx_ent_wiki_sm`, pipeline NER) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | formato de exportación hashner (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `spacy/xx_ent_wiki_sm`, un pipeline multilingüe de spaCy que incluye componentes de tokenización, etiquetado y reconocimiento de entidades. Sobre esa base se realizó un fine-tune de la tarea NER para el idioma ruso. El proceso de entrenamiento consistió en etiquetar texto de Wikipedia en ruso con GLiNER y usar esas etiquetas como supervisión para ajustar el modelo de spaCy, según se describe en el repositorio de código `daescha/pii-distill`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo NER). La innovación principal es metodológica: destilar las etiquetas de un modelo de NER zero-shot (GLiNER) en un pipeline spaCy ligero y exportarlo al formato hashner. El autor indica que la evaluación se realizó con spaCy antes de la exportación, sobre 600 párrafos de Wikipedia reservados para validación.

## Capacidades

- Reconocimiento de entidades nombradas de tipo persona (PER), localización (LOC) y organización (ORG) en texto en ruso.
- Detección de PII orientada a pipelines de anonimización y cumplimiento.
- Integración con la librería hashner (Rust) mediante `hashner::Model::load`.
- Descarga de pesos mediante `hf download` desde Hugging Face.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento (thinking mode).
- Cobertura monolingüe: únicamente ruso.

## Casos de uso

- Anonimización de documentos en ruso: el modelo identifica nombres de personas, lugares y organizaciones para sustituirlos o enmascararlos antes de compartir textos, usando la integración nativa con la librería hashner.
- Cumplimiento de protección de datos (RGPD y normativas equivalentes): detección de PII en corpus rusos para auditorías de datos y minimización de información personal en bases de datos.
- Preprocesamiento de datasets de investigación: limpieza de PII en corpus de Wikipedia u otros textos rusos antes de publicarlos o usarlos para entrenamiento.
- Enriquecimiento de pipelines de búsqueda: extracción de entidades PER/LOC/ORG en índices documentales rusos para filtrado y facetado.
- Moderación de contenido y revisión editorial: detección automática de menciones a personas y organizaciones en publicaciones rusas.
- Integración en aplicaciones Rust: al distribuirse en el formato hashner, encaja en servicios escritos en Rust que necesiten detección de PII sin depender de un runtime de Python.
- Análisis de documentos legales o periodísticos en ruso: extracción de entidades para resúmenes estructurados o grafos de conocimiento.

## Benchmarks y rendimiento

El autor publica resultados de recall/precision sobre 600 párrafos de Wikipedia en ruso reservados, comparando con el modelo base. La evaluación mide la concordancia con las etiquetas de GLiNER (realizada con spaCy, antes de la exportación).

| Modelo | PER (recall/precision) | LOC (recall/precision) | ORG (recall/precision) |
|---|---|---|---|
| xx_ent_wiki_sm | 0,683 / 0,599 | 0,756 / 0,576 | 0,211 / 0,596 |
| hashner-ru-pii | 0,696 / 0,693 | 0,727 / 0,736 | 0,419 / 0,621 |

El modelo mejora la precisión en las tres categorías y el recall en PER y ORG, con una mejora especialmente marcada en ORG (recall de 0,211 a 0,419). En LOC el recall baja ligeramente (0,756 a 0,727) pero la precisión sube de forma notable (0,576 a 0,736). No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo NER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y su origen en spaCy, se trata de un modelo muy ligero que probablemente se ejecuta en CPU.
- GPU recomendadas: no se especifican; un modelo de este tamaño no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo e incluso en CPU; no se detallan modelos concretos.
- Opciones de despliegue: librería hashner (Rust) mediante `hashner::Model::load`; también es posible ejecutarlo a través de spaCy antes de la exportación, según indica el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Idiomas | Entidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hashner-ru-pii | NER / PII | ruso | PER, LOC, ORG | CC-BY-SA-4.0 | Hugging Face (hashner) |
| spaCy `xx_ent_wiki_sm` | NER | multilingüe | PER, LOC, ORG, MISC | MIT | spaCy / Hugging Face |
| GLiNER | NER zero-shot | multilingüe | configurable por prompt | no disponible en la información | GitHub / Hugging Face |

El modelo base `xx_ent_wiki_sm` es la alternativa más directa y cubre más idiomas y la categoría MISC, pero rinde peor en ruso según la tabla del autor. GLiNER es la fuente de las etiquetas de entrenamiento y ofrece NER zero-shot configurable, aunque con mayor coste computacional. No se dispone de datos de otros modelos específicos de PII en ruso en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre ruso; no debe usarse con textos en otros idiomas.
- Solo detecta tres tipos de entidad (PER, LOC, ORG); no cubre MISC ni otras categorías de PII como correos, teléfonos o direcciones.
- La evaluación se basa en la concordancia con etiquetas de GLiNER sobre Wikipedia, no en un conjunto de referencia humano independiente; los números pueden no reflejar el rendimiento en dominios distintos (legal, médico, redes sociales).
- El recall en ORG sigue siendo moderado (0,419), por lo que puede dejar pasar organizaciones en textos reales.
- Riesgo de falsos positivos y negativos inherente a un modelo destilado de un etiquetador automático; se recomienda validación en el dominio de producción.
- La licencia CC-BY-SA-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para uso comercial y para datos derivados.
- El modelo se distribuye en un formato propietario de la librería hashner, lo que limita su uso fuera de ese ecosistema.
- No se especifican parámetros, contexto ni requisitos de hardware, lo que dificulta la planificación de despliegue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-ru-pii
- Repositorio de la librería hashner: https://github.com/daescha/hashner
- Código de entrenamiento y preparación de datos: https://github.com/daescha/pii-distill
- Dataset de Wikipedia en ruso: https://huggingface.co/datasets/wikimedia/wikipedia
- Modelo base spaCy `xx_ent_wiki_sm`: https://huggingface.co/spacy/xx_ent_wiki_sm
