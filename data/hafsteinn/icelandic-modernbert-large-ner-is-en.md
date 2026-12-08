# hafsteinn/icelandic-modernbert-large-ner-is-en

## Resumen

`hafsteinn/icelandic-modernbert-large-ner-is-en` es un modelo encoder ModernBERT de 377,8 millones de parámetros, ajustado para reconocimiento de entidades nombradas (NER) en islandés e inglés de forma simultánea. Lo desarrolla el autor `hafsteinn` a partir de su propio checkpoint base `hafsteinn/icelandic-modernbert-ws-E-large-s0`, que se describe en el artículo arXiv:2610.36230 sobre encoders ModernBERT islandeses entrenados con datos abiertos.

El modelo resuelve la extracción de entidades en un escenario bilingüe poco habitual: marca ocho tipos de entidad (Person, Location, Organization, Miscellaneous, Date, Time, Money y Percent) con etiquetas B-/I- idénticas para ambos idiomas, lo que permite procesar texto mixto islandés-inglés sin cambiar de modelo ni de esquema de etiquetas.

Es relevante porque demuestra que el entrenamiento conjunto con la misma cantidad de tokens por idioma (799.915 en islandés frente a 799.957 en inglés) no degrada el rendimiento en islandés: la F1 de nombres en MIM-GOLD-NER se mantiene en 95,5 con datos bilingües frente a 95,6 con datos solo islandeses, mientras que en inglés sube de 67,9 a 91,1 en CoNLL-2003. El modelo se publica bajo licencia MIT y se carga con las clases estándar de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención lineal y RoPE), ajustado para token-classification |
| Parametros totales | 377.826.321 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos safetensors en el repo) |
| Idiomas soportados | islandés (is) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,5 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de la familia "large" (377,8 M de parámetros) con cabeza de clasificación de tokens para BIO tagging. Parte del checkpoint `icelandic-modernbert-ws-E-large-s0`, uno de los encoders islandeses descritos en el artículo arXiv:2610.36230, y se ajusta de forma supervisada sobre datos de NER de dos idiomas. El ajuste es multi-seed: cada cifra publicada es la media de dos semillas de fine-tuning, y cada evaluación combina dos formas de presentar la frase (palabras pre-segmentadas y texto corrido).

Los datos de entrenamiento están equilibrados por número de tokens: 799.915 tokens de palabra del split de entrenamiento de MIM-GOLD-NER (el mismo split del artículo de IceBERT) y 799.957 tokens en 42.598 frases inglesas, compuestas por el split completo de entrenamiento de CoNLL-2003 (203.618 tokens) más muestras aleatorias de OntoNotes 5 (298.178) y Few-NERD (298.161). Para unificar el esquema, se aplica un mapeo explícito de tipos: en OntoNotes, GPE/LOC/FAC pasan a Location, ORG a Organization, DATE/TIME/MONEY/PERCENT se mantienen y NORP/PRODUCT/EVENT/WORK_OF_ART/LAW/LANGUAGE pasan a Miscellaneous, mientras que CARDINAL/ORDINAL/QUANTITY se descartan; en CoNLL-2003 se usan PER/LOC/ORG/MISC; en Few-NERD, location y building van a Location, organization a Organization y art/product/event y cuatro tipos "other" a Miscellaneous, dejando el resto fuera de la pérdida. En CoNLL-2003 y Few-NERD, que no anotan fechas, horas ni cantidades, un token sin entidad puede ser O o cualquier etiqueta de Date/Time/Money.

## Capacidades

- Reconocimiento de entidades nombradas con ocho tipos: Person, Location, Organization, Miscellaneous, Date, Time, Money y Percent.
- Etiquetado BIO (B-/I-) uniforme para islandés e inglés, lo que permite procesar texto bilingüe o con mezcla de idiomas sin cambiar de esquema.
- Extracción de entidades en texto corrido y en texto pre-segmentado en palabras, con resultados publicados para ambas formas de entrada.
- Manejo de entidades multipalabra (por ejemplo, `Háskóli Íslands` como Organization o `12 milljónir króna` como Money).
- Capacidad de generalización a frases fuera de los corpus de entrenamiento, con ejemplos publicados en la model card.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder discriminativo de clasificación de tokens, no un modelo generativo.

## Casos de uso

- Extracción de entidades en medios islandeses: procesar artículos de prensa para poblar una base de datos de personas, organizaciones y lugares mencionados, aprovechando la F1 de 95,5 en nombres sobre MIM-GOLD-NER.
- Anonimización y seudonimización de textos clínicos o legales: detectar Person y Location antes de aplicar enmascarado, con la ventaja de que el modelo cubre también fechas y cantidades monetarias.
- Enriquecimiento de corpus bilingües islandés-inglés: etiquetar de forma homogénea documentos que mezclan ambos idiomas (por ejemplo, comunicados de instituciones islandesas con citas en inglés) sin necesidad de enrutar por idioma.
- Indexación semántica y búsqueda: extraer entidades para construir índices de personas y organizaciones en un motor de búsqueda documental, usando la salida del pipeline con `aggregation_strategy="simple"`.
- Monitorización de noticias financieras: detectar Organization, Money y Percent en titulares y notas de prensa para alertas sobre resultados o movimientos corporativos.
- Análisis de redes de entidades: alimentar grafos de conocimiento con relaciones persona-organización-lugar a partir de grandes volúmenes de texto, dado el bajo coste de inferencia de un encoder de 378 M de parámetros.
- Preprocesado para pipelines de NLP aguas abajo: resolver correferencia, extraer relaciones o alimentar sistemas de resumen con entidades ya etiquetadas.

## Benchmarks y rendimiento

