# berilanadut/beril_fineweb_10k_128k

## Resumen

`beril_fineweb_10k_128k` es un tokenizer byte-level BPE entrenado específicamente para turco por el usuario `berilanadut`. El repositorio contiene únicamente los ficheros del tokenizer y metadatos de entrenamiento; no incluye pesos de un modelo de lenguaje. Se entrenó sobre 10.000 documentos del config `tur_Latn` del dataset FineWeb-2 con un vocabulario objetivo de 128.000 tokens y una frecuencia mínima de fusión BPE de 2.

El tokenizer está pensado para servir de base a futuros modelos en turco o para evaluar la eficiencia de tokenización en ese idioma. Su métrica principal publicada es una fertility de 1,4476 tokens por palabra sobre un conjunto de evaluación de 2.000 documentos (770.088 palabras separadas por espacios), lo que equivale a unos 1.448 tokens por cada 1.000 palabras y 5,29 caracteres por token. Estos datos permiten comparar su comportamiento frente a otros tokenizers turcos del mismo autor.

Es relevante ahora porque el turco, al ser una lengua aglutinante, suele sufrir una tokenización ineficiente con vocabularios multilingües genéricos, lo que encarece el entrenamiento y la inferencia. Un tokenizer dedicado con vocabulario grande (128K) busca reducir el número de tokens por palabra y mejorar la compresión del texto turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica: solo tokenizer) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica a un tokenizer) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizer de `transformers` (tokenizer.json, vocabulario y metadatos); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

Se trata de un tokenizer byte-level BPE, es decir, un algoritmo de segmentación subpalabra que opera sobre bytes y aplica fusiones BPE aprendidas de forma estadística. El vocabulario objetivo es de 128.000 tokens y la frecuencia mínima de fusión se fijó en 2. El entrenamiento se realizó sobre 10.000 documentos del split `train`, columna `text`, del config `tur_Latn` del dataset `HuggingFaceFW/fineweb-2`.

El autor indica que el conjunto de test compartido proviene del primer experimento de FineWeb; en la versión de 32K se usaron los primeros 10.000 registros de entrenamiento, mientras que en las versiones de 64K y 128K se filtraron las coincidencias exactas con el texto de test. No se menciona ningún tipo de ajuste por refuerzo (RLHF/DPO) ni entrenamiento de pesos, ya que el repositorio solo aloja el tokenizer.

## Capacidades

- Tokenización y detokenización de texto en turco con byte-level BPE.
- Segmentación subpalabra con vocabulario de 128.000 tokens.
- Compatibilidad con la librería `transformers` mediante `AutoTokenizer`.
- Carga directa mediante `AutoTokenizer.from_pretrained("berilanadut/beril_fineweb_10k_128k")`.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente, al no ser un modelo de lenguaje.
- No dispone de modo de pensamiento ni capacidades multimodales.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de modelos: el tokenizer puede usarse para convertir grandes volúmenes de texto turco en secuencias de IDs antes de entrenar un modelo desde cero, aprovechando su vocabulario de 128K para reducir la longitud de las secuencias.
- Evaluación comparativa de eficiencia de tokenización: su fertility de 1,4476 tokens por palabra permite compararlo con otros tokenizers turcos del mismo autor (hay 18 tokenizers comparados en el repositorio de experimentos) para elegir el más eficiente en un pipeline concreto.
- Construcción de datasets tokenizados para fine-tuning: al ser compatible con `transformers`, se puede integrar en scripts de preparación de datos que generen ficheros de entrenamiento ya tokenizados.
- Análisis de compresión de texto turco: la métrica de 5,29 caracteres por token sirve para estimar costes de almacenamiento y de contexto en aplicaciones que procesan texto turco.
- Integración en pipelines de NLP en producción para turco: cualquier tarea downstream (clasificación, NER, traducción) que requiera un tokenizer específico de turco puede usar este como componente de entrada.
- Investigación sobre lenguas aglutinantes: permite estudiar cómo un vocabulario grande (128K) frente a alternativas más pequeñas (32K, 64K) afecta a la fragmentación de palabras turcas.
- Reproducción de experimentos: el repositorio incluye el notebook de entrenamiento y los metadatos, lo que facilita reproducir o extender el experimento con otros tamaños de vocabulario o datasets.

## Benchmarks y rendimiento

El autor publica métricas de tokenización sobre un conjunto de evaluación de 2.000 documentos y 770.088 palabras separadas por espacios, procedente del primer experimento de FineWeb-2:

| Metrica | Valor |
|---|---:|
| Fertility (token/palabra) | 1,4476 |
| Tokens por 1.000 palabras | 1.448 |
| Caracteres por token | 5,29 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque el repositorio no contiene un modelo de lenguaje. El propio autor advierte que la evaluación procede de FineWeb-2 y no representa por sí sola el rendimiento en otros tipos de texto, y que no se midieron copias cercanas.

## Requisitos de hardware

- No requiere GPU: es un tokenizer y se ejecuta en CPU.
- Consumo de memoria mínimo (del orden de megabytes para el vocabulario de 128K tokens).
- Compatible con cualquier máquina capaz de ejecutar Python y `transformers`.
- No aplican opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, ya que no hay pesos de modelo que servir.
- No aplican estimaciones de latencia o throughput de inferencia de un modelo de lenguaje; el coste es el propio de tokenizar texto, proporcional al número de caracteres.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Idioma | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `berilanadut/beril_fineweb_10k_128k` | 128K | Turco | FineWeb-2 (`tur_Latn`) | no disponible | Hugging Face |
| Versiones 32K y 64K del mismo autor | 32K / 64K | Turco | FineWeb-2 (`tur_Latn`) | no disponible | Hugging Face (repositorio de experimentos) |
| Otros tokenizers turcos del autor (18 en total) | no disponible | Turco | no disponible | no disponible | Hugging Face (repositorio `turkce-bpe-tokenizer-deneyleri`) |

La comparativa se limita a los tokenizers del mismo autor porque la información proporcionada no incluye otros tokenizers turcos de referencia con métricas comparables. No se dispone de datos de licencia ni de benchmarks de terceros para establecer una comparación más amplia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas de razonamiento, código o matemáticas.
- La licencia no está especificada en la información disponible, por lo que no se puede confirmar si permite uso comercial.
- La evaluación se realizó únicamente sobre texto de FineWeb-2 (`tur_Latn`); el rendimiento en otros dominios (jurídico, técnico, redes sociales) no está medido.
- El autor advierte de que no se midieron copias cercanas en el conjunto de evaluación, lo que podría afectar a la validez de la fertility reportada.
- El vocabulario de 128K es grande, lo que aumenta el tamaño de la matriz de embeddings si se usa para entrenar un modelo desde cero.
- Solo cubre turco; no está diseñado para otros idiomas.
- No hay información sobre sesgos, alucinación ni comportamiento en producción porque no hay modelo de pesos asociado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_fineweb_10k_128k
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/05_beril_fineweb_10k_64k_128k.ipynb
- Repositorio de experimentos con 18 tokenizers: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadatos del experimento: `metadata.json` (en el repositorio del tokenizer)
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
