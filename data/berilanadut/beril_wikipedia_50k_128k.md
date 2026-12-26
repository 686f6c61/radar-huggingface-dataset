# berilanadut/beril_wikipedia_50k_128k

## Resumen

`beril_wikipedia_50k_128k` es un tokenizador Byte-Level BPE entrenado para turco por el usuario `berilanadut`. No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizador y la metadata del entrenamiento, sin pesos de red neuronal. Su interés radica en que documenta de forma explícita el proceso de entrenamiento (dataset, tamaño de vocabulario, frecuencia mínima de merge) y publica métricas de fertilidad sobre un conjunto de evaluación separado.

El tokenizador se entrenó sobre 50.000 documentos del split `train` de `wikimedia/wikipedia`, configuración `20231101.tr`, columna `text`, con un objetivo de vocabulario de 128.000 tokens y una frecuencia mínima de merge BPE de 2. El autor declara que se descartaron coincidencias exactas con texto de test normalizado en espacios para evitar fuga de datos durante el entrenamiento.

Es relevante para desarrolladores que entrenan o ajustan modelos en turco y necesitan comparar la eficiencia de tokenización frente a alternativas; el repositorio incluye una evaluación comparativa entre 18 tokenizadores y publica los notebooks del proyecto. Los resultados reportados son fertility de 1,5287 tokens por palabra, 1.529 tokens por cada 1.000 palabras y 5,01 caracteres por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-Level BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica: no contiene pesos de modelo |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (`tr`) |
| Licencia | No disponible |
| Formato de pesos | Ficheros de tokenizedor compatibles con `transformers` (no se especifica el formato exacto en la informacion proporcionada) |

Especificaciones del entrenamiento del tokenizador:

| Parametro | Valor |
|---|---|
| Vocabulario objetivo | 128.000 tokens |
| Documentos de entrenamiento | 50.000 |
| Dataset | `wikimedia/wikipedia`, config `20231101.tr`, split `train`, columna `text` |
| Frecuencia minima de merge | 2 |
| Libreria | `transformers` |
| Tags | `tokenizer`, `byte-level-bpe`, `turkish`, `endpoints_compatible`, `region:us` |

## Arquitectura y entrenamiento

El componente es un tokenizador Byte-Level BPE estándar, el mismo tipo de tokenizador empleado por la familia GPT. Al operar a nivel de bytes, garantiza cobertura de cualquier cadena UTF-8 sin tokens desconocidos, algo relevante en turco por la presencia de caracteres como `ğ`, `ı`, `ş`, `ç`, `ö` y `ü`. El vocabulario se construyó con un objetivo de 128.000 entradas y un umbral mínimo de frecuencia de merge de 2, aplicado sobre 50.000 documentos de Wikipedia en turco (volcado `20231101.tr`).

El autor indica que durante el entrenamiento se omitieron coincidencias exactas con el texto de test tras normalizar espacios, como medida contra la contaminación del conjunto de evaluación. No se detalla la composición temática del corpus ni el número de caracteres o tokens totales procesados. Tampoco se especifica si se aplicó normalización Unicode o pre-tokenización adicional más allá de la normalización de espacios mencionada.

## Capacidades

- Tokenización y detokenización de texto en turco con cobertura completa de bytes (sin tokens `<unk>` en condiciones normales).
- Segmentación adaptada a la morfología aglutinante del turco, con una ratio medida de 5,01 caracteres por token y 1,5287 tokens por palabra sobre el conjunto de evaluación.
- Integración directa con `transformers` mediante `AutoTokenizer.from_pretrained`.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades de agente: el repositorio no contiene pesos de modelo.
- No incluye tokens especiales documentados ni plantilla de chat en la información proporcionada.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de modelos de lenguaje: el tokenizador permite convertir grandes volúmenes de texto en turco a secuencias de IDs con una eficiencia medida de 1,5287 tokens por palabra, lo que reduce la longitud de secuencia frente a tokenizadores multilingües con vocabulario menor.
- Ajuste fino (fine-tuning) de modelos en turco con vocabulario propio: al disponer de 128.000 entradas se puede sustituir el tokenizador original de un modelo base y reentrenar los embeddings, ganando compacidad en las secuencias para la misma cantidad de texto.
- Análisis de eficiencia de vocabulario en investigación: el repositorio publica métricas comparativas frente a 18 tokenizadores, lo que permite usarlo como referencia reproducible en estudios sobre fertilidad y coste por token en lenguas aglutinantes.
- Sistemas de indexación y búsqueda léxica en turco: la tokenización determinista a nivel de bytes permite construir índices invertidos con vocabulario fijo de 128.000 entradas sin problemas de tokens fuera de vocabulario.
- Evaluación comparativa de pipelines de preprocesado: sirve como línea base para medir el impacto del tamaño de vocabulario y del umbral de merge en la longitud media de las secuencias antes de entrenar.
- Integración en servicios de inferencia servidos con `transformers` o endpoints compatibles: al ser un tokenizador estándar, se puede cargar mediante `AutoTokenizer` en el servidor y usar con el mismo flujo que cualquier tokenizador Hugging Face.

