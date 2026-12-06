# metrika-labs/cyrillic-bpe-tokenizer-8k

## Resumen

El cyrillic-bpe-tokenizer-8k es un tokenizador de tipo byte-level BPE desarrollado por metrika-labs, diseñado especificamente para lenguas que emplean el alfabeto cirilico. No se trata de un modelo de lenguaje completo, sino de un componente de tokenizacion que puede integrarse en la pipeline de un transformer para mejorar la eficiencia sobre texto en ruso, ucraniano, bulgaro, serbio, macedonio, kazajo, mongol, tayiko, bielorruso, kirguis, tatar y bashkir.

El tokenizador se entrena sobre el corpus mOSCAR, que agrupa las doce lenguas cirilicas mencionadas con un claro predominio del ruso (80,25 % de la muestra), seguido del ucraniano (7,62 %) y el bulgaro (6,97 %). Se publica en tres variantes de vocabulario (8k, 16k y 32k tokens), lo que permite ajustar el compromiso entre cobertura y tamano del embedding segun el modelo destino.

Su relevancia actual radica en que la mayoria de tokenizadores multilingues genericos dedican muy pocos merges al cirilico, lo que infla el numero de tokens por palabra y encarece el entrenamiento y la inferencia. Este tokenizador ofrece ratios de compresion medibles (por ejemplo, 3,33 tokens por palabra en ruso con la variante 8k) y una licencia Apache 2.0 que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE (tokenizador) |
| Parametros totales | no disponible (no es un modelo de parametros) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica (tokenizador) |
| Idiomas soportados | ru, uk, bg, sr, mk, kk, mn, tg, be, ky, tt, ba |
| Licencia | Apache 2.0 |
| Formato de pesos | ficheros de tokenizador de transformers (vocab y merges) |

## Arquitectura y entrenamiento

El componente implementa un tokenizador byte-level BPE, la misma familia que emplean GPT-2 y RoBERTa, pero con un vocabulario reducido a 8 192 tokens. El entrenamiento se realizo sobre el corpus mOSCAR, que agrega texto web de las doce lenguas cirilicas con la distribucion indicada en la model card. No se especifica en la informacion disponible el numero exacto de documentos, el tamano en tokens del corpus ni los hiperparametros de entrenamiento del BPE.

La innovacion principal es la especializacion: al concentrar el vocabulario en alfabeto cirilico, se obtienen ratios de compresion superiores a los de tokenizadores multilingues genericos. La model card reporta tokens por palabra para cada lengua y cada variante de vocabulario, lo que permite estimar el coste de secuencia antes de integrar el tokenizador en un modelo. No se menciona en la informacion disponible el uso de normalizacion Unicode especifica, pre-tokenizacion por expresiones regulares ni tecnicas de decodificacion asociadas.

## Capacidades

- Tokenizacion y detokenizacion de texto en doce lenguas cirilicas con vocabulario byte-level BPE de 8 192 tokens.
- Cobertura de caracteres fuera del vocabulario mediante el esquema byte-level, lo que evita tokens desconocidos.
- Integracion directa con la libreria transformers (tag `tokenizer`) y con endpoints compatibles.
- Variantes alternativas de 16k y 32k tokens para modelos que requieran mayor granularidad.
- No incluye generacion de texto, razonamiento, codigo, vision ni tool calling: es exclusivamente un tokenizador.
- No dispone de modo thinking ni capacidades de agente.

## Casos de uso

- Entrenamiento de modelos de lenguaje desde cero para ruso y lenguas cirilicas minoritarias: usar la variante 8k reduce el tamano de la matriz de embeddings y acelera la convergencia en corpus pequenos.
- Adaptacion de un modelo multilingue existente a cirilico: sustituir el tokenizador original por este y reentrenar los embeddings permite bajar el numero de tokens por palabra y, con ello, el coste de inferencia.
- Sistemas de busqueda y recuperacion (RAG) sobre documentos en ruso, ucraniano o bulgaro: un tokenizador especializado mejora la calidad de las representaciones y reduce el consumo de contexto.
- Clasificacion de texto y analisis de sentimiento en lenguas cirilicas: el tokenizador sirve de base para modelos encoder de menor tamano con vocabulario ajustado.
- Preprocesamiento de corpus para investigacion linguistica: los ratios de compresion por lengua permiten comparar la eficiencia de distintos esquemas de tokenizacion.
- Despliegue en entornos con recursos limitados: el vocabulario de 8k mantiene pequena la capa de embeddings, lo que facilita modelos compactos en GPU de consumo.
- Normalizacion y tokenizacion en pipelines de traduccion automatica entre lenguas cirilicas y otras familias.

## Benchmarks y rendimiento

La model card proporciona ratios de tokens por palabra por lengua y variante de vocabulario. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el artefacto es un tokenizador y no un modelo generativo.

| Lengua | Cuota en corpus | 8k | 16k | 32k |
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

- VRAM para inferencia: practicamente despreciable; el tokenizador ocupa unos pocos megabytes en memoria y no requiere GPU.
- GPU recomendadas: no aplica; puede ejecutarse en CPU sin penalizacion relevante.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: libreria transformers, tokenizers de Hugging Face, integracion en pipelines de vLLM o TGI como componente del modelo anfitrion.
- Latencia y throughput: no disponible; dependen del modelo que use el tokenizador y del hardware.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Lenguas cirilicas | Licencia | Disponibilidad |
|---|---|---|---|---|
| metrika-labs/cyrillic-bpe-tokenizer-8k | 8 192 | 12 | Apache 2.0 | Hugging Face |
| metrika-labs/cyrillic-bpe-tokenizer-16k | 16 384 | 12 | Apache 2.0 | Hugging Face |
| metrika-labs/cyrillic-bpe-tokenizer-32k | 32 768 | 12 | Apache 2.0 | Hugging Face |
| Tokenizadores multilingues genericos (p. ej. los de Llama o Mistral) | 32k-128k | Cobertura parcial | Licencia del modelo base | Hugging Face |

La comparacion con tokenizadores genericos no puede cuantificarse con los datos disponibles, ya que la model card no incluye ratios de tokens por palabra de esos sistemas sobre el mismo corpus.

## Limitaciones y advertencias

- El corpus esta fuertemente desbalanceado hacia el ruso (80,25 %), lo que puede penalizar la tokenizacion de lenguas con cuota inferior al 1 % (tatar, bashkir).
- No se documentan en la informacion disponible los sesgos de dominio del corpus mOSCAR (predominio de texto web, posible infrarrepresentacion de registros formales o tecnicos).
- Al ser un tokenizador, no genera texto y no puede alucinar por si mismo; los riesgos de alucinacion dependen del modelo que lo integre.
- La sustitucion del tokenizador en un modelo preentrenado requiere reentrenar los embeddings y puede degradar el rendimiento si no se hace con cuidado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del corpus mOSCAR para usos derivados.
- No se especifica en la informacion disponible la version de transformers minima requerida ni el formato exacto de los ficheros publicados.

## Enlaces

- Hugging Face: https://huggingface.co/metrika-labs/cyrillic-bpe-tokenizer-8k
- Variante 16k: https://huggingface.co/metrika-labs/cyrillic-bpe-tokenizer-16k
- Variante 32k: https://huggingface.co/metrika-labs/cyrillic-bpe-tokenizer-32k
- Corpus mOSCAR: https://huggingface.co/datasets/oscar-corpus/mOSCAR
- Contacto del autor: contact@metrika.cc
