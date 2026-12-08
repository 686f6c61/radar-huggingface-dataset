# daescha/hashner-fr-pii

## Resumen

hashner-fr-pii es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en frances. Lo desarrolla el autor independiente daescha y se distribuye en el formato de exportacion propio de la libreria hashner, escrita en Rust. El modelo deriva de `spacy/xx_ent_wiki_sm`, un modelo multilingue de spaCy, sobre el que se ha realizado un ajuste fino supervisado para las categorias PERSON, LOCATION y ORGANIZATION.

La relevancia del modelo radica en su enfoque practico: parte de un modelo base pequeno y multilingue y lo especializa mediante destilacion de etiquetas generadas con GLiNER sobre texto de Gretel y Wikipedia en frances, combinadas con spans dorados del corpus OpenPII. El resultado es una mejora sustancial de precision y recall respecto al modelo base en tareas de anonimizacion y enmascarado de datos personales, un caso de uso con demanda creciente por las obligaciones de cumplimiento del RGPD.

El modelo es de proposito especifico: no es un modelo generativo ni conversacional, sino un extractor de entidades. Su tamano es reducido (el repositorio ocupa 0.0 GB segun los metadatos de Hugging Face, coherente con un modelo spaCy de tipo `sm`), lo que facilita su despliegue en entornos con recursos limitados. La licencia CC-BY-SA-4.0 condiciona su uso comercial a la atribucion y a la comparticion derivada bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo NER basado en spaCy `xx_ent_wiki_sm` (pipeline estadistico de spaCy), exportado al formato hashner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del pipeline spaCy subyacente; no se documenta en la model card) |
| Tipos de cuantizacion | no disponible (formato de exportacion hashner, no se documentan cuantizaciones) |
| Idiomas soportados | frances (fr) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Formato de exportacion hashner (cargable via `hashner::Model::load`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre `spacy/xx_ent_wiki_sm`, un pipeline NER multilingue de spaCy entrenado originalmente con datos de Wikipedia. Sobre esta base se realiza un ajuste fino supervisado para las etiquetas PERSON, LOCATION y ORGANIZATION en frances. El proceso de entrenamiento combina dos fuentes de supervision: etiquetas generadas con GLiNER sobre texto de Gretel y Wikipedia en frances (destilacion de etiquetas), y spans dorados procedentes del corpus OpenPII. El codigo de entrenamiento y la preparacion de datos estan publicados en el repositorio `daescha/pii-distill`.

Los datos de entrenamiento declarados son `ai4privacy/pii-masking-openpii-1.5m` (OpenPII 1.5M, de Ai4Privacy / Ai Suisse SA, CC-BY-4.0) y `wikimedia/wikipedia` en frances (CC-BY-SA-4.0). No se especifica en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo NER). La innovacion tecnica destacable es el uso de destilacion de etiquetas desde un modelo mayor (GLiNER) para ampliar la supervision sobre texto no anotado, combinada con spans dorados para las categorias criticas de PII.

## Capacidades

- Reconocimiento de entidades nombradas en frances para las categorias PERSON, LOCATION y ORGANIZATION.
- Deteccion de informacion personal identificable (PII) orientada a tareas de anonimizacion y enmascarado.
- Extraccion de spans con precision y recall medibles, evaluados sobre los conjuntos Gretel y OpenPII.
- Procesamiento de texto en frances procedente de dominios diversos (Wikipedia, Gretel, OpenPII).
- Integracion como componente dentro de pipelines de preprocesamiento o saneamiento de datos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling: es un extractor de entidades, no un modelo generativo.
- No se documentan capacidades de agentes ni de razonamiento multi-paso.

## Casos de uso