## Benchmarks y rendimiento

El autor no publica benchmarks de modelos de lenguaje, pero sí métricas de eficiencia de tokenización sobre un conjunto de evaluación separado de 2.000 documentos con 770.088 palabras separadas por espacios, procedente de un experimento previo de FineWeb-2:

| Metrica | Valor |
|---|---|
| Fertility (token/palabra) | 1,5287 |
| Tokens por cada 1.000 palabras | 1.529 |
| Caracteres por token | 5,01 |

El autor advierte explícitamente de que la evaluación procede de FineWeb-2 y no representa por sí sola el rendimiento en otros tipos de texto, y que no se midieron copias cercanas (near-duplicates).

## Requisitos de hardware

- VRAM: no aplica para el tokenizador en sí; el consumo de memoria corresponde al proceso de tokenización en CPU (unos pocos cientos de MB según el tamaño del vocabulario y la librería).
- GPU: no requiere GPU. Cualquier CPU moderna puede ejecutar la tokenización; el rendimiento en CPU suele medirse en millones de caracteres por segundo y depende de la implementación (Rust de `tokenizers` frente a Python puro).
- El coste real de VRAM aparece cuando el tokenizador se acompaña de un modelo de lenguaje que lo use; en ese caso la VRAM depende del modelo, no del tokenizador.
- Despliegue: compatible con cualquier entorno que use `transformers` (vLLM, TGI, llama.cpp con conversión previa a GGUF cuando se combine con un modelo, etc.). El repositorio no incluye pesos de modelo, por lo que no hay binarios de inferencia propios.
- Latencia y throughput: no se publican datos de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Aspecto | `beril_wikipedia_50k_128k` | Tokenizadores BPE turcos de referencia | Tokenizadores multilingües (p. ej. vocabularios de 250k de modelos tipo LLM) |
|---|---|---|---|
| Tipo | Byte-Level BPE | BPE / Unigram (según el proyecto) | BPE multilingüe |
| Vocabulario | 128.000 | No disponible en la información proporcionada | ~250.000 |
| Corpus de entrenamiento | 50.000 documentos de Wikipedia en turco | No disponible en la información proporcionada | Corpus multilingüe amplio |
| Fertility reportada (turco) | 1,5287 | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Licencia | No disponible | No disponible en la información proporcionada | Varía según el modelo |
| Pesos de modelo | No (solo tokenizador) | No | Varía |

El autor referencia una comparativa de 18 tokenizadores en el repositorio `berilanadut/turkce-bpe-tokenizer-deneyleri`, pero los resultados de esa comparativa no se incluyen en la información disponible.

## Limitaciones y advertencias

- No contiene pesos de modelo: no puede generar texto ni realizar tareas de inferencia por sí solo.
- Licencia no especificada en la información disponible; antes de usarlo en producción o en trabajos derivados conviene consultar al autor, ya que la ausencia de licencia explícita deja el régimen de uso sin definir.
- Los datos de entrenamiento provienen solo de Wikipedia en turco, por lo que la eficiencia de tokenización puede degradarse en textos técnicos, código, jerga o registros coloquiales no representados en ese corpus.
- La evaluación se realizó sobre FineWeb-2, un dominio distinto al de entrenamiento; el propio autor advierte de que no representa el rendimiento en otros tipos de texto.
- No se midieron copias cercanas en la evaluación, por lo que la cifra de fertilidad podría estar parcialmente optimista si el conjunto de test comparte contenido con el de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado el 23 de diciembre de 2026), por lo que no hay validación externa de la comunidad.
- No se documentan tokens especiales (BOS, EOS, PAD, UNK) ni plantilla de chat, lo que obliga a definirlos manualmente si se usa con un modelo que los requiera.
- Riesgo de alucinación: no aplica directamente al tokenizador, pero sí al modelo que se entrene con él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_wikipedia_50k_128k
- Repositorio de experimentos comparativos (18 tokenizadores): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook final del proyecto: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Metadata de entrenamiento: https://huggingface.co/berilanadut/beril_wikipedia_50k_128k/blob/main/metadata.json
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
