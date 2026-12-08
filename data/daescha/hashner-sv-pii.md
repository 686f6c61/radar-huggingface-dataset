# daescha/hashner-sv-pii

## Resumen

hashner-sv-pii es un modelo de reconocimiento de entidades nombradas (NER) especializado en sueco, orientado a la detección de datos personales (PII). Lo desarrolla el autor independiente daescha y se distribuye en el formato de exportación de hashner, una librería propia escrita en Rust. El modelo parte de la base multilingüe `spacy/xx_ent_wiki_sm` (MIT) y se afina para etiquetar las clases PERSON, LOCATION y ORGANIZATION en texto sueco.

El problema que aborda es la anonimización y el filtrado de PII en corpus suecos, una tarea crítica para cumplir con normativas de protección de datos. La relevancia del modelo está en su enfoque de destilación: se entrena sobre texto etiquetado automáticamente con GLiNER (corpus Gretel y Wikipedia sueca) más spans dorados de OpenPII, lo que permite mejorar sustancialmente la precisión respecto a la base sin necesidad de un corpus anotado manualmente a gran escala.

Se trata de un modelo pequeño (hereda la arquitectura de `xx_ent_wiki_sm`, un pipeline de spaCy con embedding de tokens y componente NER) y no de un LLM generativo. Su repo en Hugging Face ocupa 0.0 GB, lo que confirma un tamaño muy reducido, adecuado para inferencia en CPU y para integrarse en pipelines de procesamiento de texto a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline NER de spaCy (base `xx_ent_wiki_sm`), exportado a formato hashner |
| Parametros totales | no disponible (repo de 0.0 GB; modelo de tamaño muy reducido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitado por la ventana del componente NER de spaCy) |
| Tipos de cuantizacion | no disponible (formato de exportación propio de hashner) |
| Idiomas soportados | sueco (sv) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | formato hashner (exportación propia); modelo base en formato spaCy |
| Libreria | hashner |
| Modelo base | spacy/xx_ent_wiki_sm |
| Datasets de entrenamiento | ai4privacy/pii-masking-openpii-1.5m, wikimedia/wikipedia |
| Region | us |

## Arquitectura y entrenamiento

El modelo es un afinamiento del componente NER del pipeline multilingüe `xx_ent_wiki_sm` de spaCy, que combina embeddings de tokens con un clasificador de entidades sobre una arquitectura de red neuronal ligera. No es un transformer generativo ni un modelo MoE: se trata de un extractor de entidades secuencial, pensado para etiquetar spans de texto con las clases PERSON, LOCATION y ORGANIZATION.

El entrenamiento sigue un esquema de destilación: se generan etiquetas automáticas con GLiNER sobre texto del corpus Gretel y de Wikipedia en sueco, y se combinan con spans dorados del dataset OpenPII 1.5M de Ai4Privacy. La evaluación reportada por el autor se hace con la propia librería hashner, y el conjunto de evaluación de OpenPII proviene del split de validación, por lo que no solapa con los textos de entrenamiento. El código de entrenamiento y preparación de datos está disponible en el repositorio `pii-distill` del autor.

## Capacidades

- Reconocimiento de entidades nombradas en sueco para las clases PERSON, LOCATION y ORGANIZATION.
- Detección de PII orientada a anonimización y filtrado de datos personales.
- Etiquetado de spans a nivel de token, apto para procesamiento por lotes de grandes corpus.
- Integración mediante la librería hashner (Rust) y descarga con `hf download`.
- No soporta generación de texto, razonamiento, código ni matemáticas (no es un modelo generativo).
- No dispone de tool calling ni de capacidades de agente.
- Capacidad multilingüe limitada: aunque la base es multilingüe, el afinamiento está orientado solo al sueco.

## Casos de uso

