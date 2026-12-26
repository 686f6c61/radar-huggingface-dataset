# berilanadut/beril_fineweb_100k_128k

## Resumen

`beril_fineweb_100k_128k` es un tokenizador Byte-Level BPE entrenado sobre textos en turco, publicado por el usuario `berilanadut` el 23 de diciembre de 2026. No es un modelo de lenguaje: el repositorio contiene exclusivamente los ficheros del tokenizador y los metadatos de su entrenamiento, sin pesos de red neuronal. Su propósito es servir como componente de tokenizacion para modelos o pipelines que operen en turco.

El tokenizador se ha entrenado con 100.000 documentos del split `train`, configuracion `tur_Latn` (columna `text`), del conjunto de datos `HuggingFaceFW/fineweb-2`, con un vocabulario objetivo de 128.000 tokens y una frecuencia minima de fusion BPE de 2. En la evaluacion indicada por el autor alcanza una fertility de 1,4208 tokens por palabra y 5,39 caracteres por token sobre un conjunto de prueba de 2.000 documentos.

Su relevancia es acotada pero util para quien necesite un vocabulario turco de 128.000 entradas entrenado con datos web de calidad de FineWeb-2, con un ecosistema dinamico en vez de uno pentadelica. El autor lo enmarca dentro de una comparativa de 18 tokenizadores de turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-Level BPE |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (ficheros de tokenizador para `transformers`, no pesos) |

## Arquitectura y entrenamiento

Se trata de un tokenizador de tipo Byte-Level BPE, entrenado con un vBPE. El vocabulario objetivo declarado es de 128.000 tokens y la frecuencia minima de fusion BPE es de 2. El corpus de entrenamiento fueron las 100.000 primeros documentos del split `train` de la configuracion `tur_Latn` de `HuggingFaceFW/fineweb-2`. Durante el entrenamiento se descartaron documentos que, tras normalizar espacios, coincidian exactamente con el texto de prueba, para evitar fugas entre los conjunto de entrenamiento y evaluacion.

La evaluacion se realizo sobre 2.000 documentos no vistos (770.088 palabras separadas por espacios) tomados de la primera experimentacion de FineWeb-2. Las metricas publicadas son fertility de 1,4208 tokens por palabra, 1.421 tokens por cada 1.000 palabras y 5,39 caracteres por token. No se indica si el tokenizador tiene un bloqueador de tokens especiales previo (pre-tokenizer) más allá del espacio raw escrtito por defecto de Byte-Level BPE.

## Capacidades

- Tokenizacion de texto en turco con vocabulario de 128.000 entradas.
- Codificacion y decodificacion a nivel de byte (Byte-Level BPE), con cobertura de cualquier cadena UTF-8.
- Generacion de `input_ids` y `attention_mask` para modelos entrenados con este tokenizador.
- Encapsulamiento en `AutoTokenizer` de `transformers`.
- Integracion en pipelines de entrenamiento e inferencia que usen la libreria `transformers`.
- No realiza generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo pensamiento: no es un modelo de lenguaje.
- Capacidad multilingue limitada al turco en la practica, aunque, por ser byte-level, puede tokenizar otros idiomas sin producir tokens desconocidos.

## Casos de uso

- Entrenamiento de un modelo de lenguaje en turco: usar este tokenizador como base para un Transformer que se entrene desde cero, ya que su vocabulario de 128.000 entradas y su fertility de 1,4208 tokens por palabra reducen la longitud de las secuencias frente a tokenizadores multilingues de vocabulario masicas.
- Ajuste de modelos existentes con adaptacion de vocabulario: incorporar este tokenizador a un modelo entrenado previamente en otro tokenizador y reajustar las capas de embeddings para reducir la fragmentacion de palabras turcas.
- Analisis de corpus turco: el tokenizador permite medir la longitud en tokens de un corpus turco (por ejemplo, 1.421 tokens por cada 1.000 palabras segun el autor), util para dimensionar presupuestos de contexto y de entrenamiento.
- Investigacion comparativa de tokenizadores: el autor publica la comparativa de 18 tokenizadores en el mismo espacio de experimentos, lo que permite replicar y comparar la fertility de este tokenizador frente a otros.
- Preprocesamiento de datos para modelos de traduccion automatica turco a otros idiomas: el tokenizador permite aplicar subword segmentation a nivel de bytes y reconstruir el texto, lo que facilita herramientas de limpieza y alineacion de pares.
- Evaluacion de calidad de datos: analizar la distribucion de tokens emitidos sobre corpus turcos para detectar anomalias (por ejemplo, exceso de caracteres de control o bytes de relleno) antes de entrenar en ellos.
- Base para un tokenizador especifico de dominio (turco juridico, clinico, etc.): reentrenar o continuar el entrenamiento BPE del tokenizador sobre un corpus de dominio y comparar su fertility frente a esta version generalista.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fertility (token/palabra) | 1,4208 |
| Tokens por 1.000 palabras | 1421 |
| Caracteres por token | 5,39 |

