# daescha/hashner-de-pii

## Resumen

hashner-de-pii es un modelo de reconocimiento de entidades nombradas (NER) en alemán especializado en la detección de información personal identificable (PII). Lo desarrolla el autor independiente daescha y se distribuye en el formato de exportación de hashner, una librería propia escrita en Rust para el despliegue de modelos NER. El modelo parte de spaCy `de_core_news_lg` y se ha ajustado fino para reconocer las categorías PERSON, LOCATION y ORGANIZATION, con un enfoque explícito hacia la anonimización y el filtrado de datos personales en textos alemanes.

El modelo resuelve un problema concreto: los NER genéricos de spaCy tienen una precisión limitada cuando se aplican a la detección de PII en textos reales, con falsos negativos frecuentes en nombres y direcciones. hashner-de-pii mejora el recall de forma sustancial sobre el modelo base en los conjuntos de evaluación Gretel y OpenPII, manteniendo una precisión razonable. Es relevante para pipelines de cumplimiento del RGPD, anonimización previa al entrenamiento y enmascarado de datos en producción.

El repositorio ocupa 0,6 GB e incluye los vectores del modelo base de spaCy. Existe una variante sin vectores de 6 MB, `hashner-de-pii-small`, pensada para despliegues ligeros. La licencia es CC-BY-4.0 y el modelo solo soporta alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NER sobre spaCy `de_core_news_lg` (transformer/CNN de spaCy con vectores estáticos) ajustado fino; exportado a formato hashner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato hashner; existe variante sin vectores de 6 MB) |
| Idiomas soportados | alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | formato hashner (librería Rust `hashner`); repo de 0,6 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre `de_core_news_lg`, el pipeline NER de spaCy para alemán, que combina representaciones vectoriales estáticas con una red neuronal para la clasificación de entidades. Sobre esa base se realiza un ajuste fino supervisado para las etiquetas PERSON, LOCATION y ORGANIZATION, orientado a maximizar el recall en la detección de PII.

Los datos de entrenamiento combinan tres fuentes: texto etiquetado con GLiNER sobre el corpus Gretel, el conjunto OpenPII 1.5M de Ai4Privacy (CC-BY-4.0) y los spans gold de GermEval 2014 (Benikova et al., CC-BY-4.0). La evaluación sobre OpenPII se realiza con el split de validación, que no solapa con los textos de entrenamiento. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un modelo NER, el ajuste es supervisado por etiquetas y no por preferencias. La innovación principal es el formato de exportación hashner, que permite cargar el modelo desde Rust con `hashner::Model::load` y descargarlo con `hf download`.

## Capacidades

- Reconocimiento de entidades nombradas en alemán para las categorías PERSON, LOCATION y ORGANIZATION.
- Detección de información personal identificable (PII) orientada a anonimización y enmascarado.
- Exportación y carga mediante la librería Rust hashner, con API nativa (`hashner::Model::load`).
- Descarga directa desde Hugging Face con `hf download daescha/hashner-de-pii --local-dir models/de`.
- Variante ligera sin vectores (`hashner-de-pii-small`, 6 MB) para entornos con restricciones de tamaño.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo exclusivamente NER.

## Casos de uso

- Anonimización previa al entrenamiento: el modelo etiqueta nombres, lugares y organizaciones en corpus alemanes para sustituirlos por tokens genéricos antes de usar los datos en el entrenamiento de otros modelos, reduciendo el riesgo de memorización de PII.
- Cumplimiento del RGPD en pipelines de datos: integrado como paso de preprocesado, permite detectar y enmascarar datos personales en textos alemanes antes de almacenarlos o compartirlos, con el recall elevado que muestra en OpenPII (0,916 en PER, 0,906 en LOC).
- Filtrado de logs y tickets de soporte: el modelo puede procesar registros de atención al cliente en alemán para eliminar nombres y direcciones antes de enviarlos a sistemas de analítica o a terceros.
- Enmascarado en documentos jurídicos y administrativos: detección de partes, juzgados y localidades en expedientes alemanes para su publicación con datos personales redactados.
- Preprocesado para búsqueda y analítica: extracción de entidades PERSON/LOC/ORG en noticias o informes alemanes para construir índices y grafos de entidades, aprovechando la mejora de recall sobre el modelo base de spaCy.
- Despliegue en servicios Rust de baja latencia: al cargarse con hashner, el modelo puede integrarse en un microservicio Rust que reciba texto y devuelva los spans de PII, sin depender de Python en producción.
- Detección de PII en correos y formularios: clasificación de campos libres en alemán para marcar automáticamente contenido sensible antes de su almacenamiento.