- Anonimización de corpus suecos: el modelo etiqueta PERSON, LOCATION y ORGANIZATION para enmascarar PII antes de publicar o compartir datasets, con precisión reportada de 0.844 en OpenPII PER y 0.953 en OpenPII LOC.
- Cumplimiento de protección de datos (GDPR): integrado en pipelines de preprocesado para detectar y redactar datos personales en documentos suecos antes de su almacenamiento o envío a terceros.
- Limpieza de logs y registros: filtrado de nombres y ubicaciones en trazas de aplicaciones antes de exportarlas a sistemas de analítica.
- Enriquecimiento de datos para búsqueda: extracción de entidades de artículos de Wikipedia sueca u otros textos para construir índices o grafos de conocimiento.
- Preprocesado para entrenamiento de LLM: eliminación de PII de corpus suecos antes de usarlos en el ajuste de modelos generativos.
- Moderación y revisión de contenido: detección de organizaciones y localizaciones en textos generados por usuarios para tareas de clasificación y control editorial.
- Investigación lingüística: análisis de densidad y distribución de entidades en corpus suecos a bajo coste computacional gracias al reducido tamaño del modelo.

## Benchmarks y rendimiento

Resultados de recall/precision reportados por el autor con la librería hashner:

| Modelo | Gretel PER | Gretel LOC | Gretel ORG | OpenPII PER | OpenPII LOC |
|---|---|---|---|---|---|
| xx_ent_wiki_sm | .639/.211 | .565/.161 | .512/.221 | .692/.425 | .252/.452 |
| hashner-sv-pii | .713/.524 | .879/.658 | .715/.456 | .681/.844 | .616/.953 |

La mejora es especialmente notable en precisión (precision) sobre OpenPII (de .425 a .844 en PER y de .452 a .953 en LOC) y en recall de LOC en Gretel (de .565 a .879). El recall de PER en OpenPII baja ligeramente (.692 a .681), lo que indica un compromiso hacia mayor precisión en esa clase.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repo (0.0 GB) y la arquitectura de spaCy, la inferencia puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no necesarias; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente si se desea acelerar el procesamiento por lotes.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: librería hashner (Rust) mediante `hashner::Model::load`; el modelo base spaCy puede desplegarse con spaCy. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hashner-sv-pii | NER (spaCy afinado) | sueco | PER, LOC, ORG | CC-BY-SA-4.0 | Hugging Face |
| spacy/xx_ent_wiki_sm | NER multilingüe | multilingüe | PER, LOC, ORG, MISC | MIT | spaCy / Hugging Face |
| GLiNER (usado para etiquetado) | NER zero-shot | multilingüe | configurable | no disponible | Hugging Face |

La comparativa directa de rendimiento con GLiNER no se ha publicado en la información disponible. Frente a su base `xx_ent_wiki_sm`, hashner-sv-pii mejora de forma clara en precisión para sueco, a costa de especializarse en un único idioma.

## Limitaciones y advertencias

- Solo cubre sueco; no debe usarse con otros idiomas sin reentrenamiento.
- Solo detecta tres clases (PERSON, LOCATION, ORGANIZATION); no cubre otras categorías de PII como correos, teléfonos, documentos de identidad o direcciones.
- Riesgo de falsos positivos y negativos inherente a un modelo destilado con etiquetas automáticas de GLiNER; se recomienda validación humana en flujos sensibles.
- La licencia CC-BY-SA-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; revisar compatibilidad para uso comercial.
- El modelo base `xx_ent_wiki_sm` es MIT, pero los datos de entrenamiento (OpenPII CC-BY-4.0 y Wikipedia CC-BY-SA-4.0) imponen condiciones de atribución.
- Sin datos publicados de latencia, throughput ni comportamiento en dominios distintos al de entrenamiento.
- El formato de pesos es propio de hashner; no es directamente compatible con ecosistemas estándar como GGUF o safetensors.
- Sin descargas ni likes registrados en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-sv-pii
- Librería hashner: https://github.com/daescha/hashner
- Código de entrenamiento y preparación de datos: https://github.com/daescha/pii-distill
- Dataset OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Modelo base spaCy `xx_ent_wiki_sm`: https://huggingface.co/spacy/xx_ent_wiki_sm
