# berilanadut/turkce-bpe-tokenizer-deneyleri

## Resumen

`berilanadut/turkce-bpe-tokenizer-deneyleri` es un repositorio de experimentos de tokenización en turco publicado por el usuario berilanadut. No contiene un modelo de lenguaje generativo, sino un conjunto de 18 tokenizadores Byte-Level BPE entrenados con distintas combinaciones de fuente de datos (FineWeb-2 en turco, Wikipedia y un corpus mixto), número de documentos de entrenamiento (10.000, 50.000, 100.000 y 200.000) y tamaño de vocabulario (32K, 64K y 128K).

El objetivo declarado es medir la eficiencia de compresión de cada configuración mediante la métrica *fertility* (tokens generados por palabra separada por espacios) sobre un conjunto de test fijo de 2.000 documentos y 770.088 palabras. El mejor resultado registrado es una fertility de 1,4208 con 100.000 documentos de FineWeb-2 y vocabulario de 128K.

Es relevante para desarrolladores e investigadores que entrenan o adaptan modelos en turco, porque permite comparar de forma controlada cómo afectan el tamaño del vocabulario y la composición del corpus al coste de tokenización, un factor directo en el coste de entrenamiento e inferencia y en la longitud efectiva de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-Level BPE (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica; tokenizadores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Turco (tr) |
| Licencia | no disponible |
| Formato de pesos | no disponible (tokenizadores; la model card no detalla el formato de los ficheros publicados) |

## Arquitectura y entrenamiento

Cada tokenizador es un Byte-Level BPE entrenado sobre texto en turco. El repositorio agrupa 18 variantes organizadas en seis bloques experimentales: FineWeb-2 con 50.000 documentos (32K/64K/128K), FineWeb-2 con 10.000 documentos (32K/64K/128K), FineWeb-2 con 100.000 documentos (32K/64K/128K), Wikipedia con 50.000 documentos (32K/64K/128K), corpus mixto ("karma") con 50.000 documentos (32K/64K/128K) y corpus mixto con 200.000 documentos (32K/64K/128K).

La evaluación se realizó sobre un conjunto de test común de 2.000 documentos (770.088 palabras) reservado a partir de los registros posteriores a los primeros 50.000 de FineWeb-2. Los experimentos posteriores leen dicho test desde un fichero externo (`fineweb_sabit_test.json` en Google Drive) y excluyen las coincidencias exactas tras normalizar espacios. La model card advierte de que los textos de test originales no se incluyen en el repositorio y de que el orden o contenido de la fuente podría alterar la reproducibilidad. Se publican 11 notebooks de entrenamiento; los notebooks 1–10 son registros históricos y el 11 contiene la ejecución final validada y una comparativa de tres frases de ejemplo para los 18 tokenizadores.

## Capacidades

- Tokenización y codificación/decodificación de texto en turco con Byte-Level BPE.
- Vocabularios de 32K, 64K y 128K entradas según la variante.
- Evaluación comparativa de eficiencia de compresión mediante fertility y caracteres por token.
- No es un modelo generativo: no dispone de generación de texto, razonamiento, código, matemáticas, visión ni capacidades multimodales.
- No soporta tool calling, function calling ni uso como agente.
- Capacidad multilingüe limitada al turco según la etiqueta de idioma declarada.

## Casos de uso

- Selección de tokenizador para un LLM en turco: comparar las 18 variantes con la tabla de fertility para elegir el equilibrio entre tamaño de vocabulario (impacto en la matriz de embeddings) y número de tokens por palabra (impacto en coste de entrenamiento e inferencia).
- Reducción de coste de contexto: un tokenizador con fertility de 1,42 frente a 1,79 implica aproximadamente un 20 % menos de tokens para el mismo texto, lo que alarga la ventana efectiva de contexto sin cambiar la arquitectura del modelo.
- Preprocesado de corpus turcos: usar las variantes de 128K para tokenizar grandes volúmenes de texto antes de entrenar o hacer fine-tuning, minimizando el número de tokens almacenados.
- Análisis de dominio: comparar la fertility de los tokenizadores entrenados con Wikipedia frente a los de FineWeb-2 para decidir qué corpus se aproxima mejor al dominio objetivo (por ejemplo, enciclopédico frente a web general).
- Reproducción de experimentos: reutilizar los notebooks publicados para replicar la metodología de evaluación con un conjunto de test propio y validar qué configuración conviene en un proyecto concreto.
- Investigación sobre tokenización en lenguas aglutinantes: el turco presenta morfología rica y sufijación productiva; este conjunto permite estudiar cómo escala la fertility con el tamaño de vocabulario y el volumen de datos.
- Auditoría de pipelines existentes: tokenizar un corpus de referencia con el tokenizador actual de un modelo y con estas variantes para cuantificar la penalización de tokens en turco.

## Benchmarks y rendimiento

Resultados de fertility publicados en la model card (menor es mejor; test de 2.000 documentos y 770.088 palabras):

| Tokenizador | Documentos | Vocabulario | Fertility | Tokens por 1.000 palabras | Caracteres/token |
|---|---:|---:|---:|---:|---:|
| fineweb_tr_bpe_32k | 50.000 | 32K | 1,6503 | 1650 | 4,64 |
| fineweb_tr_bpe_64k | 50.000 | 64K | 1,5174 | 1517 | 5,04 |
| fineweb_tr_bpe_128k | 50.000 | 128K | 1,4251 | 1425 | 5,37 |
| beril_fineweb_10k_32k | 10.000 | 32K | 1,6729 | 1673 | 4,58 |
| beril_fineweb_10k_64k | 10.000 | 64K | 1,5399 | 1540 | 4,97 |
| beril_fineweb_10k_128k | 10.000 | 128K | 1,4476 | 1448 | 5,29 |
| beril_fineweb_100k_32k | 100.000 | 32K | 1,6465 | 1646 | 4,65 |
| beril_fineweb_100k_64k | 100.000 | 64K | 1,5132 | 1513 | 5,06 |
| beril_fineweb_100k_128k | 100.000 | 128K | 1,4208 | 1421 | 5,39 |
| beril_wikipedia_50k_32k | 50.000 | 32K | 1,7911 | 1791 | 4,27 |
| beril_wikipedia_50k_64k | 50.000 | 64K | 1,6413 | 1641 | 4,66 |
| beril_wikipedia_50k_128k | 50.000 | 128K | 1,5287 | 1529 | 5,01 |
| beril_karma_50k_32k | 50.000 | 32K | 1,6871 | 1687 | 4,54 |
| beril_karma_50k_64k | 50.000 | 64K | 1,5462 | 1546 | 4,95 |
| beril_karma_50k_128k | 50.000 | 128K | 1,4453 | 1445 | 5,30 |
| beril_karma_200k_32k | 200.000 | 32K | 1,6593 | 1659 | 4,61 |
| beril_karma_200k_64k | 200.000 | 64K | 1,5238 | 1524 | 5,02 |
| beril_karma_200k_128k | 200.000 | 128K | 1,4272 | 1427 | 5,36 |

Lectura de los datos: el tamaño de vocabulario es el factor dominante (128K reduce la fertility en torno a un 13–15 % respecto a 32K en todos los bloques); el aumento de documentos de 10.000 a 100.000 en FineWeb-2 aporta una mejora menor (de 1,4476 a 1,4208 en 128K); Wikipedia rinde peor que FineWeb-2 y el corpus mixto se sitúa entre ambos. No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) porque el repositorio no contiene modelos generativos.