## Benchmarks y rendimiento

Resultados de recall/precisión publicados en la model card (formato recall/precision):

| Modelo | Gretel PER | Gretel LOC | Gretel ORG | OpenPII PER | OpenPII LOC |
|---|---|---|---|---|---|
| de_core_news_lg | 0,709/0,427 | 0,601/0,312 | 0,535/0,209 | 0,836/0,837 | 0,672/0,791 |
| hashner-de-pii | 0,816/0,498 | 0,872/0,567 | 0,770/0,365 | 0,916/0,985 | 0,906/0,923 |

La evaluación sobre OpenPII usa el split de validación y no solapa con los textos de entrenamiento. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales, que no aplican a un modelo NER.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,6 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; A100, H100, RTX 4090 o RTX 3060 no son necesarias por capacidad, pero pueden usarse para alto throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: librería Rust hashner (`hashner::Model::load`) y descarga con `hf download`; la variante `hashner-de-pii-small` de 6 MB reduce el footprint para entornos embebidos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Idiomas | Licencia | Recall/precisión (OpenPII PER) | Disponibilidad |
|---|---|---|---|---|---|
| hashner-de-pii | NER/PII | alemán | CC-BY-4.0 | 0,916/0,985 | Hugging Face, formato hashner |
| spaCy `de_core_news_lg` | NER general | alemán | MIT | 0,836/0,837 | spaCy, ampliamente desplegado |
| hashner-de-pii-small | NER/PII | alemán | CC-BY-4.0 | no disponible | Hugging Face, 6 MB sin vectores |

Frente al modelo base de spaCy, hashner-de-pii mejora el recall en todas las categorías evaluadas, a costa de una precisión algo menor en Gretel PER (0,498 frente a 0,427, en realidad superior) y con una precisión muy alta en OpenPII. La variante small prioriza tamaño sobre rendimiento, aunque no publica métricas propias.

## Limitaciones y advertencias

- Solo soporta alemán; no debe usarse con textos en otros idiomas.
- Cubre únicamente PERSON, LOCATION y ORGANIZATION; no detecta otras categorías de PII como números de teléfono, correos, IBAN o documentos de identidad.
- La precisión en Gretel ORG es baja (0,365), lo que implica un volumen notable de falsos positivos en organizaciones sobre ese dominio.
- Riesgo de alucinación de entidades: al ser un modelo NER, puede etiquetar fragmentos como entidades cuando no lo son, especialmente en textos con ruido o dominios distintos al de entrenamiento.
- El rendimiento en dominios no representados en Gretel, OpenPII o GermEval 2014 (por ejemplo, textos técnicos o jurídicos muy especializados) no está evaluado.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y respetar las atribuciones de OpenPII (Ai4Privacy/Ai Suisse SA) y GermEval 2014 (Benikova et al.).
- El modelo depende de la librería hashner y de su formato de exportación; no se distribuye en safetensors ni GGUF, lo que limita su uso con vLLM, llama.cpp u Ollama.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-de-pii
- Variante ligera: https://huggingface.co/daescha/hashner-de-pii-small
- Repositorio de la librería hashner: https://github.com/daescha/hashner
- Dataset OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- GermEval 2014 NER: https://sites.google.com/site/germeval2014ner/
- Modelo base spaCy `de_core_news_lg`: https://huggingface.co/spacy/de_core_news_lg
