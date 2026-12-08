# hafsteinn/IceBERT-large-ner-is-en

## Resumen

IceBERT-large-ner-is-en es un modelo de reconocimiento de entidades nombradas (NER) obtenido por ajuste fino del encoder `mideind/IceBERT-large` de Miðeind. Lo desarrolla el usuario de Hugging Face `hafsteinn` y resuelve la extracción de entidades en islandés e inglés de forma simultánea con un único conjunto de etiquetas, lo que permite procesar corpus bilingües sin cambiar de modelo ni de esquema de anotación.

Se trata de un transformer tipo RoBERTa (arquitectura encoder-only) con 354.056.209 parámetros, distribuido en safetensors y cargable con las clases estándar de `transformers`. Marca ocho tipos de entidad con etiquetas B-/I-: Person, Location, Organization, Miscellaneous, Date, Time, Money y Percent, idénticas en ambos idiomas.

Su relevancia radica en el protocolo de entrenamiento: se equilibró el número de tokens de cada idioma (799.915 en islandés y 799.957 en inglés) y se mapearon los esquemas de OntoNotes 5, CoNLL-2003 y Few-NERD a las ocho etiquetas comunes. El resultado es un modelo que conserva el rendimiento en islandés (F1 de nombres 95,2 en MIM-GOLD-NER) mientras añade competencia real en inglés (F1 de nombres 90,0 en CoNLL-2003).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only tipo RoBERTa (base: mideind/IceBERT-large) |
| Parametros totales | 354.056.209 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | islandés (is), inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `mideind/IceBERT-large`, un encoder transformer de tipo RoBERTa entrenado para islandés (Snæbjarnarson et al., 2022). Sobre esa base se aplica una cabeza de clasificación de tokens (`token-classification`) con ocho tipos de entidad y esquema B-/I-. El ajuste fino y la evaluación siguen el protocolo del paper arXiv:2610.36230.

Los datos de entrenamiento están balanceados por idioma: 799.915 tokens de palabra en islandés (split de entrenamiento de MIM-GOLD-NER, el mismo que usó el paper de IceBERT) y 799.957 tokens en inglés repartidos en 42.598 frases (todo el split de entrenamiento de CoNLL-2003, 203.618 tokens, más muestras aleatorias de OntoNotes 5 con 298.178 tokens y de Few-NERD con 298.161). Se aplicó un mapeo explícito de etiquetas: en OntoNotes, PERSON a Person; GPE, LOC y FAC a Location; ORG a Organization; DATE, TIME, MONEY y PERCENT sin cambios; NORP, PRODUCT, EVENT, WORK_OF_ART, LAW y LANGUAGE a Miscellaneous; CARDINAL, ORDINAL y QUANTITY a ninguna entidad. En CoNLL-2003 se usan PER, LOC, ORG y MISC; en Few-NERD, person, location y building a Location, organization, y art, product, event y cuatro tipos "other" a Miscellaneous, dejando el resto fuera de la pérdida. Para CoNLL-2003 y Few-NERD, que no anotan fechas, horas ni importes, se permitió que un token sin entidad fuera O o cualquier etiqueta Date, Time, Money o Percent, de modo que el modelo no aprendiera a suprimir esas categorías. No se documenta en la información disponible el uso de RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Reconocimiento de entidades nombradas en islandés e inglés con un esquema unificado de ocho tipos.
- Extracción de nombres de persona, ubicación y organización (evaluada de forma agregada como "names").
- Detección de expresiones temporales (Date, Time) y cantidades monetarias y porcentuales (Money, Percent).
- Clasificación de entidades misceláneas (obras, eventos, productos, leyes, idiomas, grupos).
- Procesamiento de texto en ejecución directa mediante `pipeline("token-classification")` con `aggregation_strategy="simple"`.
- Manejo de texto con palabras pre-segmentadas o como texto corrido (el autor reporta métricas para ambas formas de entrada).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Extracción de entidades en medios islandeses: procesar artículos de prensa para poblar una base de datos de personas, organizaciones y lugares citados, aprovechando el F1 de 95,2 en nombres sobre MIM-GOLD-NER.
- Anonimización de datos personales: detectar nombres de persona y organizaciones en textos islandeses antes de publicar corpus o registros, con la etiqueta Person como señal principal.
- Enriquecimiento de corpus bilingües: etiquetar de forma homogénea documentos que mezclan islandés e inglés sin necesidad de enrutar por idioma, gracias al esquema de ocho tipos compartido.
- Análisis financiero y de mercado: extraer Money y Percent de comunicados y noticias para alimentar paneles de seguimiento de magnitudes económicas.
- Indexación de archivos y bibliotecas: identificar obras (Miscellaneous), autores (Person) y fechas (Date) en fichas y catálogos, como en el ejemplo del autor con "Sjálfstætt fólk" y "Halldór Laxness".
- Normalización de entidades en pipelines de datos en inglés: usar CoNLL-2003 y OntoNotes como referencia para tareas de extracción sobre texto periodístico y corpora generales, con F1 de nombres de 90,0 y 85,5 respectivamente.
- Preprocesado para sistemas de respuesta a preguntas o RAG: detectar entidades en los documentos recuperados para resaltar y filtrar pasajes relevantes antes de pasarlos a un modelo generativo.

## Benchmarks y rendimiento

