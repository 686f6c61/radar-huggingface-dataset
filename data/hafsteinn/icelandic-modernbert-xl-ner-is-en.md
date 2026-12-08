# hafsteinn/icelandic-modernbert-xl-ner-is-en

## Resumen
El modelo `hafsteinn/icelandic-modernbert-xl-ner-is-en` es un encoder ModernBERT de aproximadamente 1.000 millones de parámetros, ajustado por el autor hafsteinn para la tarea de reconocimiento de entidades nombradas (NER) en islandés e inglés de forma simultánea. Parte del modelo base `hafsteinn/icelandic-modernbert-ws-E-xl-s0`, descrito en el artículo arXiv:2610.36230, que presenta encoders ModernBERT entrenados con datos abiertos para islandés en un rango de 12 millones a 1.000 millones de parámetros.

El modelo resuelve la extracción de menciones de entidades en textos de ambos idiomas mediante etiquetado a nivel de token con esquema B-/I- y ocho tipos de entidad: Person, Location, Organization, Miscellaneous, Date, Time, Money y Percent. La misma taxonomía se aplica a las dos lenguas, lo que permite un pipeline unificado para contenidos bilingües islandés-inglés sin necesidad de dos cabezas separadas.

Es relevante porque combina un encoder de escala grande (1B) con entrenamiento bilingüe equilibrado: el conjunto de entrenamiento contiene aproximadamente el mismo número de tokens por palabra en islandés (799.915) y en inglés (799.957). Según la model card, el entrenamiento conjunto no degrada el rendimiento en islandés y mejora sustancialmente el rendimiento en inglés respecto a un ajuste solo con datos islandeses. La licencia es MIT y los pesos están en formato safetensors, con un tamaño de repositorio de 4,0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 999.755.025 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | islandés (is), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER, esquema B-/I-) |
| Tipos de entidad | Person, Location, Organization, Miscellaneous, Date, Time, Money, Percent |
| Modelo base | hafsteinn/icelandic-modernbert-ws-E-xl-s0 |
| Tamaño del repositorio | 4,0 GB |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento
La arquitectura es ModernBERT, un encoder transformer con las optimizaciones propias de esta familia (atención con roto-embedding y otras mejoras de eficiencia descritas en la literatura ModernBERT; la model card no detalla configuraciones específicas de atención ni longitud máxima de posición). El modelo base es `hafsteinn/icelandic-modernbert-ws-E-xl-s0`, uno de los encoders presentados en el artículo "Beyond IceBERT: Open-Data ModernBERT Encoders for Icelandic from 12M to 1B Parameters" (arXiv:2610.36230). Sobre esa base se aplicó un ajuste supervisado para NER con una cabeza de clasificación de tokens.

Los datos de entrenamiento son bilingües y equilibrados en tokens por palabra. Para islandés se usó el split de entrenamiento de MIM-GOLD-NER (799.915 tokens, el mismo split del artículo de IceBERT). Para inglés se reunieron 799.957 tokens en 42.598 frases: el split completo de entrenamiento de CoNLL-2003 (203.618 tokens) y muestras aleatorias de OntoNotes 5 (298.178 tokens) y Few-NERD (298.161 tokens). Se aplicó un mapeo explícito de tipos de entidad de cada corpus a los ocho tipos del modelo: en OntoNotes, PERSON a Person; GPE, LOC y FAC a Location; ORG a Organization; DATE, TIME, MONEY y PERCENT sin cambios; NORP, PRODUCT, EVENT, WORK_OF_ART, LAW y LANGUAGE a Miscellaneous; CARDINAL, ORDINAL y QUANTITY sin entidad. En CoNLL-2003 se mapearon PER, LOC, ORG y MISC, y en Few-NERD se agruparon person; location y building a Location; organization; y art, product, event y cuatro tipos "other" a Miscellaneous, dejando el resto de "other" fuera de la pérdida. Para las frases de CoNLL-2003 y Few-NERD, que no anotan fechas, horas ni importes, se permitió que un token sin entidad fuera O o cualquier etiqueta de Date, Time, Money o Percent. La model card no detalla hiperparámetros de ajuste fino, número de épocas ni si hubo RLHF/DPO (no aplica en un encoder de clasificación).

