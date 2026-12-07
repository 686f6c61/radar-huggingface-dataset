# hafsteinn/icelandic-modernbert-xl-ner

## Resumen

El modelo `hafsteinn/icelandic-modernbert-xl-ner` es un encoder ModernBERT de aproximadamente 1.000 millones de parámetros (999.755.025 exactos según los pesos en safetensors) afinado para reconocimiento de entidades nombradas (NER) en islandés. Lo desarrolla el autor hafsteinn y se construye sobre `hafsteinn/icelandic-modernbert-ws-E-xl-s0`, un ModernBERT islandés inicializado en caliente desde Ettin con 80 tokens por parámetro. El ajuste fino se realiza sobre el corpus MIM-GOLD-NER, un conjunto anotado con ocho tipos de entidad.

El modelo resuelve la tarea de extracción de entidades (Persona, Localización, Organización, Miscelánea, Fecha, Hora, Dinero y Porcentaje) mediante etiquetado B-/I- a nivel de token, y se carga con las clases estándar de `transformers` sin código personalizado. Es relevante porque lleva el paradigma ModernBERT a un idioma de recursos limitados como el islandés con un tamaño de 1B, y porque el paper asociado (arXiv:2610.36230) documenta comparativas abiertas de encoders islandeses desde 12M hasta 1B parámetros.

La arquitectura es ModernBERT (encoder transformer con atención de contexto largo), con una ventana de hasta 8.192 tokens, aunque el ajuste fino se hizo únicamente sobre oraciones individuales. La licencia de los pesos es MIT, mientras que el corpus de entrenamiento se distribuye bajo la licencia especial de usuario de MIM-GOLD y no forma parte del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 999.755.025 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (entrenado solo con oraciones individuales) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | islandés (is) |
| Licencia | MIT (pesos); corpus MIM-GOLD bajo licencia especial de usuario |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER) |
| Modelo base | hafsteinn/icelandic-modernbert-ws-E-xl-s0 |
| Etiquetas de entidad | Person, Location, Organization, Miscellaneous, Date, Time, Money, Percent (B-/I-) |
| Tamaño del repositorio | 4,0 GB |

## Arquitectura y entrenamiento

El modelo es un `ModernBertForTokenClassification` que conserva el encoder y la capa densa más normalización de la cabeza de masked language modeling preentrenada, y añade un clasificador nuevo con dropout 0,1. El encoder base es un ModernBERT islandés de 1B inicializado en caliente desde Ettin con una proporción de 80 tokens por parámetro, según describe el paper asociado.

El ajuste fino usa AdamW con learning rate 1e-05 (la mejor tasa para este encoder en la búsqueda del paper), weight decay 0,01, warmup lineal sobre el 10% inicial de pasos y decaimiento lineal posterior, batch de 32, gradient clipping a 1,0, autocast bf16 y 3 épocas. Se conservó la época con mejor F1 de desarrollo (época 3). Los datos de entrenamiento son únicamente el split de train de MIM-GOLD-NER (46.855 oraciones); el split de dev (5.965) se usó para elegir época y ejecución, y el de test no se usó para ninguna decisión. Los sub-tokens posteriores al primero de cada palabra heredan la etiqueta de la palabra (B-X se convierte en I-X) para que la agregación `simple` del pipeline devuelva entidades completas.

Una innovación práctica destacable es el tratamiento de la forma de entrada: MIM-GOLD está tokenizado y el tokenizador escribe una coma pre-separada como token distinto (`Ġ,`) de una coma en texto corrido (`,`). Se entrenaron seis ejecuciones (tres formas de entrada con dos semillas cada una) y se liberó la de mejor F1 de dev sobre texto corrido, que fue la que mezcla ambas formas. Además, el tokenizador mantiene el espacio previo a una palabra dentro del token de la palabra, por lo que los spans devueltos pueden empezar con ese espacio (en el test, 4.381 de 5.186 spans predichos lo hacían) y conviene aplicar `.strip()`.

## Capacidades

