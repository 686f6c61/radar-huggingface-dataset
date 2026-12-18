# daescha/hashner-de-pii-small

## Resumen

`hashner-de-pii-small` es un modelo de reconocimiento de entidades nombradas (NER) en aleman orientado a la deteccion de datos personales (PII), desarrollado por el usuario `daescha`. Se trata de un fine-tuning del modelo `spacy/de_core_news_lg` sobre datos etiquetados con GLiNER a partir de texto de Gretel, junto con las anotaciones gold de OpenPII 1.5M y GermEval 2014. Detecta las clases PERSON, LOCATION y ORGANIZATION en textos en aleman.

El modelo se distribuye en el formato de exportacion de la libreria `hashner` (Rust), no en safetensors ni GGUF, y esta pensado para integrarse en pipelines de anonimizacion o enmascarado de PII en aplicaciones que procesan texto aleman. Su relevancia radica en la mejora sustancial de recall y precision frente al modelo base de spaCy en las clases evaluadas, especialmente en LOCATION y ORGANIZATION, donde el modelo base obtiene resultados notablemente inferiores.

El repositorio tiene un tamano de 0.0 GB, no registra descargas ni likes en el momento de la consulta y fue creado en diciembre de 2026. La licencia es CC-BY-4.0 y el unico idioma declarado es el aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning de spaCy `de_core_news_lg` sin vectores estaticos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aleman (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | formato de exportacion de `hashner` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `spacy/de_core_news_lg`, un modelo de spaCy para aleman, y se ha fine-tuneado para la tarea de NER con tres clases: PERSON, LOCATION y ORGANIZATION. Segun la model card, el entrenamiento se realizo sobre texto de Gretel etiquetado con GLiNER, anotaciones gold de OpenPII 1.5M (Ai4Privacy / Ai Suisse SA) y spans gold de GermEval 2014. El modelo resultante se exporta sin vectores estaticos, lo que reduce el tamano del artefacto a costa de depender de la representacion interna del transformer de spaCy.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El codigo de entrenamiento y la preparacion de datos estan publicados en el repositorio `daescha/pii-distill`.

## Capacidades

- Reconocimiento de entidades nombradas en aleman para las clases PERSON, LOCATION y ORGANIZATION.
- Deteccion de PII (datos personales) orientada a tareas de anonimizacion y enmascarado.
- Integracion con la libreria `hashner` en Rust mediante `hashner::Model::load`.
- Exportacion en formato `hashner`, cargable con `hf download` y la API de Rust.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking.
- Soporte multilingue: solo aleman.

## Casos de uso

- Anonimizacion de documentos legales en aleman: el modelo puede identificar nombres de personas, ubicaciones y organizaciones en contratos o expedientes para sustituirlos por marcadores antes de compartir el texto con terceros.
- Cumplimiento del RGPD en pipelines de datos: integrado en un proceso de ingesta, permite enmascarar PII en textos alemanes antes de almacenarlos o enviarlos a modelos externos, reduciendo el riesgo de exposicion de datos personales.
- Procesamiento de correos y comunicaciones internas: el modelo puede etiquetar entidades en correos en aleman para clasificar o redactar automaticamente informacion sensible en sistemas de archivo.
- Enriquecimiento de corpus para investigacion: los spans detectados pueden usarse para construir datasets anotados o para preetiquetar textos antes de una revision humana en proyectos de NLP en aleman.
- Deteccion de entidades en formularios y registros administrativos: el modelo puede extraer nombres, lugares y organizaciones de formularios alemanes para alimentar bases de datos estructuradas.
- Filtrado de contenido en plataformas: en foros o comentarios en aleman, el modelo puede señalar menciones a personas u organizaciones para moderacion o para aplicar politicas de privacidad.
- Preprocesamiento para sistemas de retrieval: al enmascarar PII antes de indexar documentos alemanes, se evita que datos personales queden expuestos en indices de busqueda.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo con `de_core_news_lg` en recall/precision para las clases PER, LOC y ORG sobre Gretel y OpenPII:

| Modelo | Gretel PER | Gretel LOC | Gretel ORG | OpenPII PER | OpenPII LOC |
|---|---|---|---|---|---|
| `de_core_news_lg` | .709/.427 | .601/.312 | .535/.209 | .836/.837 | .672/.791 |
| `hashner-de-pii-small` | .826/.457 | .888/.486 | .828/.294 | .869/.923 | .899/.898 |

La evaluacion de OpenPII proviene del split de validacion, por lo que no solapa con los textos de entrenamiento. No se publican resultados para MMLU, HumanEval, GSM8K ni otros benchmarks generales, ya que el modelo es un NER especializado y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al estar basado en `spacy/de_core_news_lg` sin vectores estaticos y exportado en formato `hashner`, el requisito depende del runtime de Rust y del tamano del transformer subyacente, que no se detalla.
- GPU recomendadas: no disponible. Por el tipo de modelo (NER sobre spaCy), es probable que pueda ejecutarse en CPU, pero no se confirma en la informacion proporcionada.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: la unica via documentada es la libreria `hashner` en Rust (`hashner::Model::load`), con descarga mediante `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hashner-de-pii-small` | NER fine-tuned sobre spaCy | de | PER, LOC, ORG | CC-BY-4.0 | Hugging Face, formato `hashner` |
| `spacy/de_core_news_lg` | NER spaCy | de | PER, LOC, ORG, MISC | MIT | spaCy / Hugging Face |
| `ai4privacy/pii-masking-openpii-1.5m` | Dataset de PII | multi | PII | CC-BY-4.0 | Hugging Face (dataset) |
| GermEval 2014 NER | Dataset NER | de | PER, LOC, ORG, OTH | CC-BY-4.0 | Sitio de GermEval |

El modelo supera al base `de_core_news_lg` en todas las metricas reportadas, con mejoras especialmente marcadas en LOC y ORG. No se dispone de comparativas con otros modelos NER alemanes especializados en PII en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta aleman; no se ha evaluado en otros idiomas.
- Solo detecta tres clases (PERSON, LOCATION, ORGANIZATION); no cubre otras categorias de PII como emails, telefonos, direcciones o identificadores fiscales.
- El formato de pesos es especifico de la libreria `hashner` (Rust), lo que limita su uso fuera de ese ecosistema y complica la integracion con frameworks habituales como PyTorch o transformers.
- No se especifican sesgos conocidos ni tasas de alucinacion; al ser un modelo discriminativo de NER, el riesgo de alucinacion se traduce en falsos positivos y falsos negativos en la deteccion de entidades.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero obliga a citar a los autores y las fuentes de datos (OpenPII, GermEval 2014, spaCy).
- El modelo se exporta sin vectores estaticos, lo que puede afectar al rendimiento en dominios con vocabulario poco frecuente.
- El repositorio no registra descargas ni likes y fue creado recientemente; no hay evidencia de validacion por parte de la comunidad.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-de-pii-small
- Repositorio de la libreria hashner: https://github.com/daescha/hashner
- Codigo de entrenamiento y preparacion de datos: https://github.com/daescha/pii-distill
- Dataset OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- GermEval 2014 NER: https://sites.google.com/site/germeval2014ner/
- Modelo base spaCy `de_core_news_lg`: https://huggingface.co/spacy/de_core_news_lg
