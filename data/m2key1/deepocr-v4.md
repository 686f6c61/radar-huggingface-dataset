# M2key1/deepocr-v4

## Resumen

DeepOCR v4.1 es un modelo de reconocimiento de texto a nivel de linea (OCR y HTR) especializado en documentos historicos impresos y manuscritos. Lo desarrolla David Fleischhacker (M2key1) y se distribuye bajo licencia Apache-2.0. Resuelve el problema de transcribir lineas de texto de material historico europeo, desde la Edad Media hasta la epoca moderna, donde los OCR convencionales fallan por tipografias antiguas, abreviaturas, ligaduras y caligrafias manuscritas.

El modelo combina dos componentes: un codificador visual de 156,0M de parametros (backbone CNN agrupado, cuatro capas transformer con mezcla de expertos y una cabeza CTC sobre bytes) y un decodificador de subpalabras de 305,6M de parametros, un modelo de lenguaje OLMo 3 de 238M destilado de HabsburgLLM y extendido con atencion cruzada a las caracteristicas de imagen. En total suma 461,6M de parametros.

La version v4.1 es un ajuste adicional de v4 sobre cinco colecciones mas (checo, estonio, danes, portugues e ingles) con etiquetas corregidas. Segun la model card, comete un 11% menos de errores que v4 en cartas manuscritas no vistas y devuelve linea vacia en recortes en blanco, donde v4 inventaba texto. Es relevante para proyectos de digitalizacion de archivos historicos que necesitan transcripcion fiable a nivel de linea con control sobre convenciones tipograficas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: CNN agrupada + 4 capas transformer MoE + cabeza CTC sobre bytes, con decodificador de subpalabras OLMo 3 y atencion cruzada |
| Parametros totales | 461,6M (156,0M codificador visual + 305,6M decodificador) |
| Parametros activos | 8 expertos activos por columna de 64, mas un experto compartido (solo en las capas MoE del codificador) |
| Longitud de contexto | Entrada de una linea de texto como imagen RGB, escalada a 256 px de alto y hasta 6144 px de ancho |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles de forma explicita; entrenado con material historico europeo (checo, estonio, danes, portugues, ingles entre las colecciones anadidas en v4.1) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`deepocr-v4.pt`), con configuracion de arquitectura, decodificador y tokenizador embebidos; LM KenLM byte-level 6-gram (`union_bytes_v3.bin`) y diccionario (`union_bytes_v3.dict`) |

## Arquitectura y entrenamiento

El codificador visual procesa una linea de imagen con un backbone CNN agrupado seguido de cuatro capas transformer con mezcla de expertos (64 expertos, 8 activos por columna mas un experto compartido) y una cabeza CTC sobre un vocabulario de 261 tokens de bytes, lo que permite emitir cualquier caracter Unicode. El decodificador de subpalabras es un OLMo 3 de 238M de parametros destilado de HabsburgLLM, con tokenizador de 48k, conectado a las caracteristicas de imagen mediante atencion cruzada. En inferencia, el decodificador genera cuatro lineas candidatas y la cabeza CTC puntua cada una contra la imagen, eligiendo la mejor en conjunto.

El entrenamiento usa datasets publicos de impresion y manuscritura historicas y transcripciones de linea generadas con DeepLabel. v4.1 anade colecciones en checo, estonio, danes, portugues e ingles. Durante el entrenamiento se mantuvieron las columnas de imagen enmascaradas en su sitio, el decodificador leyo las caracteristicas no enmascaradas y se introdujo un 3% de lineas en blanco o boca abajo con transcripcion vacia, lo que explica la robustez frente a recortes vacios. Una linea se lee igual de forma aislada o en lote con lineas mas largas, hasta redondeo de coma flotante. No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento de texto a nivel de linea en material historico impreso y manuscrito.
- Emision de cualquier caracter Unicode gracias a la cabeza CTC sobre bytes.
- Decodificacion con decodificador de subpalabras: genera cuatro candidatos y la cabeza CTC selecciona el mejor contra la imagen.
- Busqueda por haces CTC con modelo de lenguaje KenLM byte-level 6-gram (`transcribe_beam`) como alternativa.
- Cuatro convenciones de transcripcion configurables: `long_s` (ſ), `oblique_hyphen` (⸗), `typographic_punctuation` y `expand_abbreviations`, todas desactivadas por defecto.
- Devuelve linea vacia en recortes en blanco (300 de 300 en la evaluacion).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo image-to-text de un solo paso.
- No tiene vision general ni audio; la entrada es exclusivamente una linea de texto como imagen.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo transcribe lineas de manuscritos e impresos europeos desde la Edad Media hasta la epoca moderna, adecuado por su entrenamiento especifico en ese material y su CER del 2,94% en validacion con decodificador de subpalabras.
- Proyectos de historia y humanidades digitales: permite convertir colecciones de cartas manuscritas de alrededor de 1900 con un CER del 4,03% en material no visto, frente al 4,54% de v4, lo que reduce la correccion manual posterior.
- Preservacion de prensa historica: con la convencion `long_s` y `typographic_punctuation` activadas, transcribe textos impresos antiguos respetando la s larga y la puntuacion tipografica original.
- Extraccion de datos de registros parroquiales y censos: al devolver linea vacia en recortes en blanco, evita introducir texto espurio en pipelines de extraccion masiva donde los recortes pueden estar mal segmentados.
- Integracion en pipelines con detector de lineas: el modelo requiere segmentacion previa, por lo que se encadena tras un detector de lineas y se ejecuta por lotes; la invariancia de lectura entre linea aislada y en lote facilita el procesamiento por batches.
- Edicion y publicacion de transcripciones diplomaticas: las convenciones configurables permiten generar transcripciones con abreviaturas expandidas o sin expandir segun el criterio editorial del proyecto.
- Entrenamiento y ajuste de modelos propios: al ser Apache-2.0 y estar el codigo en GitHub, sirve como base para fine-tuning sobre colecciones especificas de una institucion.

