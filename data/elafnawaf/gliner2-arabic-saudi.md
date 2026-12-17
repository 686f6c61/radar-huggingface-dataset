# Elafnawaf/gliner2-arabic-saudi

## Resumen

GLiNER2 Arabic · Saudi es un checkpoint de extracción de información basado en la arquitectura GLiNER2, desarrollado por el usuario Elafnawaf sobre el modelo base `fastino/gliner2.5-multi-v1`. Con 287.355.159 parámetros y un encoder mDeBERTa-v3, el modelo combina cuatro cabeceras (entidades, clasificación, extracción estructurada y relaciones) en un único encoder afinado específicamente para árabe saudí y del Golfo, además de árabe estándar e inglés.

El problema que resuelve es la brecha de idioma en las cabeceras de extracción: el modelo base había sido entrenado en inglés y otras lenguas europeas, de modo que su encoder había visto árabe pero sus cabeceras no. Este checkpoint entrena las cuatro cabeceras con supervisión en árabe (noticias, Wikipedia, SMS saudíes reales, tuits del Golfo, documentos oficiales y frases dialectales), permitiendo extracción zero-shot con esquemas escritos en árabe o en inglés.

Es relevante ahora porque cubre tareas de NER, detección de PII, clasificación y extracción de relaciones en dialecto saudí con un solo pase hacia delante y sin código específico por tarea, algo poco común en modelos de extracción para árabe dialectal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (boundary architecture) con encoder mDeBERTa-v3 |
| Parametros totales | 287.355.159 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar, en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura de fronteras (boundary architecture) de GLiNER2, que empareja directamente posiciones de inicio y fin, de modo que cualquier longitud de span que quepa en la ventana codificada es alcanzable, a diferencia de la arquitectura de spans limitada a `max_width: 8` tokens. El encoder es mDeBERTa-v3 y el checkpoint se construye sobre `fastino/gliner2.5-multi-v1`, con cuatro cabeceras: entidades, clasificación, extracción estructurada y relaciones. La metadata de registros (`occurrence_policy`, cardinalidad de campos, registros anclados) está activa.

El entrenamiento se realizó con supervisión en árabe procedente de múltiples datasets: `unimelb-nlp/wikiann`, `iahlt/arabic_ner_mafat`, `iabufarha/ar_sarcasm`, `arbml/ArSarcasm_v2`, `Qanadil/ArSAS_An_Arabic_Speech-Act_and_Sentiment_Corpus_of_Tweets`, `arbml/SANAD`, `evageon/IADD`, `Babelscape/SREDFM`, `Babelscape/REDFM`, `KhalidAlharbi377/pii-detection-multisource-en-saudi-arabic`, `AhmedSSabir/Gulf-Arabic-Tweets-2018-2020` y `HebArabNlpProject/ShamNER`. Los ejemplos de entrenamiento incluían esquemas en árabe y en inglés con la misma respuesta gold, lo que permite consultar el modelo en cualquiera de los dos idiomas. El autor indica que 25 de 33 conjuntos de extracción son significativamente mejores que el modelo base y ninguno peor, medido sobre datos held-out con decodificación idéntica.

## Capacidades

- Extracción de entidades nombradas (NER) zero-shot a partir de una lista de tipos de entidad, con offsets de caracteres y confianza opcionales.
- Clasificación de texto single-label y multi-label, con una o varias tareas simultáneas.
- Extracción estructurada: dado un esquema de registro (nombres de campo), devuelve un JSON cuyos valores son subcadenas del texto.
- Extracción de relaciones: dado un conjunto de tipos de relación, devuelve pares (head, tail).
- Soporte de esquemas en árabe y en inglés en el mismo modelo.
- Especialización en dialecto saudí y del Golfo, incluyendo prefijos adjuntos («و», «بـ», «لـ») que forman parte de la mención.
- Aplicaciones de detección de PII, SMS y detección de fraude según los tags del repositorio.
- No se menciona soporte de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Detección de PII en comunicaciones saudíes: el modelo extrae números de móvil, nombres, organizaciones y montos de SMS y mensajes reales del Golfo, con offsets y confianza para redacción automática antes de almacenar o enviar datos a terceros.
- Análisis de fraude en mensajes: combinando extracción de entidades (montos, cuentas bancarias, organizaciones) con clasificación de intención, se pueden filtrar SMS sospechosos en dialecto saudí sin reglas específicas por patrón.
- Procesamiento de documentos oficiales saudíes: extracción estructurada de campos (fechas, organismos, importes) a JSON directamente desde el texto, útil en pipelines de digitalización documental.
- Monitorización de redes sociales del Golfo: clasificación de sentimiento y actos de habla sobre tuits dialectales, con extracción simultánea de entidades relevantes (lugares, personas, organizaciones).
- Enriquecimiento de noticias y Wikipedia en árabe: NER y extracción de relaciones para construir grafos de conocimiento a partir de corpus árabes estándar.
- Búsqueda y filtrado semántico en corpus árabes: usar la cabecera de clasificación para etiquetar documentos por temas definidos en tiempo de inferencia, sin reentrenamiento.
- Anonimización de datasets: extracción de entidades sensibles con `include_spans=True` para sustituir menciones por marcadores antes de publicar corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. El autor menciona que 25 de 33 conjuntos de extracción son significativamente mejores que el modelo base y ninguno peor, pero no se proporcionan cifras concretas de F1 ni de accuracy en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 287M parámetros en safetensors, el peso en fp32 ronda 1,1 GB y en fp16/bf16 unos 0,6 GB, pero no se han publicado cifras oficiales de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño de parámetros sería viable en GPUs de consumo con suficiente VRAM, pero el dato no está publicado.
- Opciones de despliegue: la librería `gliner2` con extra `gliner2[local]` y la clase `AutoExtractor.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elafnawaf/gliner2-arabic-saudi | 287.355.159 | no disponible | NER, clasificación, extracción estructurada, relaciones | cc-by-sa-4.0 | Hugging Face |
| fastino/gliner2.5-multi-v1 (base) | no disponible | no disponible | NER, clasificación, extracción estructurada, relaciones | no disponible | Hugging Face |
| Otros modelos GLiNER2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá del modelo base declarado.

## Limitaciones y advertencias

- Requiere normalización previa obligatoria del texto: el splitter de palabras de GLiNER no maneja diacríticos árabes, que fragmentan la palabra en un token por carácter e invalidan los offsets; el tatweel (`ـ`) sí coincide con `\w` y queda pegado a la palabra. Es necesario eliminar diacríticos, tatweel y caracteres invisibles antes de la inferencia.
- La clase `GLiNER2.from_pretrained` es solo de spans y rechaza este checkpoint; hay que usar `AutoExtractor`.
- Riesgo de alucinación en extracción zero-shot con tipos de entidad no vistos durante el entrenamiento; el autor advierte que el modelo es zero-shot en principio pero solo se ha medido sobre lo afinado.
- Cobertura lingüística limitada a árabe y inglés; el rendimiento en otros dialectos árabes distintos del saudí y del Golfo no está documentado.
- Licencia cc-by-sa-4.0: permite uso comercial pero exige compartir derivados bajo la misma licencia y atribución, lo que puede ser restrictivo en productos propietarios.
- No se han publicado cifras de benchmarks ni requisitos de hardware, lo que dificulta estimar rendimiento en producción.
- El modelo está orientado a token-classification; no se documentan capacidades generativas, de razonamiento ni multimodales.

## Enlaces

- https://huggingface.co/Elafnawaf/gliner2-arabic-saudi
- https://github.com/fastino-ai/GLiNER2
- https://huggingface.co/fastino/gliner2.5-multi-v1