- Reconocimiento de entidades nombradas en islandés con ocho tipos: Persona, Localización, Organización, Miscelánea, Fecha, Hora, Dinero y Porcentaje.
- Etiquetado a nivel de token con esquema B-/I- y agregación de entidades completas mediante `aggregation_strategy="simple"`.
- Procesamiento de texto corrido y de texto pre-tokenizado (el modelo se entrenó con ambas formas mezcladas).
- Manejo de expresiones numéricas y temporales: cantidades monetarias (`12 millónir króna`), porcentajes (`5%`), horas (`klukkan 19:30`) y fechas (`3. mars 2023`).
- Carga directa con `transformers` mediante `pipeline("token-classification", ...)` sin código personalizado.
- Ventana de hasta 8.192 tokens a nivel de arquitectura, aunque el ajuste fino se hizo solo con oraciones individuales.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un encoder discriminativo para etiquetado, no un modelo generativo.

## Casos de uso

- Extracción de entidades en pipelines de noticias islandesas: el modelo identifica personas, organizaciones y localizaciones en titulares y cuerpos de noticia, lo que permite construir índices de entidades y grafos de conocimiento a partir de archivos periodísticos. Es adecuado porque su F1 de 98,0 en Persona y 96,8 en Localización sobre texto corrido es alto para este dominio.
- Anonimización y enmascaramiento de datos personales: en el preprocesado de documentos islandeses, el modelo detecta nombres de persona y organizaciones para sustituirlos antes de compartir textos, aprovechando el recall de 95,6 sobre texto corrido con lectura del primer sub-token.
- Enriquecimiento de bases de datos bibliográficas y de archivo: la detección de fechas y obras misceláneas permite etiquetar registros de catálogos y textos históricos, como muestra el ejemplo de `Halldór Laxness` y `Sjálfstætt fólk`.
- Análisis financiero y de informes: la extracción de cantidades monetarias y porcentajes (`12 millónir króna`, `5%`) facilita la conversión de texto libre en campos estructurados para hojas de cálculo o bases de datos.
- Procesamiento de agendas y eventos: la detección de horas y localizaciones (`klukkan 19:30`, `Laugardalsvelli`) permite construir calendarios estructurados a partir de textos de programación cultural o deportiva.
- Preprocesado para otros modelos islandeses: como encoder de etiquetado, puede servir de paso previo para sistemas de respuesta a preguntas o de recuperación de información que necesiten identificar menciones de entidades antes de indexar.
- Investigación lingüística sobre islandés: el modelo y el paper asociado permiten estudiar el comportamiento de encoders de distintos tamaños (12M a 1B) en una tarea concreta, comparando formas de entrada y agregación.

## Benchmarks y rendimiento

F1 micro a nivel de entidad (span y tipo exactos) sobre el test de MIM-GOLD-NER (5.964 oraciones), con el split del paper de IceBERT:

| Forma de dar las oraciones al modelo | Precisión | Recall | F1 |
|---|---|---|---|
| Texto corrido, pipeline con agregación `simple`, spans con `.strip()` | 92,8 | 94,7 | 93,7 |
| Texto corrido, etiqueta de cada palabra leída de su primer sub-token | 94,8 | 95,6 | 95,2 |
| Palabras pre-separadas, etiqueta del primer sub-token | 95,0 | 95,7 | 95,4 |

El paper reporta 95,4 para este encoder, pero es la media de cinco semillas de ajuste fino con una capa lineal simple y palabras pre-separadas como entrada; esta release es una sola ejecución con otra cabeza, por lo que las cifras no son la misma medición.

F1 por tipo de entidad (texto corrido, primer sub-token):

| Tipo | Entidades en test | F1 |
|---|---|---|
| Date | 554 | 96,2 |
| Location | 934 | 96,8 |
| Miscellaneous | 673 | 89,9 |
| Money | 122 | 93,8 |
| Organization | 924 | 91,7 |
| Percent | 86 | 98,2 |
| Person | 1660 | 98,0 |
| Time | 128 | 96,1 |

Resultados de desarrollo y test de las seis ejecuciones de entrenamiento:

