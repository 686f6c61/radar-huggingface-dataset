# hafsteinn/IceBERT-ner-is-en

## Resumen

IceBERT-ner-is-en es un modelo encoder de tipo RoBERTa especializado en reconocimiento de entidades nombradas (NER), desarrollado por el usuario hafsteinn a partir del encoder islandés mideind/IceBERT de Miðeind. El modelo se ha afinado de forma simultánea sobre corpus islandeses (MIM-GOLD-NER) e ingleses (OntoNotes 5, CoNLL-2003 y Few-NERD), con el objetivo de ofrecer un etiquetador NER bilingüe islandés-inglés con un esquema unificado de ocho tipos de entidad. Con 123,8 millones de parámetros, es un modelo compacto pensado para inferencia eficiente en producción.

El interés del modelo reside en su enfoque de entrenamiento equilibrado: ambos idiomas cuentan con aproximadamente 800.000 tokens de palabra en el conjunto de entrenamiento, lo que evita el desequilibrio típico hacia el inglés. Además, el autor documenta de forma explícita el efecto del entrenamiento multilingüe sobre el rendimiento monolingüe, mostrando que la inclusión de datos ingleses apenas degrada la puntuación en islandés (F1 de nombres de 95,3 a 94,7) mientras mejora sustancialmente el rendimiento en inglés.

El modelo forma parte de un experimento más amplio que compara tres encoders IceBERT y tres encoders ModernBERT islandeses con la misma receta de afinamiento. Se distribuye bajo licencia CC-BY-4.0 y es compatible con la librería transformers mediante la tarea token-classification.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (base: mideind/IceBERT) |
| Parametros totales | 123.864.593 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | islandés (is), inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo RoBERTa, heredado de mideind/IceBERT (Snæbjarnarson et al., 2022), afinado para token-classification. La cabeza de clasificación emite etiquetas B-/I- para ocho tipos de entidad: Person, Location, Organization, Miscellaneous, Date, Time, Money y Percent, con el mismo esquema para ambos idiomas.

El entrenamiento combina 799.915 tokens de palabra islandeses (split de entrenamiento de MIM-GOLD-NER, el mismo que usó el paper de IceBERT) con 799.957 tokens ingleses en 42.598 frases: la totalidad del split de entrenamiento de CoNLL-2003 (203.618 tokens) y muestras aleatorias de OntoNotes 5 (298.178) y Few-NERD (298.161). Las etiquetas de los corpus ingleses se mapearon al esquema de ocho tipos (por ejemplo, GPE, LOC y FAC a Location; NORP, PRODUCT, EVENT, WORK_OF_ART, LAW y LANGUAGE a Miscellaneous; CARDINAL, ORDINAL y QUANTITY a ninguna entidad). Para CoNLL-2003 y Few-NERD, que no anotan fechas, horas ni cantidades, se permitió que un token sin entidad fuera O o cualquier etiqueta de Date, Time, Money o Percent, de modo que el modelo no aprendiera que las fechas inglesas no son entidades. No se menciona en la información disponible el uso de RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Reconocimiento de entidades nombradas en islandés e inglés con un esquema unificado de ocho tipos.
- Detección de nombres de persona, ubicación y organización ("names") con F1 elevado en ambos idiomas.
- Extracción de expresiones de fecha, hora, dinero y porcentaje.
- Clasificación de entidades misceláneas (obras, eventos, productos, nacionalidades, etc.) mediante el tipo Miscellaneous.
- Procesamiento de texto en ejecución continua (running text) mediante pipeline con aggregation_strategy="simple".
- Etiquetado a nivel de subtoken con agregación posterior a nivel de palabra.
- No soporta tool calling, function calling, generación de texto, razonamiento multi-step ni capacidades multimodales: es un modelo exclusivamente discriminativo de etiquetado de tokens.

## Casos de uso

- Extracción de entidades en medios islandeses: el modelo permite procesar artículos de noticias en islandés y extraer automáticamente personas, organizaciones y ubicaciones para construir índices de entidades o bases de datos de seguimiento informativo, gracias a su F1 de nombres de 94,8 en MIM-GOLD-NER.
- Anonimización y seudonimización de documentos: la detección fiable de nombres de persona (F1 de 96,8 en islandés) permite sustituir identificadores personales en textos clínicos, jurídicos o administrativos antes de su publicación o compartición.
- Enriquecimiento de corpus bilingües: al compartir esquema de etiquetas entre islandés e inglés, el modelo facilita la anotación coherente de corpus paralelos y la construcción de recursos alineados de entidades.
- Procesamiento de documentos financieros: la extracción de Money, Percent, Date y Organization permite automatizar la captura de datos en informes económicos y comunicados de prensa en ambos idiomas.
- Búsqueda semántica y motores de recuperación: la indexación de entidades detectadas mejora la precisión de búsquedas facetadas por persona, organización o lugar en repositorios documentales islandeses.
- Preprocesamiento para pipelines de PLN: el modelo puede actuar como componente previo en sistemas de resolución de correferencia, extracción de relaciones o construcción de grafos de conocimiento, aportando menciones de entidad etiquetadas y con límites de span.
- Moderación y análisis de contenido en comunidades bilingües: la detección de organizaciones y ubicaciones en textos generados por usuarios permite clasificar y filtrar contenido según entidades mencionadas.

