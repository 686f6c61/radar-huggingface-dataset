# Elafnawaf/gliner2-arabic-saudi

## Resumen

GLiNER2 Arabic · Saudi es un checkpoint de extracción de información construido sobre la arquitectura GLiNER2 (boundary architecture) y afinado por el usuario Elafnawaf a partir del modelo base `fastino/gliner2.5-multi-v1`. Con 287 millones de parámetros y un encoder mDeBERTa-v3, el modelo resuelve cuatro tareas de extracción en un único forward pass: reconocimiento de entidades (NER), clasificación de texto, extracción estructurada según un esquema de campos y extracción de relaciones. Su especialización es el árabe, y en particular el árabe saudí y del Golfo, tanto en registro formal (noticias, Wikipedia, documentos oficiales) como en registro coloquial (SMS reales, tuits dialectales).

El problema que aborda es concreto: el modelo base había sido entrenado en inglés y otras lenguas europeas, de modo que su encoder había visto árabe pero sus cabezas de extracción no. Este checkpoint reentrena las cuatro cabezas con supervisión en árabe, incluyendo esquemas de etiquetas en árabe y en inglés con la misma respuesta dorada, de forma que el modelo responde en cualquiera de los dos idiomas. El esquema forma parte de la entrada, lo que permite plantear tareas zero-shot con tipos de entidad no vistos durante el entrenamiento.

Es relevante para desarrolladores que necesitan extraer información de texto árabe real sin disponer de un pipeline específico por tarea: detección de PII, análisis de fraude en SMS, clasificación de sentimiento en dialecto o extracción de registros estructurados a partir de documentos. La arquitectura de fronteras (boundary) permite spans de cualquier longitud dentro de la ventana codificada, a diferencia de la arquitectura de spans clásica limitada a `max_width: 8`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GLiNER2 boundary architecture con encoder mDeBERTa-v3 |
| Parámetros totales | 287.355.159 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe (ar), inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Librería | gliner2 |
| Pipeline | token-classification |
| Modelo base | fastino/gliner2.5-multi-v1 |
| Tamaño del repositorio | 3,5 GB |
| Descargas | 107 |
| Fecha de creación | 2026-10-04 |
| Última actualización | 2026-11-29 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GLiNER2 de tipo boundary, que empareja directamente posiciones de inicio y fin de span en lugar de deslizar una ventana de anchura fija. Esto permite alcanzar cualquier longitud de span que quepa en la ventana codificada, sin la limitación de `max_width: 8` de la arquitectura de spans. El encoder es mDeBERTa-v3, sobre el que se montan cuatro cabezas independientes: entidades, clasificación (monoetiqueta o multietiqueta por tarea), extracción estructurada según un esquema de campos y relaciones (pares cabeza-cola por tipo). El esquema de la tarea se introduce como texto en la entrada, por lo que el modelo debe haber visto esquemas en árabe para responder a ellos.

El entrenamiento parte de `fastino/gliner2.5-multi-v1` y afina las cuatro cabezas con supervisión en árabe. Los datos citados en la model card incluyen WikiANN, Arabic NER Mafat, ArSarcasm y ArSarcasm v2, ArSAS, SANAD, IADD, SREDFM, REDFM, un corpus de detección de PII en inglés y árabe saudí, tuits del Golfo 2018-2020 y ShamNER. Los ejemplos de entrenamiento llevaban un esquema en árabe (por ejemplo, `المشاعر` con etiquetas `إيجابي / سلبي / محايد`) o su equivalente en inglés, con la misma respuesta dorada, de modo que el modelo final responde a esquemas en ambos idiomas. La model card indica que 25 de 33 conjuntos de extracción mejoran significativamente respecto al modelo base y ninguno empeora, medido sobre datos reservados con decodificación idéntica. No se especifican en la información disponible el número de tokens de entrenamiento ni si se aplicaron RLHF o DPO.

## Capacidades

- Extracción de entidades nombradas (NER) zero-shot: se le pasa una lista de tipos de entidad en árabe, inglés o ambos, y devuelve todos los spans de cada tipo.
- Extracción de entidades con offsets de carácter y puntuación de confianza, útil para redacción y anonimización.
- Clasificación de texto monoetiqueta y multietiqueta, con una o varias tareas simultáneas, cada una con su conjunto de etiquetas.
- Extracción estructurada: dado un esquema de campos, devuelve un registro JSON cuyos valores son subcadenas del texto de entrada.
- Extracción de relaciones: dada una lista de tipos de relación, devuelve pares (cabeza, cola) por tipo.
- Manejo de dialecto saudí y del Golfo, incluyendo prefijos árabes adheridos («و», «بـ», «لـ») que forman parte de la mención.
- Soporte de esquemas en árabe y en inglés con la misma respuesta, gracias al entrenamiento bilingüe del esquema.
- Capacidad zero-shot para tipos no vistos, aunque el rendimiento medido se refiere a los tipos afinados.
- Soporte de metadatos de registro (`occurrence_policy`, cardinalidad de campo, registros anclados).
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento explícito según la información disponible.