- Anonimizacion de datos antes de entrenar modelos: el modelo detecta nombres de personas, ubicaciones y organizaciones en corpus franceses para sustituirlos o enmascararlos, reduciendo el riesgo de memorizacion de PII en modelos posteriores.
- Cumplimiento del RGPD en pipelines de datos: integrado como paso de saneamiento, permite localizar y eliminar datos personales de registros, formularios o textos antes de su almacenamiento o comparticion.
- Preprocesamiento de documentacion corporativa: extraccion de entidades en contratos, informes o correos en frances para su redaccion o seudonimizacion antes de compartirlos con terceros.
- Enmascarado de PII en registros de atencion al cliente: deteccion de nombres y ubicaciones en transcripciones o tickets para su uso en analitica sin exponer datos identificativos.
- Curacion de datasets de investigacion: limpieza de corpus en frances (por ejemplo, articulos de Wikipedia o textos de Gretel) para publicacion con garantias de privacidad.
- Construccion de sistemas de redaccion documental: como componente de un pipeline mayor que detecte y sustituya entidades sensibles en textos legales o medicos en frances.
- Evaluacion comparativa de modelos NER: servir como referencia de linea base especializada en PII frente a modelos genericos multilingues como `xx_ent_wiki_sm`.

## Benchmarks y rendimiento

Resultados de recall/precision reportados por el autor con la libreria hashner:

| Modelo | Gretel PER | Gretel LOC | Gretel ORG | OpenPII PER | OpenPII LOC |
|---|---|---|---|---|---|
| xx_ent_wiki_sm | .723/.263 | .608/.273 | .439/.164 | .722/.607 | .428/.534 |
| hashner-fr-pii | .746/.566 | .894/.673 | .636/.492 | .839/.919 | .654/.921 |

La evaluacion sobre OpenPII procede del split de validacion, por lo que no solapa con los textos de entrenamiento. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K y similares) en la informacion disponible, ya que no aplican a un modelo NER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano del repositorio (0.0 GB) y el modelo base spaCy `sm`, se trata de un modelo muy ligero que previsiblemente cabe en CPU.
- GPU recomendadas: no se especifican; un modelo de este tamano no requiere GPU dedicada.
- Cabe en GPU consumer: previsiblemente si, aunque no se documenta oficialmente.
- Opciones de despliegue: la libreria hashner (Rust, `hashner::Model::load`) es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Categorias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hashner-fr-pii | NER especializado en PII | fr | PERSON, LOCATION, ORGANIZATION | CC-BY-SA-4.0 | Hugging Face (formato hashner) |
| spacy/xx_ent_wiki_sm | NER multilingue generico | multilingue | PERSON, LOCATION, ORGANIZATION, etc. | MIT | spaCy / Hugging Face |
| GLiNER (usado para etiquetado) | NER zero-shot | multilingue | configurable por prompt | no disponible en esta ficha | Hugging Face |

La comparativa directa con modelos generativos no procede por tratarse de tareas distintas. Frente a `xx_ent_wiki_sm`, hashner-fr-pii mejora el recall y la precision en todas las categorias evaluadas, a costa de restringirse al frances y a tres etiquetas. No se dispone de datos comparativos con otros modelos NER especializados en PII en frances en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre frances y tres categorias (PERSON, LOCATION, ORGANIZATION); no detecta otras PII como numeros de tarjeta, correos, telefonos o identificadores fiscales.
- Al derivar de un modelo estadistico de spaCy, puede heredar sesgos de los datos de Wikipedia y de Gretel, con posible infrarrepresentacion de nombres no occidentales o de minorias.
- Riesgo de alucinacion de entidades: como todo NER estadistico, puede producir falsos positivos en textos con nombres propios ambiguos o en dominios alejados del entrenamiento.
- La licencia CC-BY-SA-4.0 obliga a atribuir y a compartir bajo la misma licencia cualquier obra derivada, lo que puede condicionar su integracion en productos comerciales cerrados.
- El modelo base `xx_ent_wiki_sm` es MIT, pero el modelo ajustado se distribuye bajo CC-BY-SA-4.0; conviene revisar la compatibilidad con el uso previsto.
- El formato de pesos es propietario de la libreria hashner (Rust); no hay conversion documentada a safetensors, GGUF u ONNX, lo que limita su uso fuera de ese ecosistema.
- No se documentan umbrales de confianza ni calibracion, por lo que en produccion conviene validar la precision sobre el dominio concreto antes de confiar en el enmascarado automatico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-fr-pii
- Libreria hashner: https://github.com/daescha/hashner
- Codigo de entrenamiento y preparacion de datos: https://github.com/daescha/pii-distill
- Dataset OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset Wikipedia (frances): https://huggingface.co/datasets/wikimedia/wikipedia
- Modelo base spaCy `xx_ent_wiki_sm`: https://huggingface.co/spacy/xx_ent_wiki_sm
