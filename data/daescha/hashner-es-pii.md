# daescha/hashner-es-pii

## Resumen

hashner-es-pii es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en espanol, concretamente de las categorias PERSON, LOCATION y ORGANIZATION. Lo desarrolla el usuario daescha y se distribuye en el formato de exportacion de la libreria hashner, escrita en Rust, que permite cargar el modelo e inferir localmente sin depender del ecosistema Python.

El modelo parte del checkpoint multilingue `spacy/xx_ent_wiki_sm` (MIT) y se ajusta con textos etiquetados mediante GLiNER sobre el corpus Gretel y Wikipedia en espanol, ademas de spans dorados de OpenPII. La relevancia practica reside en su aplicacion a tareas de anonimizacion y redaccion de datos antes de procesar textos con modelos generativos o de almacenarlos en sistemas sujetos a normativa de proteccion de datos.

El repositorio tiene un tamano de 0,0 GB y no registra descargas ni likes en el momento de la consulta, lo que indica un proyecto experimental y de reciente publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tune de `spacy/xx_ent_wiki_sm`, pipeline NER de spaCy) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Espanol (`es`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Formato de exportacion hashner (carpeta local cargable con `hashner::Model::load`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `spacy/xx_ent_wiki_sm`, un modelo NER multilingue de spaCy. Sobre esa base se ha entrenado para la tarea de etiquetado de entidades PERSON, LOCATION y ORGANIZATION en espanol. El autor indica que el ajuste se realizo sobre texto de Gretel y Wikipedia en espanol etiquetado con GLiNER, complementado con spans dorados procedentes de OpenPII.

Los datos de entrenamiento citados son el dataset `ai4privacy/pii-masking-openpii-1.5m` (OpenPII 1.5M, de Ai4Privacy / Ai Suisse SA, CC-BY-4.0) y `wikimedia/wikipedia` en espanol (CC-BY-SA-4.0). El codigo de entrenamiento y de preparacion de datos esta en el repositorio `daescha/pii-distill`. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas como RLHF o DPO, que por otra parte no son habituales en tareas de etiquetado secuencial.

## Capacidades

- Reconocimiento de entidades nombradas en espanol para tres categorias: PERSON, LOCATION y ORGANIZATION.
- Deteccion de informacion personal identificable (PII) orientada a tareas de anonimizacion y redaccion de datos.
- Inferencia local mediante la libreria hashner en Rust, sin dependencia del stack de Python.
- Exportacion en el formato propio de hashner, cargable desde disco con `hf download` y `hashner::Model::load`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; se trata de un modelo exclusivamente de etiquetado.
- No se documenta soporte multilingue mas alla del espanol, pese a que el modelo base sea multilingue.

## Casos de uso

- Anonimizacion previa a inferencia con LLM: el modelo permite sustituir nombres de personas, lugares y organizaciones por marcadores antes de enviar texto a un modelo generativo externo, reduciendo la exposicion de datos personales.
- Redaccion de expedientes y documentos internos: en flujos de cumplimiento normativo (por ejemplo, RGPD) se puede usar para localizar y enmascarar PII en textos antes de archivarlos o compartirlos con terceros.
- Preprocesado de corpus para investigacion: al etiquetar entidades en textos de Wikipedia y otros corpus en espanol, facilita la construccion de datasets anonimizados o el analisis de menciones de entidades.
- Integracion en pipelines en Rust: al cargarse con `hashner::Model::load`, encaja en servicios de backend escritos en Rust donde se quiera evitar un runtime de Python para el filtrado de datos.
- Enriquecimiento de registros para analitica: la extraccion de PERSON, LOCATION y ORGANIZATION permite poblar indices o bases de datos con entidades detectadas en texto libre en espanol.
- Filtrado de contenido en formularios y correos: se puede aplicar en la entrada de datos para detectar y advertir sobre informacion personal antes de su almacenamiento.

## Benchmarks y rendimiento

El autor publica resultados de recall/precision medidos con hashner, comparando el modelo base con el ajustado:

| Modelo | Gretel PER | Gretel LOC | Gretel ORG | OpenPII PER | OpenPII LOC |
|---|---|---|---|---|---|
| xx_ent_wiki_sm | .667/.265 | .551/.169 | .339/.165 | .657/.562 | .657/.659 |
| this model | .751/.537 | .827/.493 | .668/.419 | .912/.936 | .930/.973 |

El autor indica que la evaluacion de OpenPII procede del split de validacion, por lo que no solapa con los textos de entrenamiento. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) al no ser aplicables a un modelo de etiquetado secuencial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un modelo NER basado en spaCy, es previsible que sea muy reducida, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tipo de tarea es probable que pueda ejecutarse en CPU, aunque no se documenta.
- Opciones de despliegue: libreria hashner (Rust) mediante `hashner::Model::load`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Contexto | Rendimiento publicado |
|---|---|---|---|---|---|
| hashner-es-pii | NER (PERSON/LOC/ORG) | es | CC-BY-SA-4.0 | no disponible | Ver tabla de benchmarks |
| spacy/xx_ent_wiki_sm | NER multilingue (base) | multi | MIT | no disponible | Inferior en todas las metricas publicadas |
| Otros modelos NER en espanol | NER | es | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre tres categorias de entidades (PERSON, LOCATION, ORGANIZATION); no detecta otras PII como correos, telefonos, direcciones o identificadores fiscales.
- Solo soporta espanol; no se garantiza su comportamiento en otros idiomas pese a partir de un modelo base multilingue.
- No se han publicado datos sobre sesgos, tasas de alucinacion (no aplica en sentido estricto a un modelo de etiquetado) ni evaluacion en dominios distintos de Gretel, Wikipedia y OpenPII.
- La licencia CC-BY-SA-4.0 impone atribucion y compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para uso comercial.
- El modelo se distribuye en un formato propietario de la libreria hashner, lo que limita su portabilidad a otros ecosistemas.
- El repositorio no registra descargas ni likes y el proyecto parece experimental; no hay evidencia de mantenimiento continuado.
- Las metricas publicadas son de recall/precision sobre conjuntos concretos y no sustituyen a una evaluacion propia en el dominio de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-es-pii
- Libreria hashner: https://github.com/daescha/hashner
- Codigo de entrenamiento y preparacion de datos: https://github.com/daescha/pii-distill
- Dataset OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Modelo base: https://huggingface.co/spacy/xx_ent_wiki_sm