F1 a nivel de entidad (span y tipo exactos) en los conjuntos de test; cada cifra es la media de dos formas de presentar la frase (palabras pre-segmentadas y texto corrido).

| Conjunto de test | names | Person | todos los tipos anotados |
|---|---|---|---|
| MIM-GOLD-NER (islandés) | 95,2 | 97,1 | 94,0 |
| OntoNotes 5 (inglés) | 85,5 | 89,0 | 82,4 |
| CoNLL-2003 (inglés) | 90,0 | 95,0 | 87,9 |
| Few-NERD (inglés, 6.000 frases) | 76,3 | 84,7 | 73,1 |

F1 por tipo en MIM-GOLD-NER (texto corrido):

| Tipo | Entidades en test | F1 |
|---|---|---|
| Date | 554 | 94,8 |
| Location | 934 | 95,0 |
| Miscellaneous | 673 | 85,8 |
| Money | 122 | 94,2 |
| Organization | 924 | 91,7 |
| Percent | 86 | 98,9 |
| Person | 1660 | 97,2 |
| Time | 128 | 95,0 |

Comparación del efecto de los datos de entrenamiento (F1 de nombres, media de dos semillas de ajuste fino):

| Entrenado con | MIM-GOLD-NER | OntoNotes 5 | CoNLL-2003 | Few-NERD |
|---|---|---|---|---|
| Islandés | 95,5 | 67,9 | 67,3 | 63,6 |
| Inglés | 80,2 | 84,7 | 89,5 | 76,2 |
| Ambos | 95,2 | 84,9 | 89,8 | 76,5 |

A través de `pipeline(..., aggregation_strategy="simple")` sobre texto corrido y con spans recortados: F1 de nombres 93,2 y F1 de Person 95,7 en MIM-GOLD-NER; F1 de nombres 86,6 y F1 de Person 92,2 en CoNLL-2003. El autor advierte que CoNLL-2003 y Few-NERD no anotan fechas, horas ni importes, y que los tipos de los corpus ingleses se mapearon a los ocho tipos, por lo que estas cifras no son comparables con las publicadas sobre los conjuntos de etiquetas originales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,4 GB de pesos, más el estado del optimizador y activaciones según el lote; con 354 millones de parámetros, un lote pequeño cabe holgadamente en 4 GB.
- En fp16/bf16 la huella de pesos baja a unos 0,7 GB; la cuantización a 8 bits reduce aún más el consumo, aunque el autor no documenta configuraciones específicas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16 con lotes moderados (RTX 3050, RTX 4060, T4). Para throughput alto en servidor, A100, H100 o L4.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: `transformers` (pipeline de token-classification), vLLM no aplica de forma nativa a encoders de clasificación, TGI para tareas de clasificación/extracción, y ONNX Runtime o TorchScript para exportación; no se documenta soporte de llama.cpp ni Ollama, orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas en la información proporcionada para construir una comparativa numérica fiable. Como referencia cualitativa, el autor compara este modelo con otros cinco del mismo experimento: tres encoders ModernBERT islandeses y tres encoders IceBERT, todos ajustados con la misma receta. La tabla de resultados del autor muestra que la variante IceBERT-large con datos bilingües alcanza F1 de nombres de 95,2 en MIM-GOLD-NER, 84,9 en OntoNotes 5, 89,8 en CoNLL-2003 y 76,5 en Few-NERD, valores que el autor presenta como referencia frente a las demás variantes del experimento. No se dispone de los números de esos otros cinco modelos en esta ficha, por lo que la comparación cuantitativa con alternativas externas (por ejemplo, modelos NER multilingües genéricos) queda como no disponible.

## Limitaciones y advertencias

- El modelo solo cubre islandés e inglés; no se ha entrenado ni evaluado en otras lenguas.
- Los tipos de los corpus ingleses se remapearon a las ocho etiquetas, por lo que los F1 reportados no son directamente comparables con los publicados sobre los esquemas originales de CoNLL-2003, OntoNotes o Few-NERD.
- El ejemplo del autor con "Satya Nadella" muestra un fallo de segmentación ("Satya N" como Person y "ad" como Organization), señal de que la tokenización de nombres poco frecuentes puede romper la entidad.
- El pipeline puede devolver spans que empiezan con un espacio previo a la palabra; el autor recomienda aplicar `.strip()`.
- Riesgo de alucinación de entidades en texto ruidoso o dominios alejados de los corpus de entrenamiento (noticias y textos generales); no se documentan evaluaciones fuera de dominio.
- No se documentan sesgos demográficos ni geográficos específicos, pero al entrenarse sobre corpus periodísticos y anotados manualmente puede heredar los sesgos de cobertura de esas fuentes.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar tanto el trabajo de IceBERT (Snæbjarnarson et al., 2022) como el protocolo de arXiv:2610.36230.
- No se documenta la longitud máxima de contexto soportada, lo que obliga a verificar experimentalmente el truncamiento en documentos largos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hafsteinn/IceBERT-large-ner-is-en
- Modelo base: https://huggingface.co/mideind/IceBERT-large
- Paper del protocolo de ajuste fino y evaluación: https://arxiv.org/abs/2610.36230
- Referencia de IceBERT (Snæbjarnarson et al., 2022): citada en la model card, sin enlace directo en la información disponible.
