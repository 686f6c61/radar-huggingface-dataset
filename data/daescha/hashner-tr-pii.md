# daescha/hashner-tr-pii

## Resumen

hashner-tr-pii es un modelo de reconocimiento de entidades nombradas (NER) especializado en turco, orientado a la deteccion de informacion personal identificable (PII). Lo desarrolla el autor independiente daescha y se distribuye en el formato de exportacion propio de la libreria hashner, una herramienta de inferencia escrita en Rust. El modelo se obtiene por ajuste fino (fine-tuning) del modelo multilingue de spaCy `xx_ent_wiki_sm` sobre texto de Wikipedia en turco etiquetado previamente con GLiNER, dentro de un pipeline de destilacion de etiquetas documentado en el repositorio pii-distill.

El modelo resuelve la tarea de clasificacion de tokens en tres categorias: PERSON (persona), LOCATION (ubicacion) y ORGANIZATION (organizacion). Su relevancia practica esta en el contexto del cumplimiento normativo: la deteccion automatica de PII en textos en turco permite anonimizar o redactar datos personales en corpus, registros y flujos documentales antes de su procesamiento o publicacion. El turco es un idioma con relativamente pocos recursos NER de calidad, y este modelo parte de una base multilingue debil y la mejora de forma sustancial en las tres categorias.

