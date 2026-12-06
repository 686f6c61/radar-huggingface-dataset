# metrika-labs/cyrillic-bpe-tokenizer-16k

## Resumen

El cyrillic-bpe-tokenizer-16k es un tokenizador de tipo byte-level BPE desarrollado por metrika-labs, especializado en lenguas que emplean el alfabeto cirílico. No se trata de un modelo de lenguaje completo, sino de un componente de tokenizacion que puede integrarse en la libreria transformers como paso previo a modelos de lenguaje. Su vocabulario es de 16.000 tokens y forma parte de una familia de tres versiones (8k, 16k y 32k) entrenadas sobre el mismo corpus.

El problema que resuelve es la ineficiencia de los tokenizadores multilingues genericos cuando procesan texto cirilico: un tokenizador disenado principalmente para ingles o latin suele fragmentar las palabras cirilicas en muchos subtokens, lo que incrementa el coste computacional y reduce la longitud efectiva del contexto disponible. Este tokenizador esta entrenado especificamente sobre mOSCAR, un corpus que cubre 12 lenguas cirilicas, con lo que optimiza la relacion caracteres/token para cada una de ellas.

Es relevante para desarrolladores que construyan o adapten modelos de lenguaje para ruso, ucraniano, bulgaro, serbio, macedonio, kazajo, mongol, tayiko, bielorruso, kirguis, tatar y bashkir. La model card publica metricas de compresion por idioma para las tres versiones del vocabulario, lo que permite elegir el tamano adecuado segun el equilibrio entre cobertura y eficiencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE (tokenizador, no modelo de lenguaje) |
| Parametros totales | no disponible (no es un modelo neuronal con parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | ru, uk, bg, sr, mk, kk, mn, tg, be, ky, tt, ba |
| Licencia | apache-2.0 |
| Formato de pesos | tokenizer de transformers (vocabulario BPE y ficheros de configuracion) |

## Arquitectura y entrenamiento

Se trata de un tokenizador byte-level BPE, es decir, un algoritmo de compresion de secuencias que construye un vocabulario de 16.000 tokens fusionando iterativamente los pares de bytes mas frecuentes. Al operar a nivel de byte, garantiza cobertura de cualquier entrada sin tokens de tipo unknown, algo habitual en tokenizadores byte-level. El vocabulario final esta optimizado para el alfabeto cirilico y sus variantes nacionales.

El entrenamiento se realizo sobre el corpus mOSCAR, que reune datos de 12 lenguas cirilicas. La distribucion del corpus esta fuertemente sesgada hacia el ruso (80,25 %), seguido de ucraniano (7,62 %) y bulgaro (6,97 %); el resto de lenguas representan menos del 2 % cada una. Esa distribucion explica que las metricas de compresion sean mejores para el ruso y algo peores para lenguas con poca representacion como bashkir o tatar. La model card no detalla el numero de tokens de entrenamiento ni si hubo normalizacion o filtrado adicional del corpus.

## Capacidades

- Tokenizacion de texto en 12 lenguas cirilicas con un vocabulario de 16.000 tokens.
- Cobertura byte-level, sin tokens unknown para entradas fuera del vocabulario.
- Metricas de compresion publicadas por idioma: valores de caracteres por token entre 1,67 (bashkir) y 3,65 (ruso) en la version 16k.
- Compatibilidad con la libreria transformers y con endpoints compatibles segun los tags del repositorio.
- Familia escalable: versiones de 8k, 16k y 32k tokens para ajustar el equilibrio entre tamano de vocabulario y compresion.
- No incluye generacion de texto, razonamiento, codigo, vision ni tool calling: es exclusivamente un componente de tokenizacion.

## Casos de uso

- Preprocesamiento para modelos de lenguaje en ruso: sustituir el tokenizador generico de un modelo base por este tokenizador de 16k reduce el numero de tokens por palabra y libera ventana de contexto efectiva en tareas de generacion y comprension.
- Entrenamiento de modelos desde cero para lenguas cirilicas: usar este vocabulario como base para un modelo pequeno o mediano evita malgastar capacidad del embedding en fragmentar palabras cirilicas.
- Analisis de corpus multilingues cirilicos: calcular estadisticas de longitud en tokens, frecuencias y costes de inferencia sobre textos en kazajo, kirguis o tayiko con una tokenizacion coherente entre lenguas.
- Sistemas de busqueda y recuperacion (RAG) en lenguas cirilicas: tokenizar documentos y consultas con el mismo vocabulario mejora la consistencia de los indices y reduce el coste de almacenamiento de embeddings de texto.
- Pipelines de traduccion automatica entre lenguas cirilicas: compartir un unico tokenizador entre origen y destino simplifica la arquitectura y reduce el vocabulario total del sistema.
- Filtrado y deduplicacion de datasets: la tokenizacion byte-level y la compresion conocida por idioma permiten estimar el tamano real de un corpus en tokens antes de entrenar.
- Evaluacion comparativa de tokenizadores: las metricas publicadas por idioma permiten justificar la eleccion de 8k, 16k o 32k segun la mezcla linguistica del proyecto.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) porque el artefacto no es un modelo de lenguaje. Si publica metricas de compresion (caracteres por token) por idioma para las tres versiones del vocabulario:

| Idioma | Cuota del corpus | 8k | 16k | 32k |
|---|---:|---:|---:|---:|
| Ruso | 80,25 % | 3,33 | 3,65 | 3,91 |
| Ucraniano | 7,62 % | 2,68 | 3,02 | 3,38 |
| Bulgaro | 6,97 % | 2,83 | 3,12 | 3,42 |
| Serbio | 1,86 % | 2,48 | 2,72 | 3,00 |
| Macedonio | 1,30 % | 2,68 | 2,96 | 3,28 |
| Kazajo | 0,73 % | 2,06 | 2,37 | 2,76 |
| Mongol | 0,36 % | 1,92 | 2,14 | 2,49 |
| Tayiko | 0,36 % | 2,08 | 2,26 | 2,51 |
| Bielorruso | 0,28 % | 2,09 | 2,25 | 2,43 |
| Kirguis | 0,16 % | 2,04 | 2,26 | 2,53 |
| Tatar | 0,10 % | 1,87 | 2,09 | 2,29 |
| Bashkir | 0,01 % | 1,52 | 1,67 | 1,82 |
| Total | 100 % | 3,16 | 3,48 | 3,76 |

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; un tokenizador BPE de 16k tokens ocupa unos pocos megabytes en memoria y no requiere GPU.
- GPU recomendadas: no aplica; la tokenizacion se ejecuta en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: carga mediante la clase AutoTokenizer de transformers; puede servirse dentro de cualquier pipeline o endpoint compatible con transformers. No aplica a vLLM, llama.cpp u Ollama como modelo independiente, aunque puede integrarse en ellos como componente del modelo que lo utilice.
- Latencia y throughput: no publicados; al ser un BPE byte-level, el coste por token es del orden de microsegundos en CPU y escala linealmente con la longitud del texto.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyrillic-bpe-tokenizer-16k | 16.000 | 12 lenguas cirilicas | apache-2.0 | Hugging Face |
| cyrillic-bpe-tokenizer-8k | 8.000 | 12 lenguas cirilicas | apache-2.0 | Hugging Face |
| cyrillic-bpe-tokenizer-32k | 32.000 | 12 lenguas cirilicas | apache-2.0 | Hugging Face |

No se dispone de informacion sobre tokenizadores comparables de otros autores en la informacion proporcionada, por lo que la comparativa se limita a las tres versiones de la propia familia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a prompts; solo tokeniza.
- Fuerte sesgo hacia el ruso en el corpus de entrenamiento (80,25 %), lo que se traduce en peor compresion para lenguas con poca representacion como bashkir (1,67 caracteres por token en 16k) o tatar (2,09).
- Las metricas de compresion publicadas son las unicas disponibles; no hay evaluacion en tareas downstream ni comparacion con tokenizadores de terceros.
- La model card no detalla el numero de tokens de entrenamiento, el proceso de limpieza del corpus ni posibles sesgos de dominio de mOSCAR.
- Al ser byte-level, no produce tokens unknown, pero puede fragmentar caracteres no cirilicos (latinos, simbolos, emojis) en varios tokens, con el coste asociado.
- Licencia apache-2.0, que permite uso comercial y modificacion con atribucion; no se han identificado restricciones adicionales en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/metrika-labs/cyrillic-bpe-tokenizer-16k
- Version 8k: https://huggingface.co/metrika-labs/cyrillic-bpe-tokenizer-8k
- Version 32k: https://huggingface.co/metrika-labs/cyrillic-bpe-tokenizer-32k
- Corpus mOSCAR: https://huggingface.co/datasets/oscar-corpus/mOSCAR
- Contacto del autor: contact@metrika.cc