## Requisitos de hardware

- Inferencia: no requiere GPU. La tokenización Byte-Level BPE se ejecuta en CPU con coste despreciable; el único recurso relevante es la memoria para cargar el vocabulario (decenas o pocos cientos de kilobytes según el tamaño).
- GPU recomendadas: no aplica; cualquier CPU sirve.
- Cabe en cualquier equipo, incluidos portátiles y entornos sin acelerador.
- Despliegue: puede integrarse en pipelines con las librerías de tokenización de Hugging Face (`tokenizers`, `transformers`) y usarse como componente de cualquier framework de entrenamiento o inferencia (PyTorch, vLLM, llama.cpp en la fase de tokenización previa a la cuantización a GGUF).
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica, la tokenización BPE en CPU procesa del orden de millones de caracteres por segundo por núcleo, pero no hay mediciones publicadas en la model card.

## Comparativa con modelos similares

No se han publicado comparativas frente a tokenizadores de referencia (por ejemplo, los tokenizadores de modelos multilingües como Llama, Mistral o Qwen) en la información disponible. La comparativa interna entre las 18 variantes se recoge en la tabla de benchmarks anterior.

| Variante | Documentos | Vocabulario | Fertility | Licencia |
|---|---:|---:|---:|---|
| beril_fineweb_100k_128k | 100.000 | 128K | 1,4208 | no disponible |
| fineweb_tr_bpe_128k | 50.000 | 128K | 1,4251 | no disponible |
| beril_karma_200k_128k | 200.000 | 128K | 1,4272 | no disponible |
| beril_wikipedia_50k_32k | 50.000 | 32K | 1,7911 | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas; solo tokeniza. La propia model card indica que la fertility mide eficiencia de compresión y que para evaluar capacidades lingüísticas hace falta evaluar un modelo aparte.
- La licencia no está declarada en la información disponible, por lo que el uso comercial queda sin garantía legal hasta que el autor la especifique.
- La evaluación se limita al turco y a un único conjunto de test de 2.000 documentos; los resultados pueden no generalizar a otros dominios (jurídico, técnico, coloquial) ni a otros idiomas.
- El conjunto de test no está incluido en el repositorio y depende de un fichero externo en Google Drive; si la fuente de datos cambia de orden o contenido, los resultados no son reproducibles de forma exacta.
- Los notebooks 1–10 son registros históricos con correcciones posteriores (incluida la corrección de una celda de control en el notebook 10 para evitar vaciar el fichero de test); conviene usar el notebook 11 como referencia validada.
- La métrica de fertility se calcula sobre palabras separadas por espacios, lo que puede penalizar o favorecer de forma distinta a lenguas con sufijación y clíticos como el turco; no sustituye a una evaluación extremo a extremo sobre un modelo entrenado.
- El repositorio no documenta el formato exacto de los ficheros de tokenizador publicados ni el pipeline de uso; es necesario inspeccionar cada subrepositorio para confirmar compatibilidad con las librerías de tokenización.