F1 a nivel de entidad (span y tipo exactos) en los conjuntos de test, media de las dos formas de presentación de la frase (palabras pre-segmentadas y texto corrido):

| Conjunto de test | Nombres (Person+Location+Organization) | Person | Todos los tipos anotados |
|---|---|---|---|
| MIM-GOLD-NER (islandés) | 95,5 | 97,5 | 94,6 |
| OntoNotes 5 (inglés) | 88,3 | 90,5 | 85,0 |
| CoNLL-2003 (inglés) | 91,4 | 95,3 | 89,8 |
| Few-NERD (inglés, 6.000 frases) | 78,4 | 86,6 | 75,4 |

A través de `pipeline(..., aggregation_strategy="simple")` sobre texto corrido, con spans recortados: F1 de nombres 95,0 y F1 de Person 97,3 en MIM-GOLD-NER; F1 de nombres 90,1 y F1 de Person 94,0 en CoNLL-2003. La tabla anterior usa la etiqueta del primer sub-token de cada palabra, mientras que el pipeline usa la de todos los sub-tokens.

F1 por tipo en MIM-GOLD-NER (texto corrido):

| Tipo | Entidades en test | F1 |
|---|---|---|
| Date | 554 | 96,3 |
| Location | 934 | 95,9 |
| Miscellaneous | 673 | 86,9 |
| Money | 122 | 95,1 |
| Organization | 924 | 91,9 |
| Percent | 86 | 98,8 |
| Person | 1660 | 97,5 |
| Time | 128 | 97,3 |

Efecto de los datos ingleses sobre las puntuaciones islandesas (F1 de nombres, media de dos semillas de fine-tuning):

| Entrenado con | MIM-GOLD-NER | OntoNotes 5 | CoNLL-2003 | Few-NERD |
|---|---|---|---|---|
| Islandés | 95,6 | 72,2 | 67,9 | 69,8 |
| Inglés | 81,3 | 88,3 | 91,6 | 78,6 |
| Ambos | 95,5 | 88,1 | 91,1 | 78,5 |

Advertencia del autor: los tipos de los corpus ingleses se remapearon a los ocho tipos del modelo, por lo que estas cifras no son comparables con las publicadas sobre los conjuntos de etiquetas originales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo para pesos (377,8 M de parámetros × 4 bytes), más activaciones y memoria del tokenizador; en fp16/bf16 baja a unos 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16 en lotes pequeños; A100, H100, L4 o RTX 4090/3090 son suficientes y permiten lotes grandes.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 2060, RTX 3060, RTX 4060 y superiores; también en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, TGI (Text Generation Inference no aplica a encoders, pero sí `text-embeddings-inference` o servidores de inferencia genéricos), ONNX Runtime, o exportación a GGUF para llama.cpp si se convierte el encoder.
- Latencia y throughput: no disponible en la información proporcionada; al ser un encoder de 378 M de parámetros, el coste por frase es bajo y el throughput escala con el tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `hafsteinn/icelandic-modernbert-large-ner-is-en` | 377,8 M | no disponible | is, en | MIT | NER bilingüe con ocho tipos; F1 nombres 95,5 en MIM-GOLD-NER |
| `hafsteinn/icelandic-modernbert-ws-E-large-s0` (base) | no disponible | no disponible | is | no disponible | Checkpoint base sin ajuste de NER |
| Encoders IceBERT (mismo experimento) | no disponible | no disponible | is | no disponible | La model card indica que se aplicó la misma receta a tres encoders IceBERT; cifras comparativas no incluidas en la información disponible |
| Modelos NER ingleses tipo BERT-base (CoNLL-2003) | ~110 M | 512 | en | varía | Referencia habitual en CoNLL-2003; no se dispone de comparación directa publicada en esta card |

No se dispone de comparaciones numéricas directas con alternativas en la información proporcionada más allá de las tres variantes de datos de entrenamiento de la propia tabla del autor.

## Limitaciones y advertencias

- Solo cubre dos idiomas (islandés e inglés); el rendimiento en otros idiomas no está evaluado.
- El esquema de ocho tipos obliga a remapear las etiquetas de corpus ingleses estándar, por lo que las cifras no son directamente comparables con las publicadas en CoNLL-2003, OntoNotes 5 o Few-NERD originales.
- Few-NERD es el punto débil: F1 de nombres 78,4, muy por debajo de los otros conjuntos, lo que sugiere menor robustez ante dominios con entidades poco frecuentes o de tipos "other".
- Miscellaneous es el tipo con peor F1 en islandés (86,9), por debajo de Organization (91,9) y muy lejos de Person (97,5); conviene revisar manualmente esa categoría en producción.
- En CoNLL-2003 y Few-NERD no se anotan fechas, horas ni cantidades; el modelo puede emitir etiquetas Date/Time/Money en esos corpus sin que exista una referencia correcta, lo que afecta a la evaluación pero también refleja una decisión de entrenamiento que puede inducir falsos positivos en dominios sin esas entidades.
- Riesgo de alucinación de spans: al ser un clasificador de tokens, puede generar entidades espurias en texto ambiguo o con nombres propios poco frecuentes; se recomienda umbral de confianza y validación posterior.
- Sesgos no documentados en la información proporcionada: no se detallan análisis de sesgo por género, origen o dominio.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías ni soporte.
- El modelo no es generativo: no admite instrucciones, tool calling ni razonamiento multi-paso; cualquier caso de uso que requiera generación debe combinarse con otro modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hafsteinn/icelandic-modernbert-large-ner-is-en
- Checkpoint base: https://huggingface.co/hafsteinn/icelandic-modernbert-ws-E-large-s0
- Artículo: https://arxiv.org/abs/2610.36230 (Beyond IceBERT: Open-Data ModernBERT Encoders for Icelandic from 12M to 1B Parameters)
