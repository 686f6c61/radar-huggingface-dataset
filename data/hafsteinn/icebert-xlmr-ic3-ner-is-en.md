# hafsteinn/IceBERT-xlmr-ic3-ner-is-en

## Resumen

IceBERT-xlmr-ic3-ner-is-en es un modelo encoder de tipo RoBERTa fine-tuneado para reconocimiento de entidades nombradas (NER) en islandés e inglés de forma simultánea. Lo publica el usuario hafsteinn sobre el encoder `mideind/IceBERT-xlmr-ic3` de Miðeind (Snæbjarnarson et al., 2022), y el protocolo de fine-tuning y evaluacion sigue el paper arXiv:2610.36230. Con 277,5 millones de parametros, es un modelo de talla base disenado especificamente para token classification, no para generacion de texto.

El modelo resuelve un problema concreto: la mayoria de los sistemas NER de alta calidad estan entrenados solo en ingles, mientras que el islandes, con pocos recursos, queda fuera de las herramientas estandar. Este modelo entrena con el mismo numero de tokens de palabra en ambos idiomas (799.915 en islandes, 799.957 en ingles) para evitar que el ingles domine el ajuste, y etiqueta ocho tipos de entidad con esquema B-/I-: Person, Location, Organization, Miscellaneous, Date, Time, Money y Percent.

Es relevante porque demuestra que anadir datos en ingles no degrada el rendimiento en islandes: la F1 de nombres en MIM-GOLD-NER pasa de 95,2 (solo islandes) a 94,5 (ambos idiomas), mientras que en ingles sube de 68,7-71,2 a 87,2-91,1 segun el corpus. El modelo forma parte de un experimento con seis variantes (tres encoders ModernBERT islandeses y tres IceBERT) bajo la misma receta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (base_model: mideind/IceBERT-xlmr-ic3) |
| Parametros totales | 277.466.129 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | islandes (is), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo RoBERTa, heredado de `mideind/IceBERT-xlmr-ic3`, con una cabeza de token classification para el esquema B-/I- sobre ocho tipos de entidad. No es un modelo generativo ni un MoE: es un clasificador de tokens que asigna una etiqueta a cada subtoken. El pipeline estandar de `transformers` (`pipeline("token-classification", ...)`) lo carga directamente.

El fine-tuning usa datos balanceados por numero de tokens de palabra: 799.915 tokens islandeses del split de entrenamiento de MIM-GOLD-NER (el mismo que uso el paper de IceBERT) y 799.957 tokens ingleses en 42.598 frases, compuestos por todo el split de entrenamiento de CoNLL-2003 (203.618 tokens) y muestras aleatorias de OntoNotes 5 (298.178) y Few-NERD (298.161). Los tipos de entidad de los corpus ingleses se mapean a los ocho tipos del modelo: en OntoNotes, GPE, LOC y FAC pasan a Location, ORG a Organization, DATE, TIME, MONEY y PERCENT se mantienen, y NORP, PRODUCT, EVENT, WORK_OF_ART, LAW y LANGUAGE pasan a Miscellaneous; CARDINAL, ORDINAL y QUANTITY se descartan. En CoNLL-2003 se usan PER, LOC, ORG y MISC. En Few-NERD, person, location y building pasan a Location, organization se mantiene, y art, product, event y cuatro tipos "other" pasan a Miscellaneous, dejando el resto fuera de la loss. Para las frases de CoNLL-2003 y Few-NERD, que no marcan fechas, horas ni cantidades, un token sin entidad podia ser O o cualquier etiqueta Date, Time, Money o Percent, de modo que el modelo no aprendiera a suprimir esas categorias en ingles. La model card no detalla hiperparametros, numero de epochs ni si hubo entrenamiento multi-semilla en la publicacion final (las tablas de ablacion indican media de dos semillas de fine-tuning).

## Capacidades