Se trata de un modelo de proposito especifico, no generativo: no es un LLM ni produce texto, sino un etiquetador de secuencias. El repositorio ocupa 0.0 GB (pesos ligeros, coherentes con la arquitectura de spaCy subyacente). La informacion publicada no incluye datos sobre el tamano en parametros ni sobre la longitud de contexto, que en este tipo de modelos viene determinada por la arquitectura del pipeline de spaCy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline NER de spaCy (base `spacy/xx_ent_wiki_sm`), exportado al formato hashner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por la arquitectura de spaCy subyacente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | formato de exportacion hashner (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del componente NER del pipeline `xx_ent_wiki_sm` de spaCy, un modelo multilingue entrenado originalmente sobre Wikipedia. Sobre esa base, el autor ha realizado un fine-tuning supervisado para las etiquetas PERSON, LOCATION y ORGANIZATION en turco. Los datos de entrenamiento proceden de Wikipedia en turco (dataset `wikimedia/wikipedia`), etiquetados automaticamente con GLiNER como paso previo de destilacion de etiquetas; el codigo de preparacion de datos y de entrenamiento esta publicado en el repositorio `daescha/pii-distill`.

La innovacion tecnica principal no esta en la arquitectura, sino en el flujo de trabajo: se usa un modelo de extraccion de entidades de proposito general (GLiNER) para generar etiquetas sobre texto no anotado y se destila ese conocimiento en un modelo NER ligero y rapido de spaCy. El resultado se exporta a un formato binario propio consumido por la libreria hashner, escrita en Rust, lo que permite cargar el modelo con `hashner::Model::load("models/tr")`. No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (no aplicable en un modelo discriminativo de este tipo).

## Capacidades

- Reconocimiento de entidades nombradas en turco para tres clases: PERSON, LOCATION y ORGANIZATION.
- Deteccion de informacion personal identificable (PII) en texto libre, orientada a tareas de anonimizacion y redaccion.
- Etiquetado a nivel de token sobre texto de Wikipedia y, presumiblemente, dominios similares.
- Integracion en pipelines de procesamiento en Rust mediante la libreria hashner.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de tool calling ni de capacidades de agente.
- Capacidad multilingue limitada: solo se declara turco, aunque la base `xx_ent_wiki_sm` es multilingue.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Anonimizacion de corpus en turco: el modelo etiqueta personas, ubicaciones y organizaciones en textos de Wikipedia o documentos similares, permitiendo sustituir o redactar PII antes de publicar o compartir un dataset.
- Cumplimiento de proteccion de datos (KVKK/GDPR): integrado en un pipeline de preprocesamiento, detecta nombres y organizaciones en registros de atencion al cliente o formularios en turco antes de almacenarlos o enviarlos a un LLM externo.
- Enmascaramiento en logs y trazas: aplicado sobre logs de aplicaciones en turco, permite redactar nombres de personas y ubicaciones antes de la retencion o el envio a sistemas de observabilidad.
- Preprocesamiento para LLMs: como paso previo a la inferencia de un modelo generativo, se usa para eliminar PII del prompt y reducir el riesgo de filtracion de datos personales.
- Extraccion de entidades para analisis documental: en pipelines de procesamiento de noticias o articulos en turco, extrae personas, lugares y organizaciones para indexacion, busqueda o construccion de grafos de conocimiento.
- Despliegue ligero en produccion: gracias a su tamano reducido y a la libreria hashner en Rust, puede ejecutarse en entornos con recursos limitados o como microservicio de bajo coste en un flujo de ingestión de documentos.
- Filtrado de datasets de entrenamiento: deteccion de PII en corpus turcos antes de usarlos para entrenar otros modelos, evitando memorizacion de datos personales.

## Benchmarks y rendimiento

Resultados de recall/precision publicados por el autor sobre 600 parrafos de Wikipedia en turco reservados para evaluacion. La comparacion es contra las etiquetas de GLiNER (no contra anotacion humana), por lo que mide concordancia con el profesor de destilacion:

| Modelo | PER (R/P) | LOC (R/P) | ORG (R/P) |
|---|---|---|---|
| xx_ent_wiki_sm | .597/.230 | .336/.317 | .183/.489 |
| hashner-tr-pii | .617/.744 | .688/.668 | .542/.624 |

El autor indica que OpenPII y la evaluacion de Gretel no contienen textos en turco, por lo que no se reportan resultados en esos conjuntos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo NER.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; al tratarse de un modelo NER de spaCy exportado, cabe holgadamente en CPU y en cualquier GPU consumer. No se dispone de cifras exactas.
- GPU recomendadas: no es necesario GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, una GTX 1650 o superior es mas que suficiente.
- Cabe en GPU consumer: si, en cualquier modelo, e incluso en entornos sin GPU.
- Opciones de despliegue: libreria hashner (Rust) mediante `hashner::Model::load`; el modelo base spaCy puede ejecutarse con spaCy en Python.
- Latencia y throughput estimados: no disponibles. Por la naturaleza del modelo (spaCy + Rust), se espera baja latencia y alto throughput en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Entidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hashner-tr-pii | NER spaCy exportado a hashner | Turco | PER, LOC, ORG | CC-BY-SA-4.0 | Hugging Face |
| spaCy `xx_ent_wiki_sm` | NER multilingue spaCy | Multilingue | PER, LOC, ORG, MISC | MIT | spaCy / Hugging Face |
| GLiNER | Extraccion zero-shot de entidades | Multilingue | Configurables por prompt | Apache-2.0 (segun version) | Hugging Face / GitHub |

El modelo mejora de forma clara a su base `xx_ent_wiki_sm` en las tres categorias, especialmente en ORGANIZATION (recall de .183 a .542) y LOCATION (recall de .336 a .688). Frente a GLiNER, que es un modelo de extraccion zero-shot mas pesado y configurable, hashner-tr-pii es mucho mas ligero y rapido, pero limitado a tres clases y al turco. No se dispone de datos de otros modelos NER especificos para turco en la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas de evaluacion y entrenamiento proceden de GLiNER, no de anotacion humana; los resultados miden concordancia con el profesor de destilacion y pueden no reflejar el rendimiento frente a anotadores humanos.
- El modelo solo cubre tres clases (PER, LOC, ORG); no detecta otras categorias de PII como correos, telefonos, numeros de identificacion o direcciones.
- Solo se declara soporte para turco; el rendimiento en otros idiomas no esta validado.
- Al ser un modelo NER, no genera texto, pero puede producir falsos positivos y falsos negativos en la deteccion de PII, con el riesgo asociado de filtracion de datos en produccion.
- La licencia CC-BY-SA-4.0 impone condiciones de atribucion y comparticion bajo la misma licencia; conviene revisar su compatibilidad con el uso comercial previsto.
- El formato de pesos es propietario de la libreria hashner, lo que limita su uso a esa libreria y complica la integracion con ecosistemas como spaCy, Hugging Face Transformers o vLLM.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un modelo muy reciente y sin validacion independiente.
- No se han publicado detalles sobre sesgos, composicion del dataset ni procesos de control de calidad de las etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-tr-pii
- Repositorio de la libreria hashner: https://github.com/daescha/hashner
- Codigo de entrenamiento y preparacion de datos: https://github.com/daescha/pii-distill
- Dataset de Wikipedia en turco: https://huggingface.co/datasets/wikimedia/wikipedia
- Modelo base spaCy `xx_ent_wiki_sm`: https://huggingface.co/spacy/xx_ent_wiki_sm