## Enlaces

- Repositorio principal: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- fineweb_tr_bpe_32k: https://huggingface.co/berilanadut/fineweb_tr_bpe_32k
- fineweb_tr_bpe_64k: https://huggingface.co/berilanadut/fineweb_tr_bpe_64k
- fineweb_tr_bpe_128k: https://huggingface.co/berilanadut/fineweb_tr_bpe_128k
- beril_fineweb_10k_32k: https://huggingface.co/berilanadut/beril_fineweb_10k_32k
- beril_fineweb_10k_64k: https://huggingface.co/berilanadut/beril_fineweb_10k_64k
- beril_fineweb_10k_128k: https://huggingface.co/berilanadut/beril_fineweb_10k_128k
- beril_fineweb_100k_32k: https://huggingface.co/berilanadut/beril_fineweb_100k_32k
- beril_fineweb_100k_64k: https://huggingface.co/berilanadut/beril_fineweb_100k_64k
- beril_fineweb_100k_128k: https://huggingface.co/berilanadut/beril_fineweb_100k_128k
- beril_wikipedia_50k_32k: https://huggingface.co/berilanadut/beril_wikipedia_50k_32k
- beril_wikipedia_50k_64k: https://huggingface.co/berilanadut/beril_wikipedia_50k_64k
- beril_wikipedia_50k_128k: https://huggingface.co/berilanadut/beril_wikipedia_50k_128k
- beril_karma_50k_32k: https://huggingface.co/berilanadut/beril_karma_50k_32k
- beril_karma_50k_64k: https://huggingface.co/berilanadut/beril_karma_50k_64k
- beril_karma_50k_128k: https://huggingface.co/berilanadut/beril_karma_50k_128k
- beril_karma_200k_32k: https://huggingface.co/berilanadut/beril_karma_200k_32k
- beril_karma_200k_64k: https://huggingface.co/berilanadut/beril_karma_200k_64k
- beril_karma_200k_128k: https://huggingface.co/berilanadut/beril_karma_200k_128k
