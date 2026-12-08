# hafsteinn/icelandic-modernbert-base-ner-is-en

## Resumen

El modelo `hafsteinn/icelandic-modernbert-base-ner-is-en` es un encoder ModernBERT de tipo base afinado para reconocimiento de entidades nombradas (NER) en islandés e inglés de forma simultánea. Lo desarrolla el autor hafsteinn y se apoya en el encoder islandés `hafsteinn/icelandic-modernbert-ws-E-base-s0`, descrito en el artículo arXiv:2610.36230 "Beyond IceBERT: Open-Data ModernBERT Encoders for Icelandic from 12M to 1B Parameters". El modelo resuelve la extracción de entidades en un contexto bilingüe poco cubierto: el islandés, un idioma de bajos recursos, junto con el inglés.

La arquitectura es ModernBERT (encoder transformer con atención optimizada), con 136.101.137 parámetros totales y un repositorio de 0,5 GB en safetensors. Se distribuye con licencia MIT y se carga con las clases estándar de `transformers` mediante el pipeline `token-classification`. Marca ocho tipos de entidad con etiquetas B-/I-: Person, Location, Organization, Miscellaneous, Date, Time, Money y Percent, usando el mismo esquema para ambos idiomas.

Su relevancia actual reside en que demuestra que añadir datos en inglés al entrenamiento NER en islandés no degrada el rendimiento en islandés (F1 de nombres de 94,8 frente a 95,2 solo con islandés) y mejora sustancialmente el rendimiento en inglés. Forma parte de un experimento con seis modelos (tres encoders ModernBERT islandeses y tres IceBERT) bajo la misma receta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 136.101.137 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | islandés (is), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER) |
| Modelo base | hafsteinn/icelandic-modernbert-ws-E-base-s0 |
| Tamano del repositorio | 0,5 GB |
| Etiquetas de entidad | Person, Location, Organization, Miscellaneous, Date, Time, Money, Percent |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de tamano base (136M de parametros) afinado para etiquetado de tokens. Parte del encoder islandes `hafsteinn/icelandic-modernbert-ws-E-base-s0`, entrenado sobre datos abiertos y descrito en el articulo arXiv:2610.36230. El ajuste fino para NER combina datos de islandes e ingles con el mismo numero de tokens por idioma: 799.915 tokens de palabra del split de entrenamiento de MIM-GOLD-NER (el mismo split que uso el articulo de IceBERT) y 799.957 tokens de palabra en 42.598 frases del lado ingles, compuestas por todo el split de entrenamiento de CoNLL-2003 (203.618 tokens) y muestras aleatorias de OntoNotes 5 (298.178) y Few-NERD (298.161).

El autor aplica un mapeo explicito de tipos de entidad para unificar los esquemas de los distintos corpus. En OntoNotes: PERSON a Person; GPE, LOC y FAC a Location; ORG a Organization; DATE, TIME, MONEY y PERCENT sin cambios; NORP, PRODUCT, EVENT, WORK_OF_ART, LAW y LANGUAGE a Miscellaneous; CARDINAL, ORDINAL y QUANTITY a ninguna entidad. En CoNLL-2003 se usan PER, LOC, ORG y MISC. En Few-NERD, person, location y building (a Location), organization, y art, product, event y cuatro de los tipos "other" a Miscellaneous; el resto de tipos "other" se excluyeron de la perdida. Para las frases de CoNLL-2003 y Few-NERD, que no marcan fechas, horas ni importes, un token sin entidad podia ser O o cualquiera de los tipos Date, Time, Money o Percent. No se documenta en la informacion disponible el uso de RLHF, DPO ni innovaciones de decodificacion especulativa.

## Capacidades

- Reconocimiento de entidades nombradas en islandes e ingles con ocho tipos: Person, Location, Organization, Miscellaneous, Date, Time, Money y Percent.
- Etiquetado con esquema B-/I- a nivel de token, con soporte de agregacion de subtokens mediante `aggregation_strategy="simple"` en el pipeline.
- Procesamiento de texto en ejecucion (running text) y de frases pre-segmentadas en palabras.
- Capacidad bilingue real: el mismo modelo y esquema de etiquetas sirve para ambos idiomas.
- Extraccion de entidades monetarias y porcentajes (Money, Percent), poco habitual en modelos NER genericos.
- Deteccion de fechas y horas (Date, Time) ademas de las entidades clasicas de nombres.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de etiquetado.

## Casos de uso

- Extraccion de entidades en noticias islandesas: el modelo identifica personas, organizaciones y lugares en articulos de medios islandeses con F1 de nombres de 94,9 en MIM-GOLD-NER, adecuado para pipelines de enriquecimiento de contenido editorial.
- Anonimizacion y seudonimizacion de datos: deteccion de nombres de persona (F1 97,1 en islandes) para enmascarar informacion personal en documentos antes de su publicacion o comparticion.
- Procesamiento de documentos financieros: extraccion de importes (Money, F1 94,2) y porcentajes (Percent, F1 98,9) en textos islandeses, util para conciliacion y extraccion de datos de facturas o informes.
- Analisis de entidades en corpus bilingues islandes-ingles: al compartir esquema de etiquetas, permite construir indices unificados de entidades sobre documentacion mixta sin cambiar de modelo.
- Enriquecimiento de bases de datos y grafos de conocimiento: deteccion de organizaciones y lugares para poblar relaciones y entidades en un grafo a partir de texto no estructurado.
- Indexacion y busqueda semantica: extraccion de fechas y lugares para facetar resultados de busqueda o construir filtros temporales y geograficos en un motor de recuperacion.
- Preprocesado para pipelines de NLP en islandes: primer paso de NER antes de tareas de resolucion de correferencia, extraccion de relaciones o clasificacion documental.