| Entrada de entrenamiento | Semilla | Mejor época | Dev F1 (texto corrido) | Test F1 (texto corrido) | Dev F1 (pre-separado) | Test F1 (pre-separado) |
|---|---|---|---|---|---|---|
| Texto corrido | 0 | 3 | 96,5 | 95,4 | 95,7 | 94,7 |
| Texto corrido | 1 | 3 | 96,4 | 95,6 | 95,6 | 94,7 |
| Ambas formas, mezcladas | 0 | 3 | 96,6 | 95,2 | 96,6 | 95,4 (liberada) |
| Ambas formas, mezcladas | 1 | 3 | 96,4 | 95,5 | 96,5 | 95,3 |
| Pre-separado | 0 | 3 | 87,2 | 86,0 | 96,6 | 95,3 |
| Pre-separado | 1 | 3 | 84,9 | 83,7 | 96,7 | 95,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~1.000 millones de parámetros en fp32, los pesos ocupan unos 4 GB; en bf16/fp16, unos 2 GB. La memoria adicional depende de la longitud de secuencia procesada.
- GPU recomendadas: A100, H100 o L40S para lotes grandes y secuencias largas; una RTX 4090 (24 GB) es sobrada para inferencia en bf16 con lotes moderados.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en bf16, como RTX 3060/4060 o superiores, siempre que el tamaño de lote y la longitud de secuencia sean moderados.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`; también puede servirse con TGI (Text Generation Inference, para tareas de clasificación) o con `optimum`/ONNX Runtime para reducir latencia. No se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un encoder no generativo, la latencia es de un solo paso por secuencia, considerablemente menor que la de un modelo autoregresivo del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 en MIM-GOLD-NER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hafsteinn/icelandic-modernbert-xl-ner | 999.755.025 | 8.192 | 95,2 (texto corrido, primer sub-token) | MIT | Hugging Face |
| Encoder islandés del paper (media de 5 semillas) | ~1B (misma familia) | no disponible | 95,4 (pre-separado) | no disponible | no disponible |
| IceBERT (referencia del paper) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos numéricos de otros modelos comparables (IceBERT u otros encoders islandeses) más allá de la referencia al paper, por lo que la comparativa cuantitativa con alternativas queda limitada a lo indicado. No se dispone de cifras de parámetros, contexto ni licencia de IceBERT en los datos facilitados.

## Limitaciones y advertencias

- Cobertura temporal y de dominio: MIM-GOLD contiene textos islandeses de la década de 2000 (noticias, blogs, libros y otros tipos); los nombres posteriores y otros tipos de texto no están cubiertos por la puntuación de test.
- Nivel de oración: la puntuación es a nivel de oración. El modelo acepta hasta 8.192 tokens, pero se ajustó solo con oraciones individuales, por lo que el rendimiento en documentos largos no está validado.
- Variabilidad entre ejecuciones: es una sola ejecución de ajuste fino; la tabla de resultados muestra diferencias notables entre semillas y formas de entrada (por ejemplo, F1 de test en texto corrido entre 83,7 y 95,6 según la ejecución).
- Sensibilidad a la forma de entrada: entrenar solo con palabras pre-separadas degrada gravemente el rendimiento en texto corrido (F1 de test 86,0 y 83,7), lo que indica que la tokenización de entrada influye de forma crítica.
- Espacios en los spans: el tokenizador incluye el espacio previo dentro del token de la palabra, por lo que los spans devueltos pueden empezar con espacio; es necesario aplicar `.strip()`.
- Agregación del pipeline: la agregación `simple` usa la etiqueta de todos los sub-tokens y cuesta 1,5 puntos frente a leer solo el primer sub-token de cada palabra.
- Licencia del corpus: MIM-GOLD-NER se distribuye con la licencia especial de usuario de MIM-GOLD y no forma parte del repositorio; los pesos son MIT, pero el uso comercial debe revisar las condiciones del corpus si se redistribuye o se reentrena.
- Idiomas: solo islandés; no hay soporte multilingüe declarado.
- Sesgos y alucinación: no se documentan sesgos específicos en la información disponible; al ser un modelo discriminativo, el riesgo de alucinación generativa no aplica, pero sí el de falsos positivos y negativos en la detección de entidades.
- Sin datos de cuantización: no se han publicado tipos de cuantización ni pesos GGUF, lo que limita el despliegue en entornos de muy bajos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hafsteinn/icelandic-modernbert-xl-ner
- Modelo base: https://huggingface.co/hafsteinn/icelandic-modernbert-ws-E-xl-s0
- Paper: https://arxiv.org/abs/2610.36230 (Beyond IceBERT: Open-Data ModernBERT Encoders for Icelandic from 12M to 1B Parameters)
- Corpus MIM-GOLD-NER (CLARIN-IS): http://hdl.handle.net/20.500.12537/42
