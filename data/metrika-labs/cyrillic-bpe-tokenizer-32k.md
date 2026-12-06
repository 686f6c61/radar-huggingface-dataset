# metrika-labs/cyrillic-bpe-tokenizer-32k

## Resumen

El cyrillic-bpe-tokenizer-32k es un tokenizador byte-level BPE desarrollado por metrika-labs, especializado en el alfabeto cirilico y entrenado sobre el corpus mOSCAR, que cubre 12 lenguas que emplean este sistema de escritura (ruso, ucraniano, bulgaro, serbio, macedonio, kazajo, mongol, tayiko, bielorruso, kirguis, tatar y baskir). No es un modelo generativo, sino un componente de tokenizacion disenado para integrarse en pipelines de entrenamiento e inferencia de modelos de lenguaje que operen con estas lenguas. Su version de 32k ofrece el vocabulario mas amplio de la familia (frente a las variantes de 8k y 16k), lo que se traduce en una mayor eficiencia de compresion por token.

El problema que aborda es la infrarepresentacion del cirilico en los tokenizadores multilingues generalistas, que suelen asignar pocos tokens a estas lenguas y fragmentan las palabras en secuencias mas largas, encareciendo el entrenamiento y la inferencia. Al entrenar un BPE especificamente sobre datos cirilicos con una distribucion realista (el ruso domina con un 80,25 % del corpus), el tokenizador logra ratios de compresion superiores a los de tokenizadores genericos para estas lenguas.

La relevancia actual radica en la creciente demanda de modelos eficientes para lenguas no inglesas y en la posibilidad de reutilizar este tokenizador en proyectos de investigacion o desarrollo que necesiten un vocabulario optimizado para el espacio postsovietico y Asia Central. Se publica bajo licencia Apache 2.0, lo que facilita su adopcion comercial, y es compatible con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo neuronal) |
| Parametros totales | no disponible (tokenizador, no modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no disponible (no aplica a tokenizadores) |
| Idiomas soportados | ru, uk, bg, sr, mk, kk, mn, tg, be, ky, tt, ba |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (artefactos de tokenizador: vocab y merges) |

## Arquitectura y entrenamiento

Se trata de un tokenizador byte-level BPE con un vocabulario de 32 000 tokens. El entrenamiento se realizo sobre el corpus mOSCAR, un conjunto multilingue derivado de OSCAR que recoge texto web en las 12 lenguas cirilicas indicadas. La distribucion del corpus esta fuertemente sesgada hacia el ruso (80,25 %), seguido de ucraniano (7,62 %) y bulgaro (6,97 %); el resto de lenguas representa menos del 2 % cada una, con el baskir en el extremo inferior (0,01 %).

La model card reporta ratios de compresion (presumiblemente tokens por palabra o caracteres por token, aunque la unidad no se explicita) que mejoran al aumentar el tamano del vocabulario: el total pasa de 3,16 en la version de 8k a 3,76 en la de 32k. Por lengua, el ruso alcanza 3,91 con 32k, el ucraniano 3,38 y el bulgaro 3,42, mientras que las lenguas con menor representacion como el baskir se quedan en 1,82. No se documentan innovaciones tecnicas adicionales mas alla del propio diseno byte-level, que garantiza cobertura de cualquier cadena Unicode sin tokens de reserva para caracteres desconocidos.

## Capacidades

- Tokenizacion byte-level BPE de texto en 12 lenguas cirilicas, con cobertura completa de caracteres gracias al esquema byte-level.
- Vocabulario de 32 000 tokens, el mayor de la familia, optimizado para compresion en ruso y lenguas eslavas orientales y meridionales.
- Compatible con la libreria transformers y con el ecosistema Hugging Face (endpoints_compatible).
- Capacidad de servir como tokenizador base para entrenar modelos de lenguaje desde cero en estas lenguas.
- No incluye generacion de texto, razonamiento, codigo, vision ni tool calling: es exclusivamente un componente de preprocesamiento.
- No dispone de modo thinking ni capacidades de agente.
- Soporte multilingue limitado al conjunto de lenguas cirilicas entrenadas; no cubre alfabetos latino, arabe ni otros.

## Casos de uso

- Entrenamiento de modelos de lenguaje desde cero para ruso y lenguas cirilicas: el tokenizador permite construir un vocabulario adaptado que reduce la longitud de las secuencias y, por tanto, el coste computacional del entrenamiento en comparacion con tokenizadores multilingues genericos.
- Fine-tuning de modelos existentes con vocabulario ampliado: se puede sustituir o extender el tokenizador de un modelo base para mejorar la eficiencia en inferencia sobre texto cirilico, especialmente en despliegues con presupuesto de tokens limitado.
- Investigacion en tokenizacion multilingue: sirve como referencia para estudiar el efecto del tamano de vocabulario (8k, 16k, 32k) en la compresion y en el rendimiento downstream sobre lenguas de bajos recursos.
- Procesamiento de corpus web cirilicos: util para pipelines de deduplicacion, analisis de frecuencia de tokens y preprocesamiento de datasets como mOSCAR antes de tareas de modelado.
- Desarrollo de asistentes o buscadores para Asia Central y Europa del Este: al integrarse en un modelo base, mejora la calidad de la tokenizacion en kazajo, kirguis, tayiko o mongol, lenguas habitualmente mal cubiertas por tokenizadores comerciales.
- Evaluacion comparativa de eficiencia de tokenizadores: permite medir tokens por palabra y coste por caracter en las 12 lenguas, informacion util para decidir que variante (8k, 16k o 32k) adoptar segun el equilibrio entre tamano de embedding y compresion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K, etc.), ya que se trata de un tokenizador. El unico dato de rendimiento disponible es la tabla de ratios de compresion por lengua y version, reproducida a continuacion:

| Lengua | Cuota | 8k | 16k | 32k |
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
| Baskir | 0,01 % | 1,52 | 1,67 | 1,82 |
| Total | 100 % | 3,16 | 3,48 | 3,76 |

No se especifica en la informacion disponible la unidad de estos ratios (tokens por palabra, caracteres por token u otra metrica).

## Requisitos de hardware

- Al ser un tokenizador, no requiere GPU para su uso en inferencia: se ejecuta en CPU con un coste de memoria minimo (del orden de megabytes para el vocabulario y las reglas de merge).
- No aplica VRAM estimada para inferencia de modelo, ya que no contiene pesos neuronales.
- La GPU solo seria relevante si el tokenizador se integra en un pipeline de entrenamiento o inferencia de un modelo de lenguaje, en cuyo caso los requisitos vienen determinados por ese modelo.
- Despliegue mediante la libreria transformers (clase correspondiente de tokenizador) o exportacion a formatos compatibles con llama.cpp u otros runners que admitan vocabularios BPE.
- Latencia y throughput: no disponibles; dependen del hardware y del volumen de texto a tokenizar, aunque en la practica son despreciables frente al coste del modelo que lo utilice.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Lenguas | Licencia | Disponibilidad |
|---|---|---|---|---|
| metrika-labs/cyrillic-bpe-tokenizer-32k | 32 000 | 12 cirilicas | Apache 2.0 | Hugging Face |
| metrika-labs/cyrillic-bpe-tokenizer-16k | 16 000 | 12 cirilicas | Apache 2.0 | Hugging Face |
| metrika-labs/cyrillic-bpe-tokenizer-8k | 8 000 | 12 cirilicas | Apache 2.0 | Hugging Face |
| Tokenizadores multilingues genericos (p. ej. los de familias LLM comerciales) | variable | decenas o cientos | variable | variable |

La informacion disponible no permite comparar con tokenizadores especificos de terceros mediante cifras de compresion homogeneas; los datos de la tabla de rendimiento solo son comparables entre las tres variantes de la propia familia.

## Limitaciones y advertencias

- El corpus esta fuertemente sesgado hacia el ruso (80,25 %), por lo que la compresion es notablemente peor en lenguas con poca representacion como baskir (1,82) o tatar (2,29); esto puede penalizar el rendimiento en esas lenguas.
- Los ratios de compresion publicados no especifican su unidad, lo que dificulta la comparacion directa con otros tokenizadores.
- No es un modelo de lenguaje: no genera texto ni resuelve tareas; su utilidad depende de integrarse en un modelo base.
- La cobertura linguistica se limita a las 12 lenguas cirilicas entrenadas; no se garantiza un buen comportamiento en otras lenguas cirilicas no incluidas ni en textos con mezcla de alfabetos.
- No se documentan sesgos mas alla del sesgo de representacion del corpus; al ser un tokenizador, los sesgos sociales dependeran del modelo que lo use.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones de la licencia del corpus mOSCAR si se redistribuyen datos derivados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/metrika-labs/cyrillic-bpe-tokenizer-32k
- Version 8k: https://huggingface.co/metrika-labs/cyrillic-bpe-tokenizer-8k
- Version 16k: https://huggingface.co/metrika-labs/cyrillic-bpe-tokenizer-16k
- Corpus mOSCAR: https://huggingface.co/datasets/oscar-corpus/mOSCAR
- Contacto del autor: contact@metrika.cc