## Benchmarks y rendimiento

F1 a nivel de entidad (span y tipo exactos) en los conjuntos de test. Cada numero es la media de dos formas de dar la frase al modelo: como palabras pre-segmentadas y como texto en ejecucion. "Names" agrupa Person, Location y Organization.

| Conjunto de test | Names | Person | Todos los tipos anotados |
|---|---|---|---|
| MIM-GOLD-NER (islandes) | 94,9 | 97,1 | 93,8 |
| OntoNotes 5 (ingles) | 85,8 | 89,3 | 82,9 |
| CoNLL-2003 (ingles) | 90,5 | 95,4 | 88,5 |
| Few-NERD (ingles, 6.000 frases) | 77,5 | 85,1 | 74,3 |

Mediante `pipeline(..., aggregation_strategy="simple")` sobre texto en ejecucion: F1 de nombres 94,1 y F1 de Person 97,0 en MIM-GOLD-NER; F1 de nombres 88,6 y F1 de Person 94,4 en CoNLL-2003.

F1 por tipo en MIM-GOLD-NER (texto en ejecucion):

| Tipo | Entidades en test | F1 |
|---|---|---|
| Date | 554 | 95,4 |
| Location | 934 | 95,5 |
| Miscellaneous | 673 | 85,8 |
| Money | 122 | 94,2 |
| Organization | 924 | 90,0 |
| Percent | 86 | 98,9 |
| Person | 1660 | 97,2 |
| Time | 128 | 97,3 |

Efecto de los datos en ingles sobre las puntuaciones en islandes (F1 de nombres, media de dos semillas de ajuste fino):

| Entrenado con | MIM-GOLD-NER | OntoNotes 5 | CoNLL-2003 | Few-NERD |
|---|---|---|---|---|
| Islandes | 95,2 | 66,1 | 63,9 | 64,3 |
| Ingles | 81,8 | 85,4 | 90,4 | 76,9 |
| Ambos | 94,8 | 86,2 | 90,7 | 77,4 |

Nota del autor: CoNLL-2003 y Few-NERD no marcan fechas, horas ni importes, por lo que solo se puntuan sus propios tipos, y los tipos de los corpus ingleses se mapearon a los ocho tipos del modelo, de modo que estas cifras no son comparables con las publicadas sobre los conjuntos de etiquetas originales.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 136M de parametros, la inferencia en FP32 requiere aproximadamente 0,5-0,6 GB de VRAM; en FP16 alrededor de 0,3 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y tambien en CPU para volumenes moderados.
- Cabe en GPU consumer: si, en todas las GPU consumer modernas e incluso en GPUs integradas para lotes pequenos.
- Opciones de despliegue: `transformers` con pipeline `token-classification`, ademas de los formatos y servidores compatibles con el tag `endpoints_compatible`; no se documentan en la informacion disponible opciones especificas como vLLM, llama.cpp u Ollama (este ultimo no seria el formato habitual para un encoder de clasificacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La model card compara este encoder con otros cinco modelos del mismo experimento (tres ModernBERT islandeses y tres IceBERT) bajo la misma receta, pero no aporta sus especificaciones completas ni sus puntuaciones individuales en la informacion disponible. Como referencia de categoria, se puede contrastar con el modelo base y con IceBERT:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hafsteinn/icelandic-modernbert-base-ner-is-en | 136M | no disponible | NER is/en | MIT | Hugging Face |
| hafsteinn/icelandic-modernbert-ws-E-base-s0 (base) | no disponible | no disponible | encoder base | no disponible | Hugging Face |
| IceBERT | no disponible | no disponible | encoder islandes | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre ocho tipos de entidad; no detecta tipos adicionales como CARDINAL, ORDINAL, QUANTITY, LAW, LANGUAGE o EVENT, que se mapearon a Miscellaneous o se excluyeron.
- Las cifras de CoNLL-2003 y Few-NERD no son comparables con las publicadas sobre los conjuntos de etiquetas originales, segun advierte el propio autor.
- Riesgo de alucinacion de spans: el pipeline puede devolver spans que empiezan con el espacio anterior a la palabra, por lo que la model card recomienda aplicar `.strip()` a los spans.
- Limitacion de idioma: fuera de islandes e ingles el rendimiento no esta documentado ni garantizado.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con corpus periodisticos y academicos (MIM-GOLD-NER, OntoNotes, CoNLL-2003, Few-NERD) puede heredar los sesgos de dominio y de anotacion de esas fuentes.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; se recomienda citar el articulo arXiv:2610.36230.
- Caveat para produccion: es un modelo discriminativo de etiquetado, no un generador; no debe usarse para tareas generativas, tool calling ni razonamiento.
- El experimento NER de esta model card no aparece en el articulo citado; las cifras de NER provienen unicamente de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hafsteinn/icelandic-modernbert-base-ner-is-en
- Modelo base: https://huggingface.co/hafsteinn/icelandic-modernbert-ws-E-base-s0
- Articulo: https://arxiv.org/abs/2610.36230 (Beyond IceBERT: Open-Data ModernBERT Encoders for Icelandic from 12M to 1B Parameters)