## Benchmarks y rendimiento

F1 a nivel de entidad (span y tipo exactos) en los conjuntos de test; media de dos formas de presentar la frase (palabras pre-segmentadas y texto continuo):

| Conjunto de test | Nombres | Person | Todos los tipos anotados |
|---|---|---|---|
| MIM-GOLD-NER (islandés) | 94,8 | 96,8 | 93,7 |
| OntoNotes 5 (inglés) | 84,2 | 88,6 | 81,1 |
| CoNLL-2003 (inglés) | 89,2 | 93,9 | 87,3 |
| Few-NERD (inglés, 6.000 frases) | 75,7 | 84,2 | 72,3 |

A través de pipeline con aggregation_strategy="simple" sobre texto continuo: nombres F1 93,3 y Person F1 96,5 en MIM-GOLD-NER; nombres F1 86,8 y Person F1 91,6 en CoNLL-2003.

F1 por tipo en MIM-GOLD-NER (texto continuo):

| Tipo | Entidades en test | F1 |
|---|---|---|
| Date | 554 | 94,8 |
| Location | 934 | 95,1 |
| Miscellaneous | 673 | 86,1 |
| Money | 122 | 95,1 |
| Organization | 924 | 90,8 |
| Percent | 86 | 98,8 |
| Person | 1660 | 96,8 |
| Time | 128 | 94,3 |

Efecto del entrenamiento bilingüe sobre F1 de nombres (media de dos semillas de afinamiento):

| Entrenado con | MIM-GOLD-NER | OntoNotes 5 | CoNLL-2003 | Few-NERD |
|---|---|---|---|---|
| Islandés | 95,3 | 63,0 | 64,5 | 58,0 |
| Inglés | 82,1 | 83,9 | 89,3 | 76,1 |
| Ambos | 94,7 | 84,4 | 89,4 | 75,8 |

Nota: los tipos de los corpus ingleses se mapearon al esquema de ocho tipos, por lo que estas cifras no son comparables con las publicadas sobre los conjuntos de etiquetas originales.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,5 GB de pesos; en fp16, unos 0,25 GB; en int8, unos 0,13 GB. Con overhead de activaciones y batch, cabe holgadamente en menos de 1-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; también funciona en CPU con latencia aceptable para lotes pequeños.
- Cabe en cualquier GPU consumer, incluidas integradas con suficiente memoria compartida, y en CPU.
- Opciones de despliegue: transformers pipeline, TGI (Text Generation Inference no aplica a clasificación, pero sí servidores de inferencia tipo TorchServe o FastAPI), ONNX Runtime y llama.cpp no aplica (no es un modelo generativo GGUF). Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (123,8 M de parámetros) se espera un throughput alto en GPU y procesamiento en tiempo real de frases individuales en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| hafsteinn/IceBERT-ner-is-en | 123,8 M | no disponible | is, en | CC-BY-4.0 | NER bilingüe con esquema unificado de 8 tipos |
| mideind/IceBERT (base) | no disponible | no disponible | is | no disponible | Encoder base sin cabeza NER; requiere afinamiento |
| Encoders ModernBERT islandeses del mismo experimento | no disponible | no disponible | is (y en en el experimento) | no disponible | Misma receta; comparados en la tabla del autor (resultados no incluidos en la información disponible) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- El modelo solo cubre islandés e inglés; no se ha entrenado para otros idiomas y su rendimiento fuera de estos será deficiente.
- Es un modelo discriminativo de etiquetado de tokens: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir falsos positivos y negativos en la detección de entidades, especialmente en textos de dominio muy distinto al de entrenamiento.
- Los corpus de entrenamiento (noticias, OntoNotes, Few-NERD) pueden introducir sesgos de dominio y de anotación; el rendimiento en textos técnicos, legales o informales puede degradarse.
- Las puntuaciones en corpus ingleses no son comparables con las publicadas sobre los conjuntos de etiquetas originales, debido al mapeo de tipos realizado.
- El esquema de ocho tipos es fijo; no se pueden obtener tipos adicionales sin reentrenamiento.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor del modelo y el paper de IceBERT (Snæbjarnarson et al., 2022) y el protocolo de arXiv:2610.36230.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validación por la comunidad es aún inexistente.
- El pipeline puede devolver spans que empiezan con un espacio previo a la palabra; se recomienda aplicar .strip() como indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hafsteinn/IceBERT-ner-is-en
- Encoder base: https://huggingface.co/mideind/IceBERT
- Paper del protocolo de afinamiento y evaluación: https://arxiv.org/abs/2610.36230