## Casos de uso

- Detección y redacción de PII en textos árabes: el modelo extrae números de móvil, nombres y organizaciones con offsets de carácter y confianza, lo que permite sustituir los spans por marcadores en un pipeline de anonimización antes de almacenar o enviar datos.
- Análisis de fraude en SMS: con entrenamiento sobre SMS saudíes reales, el modelo puede extraer importes, números de cuenta, entidades bancarias y fechas de mensajes sospechosos, y clasificar el mensaje por categoría de riesgo en una sola pasada.
- Procesamiento de documentos oficiales saudíes: la extracción estructurada por esquema de campos permite convertir contratos o comunicaciones en registros JSON con valores literales del texto, sin código específico por tipo de documento.
- Monitorización de redes sociales en dialecto del Golfo: clasificación de sentimiento y actos de habla sobre tuits, con esquemas en árabe (`المشاعر` → `إيجابي / سلبي / محايد`), aprovechando el entrenamiento sobre ArSarcasm y ArSAS.
- Construcción de bases de conocimiento: la extracción de relaciones (cabeza, cola) por tipo permite poblar grafos de entidades a partir de noticias en árabe estándar, usando tipos de relación definidos en el momento de la inferencia.
- Enriquecimiento de atención al cliente: a partir de transcripciones o correos en árabe, extraer persona, organización, lugar, importe y fecha para enrutar tickets o rellenar formularios internos con un único modelo en lugar de varios clasificadores.
- Normalización de datos para analítica: extracción de entidades y campos estructurados de tuits y noticias para alimentar cuadros de mando, con esquemas bilingües que permiten reutilizar el mismo modelo en equipos que trabajan en inglés y en árabe.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica que 25 de 33 conjuntos de extracción mejoran significativamente respecto al modelo base y ninguno empeora, sobre datos reservados y con decodificación idéntica, pero no se proporcionan los valores de F1 ni de accuracy por conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: con 287 millones de parámetros en precisión completa (fp32) serían aproximadamente 1,15 GB solo de pesos; en fp16 alrededor de 0,6 GB. El repositorio ocupa 3,5 GB, lo que sugiere que incluye pesos en varios formatos o precisión. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería poder ejecutar el modelo en fp16, incluyendo GTX 1650, RTX 3050 y superiores. Para lotes grandes o despliegue concurrente se recomiendan RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño del modelo.
- Opciones de despliegue: la librería oficial es `gliner2` con `AutoExtractor` (instalación mediante `pip install "gliner2[local]"`). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Tareas |
|---|---|---|---|---|---|
| Elafnawaf/gliner2-arabic-saudi | 287 M | no disponible | ar, en | CC BY-SA 4.0 | NER, clasificación, extracción estructurada, relaciones |
| fastino/gliner2.5-multi-v1 (base) | no disponible | no disponible | multilingüe | no disponible | NER, clasificación, extracción estructurada, relaciones |
| GLiNER clásico (span architecture) | no disponible | no disponible | multilingüe | no disponible | NER principalmente, con `max_width: 8` |

La comparación con alternativas de NER árabe específicas (por ejemplo, modelos CAMeL o AraBERT afinados para NER) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El divisor de palabras de GLiNER es `\w+(?:[-_]\w+)*|\S`, y `\w` de Python no cubre los diacríticos árabes: una palabra con vocales se fragmenta en un token por carácter y los offsets de span posteriores quedan sin sentido. Es obligatorio normalizar (eliminar diacríticos, tatweel y caracteres invisibles) antes de la inferencia.
- El tatweel (`ـ`) sí coincide con `\w` y permanece adherido a la palabra real si no se elimina, lo que puede alterar los spans.
- `GLiNER2.from_pretrained` es solo para arquitectura de spans y rechaza este checkpoint; hay que usar `AutoExtractor.from_pretrained`.
- El rendimiento medido se refiere a los tipos de entidad y esquemas afinados; el comportamiento zero-shot con tipos no vistos no está cuantificado en la información disponible.
- No se especifican sesgos conocidos ni tasas de alucinación en la información proporcionada. Al ser un extractor, los valores devueltos son subcadenas del texto, lo que reduce el riesgo de invención, pero la clasificación y las relaciones sí pueden ser incorrectas.
- La licencia CC BY-SA 4.0 permite uso comercial pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- El modelo solo cubre árabe e inglés; no se ha validado en otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar el procesamiento de documentos largos.
- El número de descargas (107) y la ausencia de likes sugieren una validación comunitaria limitada; conviene evaluar sobre datos propios antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elafnawaf/gliner2-arabic-saudi
- Repositorio GLiNER2: https://github.com/fastino-ai/GLiNER2
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1