- Reconocimiento de entidades nombradas en islandes e ingles con ocho tipos: Person, Location, Organization, Miscellaneous, Date, Time, Money y Percent.
- Etiquetado a nivel de subtoken con esquema B-/I-, agregable a spans mediante `aggregation_strategy="simple"`.
- Procesamiento de texto en ejecucion (running text) y de palabras pre-segmentadas; la evaluacion promedia ambas formas de entrada.
- Manejo de entidades multipalabra y de nombres propios islandeses con caracteres especiales (þ, ð, æ, ö).
- Extraccion de fechas, horas, cantidades monetarias y porcentajes, tanto en islandes como en ingles.
- Capacidad multilingue limitada a los dos idiomas de entrenamiento (is, en); no se documenta soporte para otros idiomas.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador de tokens.

## Casos de uso

- Extraccion de entidades en medios islandeses: procesar articulos de prensa en islandes para poblar bases de datos de personas, organizaciones y lugares citados, aprovechando la F1 de 96,9 en Person y 95,3 en Location sobre MIM-GOLD-NER.
- Anonimizacion y seudonimizacion de textos: detectar nombres de personas y organizaciones en documentos islandeses antes de publicarlos o compartirlos, con la ventaja de que el modelo cubre tanto islandes como ingles en el mismo pipeline.
- Enriquecimiento de bases de datos de clientes: extraer fechas, importes y porcentajes de contratos o facturas en ingles e islandes (Money F1 94,7, Percent F1 98,8 en MIM-GOLD-NER) para alimentar sistemas de contabilidad o CRM.
- Indexacion y busqueda semantica: etiquetar entidades en corpus bilingues para construir indices de busqueda por entidad (por ejemplo, "todas las noticias que mencionan a X organizacion"), usando la salida del pipeline como metadatos.
- Analisis de noticias financieras: extraer organizaciones, personas e importes de comunicados en ingles (CoNLL-2003 names F1 91,1) para monitorizar fusiones, nombramientos o resultados.
- Preprocesamiento para pipelines de NLP en islandes: servir como primer paso de NER antes de tareas de resolucion de correferencia, extraccion de relaciones o resumen, dado que el islandes carece de herramientas NER comerciales maduras.
- Investigacion linguistica comparada: analizar la distribucion de tipos de entidad en corpus paralelos islandes-ingles, ya que el modelo usa el mismo conjunto de etiquetas en ambos idiomas.

## Benchmarks y rendimiento

F1 a nivel de entidad (span y tipo exactos) en los conjuntos de test, media de dos formas de entrada (palabras pre-segmentadas y texto en ejecucion). "Names" agrupa Person, Location y Organization.

| Conjunto de test | Names | Person | Todos los tipos anotados |
|---|---|---|---|
| MIM-GOLD-NER (islandes) | 94,5 | 96,9 | 93,3 |
| OntoNotes 5 (ingles) | 87,4 | 90,9 | 84,3 |
| CoNLL-2003 (ingles) | 91,1 | 95,1 | 89,3 |
| Few-NERD (ingles, 6.000 frases) | 78,9 | 86,6 | 75,4 |

F1 por tipo en MIM-GOLD-NER (texto en ejecucion):

| Tipo | Entidades en test | F1 |
|---|---|---|
| Date | 554 | 94,2 |
| Location | 934 | 95,3 |
| Miscellaneous | 673 | 84,3 |
| Money | 122 | 94,7 |
| Organization | 924 | 89,4 |
| Percent | 86 | 98,8 |
| Person | 1660 | 96,8 |
| Time | 128 | 95,8 |

A traves de `pipeline(..., aggregation_strategy="simple")` sobre texto en ejecucion y con spans recortados: names F1 92,8 y Person F1 95,9 en MIM-GOLD-NER; names F1 89,1 y Person F1 93,6 en CoNLL-2003. El pipeline usa la etiqueta de cada subtoken, mientras que la tabla principal usa la del primer subtoken de cada palabra.

Ablacion del efecto del ingles (F1 de nombres, media de dos semillas de fine-tuning):