## Capacidades
- Reconocimiento de entidades nombradas en islandés e inglés con ocho tipos: Person, Location, Organization, Miscellaneous, Date, Time, Money y Percent.
- Etiquetado a nivel de token con esquema B-/I-, compatible con `pipeline("token-classification", aggregation_strategy="simple")` de transformers.
- Manejo de texto en ejecución continua (running text) además de palabras pre-segmentadas; la model card reporta métricas para ambas formas de entrada.
- Extracción de entidades multipalabra (por ejemplo, "Háskóli Íslands", "3. mars 2023", "$7.5 billion") gracias a la agregación de subtokens.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un encoder de clasificación, no un modelo generativo.
- Capacidad multilingüe limitada a los dos idiomas entrenados (is, en); no se documenta transferencia a otras lenguas.
- Integración con la librería transformers y endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso
- Extracción de entidades en medios islandeses: procesar artículos de prensa en islandés para poblar bases de datos de personas, organizaciones y lugares citados, aprovechando el F1 de nombres de 96,5 en MIM-GOLD-NER.
- Pipeline bilingüe de contenidos: un mismo modelo etiqueta textos en islandés e inglés, útil para redacciones o agencias que publican en ambos idiomas sin mantener dos modelos separados.
- Anonimización y seudonimización de documentos: detectar Person, Location y Organization en informes o historiales antes de publicarlos, con la ventaja de que el modelo marca también Date y Time, relevantes para desidentificación temporal.
- Enriquecimiento de bases de datos financieras: extraer Money y Percent junto con Organization en notas de prensa o informes, con F1 de 94,2 en Money y 98,8 en Percent sobre MIM-GOLD-NER.
- Indexación y búsqueda semántica: generar metadatos de entidades para motores de búsqueda internos o sistemas de recuperación documental en corpus islandeses e ingleses.
- Análisis de documentos legales o administrativos: identificar organizaciones, fechas e importes en contratos o resoluciones, donde la precisión en Date (95,9) y Organization (93,0) es crítica.
- Preprocesado para otros modelos: usar las entidades detectadas como entrada estructurada para sistemas posteriores de resumen, extracción de relaciones o generación aumentada por recuperación.
- Monitorización de menciones de marca: rastrear Organization y Person en redes o boletines para alertas de reputación en ambos idiomas.

## Benchmarks y rendimiento
La model card reporta F1 a nivel de entidad (span y tipo exactos) en los conjuntos de test, como media de dos formas de presentar la frase (palabras pre-segmentadas y texto continuo). "Names" agrupa Person, Location y Organization.

| Conjunto de test | Names | Person | Todos los tipos anotados |
|---|---|---|---|
| MIM-GOLD-NER (islandés) | 96,5 | 98,4 | 95,4 |
| OntoNotes 5 (inglés) | 89,4 | 91,7 | 85,9 |
| CoNLL-2003 (inglés) | 92,6 | 96,4 | 90,9 |
| Few-NERD (inglés, 6.000 frases) | 79,4 | 87,9 | 76,4 |

F1 por tipo en MIM-GOLD-NER (texto continuo):

| Tipo | Entidades en test | F1 |
|---|---|---|
| Date | 554 | 95,9 |
| Location | 934 | 96,6 |
| Miscellaneous | 673 | 88,4 |
| Money | 122 | 94,2 |
| Organization | 924 | 93,0 |
| Percent | 86 | 98,8 |
| Person | 1660 | 98,4 |
| Time | 128 | 97,7 |