Estos valores se miden sobre 2.000 documentos (770.088 palabras) de `FineWeb-2` `tur_Latn`. El autor advierte de que los resultados procedentes de `FineWeb-2` no representan por si solos el rendimiento en otros tipos de texto y que no se han medido cuasi-duplicados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje.

## Requisitos de hardware

- No aplica el calculo de VRAM para pesos, ya que el repositorio no contiene pesos de modelo.
- El tokenizador se carga en CPU y ocupa unos pocos megabytes en memoria (128.000 entradas de vocabulario mas ficheros de fusiones BPE).
- Cabe en cualquier equipo, incluidos portatiles modestos y entornos sin GPU.
- Despliegue: se usa como componente de `transformers` (`AutoTokenizer.from_pretrained`); el tag `endpoints_compatible` indica que puede servir como tokenizador de un endpoint compatible con `transformers`.
- Latencia y throughput: no aplican como modelo generativo; el coste de una llamada a `tokenize`/`encode` es del orden de microsegundos por texto corto, pero no se han publicado medidas.

## Comparativa con modelos similares

| Tokenizador | Tamano de vocabulario | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `berilanadut/beril_fineweb_100k_128k` | 128.000 | Byte-Level BPE | `tr` | no disponible | Hugging Face, 0 descargas, 0 likes |
| `berilanadut/turkce-bpe-tokenizer-deneyleri` | conjunto de 18 tokenizadores comparados | Byte-Level BPE | `tr` | no disponible | Hugging Face |
| Tokenizador multilingue tipo por ejemplo XLM-RoBERTa | 250.000 aprox. | SentencePiece/BPE | multilingue | no disponible | Hugging Face |
| Tokenizador turco de por ejemplo BERTurk/LD produkts | no disponible | BPE/WordPiece | `tr` | no disponible | Hugging Face |

No se dispone de datos suficiente para comparar valores numericos de fertility entre estos tokenizadores; el autor publica la comparativa de los 18 experimentos en su repositorio `turkce-bpe-tokenizer-deneyleri`.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni tiene capacidades de razonamiento. Su uso esta limitado a tokenizacion y a servir como componente en otros sistemas.
- El entrenamiento se hizo con 100.000 documentos de `FineWeb-2` en la configuracion `tur_Latn`; el vocabulario puede estar sesgado hacia el registro web y hacia los temas presentes en ese subconjunto.
- La fertility de 1,4208 tokens por palabra se ha medido sobre 2.000 documentos de `FineWeb-2`; el autor advierte de que no representa el rendimiento en otros dominios.
- No se han medido cuasi-duplicados en el conjunto de test, lo que puede inflar ligeramente las metricas.
- No se conoce la licencia del repositorio ni de los datos base; conviene revisar la licencia de `HuggingFaceFW/fineweb-2` antes de uso comercial.
- El autor no puede garantizar compatibilidad con modelos ya entrenados; usar este tokenizador en un modelo existente normalmente requiere reajustar embeddings y, potencialmente, preentrenar de nuevo las capas superiores.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/berilanadut/beril_fineweb_100k_128k
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Repositorio de experimentos y comparativa de 18 tokenizadores: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook final del experimento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Metadatos de la experimentacion: https://huggingface.co/berilanadut/beril_fineweb_100k_128k/blob/main/metadata.json