| Entrenado con | MIM-GOLD-NER | OntoNotes 5 | CoNLL-2003 | Few-NERD |
|---|---|---|---|---|
| Islandes | 95,2 | 71,2 | 68,7 | 67,9 |
| Ingles | 81,6 | 87,0 | 91,0 | 78,5 |
| Ambos | 94,5 | 87,2 | 91,1 | 78,6 |

Nota: CoNLL-2003 y Few-NERD no marcan fechas, horas ni importes, por lo que solo se puntuan sus propios tipos. Los tipos de los corpus ingleses se mapearon a los ocho tipos del modelo, asi que estos numeros no son comparables con las puntuaciones publicadas sobre los conjuntos de etiquetas originales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (277,5 M de parametros), alrededor de 0,6 GB en fp16 y menos de 0,4 GB en cuantizacion de 8 bits. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. En CPU tambien es viable para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (pipeline de token-classification), TGI (Text Generation Inference no aplica; usar el servidor de inferencia de transformers), vLLM no es adecuado para token classification, llama.cpp/Ollama no soportan este formato de clasificador sin conversion, ONNX Runtime es una opcion valida para produccion de baja latencia.
- Latencia y throughput: no disponible en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en GPU (miles de frases por segundo en lote), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | NER islandes |
|---|---|---|---|---|---|
| IceBERT-xlmr-ic3-ner-is-en (este) | 277,5 M | no disponible | is, en | CC-BY-4.0 | Si, F1 names 94,5 en MIM-GOLD-NER |
| mideind/IceBERT-xlmr-ic3 (base) | no disponible | no disponible | is | no disponible | No (encoder sin fine-tuning NER) |
| Encoders ModernBERT islandeses del mismo experimento | no disponible | no disponible | is, en | no disponible | Si (variantes comparadas en la model card) |
| Modelos NER solo en ingles (p. ej. basados en RoBERTa) | variable | variable | en | variable | No |

La model card menciona que este modelo es uno de seis del mismo experimento (tres encoders ModernBERT islandeses y tres IceBERT) bajo la misma receta, pero no incluye la tabla comparativa completa entre ellos en la informacion disponible. No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre islandes e ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- El conjunto de ocho tipos es una simplificacion: los tipos originales de OntoNotes, CoNLL-2003 y Few-NERD se mapearon de forma agresiva (por ejemplo, NORP, PRODUCT, EVENT, WORK_OF_ART, LAW y LANGUAGE se agrupan en Miscellaneous), lo que puede producir confusiones en categorias heterogeneas.
- Los numeros de CoNLL-2003 y Few-NERD no son comparables con las puntuaciones publicadas sobre sus etiquetas originales, por el mapeo de tipos y porque esos corpus no anotan fechas, horas ni importes.
- La F1 en Few-NERD es notablemente mas baja (78,9 en names, 75,4 en todos los tipos), lo que sugiere menor robustez en dominios con entidades poco frecuentes o de tipos "other".
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de falsos positivos y de spans mal delimitados; la model card advierte que un span del pipeline puede empezar con el espacio anterior a la palabra, por lo que hay que aplicar `.strip()`.
- El pipeline con `aggregation_strategy="simple"` usa la etiqueta de cada subtoken, lo que produce resultados ligeramente distintos (names F1 92,8 frente a 94,5 en MIM-GOLD-NER) de la evaluacion principal.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar el paper de Miðeind (Snaebjarnarson et al., 2022) y el paper arXiv:2610.36230 segun indica la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-08; es un artefacto de investigacion reciente sin validacion independiente conocida.
- No se documentan sesgos especificos, pero al entrenarse con corpus periodisticos y academicos (MIM-GOLD-NER, OntoNotes, CoNLL, Few-NERD) puede heredar sesgos de cobertura geografica y de representacion de nombres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hafsteinn/IceBERT-xlmr-ic3-ner-is-en
- Modelo base: https://huggingface.co/mideind/IceBERT-xlmr-ic3
- Paper del protocolo de fine-tuning: https://arxiv.org/abs/2610.36230
- Referencia del encoder (Snaebjarnarson et al., 2022): citado en la model card, sin URL explicita en la informacion proporcionada.