## Benchmarks y rendimiento

Tasa de error de caracter (CER), menor es mejor. Todos los modelos se evaluan sobre las mismas lineas y etiquetas.

| Material | Decodificacion | v3 | v4 | v4.1 |
|---|---|---|---|---|
| Muestra de validacion reservada, 1.721 lineas | greedy | 5,49% | 5,19% | 3,48% |
| | beam 10 + KenLM | 5,08% | 4,77% | 3,11% |
| | decodificador de subpalabras | no disponible | 4,45% | 2,94% |
| Cartas manuscritas no vistas de alrededor de 1900, 1.972 lineas | beam 10 + KenLM | 9,15% | 5,94% | 5,13% |
| | decodificador de subpalabras | no disponible | 4,54% | 4,03% |
| Lineas reservadas de las cinco colecciones anadidas en v4.1, 2.000 lineas | decodificador de subpalabras | no disponible | 18,04% | 4,79% |

En 300 recortes en blanco, v4.1 devuelve linea vacia en todos; v4 escribia texto en todos. La model card senala que las cifras de v3 y v4 difieren de versiones anteriores de la tarjeta porque la muestra y las etiquetas se han corregido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 461,6M de parametros en precision completa el peso ronda 1,8 GB, y el repositorio ocupa 3,8 GB incluyendo el modelo de lenguaje KenLM y el diccionario.
- GPU recomendadas: no especificadas en la model card; el ejemplo de uso selecciona CUDA si esta disponible y cae a CPU en caso contrario.
- Cabe en GPU de consumo: por tamano (menos de 500M de parametros) es previsible que quepa en GPUs de consumo, pero no se confirma en la informacion disponible.
- Opciones de despliegue: el codigo de inferencia (`infer.py` del repositorio DeepOCR, commit `163c1b2` o posterior) con PyTorch; tambien DeepLabel lee con el decodificador de subpalabras. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. La unica comparacion interna es con las versiones anteriores del propio modelo (v3 y v4), recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepOCR v4.1 | 461,6M | linea de hasta 6144 px de ancho | Apache-2.0 | Hugging Face y GitHub |
| DeepOCR v4.0 | 461,6M | linea de hasta 6144 px de ancho | Apache-2.0 | Hugging Face (revision `v4.0`) |
| DeepOCR v3 | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos OCR/HTR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Lee solo lineas individuales: necesita un detector de lineas o segmentacion previa.
- Una linea de una o dos palabras da poco contexto al decodificador, que puede escribir una palabra mas comun que la que aparece en la pagina.
- Las lineas boca abajo no se leen: v4.1 devuelve linea vacia en casi todas; hay que girar el recorte antes.
- En secuencias de puntos guia el decodificador puede escribir un punto de mas o de menos; la busqueda por haces los cuenta con mas exactitud.
- Rinde mejor en material parecido a sus datos de entrenamiento (impresion y manuscritura europeas de la Edad Media a la epoca moderna); los idiomas raros en el entrenamiento se leen claramente peor.
- No se detallan sesgos conocidos ni tasas de alucinacion mas alla del comportamiento en recortes en blanco y en lineas cortas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento originales, no detalladas en la model card.
- No hay datos publicados de cuantizacion, latencia ni throughput, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/M2key1/deepocr-v4
- Codigo, entrenamiento y arquitectura (DeepOCR): https://github.com/m2key1/DeepOCR
- Herramienta de etiquetado DeepLabel: https://github.com/m2key1/DeepLabel
- Modelo base HabsburgLLM: https://huggingface.co/M2key1/HabsburgLLM
- Repositorio HabsburgLLM: https://github.com/m2key1/HabsburgLLM
