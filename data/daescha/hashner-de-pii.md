# daescha/hashner-de-pii

## Resumen

hashner-de-pii es un modelo de reconocimiento de entidades nombradas (NER) en aleman, especializado en la deteccion de datos personales (PII) de las categorias PERSON, LOCATION y ORGANIZATION. Lo desarrolla el autor daescha y se distribuye en el formato de exportacion de la libreria hashner, una implementacion en Rust para inferencia de modelos NER. El modelo parte de `spacy/de_core_news_lg` (el modelo aleman grande de spaCy) y se afina sobre spans etiquetados con GLiNER a partir de texto de Gretel, junto con los conjuntos OpenPII 1.5M y GermEval 2014.

Su relevancia radica en que ofrece una mejora sustancial frente al modelo base de spaCy en tareas de anonimizacion y enmascarado de PII en aleman: segun la model card, la recall en PERSON pasa de 0,709 a 0,816 y en LOCATION de 0,601 a 0,872 sobre el conjunto de evaluacion Gretel, con mejoras similares en OpenPII. El repositorio ocupa 0,6 GB e incluye los vectores del modelo base; existe una variante sin vectores de 6 MB llamada hashner-de-pii-small.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo NER basado en spaCy `de_core_news_lg` (transformer/CNN de spaCy con vectores estaticos), exportado al formato hashner |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato hashner propio; existe variante sin vectores de 6 MB) |
| Idiomas soportados | aleman (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | formato hashner (libreria `hashner`, Rust); tamano del repo 0,6 GB |

## Arquitectura y entrenamiento

El modelo no es un LLM generativo, sino un tagger de entidades nombradas. Se construye sobre `spacy/de_core_news_lg`, el modelo grande de spaCy para aleman, y se afina para las tres etiquetas PERSON, LOCATION y ORGANIZATION. El entrenamiento combina spans etiquetados con GLiNER sobre texto de Gretel, el conjunto OpenPII 1.5M de Ai4Privacy / Ai Suisse SA y los spans gold de GermEval 2014 (Benikova et al.). No se indica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO (no aplica a un modelo NER).

La innovacion principal es el formato de exportacion hashner, pensado para inferencia en Rust, y la destilacion de etiquetas GLiNER sobre texto sintetico para ampliar la cobertura de PII en aleman. El codigo de entrenamiento y preparacion de datos esta en el repositorio `daescha/pii-distill`.

## Capacidades

- Reconocimiento de entidades nombradas en aleman para las categorias PERSON, LOCATION y ORGANIZATION.
- Deteccion de PII orientada a anonimizacion y enmascarado de texto.
- Inferencia mediante la libreria hashner en Rust (`hashner::Model::load`).
- Descarga de pesos con `hf download daescha/hashner-de-pii --local-dir models/de`.
- Variante ligera sin vectores (`hashner-de-pii-small`, 6 MB) para despliegues con restricciones de tamano.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales; es exclusivamente un tagger NER.

## Casos de uso

- Anonimizacion de documentos legales o administrativos en aleman: el modelo identifica nombres de personas, lugares y organizaciones para sustituirlos por marcadores antes de compartir el texto con terceros o almacenarlo.
- Cumplimiento del RGPD en pipelines de datos: se integra como paso previo de redaccion de PII en flujos de ingesta de correos, formularios o registros, aprovechando la mejora en recall frente a `de_core_news_lg`.
- Procesamiento de historiales clinicos o registros de atencion al cliente: enmascarado de nombres y ubicaciones en texto aleman antes de enviarlo a modelos generativos o a sistemas de analitica.
- Construccion de corpus de investigacion: eliminacion de entidades identificativas de conjuntos de texto aleman para publicar datasets abiertos.
- Extraccion estructurada de entidades en noticias o documentos economicos: alimentar bases de datos de personas, lugares y organizaciones detectadas en texto aleman.
- Moderacion y privacidad en plataformas: deteccion en tiempo real de datos personales en comentarios o mensajes escritos en aleman, con despliegue ligero gracias a la variante sin vectores.

## Benchmarks y rendimiento

La model card publica resultados de recall/precision obtenidos con hashner sobre dos conjuntos de evaluacion:

| Modelo | Gretel PER | Gretel LOC | Gretel ORG | OpenPII PER | OpenPII LOC |
|---|---|---|---|---|---|
| de_core_news_lg | .709/.427 | .601/.312 | .535/.209 | .836/.837 | .672/.791 |
| hashner-de-pii | .816/.498 | .872/.567 | .770/.365 | .916/.985 | .906/.923 |

La evaluacion de OpenPII procede del split de validacion, sin solapamiento con los textos de entrenamiento. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks generativos, al no ser un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,6 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo RTX 3060 o superior) es mas que suficiente.
- Variante ligera: `hashner-de-pii-small` (6 MB sin vectores) para entornos con memoria muy limitada.
- Opciones de despliegue: libreria hashner (Rust) mediante `hashner::Model::load`; descarga con `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Categorias PII | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hashner-de-pii | NER (spaCy afinado, formato hashner) | de | PERSON, LOCATION, ORGANIZATION | CC-BY-4.0 | Hugging Face (daescha) |
| spaCy de_core_news_lg | NER spaCy | de | PERSON, LOCATION, ORGANIZATION, MISC | MIT | spaCy / GitHub |
| hashner-de-pii-small | NER sin vectores (6 MB) | de | PERSON, LOCATION, ORGANIZATION | CC-BY-4.0 | Hugging Face (daescha) |

Frente a `de_core_news_lg`, hashner-de-pii mejora de forma consistente la recall y la precision en las categorias evaluadas (por ejemplo, LOC en Gretel pasa de .601/.312 a .872/.567). La variante small reduce el tamano a 6 MB a costa de prescindir de vectores. No se dispone de datos comparativos con otros modelos NER alemanes especializados en PII en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre aleman y tres categorias (PERSON, LOCATION, ORGANIZATION); no detecta otras PII como telefonos, correos, IBAN o direcciones.
- Riesgo de falsos positivos y negativos inherente a la deteccion NER; la precision en ORGANIZATION sobre Gretel es de 0,365, relativamente baja.
- No se documentan sesgos especificos, aunque el entrenamiento con texto sintetico de Gretel y OpenPII puede introducir sesgos de dominio.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar OpenPII (Ai4Privacy / Ai Suisse SA), GermEval 2014 (Benikova et al.) y el modelo base spaCy (MIT).
- El formato hashner es propietario de la libreria homonima en Rust; no hay soporte documentado en ecosistemas Python como spaCy o Transformers.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- No es un modelo generativo: no debe usarse para tareas de generacion, razonamiento ni conversacion.

## Enlaces

- Hugging Face: https://huggingface.co/daescha/hashner-de-pii
- Variante ligera: https://huggingface.co/daescha/hashner-de-pii-small
- Libreria hashner: https://github.com/daescha/hashner
- Codigo de entrenamiento y preparacion de datos: https://github.com/daescha/pii-distill
- Dataset OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- GermEval 2014 NER: https://sites.google.com/site/germeval2014ner/
- Modelo base spaCy `de_core_news_lg`: https://huggingface.co/spacy/de_core_news_lg