A través de `pipeline(..., aggregation_strategy="simple")` sobre texto continuo, con spans recortados: Names F1 95,8 y Person F1 98,3 en MIM-GOLD-NER; Names F1 91,4 y Person F1 95,7 en CoNLL-2003.

Efecto del idioma de entrenamiento (Names F1, media de dos semillas de ajuste fino):

| Entrenado con | MIM-GOLD-NER | OntoNotes 5 | CoNLL-2003 | Few-NERD |
|---|---|---|---|---|
| Islandés | 96,4 | 78,1 | 79,9 | 71,9 |
| Inglés | 65,8 | 88,6 | 92,4 | 79,7 |
| Ambos | 96,6 | 89,3 | 92,4 | 79,5 |

Advertencia de la model card: CoNLL-2003 y Few-NERD no marcan fechas, horas ni importes, por lo que solo se puntúan sus propios tipos; además, los tipos de los corpus ingleses se mapearon a los ocho tipos del modelo, así que estas cifras no son comparables con las publicadas sobre los conjuntos de etiquetas originales.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 4 GB solo para pesos (999.755.025 parámetros × 4 bytes), más overhead de activaciones y del pipeline.
- En fp16/bf16: aproximadamente 2 GB para pesos, más overhead; cabe con holgura en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090.
- En cuantización de 8 bits: aproximadamente 1 GB para pesos; en 4 bits, aproximadamente 0,5 GB, aunque la model card no documenta variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con lotes moderados; A100/H100 no son necesarias para inferencia, pero pueden aportar throughput en lotes grandes.
- Despliegue: transformers (clase `pipeline` de token-classification), y por compatibilidad de formato safetensors, servidores de inferencia estándar del ecosistema (TGI, vLLM con soporte de encoders, endpoints de Hugging Face). La model card no documenta integración con llama.cpp u Ollama (no aplica a un encoder de clasificación en el flujo habitual).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hafsteinn/icelandic-modernbert-xl-ner-is-en | 999.755.025 | no disponible | NER is/en | MIT | Hugging Face |
| hafsteinn/icelandic-modernbert-ws-E-xl-s0 (base) | no disponible | no disponible | encoder base | no disponible | Hugging Face |
| Encoders IceBERT (mencionados en el artículo) | no disponible | no disponible | encoder islandés | no disponible | no disponible |

La model card indica que este modelo es uno de seis de un mismo experimento: la misma receta se aplicó a tres encoders ModernBERT islandeses y tres encoders IceBERT, y la tabla de resultados comparativa entre ellos está al final de la model card original, pero su contenido no se incluye en la información disponible. No se dispone de cifras de benchmarks de esos modelos alternativos para una comparación cuantitativa completa.

## Limitaciones y advertencias
- Es un modelo de clasificación de tokens, no generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y negativos en la detección de entidades; la precisión cae en Few-NERD (Names F1 79,4) y en tipos como Miscellaneous (F1 88,4).
- Las métricas en corpus ingleses no son comparables con las publicadas sobre las etiquetas originales, porque los tipos se remapearon a las ocho categorías del modelo.
- Cobertura lingüística limitada a islandés e inglés; no se documenta rendimiento en otras lenguas ni en variedades dialectales.
- El rendimiento en islandés depende del dominio de MIM-GOLD-NER; en textos muy alejados (técnicos, coloquiales, redes sociales) el rendimiento puede degradarse y no se reportan métricas fuera de dominio.
- La longitud de contexto no está documentada en la información disponible; conviene verificar la configuración del modelo base antes de procesar documentos largos.
- Licencia MIT: permite uso comercial, pero se recomienda citar el artículo arXiv:2610.36230 según indica la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción ni de validación independiente.
- El experimento NER no está incluido en el artículo citado; las métricas proceden únicamente de la model card del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hafsteinn/icelandic-modernbert-xl-ner-is-en
- Modelo base: https://huggingface.co/hafsteinn/icelandic-modernbert-ws-E-xl-s0
- Artículo: https://arxiv.org/abs/2610.36230
