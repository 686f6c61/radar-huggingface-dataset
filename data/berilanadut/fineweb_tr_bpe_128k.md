# berilanadut/fineweb_tr_bpe_128k

## Resumen

`fineweb_tr_bpe_128k` es un tokenizer Byte-Level BPE entrenado especificamente para turco por el usuario berilanadut. No se trata de un modelo de lenguaje con pesos: el repositorio contiene unicamente los ficheros del tokenizer y metadatos de entrenamiento, por lo que su funcion es convertir texto turco en IDs de tokens y viceversa dentro de pipelines de transformers.

El entrenamiento se realizo sobre 50.000 documentos del subconjunto `tur_Latn` (split `train`, columna `text`) del dataset FineWeb-2, con un vocabulario objetivo de 128.000 tokens y una frecuencia minima de fusion BPE de 2. La evaluacion se hizo sobre 2.000 documentos reservados (770.088 palabras separadas por espacios), obteniendo una fertility de 1,4251 tokens por palabra y 5,37 caracteres por token.

Su relevancia es acotada pero concreta: ofrece una alternativa de vocabulario grande (128K) para tokenizar turco con mejor compresion por token que vocabularios multilingues genericos de menor tamano, y viene acompanado de un estudio comparativo frente a otros 18 tokenizers publicados en un repositorio de experimentos. Es util para quien entrene o ajuste modelos especificamente en turco y quiera controlar el coste de tokenizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (no contiene pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (codigo `tr`) |
| Licencia | No disponible |
| Formato de pesos | Ficheros de tokenizer (tokenizer.json / vocabulario y merges) cargables con `AutoTokenizer` de transformers |

## Arquitectura y entrenamiento

El tokenizer emplea Byte-Level BPE, es decir, parte de la representacion en bytes del texto y aplica fusiones BPE aprendidas estadisticamente sobre el corpus. El vocabulario objetivo es de 128.000 tokens y la frecuencia minima de fusion se fijo en 2, lo que permite incorporar unidades subword de aparicion poco frecuente, algo relevante en una lengua aglutinante como el turco.

El corpus de entrenamiento son 50.000 documentos del split `train` de `HuggingFaceFW/fineweb-2`, configuracion `tur_Latn`, columna `text`. Los 2.000 registros siguientes se reservaron para evaluacion. No hay informacion sobre tecnicas adicionales (normalizacion, filtrado, pre-tokenizacion) ni sobre pesos de modelo, ya que el trabajo se limita al entrenamiento del tokenizer. La evaluacion reporta 770.088 palabras separadas por espacios en el conjunto de test.

## Capacidades

- Tokenizacion y detokenizacion de texto turco en representacion byte-level, robusta frente a caracteres no vistos (incluidas letras turcas como `ı`, `ğ`, `ş`, `ç`, `ö`, `ü`).
- Vocabulario de 128.000 tokens, pensado para reducir el numero de tokens por palabra respecto a vocabularios multilingues mas pequenos.
- Uso directo con la libreria `transformers` mediante `AutoTokenizer.from_pretrained`.
- Compatible con la etiqueta `endpoints_compatible` del Hub, es decir, puede servirse a traves de la API de inferencia de Hugging Face para operaciones de tokenizacion.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: al no contener pesos, no ejecuta ninguna tarea de modelado.
- Soporte multilingue limitado al turco; no hay evidencia de cobertura de otros idiomas.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: el tokenizer se puede usar para preparar corpus y fijar el vocabulario de un LLM o de un modelo encoder (BERT-like) entrenado o ajustado desde cero en turco, aprovechando el vocabulario de 128K para mejorar la eficiencia de secuencia.
- Ajuste fino (fine-tuning) de modelos existentes con vocabulario propio: en escenarios donde se reemplaza el tokenizer original por uno adaptado al turco, sirve para reentrenar embeddings y reducir la longitud media de las secuencias.
- Estimacion de costes de inferencia y presupuesto de contexto: con una fertility medida de 1,4251 tokens por palabra sobre FineWeb-2 turco, permite proyectar cuantos tokens consumira un corpus o un prompt antes de elegir un modelo concreto.
- Analisis de compresion y comparativas de tokenizers: los datos de evaluacion (fertility, tokens por 1.000 palabras, caracteres por token) permiten contrastar este tokenizer con los otros 18 analizados en el repositorio de experimentos.
- Preprocesamiento en pipelines de NLP turco: clasificacion de texto, etiquetado de secuencias o indexacion documental en un motor de busqueda que necesite segmentar texto turco en subwords.
- Limpieza y depuracion de datasets: la funcion `tokenize` permite inspeccionar como se fragmentan palabras turcas concretas y detectar problemas de normalizacion en un corpus antes de entrenar.
- Prototipado rapido de un vocabulario turco de gran tamano: util como punto de partida reproducible (configuracion, dataset y criterios de fusion documentados) para equipos que necesiten construir sus propios tokenizers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos proporcionados son metricas de tokenizacion sobre un conjunto de evaluacion de 2.000 documentos turcos:

| Metrica | Valor |
|---|---:|
| Fertility (tokens por palabra) | 1,4251 |
| Tokens por 1.000 palabras | 1.425 |
| Caracteres por token | 5,37 |
| Documentos de evaluacion | 2.000 |
| Palabras separadas por espacios | 770.088 |
| Documentos de entrenamiento | 50.000 |
| Tamano de vocabulario objetivo | 128.000 |

No se proporcionan resultados comparativos numericos frente a los otros 18 tokenizers mencionados en el repositorio de experimentos, solo el enlace a ese estudio.

## Requisitos de hardware

- No requiere GPU: es un tokenizer, se ejecuta en CPU.
- Memoria en RAM del orden de decenas de megabytes al cargar el vocabulario y las reglas de fusion; el consumo exacto no esta publicado.
- Despliegue mediante la libreria `transformers` (`AutoTokenizer`) o, si los artefactos estan en formato compatible, con tokenizers de Hugging Face; tambien disponible a traves de los endpoints compatibles del Hub.
- No aplica cuantizacion, VRAM ni throughput de inferencia de modelo, por tratarse de un componente de preprocesamiento.
- El coste real de computo aparece aguas abajo: con 1,4251 tokens por palabra, el numero de tokens consumidos por los modelos que lo usen sobre texto turco de tipo FineWeb-2 sera aproximadamente ese multiplo del numero de palabras.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Corpus de entrenamiento | Enfoque | Licencia |
|---|---:|---|---|---|
| `berilanadut/fineweb_tr_bpe_128k` | 128.000 | FineWeb-2 `tur_Latn` (50.000 documentos) | Byte-Level BPE especifico para turco | No disponible |
| Tokenizers multilingues de uso comun (p. ej. vocabularios tipo SentencePiece BPE de familias LLM) | Variable, habitualmente 32K-256K compartidos entre idiomas | Corpus multilingues generales | BPE/SentencePiece multilingue | Segun el modelo anfitrion |
| `tokenizers` oficiales de modelos turcos de la comunidad | No disponible | No disponible | BPE/Unigram | No disponible |

No hay datos comparativos publicados en la informacion disponible frente a modelos con nombre y resultados numericos; el autor enlaza a un estudio propio con 18 tokenizers, pero el contenido de esa comparativa no forma parte de esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene capacidades de razonamiento, codigo o vision. Cualquier evaluacion de "rendimiento" debe referirse a metricas de tokenizacion, no a tareas de comprension.
- La licencia no esta declarada en la informacion disponible, lo que impide asumir uso comercial libre; conviene contactar con el autor antes de integrarlo en producto.
- La evaluacion se limita a 2.000 documentos procedentes de FineWeb-2 (`tur_Latn`), un corpus web; el propio autor advierte de que no representa por si sola otros tipos de texto (tecnico, legal, conversacional) y de que no se midieron copias cercanas (near-duplicates).
- Vocabulario de 128.000 tokens: si se usa con modelos preentrenados que ya tienen su propio vocabulario, no son intercambiables sin reentrenar embeddings y capas de salida, con el coste asociado.
- Un unico idioma (`tr`) y representacion `tur_Latn`: no hay evaluacion para turco en otros alfabetos ni para mezcla de idiomas.
- El repositorio es practicamente nuevo (creado en diciembre de 2026) y con cero descargas y cero likes registrados, por lo que no hay validacion independiente de terceros.
- Riesgo de que el numero de ficheros y la configuracion del tokenizer no coincidan con lo documentado en la model card: no se publica el detalle de `metadata.json` en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/berilanadut/fineweb_tr_bpe_128k
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Repositorio de experimentos con 18 tokenizers (comparativa y resultados): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook final del proyecto (Karma 200K y comparativa de 18 tokenizers): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Metadatos de entrenamiento referenciados en la model card: `metadata.json` (dentro del repositorio del tokenizer)
