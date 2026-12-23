# berilanadut/beril_karma_50k_32k

## Resumen

`beril_karma_50k_32k` es un tokenizer de tipo Byte-Level BPE entrenado específicamente para turco por el usuario berilanadut. No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizer y los metadatos de entrenamiento, sin pesos de red neuronal. Su propósito es ofrecer una segmentación más eficiente del turco que los tokenizers multilingües genéricos, reduciendo el número de tokens necesarios para representar texto en ese idioma.

El tokenizer se entrenó sobre 50.000 documentos procedentes de dos fuentes: 25.000 de FineWeb-2 (configuración `tur_Latn`) y 25.000 de Wikipedia en turco (`20231101.tr`), con un vocabulario objetivo de 32.000 tokens y una frecuencia mínima de fusión BPE de 2. En la evaluación publicada sobre 2.000 documentos reservados de FineWeb-2 alcanza una fertility de 1,6871 tokens por palabra y 4,54 caracteres por token.

Es relevante para desarrolladores que construyan modelos o pipelines en turco, ya que un tokenizer especializado con vocabulario de 32.000 entradas puede reducir la longitud efectiva de las secuencias frente a tokenizers multilingües de vocabulario mucho mayor, con el consiguiente ahorro en coste de entrenamiento e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (tokenizer, sin pesos de modelo) |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | ficheros de tokenizer de `transformers` (vocabulario y merges) |

## Arquitectura y entrenamiento

Se trata de un tokenizer Byte-Level BPE, es decir, opera sobre bytes y aplica fusiones BPE aprendidas sobre un corpus turco. El vocabulario objetivo es de 32.000 tokens y la frecuencia mínima de fusión es 2. El corpus de entrenamiento combina 25.000 documentos de FineWeb-2 (`tur_Latn`, split `train`, columna `text`) y 25.000 documentos de Wikipedia en turco (`20231101.tr`, split `train`, columna `text`), para un total de 50.000 documentos.

Durante el entrenamiento se descartaron coincidencias exactas con el texto de test tras normalizar espacios, para evitar contaminación. La evaluación se realizó sobre 2.000 documentos reservados del primer experimento de FineWeb-2, con 770.088 palabras separadas por espacios, obteniendo una fertility de 1,6871 tokens por palabra, 1.687 tokens por cada 1.000 palabras y 4,54 caracteres por token.

## Capacidades

- Segmentación de texto turco en tokens mediante Byte-Level BPE.
- Codificación y decodificación de cadenas con la API `AutoTokenizer` de `transformers`.
- Manejo de caracteres turcos (incluidas letras como ç, ğ, ı, ö, ş, ü) a nivel de byte.
- Compatibilidad con `endpoints_compatible` según las etiquetas del repositorio.
- No incluye generación de texto, razonamiento, código, visión ni tool calling: al no contener pesos de modelo, no tiene capacidades generativas.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de modelos de lenguaje: el tokenizer permite convertir grandes volúmenes de texto turco en secuencias de IDs con una fertility de 1,6871 tokens por palabra, lo que reduce la longitud de las secuencias respecto a tokenizers multilingües.
- Tokenización en pipelines de clasificación o NER en turco: al estar especializado en el idioma, segmenta mejor sufijos y aglutinaciones propias del turco, lo que puede mejorar la calidad de las representaciones en tareas downstream.
- Evaluación comparativa de tokenizers: el repositorio forma parte de un conjunto de 18 tokenizers comparados, por lo que sirve como referencia para medir el impacto del tamaño de vocabulario y de la composición del corpus en la eficiencia de tokenización.
- Construcción de modelos pequeños específicos para turco: un vocabulario de 32.000 tokens reduce el tamaño de la matriz de embeddings frente a vocabularios de 100.000 o más, lo que abarata el entrenamiento de modelos compactos.
- Análisis de eficiencia de tokenización en producción: los metadatos de evaluación (fertility, caracteres por token) permiten estimar el coste de inferencia y el consumo de contexto antes de desplegar un modelo que use este tokenizer.
- Investigación sobre normalización y limpieza de corpus turcos: el proceso de entrenamiento documentado (descarte de coincidencias exactas con test, frecuencia mínima de fusión) sirve como plantilla reproducible para experimentos similares.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Fertility (token/kelim) | 1,6871 |
| Tokens por 1.000 palabras | 1.687 |
| Caracteres por token | 4,54 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el repositorio no contiene pesos de modelo. La evaluación publicada se limita a métricas de tokenización sobre 2.000 documentos reservados de FineWeb-2 (770.088 palabras).

## Requisitos de hardware

- VRAM para inferencia: no aplica; un tokenizer no requiere GPU ni memoria de acelerador.
- GPU recomendadas: no aplica; la tokenización se ejecuta en CPU.
- Cabe en cualquier equipo, incluidos portátiles sin GPU.
- Despliegue: se carga con `AutoTokenizer.from_pretrained` de la librería `transformers`; también puede integrarse en pipelines de `tokenizers` o en servidores de inferencia que carguen el tokenizer junto a un modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del volumen de texto.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| beril_karma_50k_32k | 32.000 | turco | no disponible | Hugging Face (berilanadut) |
| Tokenizers multilingües de referencia (p. ej. los usados por modelos multilingües de gran tamaño) | no disponible | multilingüe | no disponible | no disponible |

No se dispone de datos comparativos publicados en la información proporcionada frente a otros tokenizers turcos concretos; el autor referencia un repositorio con la comparación de 18 tokenizers, pero los resultados no se incluyen en esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede usarse para tareas de razonamiento, código o visión.
- La evaluación se realizó únicamente sobre documentos de FineWeb-2; el propio autor advierte de que no representa por sí sola el rendimiento en otros tipos de texto.
- No se midió la presencia de copias cercanas (near-duplicates) en la evaluación.
- El tokenizer está entrenado solo para turco; su uso con otros idiomas puede degradar la eficiencia de tokenización.
- La licencia no está indicada, por lo que no se puede confirmar si el uso comercial está permitido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- Los datos de creación y actualización del repositorio figuran como 2026-12-23, fecha posterior a la consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_karma_50k_32k
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/08_beril_karma_50k_32k_64k_128k.ipynb
- Comparativa de 18 tokenizers y notebooks: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadatos de la experiencia: https://huggingface.co/berilanadut/beril_karma_50k_32k/blob/main/metadata.json
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
