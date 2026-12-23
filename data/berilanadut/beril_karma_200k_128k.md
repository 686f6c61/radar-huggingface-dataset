# berilanadut/beril_karma_200k_128k

## Resumen

`beril_karma_200k_128k` es un tokenizer Byte-Level BPE entrenado específicamente para turco por el usuario berilanadut. No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizer (vocabulario y merges) y los metadatos de su entrenamiento, sin pesos de red neuronal asociados. Su propósito es servir como pieza de tokenización para modelos de lenguaje en turco, un idioma con morfología aglutinante que suele penalizar los tokenizers entrenados principalmente en inglés.

El tokenizer se ha entrenado sobre 200.000 documentos procedentes de cuatro fuentes: FineWeb-2 (configuración `tur_Latn`, 100.000 documentos), Wikipedia en turco (60.000), un corpus de noticias de `p0uy4/thd-temporal` (35.000) y reseñas de películas de `asparius/Turkish-Movie-Review` (5.000). El vocabulario objetivo es de 128.000 tokens, con una frecuencia mínima de merge BPE de 2. La evaluación reportada sobre 2.000 documentos reservados de FineWeb-2 arroja una fertility de 1,4272 tokens por palabra y 5,36 caracteres por token.

Su relevancia es acotada pero concreta: para quien entrene o adapte modelos en turco, disponer de un tokenizer con vocabulario grande (128k) y evaluado en fertility sobre corpus turco permite reducir la longitud de las secuencias respecto a tokenizers multilingües genéricos, lo que se traduce en menor coste de contexto y mayor eficiencia por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo de lenguaje; sin pesos neuronales) |
| Parametros totales | no disponible (no aplica: el repositorio no contiene pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un tokenizer) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizer de `transformers` (vocabulario y merges); no hay safetensors ni GGUF |

Otros datos tecnicos del tokenizer:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario objetivo | 128.000 |
| Frecuencia minima de merge BPE | 2 |
| Documentos de entrenamiento | 200.000 |
| Fertility (token/palabra) | 1,4272 |
| Tokens por 1.000 palabras | 1.427 |
| Caracteres por token | 5,36 |
| Conjunto de evaluacion | 2.000 documentos de FineWeb-2, 770.088 palabras separadas por espacios |

## Arquitectura y entrenamiento

El tokenizer emplea Byte-Level BPE, un esquema que parte de la representacion en bytes del texto y aplica fusiones iterativas de pares frecuentes hasta alcanzar el tamano de vocabulario objetivo de 128.000 tokens. El nivel de bytes garantiza cobertura de cualquier secuencia UTF-8 sin tokens de desconocido, algo relevante en turco por la presencia de caracteres como `ğ`, `ı`, `ş`, `ç`, `ö` y `ü`. La frecuencia minima de merge se fija en 2, lo que permite incorporar pares poco frecuentes pero validos en un corpus de 200.000 documentos.

El corpus de entrenamiento combina cuatro datasets con pesos distintos: FineWeb-2 `tur_Latn` (100.000 documentos, texto web general), Wikipedia en turco del snapshot `20231101.tr` (60.000, texto enciclopedico), `p0uy4/thd-temporal` split `finetune` columna `news` (35.000, noticias) y `asparius/Turkish-Movie-Review` (5.000, resenas). Durante el entrenamiento se descartaron coincidencias exactas con el texto de test normalizado en cuanto a espacios. La evaluacion se realizo sobre 2.000 documentos reservados en el primer experimento de FineWeb-2, midiendo fertility como tokens por palabra sobre 770.088 palabras separadas por espacios.

El autor mantiene un repositorio de experimentos (`turkce-bpe-tokenizer-deneyleri`) con 18 tokenizers comparados y el notebook concreto de entrenamiento de esta variante (identificado como `11_beril_karma_200k_64k_128k_final`, lo que sugiere una comparativa entre vocabularios de 64k y 128k).

## Capacidades

- Tokenizacion y detokenizacion de texto en turco con cobertura completa a nivel de byte (sin tokens de desconocido).
- Segmentacion morfologica implicita mediante BPE: al estar entrenado sobre turco, captura sufijos y flexiones frecuentes del idioma.
- Integracion directa con la libreria `transformers` mediante `AutoTokenizer.from_pretrained`.
- Compatibilidad declarada con `endpoints_compatible` en los tags del repositorio.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento: es exclusivamente un tokenizer.
- No dispone de etiquetas think ni de ninguna capacidad de inferencia generativa.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco desde cero: el tokenizer sirve como pieza base para preentrenar modelos con vocabulario optimizado para turco, reduciendo la longitud media de secuencia frente a tokenizers multilingues y, con ello, el coste computacional por documento.
- Adaptacion de modelos existentes al turco: puede emplearse para reentrenar la capa de embeddings de un modelo multilingue y sustituir su tokenizer por uno con mejor fertility en turco.
- Tokenizacion de corpus web y noticias para analisis de frecuencia: los 128.000 tokens y la fertility de 1,4272 permiten construir estadisticas de vocabulario y estudios de distribucion lexica sobre textos turcos.
- Sistemas de recuperacion de informacion y busqueda en turco: un tokenizer con segmentacion adaptada al idioma mejora la calidad de indices invertidos y de coincidencias por subpalabra en buscadores internos.
- Preprocesado de pipelines de clasificacion de texto turco (resenas, noticias): el tokenizer se integra en el pipeline de `transformers` y alimenta modelos de clasificacion o embedding entrenados con el mismo vocabulario.
- Investigacion comparativa de tokenizers: el repositorio de experimentos del autor permite replicar y comparar 18 configuraciones distintas (tamanos de vocabulario, corpus, frecuencias minimas) sobre el mismo conjunto de evaluacion.
- Generacion de datasets sinteticos o aumento de datos en turco: la tokenizacion byte-level facilita manipulaciones a nivel de token sin perdida de caracteres especiales.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la model card son las metricas de tokenizacion sobre el conjunto reservado de FineWeb-2:

| Metrica | Valor |
|---|---:|
| Fertility (token/palabra) | 1,4272 |
| Tokens por 1.000 palabras | 1.427 |
| Caracteres por token | 5,36 |
| Documentos de evaluacion | 2.000 |
| Palabras evaluadas | 770.088 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque este repositorio no contiene un modelo de lenguaje. Tampoco se ofrecen comparaciones numericas frente a otros tokenizers en la informacion disponible; el autor remite a su repositorio de experimentos para la comparativa de 18 tokenizers.

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo; un tokenizer se ejecuta en CPU y ocupa del orden de unos pocos megabytes en memoria (vocabulario de 128.000 entradas mas merges).
- GPU recomendadas: no aplica. La tokenizacion de texto se realiza en CPU con latencias de microsegundos a milisegundos por documento; no requiere aceleracion.
- Cabe en cualquier equipo, incluidos portatiles sin GPU y entornos contenedorizados de bajo consumo.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), y cualquier runtime que cargue tokenizers BPE de Hugging Face (por ejemplo, `tokenizers` de la propia libreria). No aplica vLLM, llama.cpp, Ollama ni TGI, que requieren pesos de modelo.
- Latencia y throughput: no disponible de forma explicita; al ser un tokenizer BPE con 128.000 entradas, el coste dominante es la busqueda en el vocabulario y las fusiones, con throughput tipicamente de cientos de miles a millones de tokens por segundo en CPU.

## Comparativa con modelos similares

No se dispone de datos numericos de otros tokenizers en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales conocidas del ecosistema:

| Tokenizer | Idioma principal | Vocabulario | Evaluacion reportada | Licencia |
|---|---|---|---|---|
| `berilanadut/beril_karma_200k_128k` | Turco | 128.000 | Fertility 1,4272 sobre FineWeb-2 tr | no disponible |
| Tokenizers multilingues genericos (familia XLM-R, etc.) | Multilingue | ~250.000 (tipo) | no disponible en esta ficha | segun modelo base |
| Otros tokenizers del repositorio de experimentos del autor | Turco | 64.000 y variantes | comparativa en el repositorio del autor | no disponible |

La ventaja estructural de este tokenizer frente a uno multilingue es un vocabulario dedicado al turco con 128.000 entradas, lo que en principio reduce la fragmentacion de palabras aglutinadas. La desventaja es que no cubre otros idiomas y que su licencia no esta declarada, lo que condiciona su uso comercial.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas; solo tokeniza. Cualquier expectativa de inferencia generativa es incorrecta.
- La licencia no esta especificada en la model card ni en los metadatos, por lo que el uso comercial queda sin marco legal claro hasta que el autor la declare.
- La evaluacion se ha realizado unicamente sobre documentos de FineWeb-2; el propio autor advierte de que no representa el rendimiento en otros tipos de texto (noticias, resenas, Wikipedia) ni se han medido copias cercanas en el conjunto de test.
- El tokenizer esta entrenado solo en turco (`tr`); su uso con otros idiomas o con mezclas de idiomas degradara la eficiencia de tokenizacion.
- El vocabulario de 128.000 tokens implica una matriz de embeddings mas grande en los modelos que lo adopten, lo que incrementa el numero de parametros y la memoria asociada a la capa de embeddings.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad sobre su calidad.
- La fecha de creacion y actualizacion registrada (diciembre de 2026) es posterior a la fecha habitual de publicaciones del ecosistema; conviene verificar la integridad de los ficheros antes de usarlo en produccion.
- Los enlaces relativos de la model card (`metadata.json`) apuntan a rutas del propio repositorio; asegurarse de resolverlos contra la URL del repo en Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_karma_200k_128k
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Repositorio de experimentos con 18 tokenizers: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadatos de la experimentacion: https://huggingface.co/berilanadut/beril_karma_200k_128k/blob/main/metadata.json
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset thd-temporal: https://huggingface.co/datasets/p0uy4/thd-temporal
- Dataset Turkish-Movie-Review: https://huggingface.co/datasets/asparius/Turkish-Movie-Review
