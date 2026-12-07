# daescha/hashner-es-pii

## Resumen

hashner-es-pii es un modelo de reconocimiento de entidades nombradas (NER) especializado en espanol, orientado a la deteccion de informacion personal identificable (PII). Lo desarrolla el autor daescha y se distribuye en el formato de exportacion de su propia libreria, hashner, una herramienta de inferencia escrita en Rust. El modelo detecta tres tipos de entidad: PERSON (persona), LOCATION (ubicacion) y ORGANIZATION (organizacion), que en el contexto de PII cubren nombres de personas, direcciones y lugares, y nombres de empresas u organismos.

Tecnicamente no es un modelo entrenado desde cero: parte de `spacy/xx_ent_wiki_sm`, un modelo NER multilingue de spaCy, y lo afina para espanol sobre texto etiquetado con GLiNER (corpus Gretel y Wikipedia en espanol) mas spans dorados del dataset OpenPII. El resultado es un modelo ligero, sin arquitectura de gran language model ni ventana de contexto en el sentido habitual de los LLM, pensado para ser desplegado como componente de anonimizacion y filtrado de datos en pipelines de tratamiento de texto.

Su relevancia es practica: mejora de forma notable el recall y la precision frente al modelo base en la tarea de PII, especialmente en el conjunto OpenPII, y ofrece una via de despliegue en Rust de bajo coste. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y sin pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NER basado en spaCy `xx_ent_wiki_sm` (modelo estadistico de entidades de spaCy), afinado y exportado al formato hashner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol (es) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | formato de exportacion hashner (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo se construye por fine-tuning de `spacy/xx_ent_wiki_sm`, el modelo NER multilingue de spaCy, sobre un corpus en espanol. Segun la model card, el entrenamiento combina texto etiquetado con GLiNER procedente del corpus Gretel y de Wikipedia en espanol, junto con spans dorados del dataset OpenPII (`ai4privacy/pii-masking-openpii-1.5m`). La salida se exporta al formato propio de la libreria hashner, que se encarga de la carga y la inferencia.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo NER). Tampoco se especifican hiperparametros de entrenamiento ni la arquitectura interna concreta mas alla del modelo base de spaCy. La innovacion destacable es el propio formato hashner y su runtime en Rust, que permite integrar el modelo en aplicaciones nativas sin depender del ecosistema Python de spaCy.

## Capacidades

- Reconocimiento de entidades nombradas en espanol para las categorias PERSON, LOCATION y ORGANIZATION.
- Deteccion de informacion personal identificable: nombres de personas, direcciones y lugares, y nombres de organizaciones.
- Etiquetado a nivel de span, apto para anonimizacion y seudonimizacion de texto.
- Integracion nativa mediante la libreria hashner en Rust (carga con `hashner::Model::load`).
- Descarga de pesos mediante `hf download` al directorio local indicado.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- Capacidad multilingue limitada al espanol, pese a partir de un modelo base multilingue.

## Casos de uso

- Anonimizacion de textos antes de almacenarlos o compartirlos: el modelo etiqueta nombres de personas, direcciones y organizaciones para sustituirlos por marcadores, reduciendo la exposicion de PII en bases de datos y ficheros de registro.
- Cumplimiento de proteccion de datos (RGPD): integrado en un pipeline previo al envio de textos a sistemas de terceros, permite detectar y enmascarar PII de forma automatica antes del tratamiento.
- Preprocesado de corpus para entrenamiento de modelos: filtrar o redactar entidades personales en datasets de texto en espanol evita memorizar datos sensibles durante el entrenamiento.
- Redaccion de documentos legales o medicos: deteccion de nombres de personas y organizaciones en informes para generar versiones publicables con datos personales suprimidos.
- Moderacion y filtrado de contenido generado por usuarios: identificar y marcar menciones a personas u organizaciones en comentarios y formularios antes de su publicacion.
- Extraccion de entidades para analitica: poblar indices o grafos de conocimiento con personas, lugares y organizaciones detectadas en noticias o documentos en espanol.
- Componente de bajo coste en servicios Rust: al integrarse con la libreria hashner, encaja en servicios backend nativos donde no se quiere arrastrar un stack Python.

## Benchmarks y rendimiento

Resultados de recall/precision con hashner, segun la model card. El conjunto OpenPII corresponde al split de validacion.

| Modelo | Gretel PER | Gretel LOC | Gretel ORG | OpenPII PER | OpenPII LOC |
|---|---|---|---|---|---|
| xx_ent_wiki_sm | .667/.265 | .551/.169 | .339/.165 | .657/.562 | .657/.659 |
| this model | .751/.537 | .827/.493 | .668/.419 | .912/.936 | .930/.973 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al derivar de `xx_ent_wiki_sm`, un modelo NER ligero de spaCy, la huella esperada es muy reducida, pero no se confirma en la informacion.
- GPU recomendadas: no disponible; por el tipo de modelo probablemente no requiere GPU, aunque no se documenta.
- Cabe en GPU de consumo: no disponible de forma explicita; el tamano del repo (0.0 GB) sugiere un modelo muy pequeno.
- Opciones de despliegue: libreria hashner (Rust), con carga mediante `hashner::Model::load`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Entidades | Licencia | Notas |
|---|---|---|---|---|---|
| hashner-es-pii | NER afinado desde spaCy | es | PERSON, LOCATION, ORGANIZATION | CC-BY-SA-4.0 | Formato hashner, runtime Rust |
| spacy/xx_ent_wiki_sm | NER multilingue (base) | multilingue | PERSON, LOC, ORG y otras | MIT | Modelo base; menor recall/precision en PII segun la model card |
| spaCy es_core_news_* | Pipeline NER en espanol | es | PERSON, LOC, ORG, MISC | MIT | Alternativa del ecosistema spaCy; sin datos comparativos en la informacion |

No se dispone de comparativas con otros modelos especializados en PII en espanol en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes en el momento de la consulta; madurez y mantenimiento no verificables.
- Solo cubre tres categorias de entidad (PERSON, LOCATION, ORGANIZATION); no detecta otras PII como correos, telefonos, documentos de identidad o datos bancarios.
- Entrenado y evaluado unicamente en espanol; el rendimiento en otros idiomas no esta garantizado pese al modelo base multilingue.
- Riesgo de falsos positivos y negativos inherente a la tarea NER; la model card reporta precisiones por debajo de 1.0, por lo que no debe usarse como unico mecanismo de anonimizacion en entornos regulados.
- La licencia CC-BY-SA-4.0 impone atribucion y compartir-al-igual de las obras derivadas; conviene revisar las implicaciones para uso comercial y para la redistribucion del modelo o de sus salidas.
- El formato de pesos es propietario de la libreria hashner; no hay pesos en safetensors ni GGUF, lo que limita la portabilidad a otros runtimes.
- No se documentan sesgos especificos ni el impacto de la composicion del dataset de entrenamiento.
- La fecha de creacion del repositorio (2026) y la ausencia de pipeline declarado aconsejan validar el modelo en el caso de uso concreto antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-es-pii
- Repositorio de la libreria hashner: https://github.com/daescha/hashner
- Dataset OpenPII 1.5M (Ai4Privacy / Ai Suisse SA, CC-BY-4.0): https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset Wikipedia en espanol (CC-BY-SA-4.0): https://huggingface.co/datasets/wikimedia/wikipedia
- Modelo base spaCy `xx_ent_wiki_sm`: no disponible (referenciado en la model card como `spacy/xx_ent_wiki_sm`)
