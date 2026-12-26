# berilanadut/beril_karma_200k_128k

## Resumen

`beril_karma_200k_128k` es un tokenizer de tipo Byte-Level BPE entrenado específicamente sobre texto en turco por el usuario berilanadut. No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizer y la metadata del entrenamiento, sin pesos de red neuronal. Su interés radica en que está optimizado para la morfología aglutinante del turco, con una tasa de fertilidad medida de 1,4272 tokens por palabra sobre un conjunto de evaluación reservado.

El entrenamiento emplea 200.000 documentos procedentes de cuatro fuentes: FineWeb-2 (configuración `tur_Latn`), Wikipedia en turco, un corpus temporal de noticias y reseñas de cine turcas. El vocabulario objetivo es de 128.000 entradas y la frecuencia mínima de fusión BPE es 2. El autor lo presenta como parte de una comparativa más amplia de 18 tokenizers para turco.

Es relevante para desarrolladores que entrenan modelos de lenguaje en turco desde cero o que quieren reducir el coste de tokenización en ese idioma, ya que un vocabulario grande y bien ajustado a la lengua reduce la longitud efectiva de las secuencias y, con ello, el coste de atención y el consumo de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no contiene pesos de modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica (artefacto de tokenizacion) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizer de `transformers` (`tokenizer.json`, `tokenizer_config.json`, etc.) |

## Arquitectura y entrenamiento

Se trata de un tokenizer Byte-Level BPE con un vocabulario objetivo de 128.000 tokens y una frecuencia mínima de fusión de 2. La tokenización opera a nivel de bytes, por lo que no requiere tokens de respaldo para caracteres fuera del vocabulario entrenado, algo relevante en turco por la presencia de caracteres como `ğ`, `ı`, `ş`, `ç`, `ö` y `ü`.

El corpus de entrenamiento suma 200.000 documentos: 100.000 de `HuggingFaceFW/fineweb-2` (config `tur_Latn`, split `train`, columna `text`), 60.000 de `wikimedia/wikipedia` (config `20231101.tr`), 35.000 de `p0uy4/thd-temporal` (split `finetune`, columna `news`) y 5.000 de `asparius/Turkish-Movie-Review`. Durante el entrenamiento se descartaron coincidencias exactas con el texto de test normalizado en cuanto a espacios en blanco, para evitar contaminación del conjunto de evaluación.

La evaluación se realizó sobre 2.000 documentos reservados en el primer experimento con FineWeb-2, con 770.088 palabras separadas por espacios. Los resultados reportados son fertility de 1,4272 tokens por palabra, 1.427 tokens por cada 1.000 palabras y 5,36 caracteres por token. El propio autor advierte de que esta métrica mide únicamente la eficiencia en ese conjunto de test derivado de FineWeb-2 y no representa por sí sola el rendimiento en otros tipos de texto, y que no se midieron duplicados cercanos.

## Capacidades

- Tokenizacion de texto en turco con vocabulario de 128.000 entradas.
- Codificacion y decodificacion byte-level, sin tokens desconocidos para caracteres no vistos.
- Integracion directa con la libreria `transformers` mediante `AutoTokenizer`.
- Compatibilidad con `endpoints_compatible` segun las etiquetas del repositorio.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: es exclusivamente un artefacto de preprocesado.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco desde cero: usar este tokenizer como capa de tokenizacion reduce la longitud media de las secuencias (1,4272 tokens por palabra) frente a tokenizers multilingues genericos, lo que abarata el entrenamiento y amplia el contexto efectivo.
- Ajuste fino de modelos existentes en turco: permite sustituir el tokenizer original por uno mas eficiente en turco, reorganizando las embeddings de entrada y salida segun el nuevo vocabulario.
- Analisis de corpus turcos: calcular estadisticas de longitud en tokens, fertibilidad por dominio o coste de inferencia estimado antes de desplegar un modelo.
- Sistemas de recuperacion de informacion y busqueda: indexar documentos turcos en representaciones de tokens mas compactas para reducir el tamano de los indices.
- Procesamiento de noticias y reseñas: el entrenamiento incluye corpus de noticias (`thd-temporal`) y reseñas de cine, por lo que el segmentado es adecuado para esos dominios concretos.
- Evaluacion comparativa de tokenizers: el autor publica una comparativa de 18 tokenizers en turco que puede reutilizarse como marco de referencia para elegir tokenizer en proyectos academicos o industriales.
- Preprocesado en pipelines de clasificacion de texto turco: tareas de sentimiento, topic modeling o etiquetado de secuencias donde la eficiencia de tokenizacion afecta al coste por peticion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fertility (token/kelime) | 1,4272 |
| Tokens por 1.000 palabras | 1.427 |
| Caracteres por token | 5,36 |
| Documentos de evaluacion | 2.000 |
| Palabras separadas por espacios | 770.088 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque el artefacto no es un modelo de lenguaje. Tampoco hay comparativa numerica frente a otros tokenizers en la informacion disponible, aunque el autor enlaza un notebook con la comparativa de 18 tokenizers.

## Requisitos de hardware

- VRAM: no aplica; el tokenizer es un fichero JSON de tamano reducido que se carga en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier entorno, incluido un portatil sin GPU.
- Despliegue: carga directa con `transformers` (`AutoTokenizer.from_pretrained`), uso en pipelines de preprocesado, y exportacion a otros formatos compatibles con `tokenizers` de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica la tokenizacion en CPU con vocabulario de 128.000 entradas es del orden de millones de tokens por segundo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Tokenizer | Autor | Vocabulario | Idioma principal | Licencia |
|---|---|---|---|---|
| beril_karma_200k_128k | berilanadut | 128.000 | turco | no disponible |
| Otros tokenizers de la comparativa del autor | berilanadut | no disponible | turco | no disponible |
| Tokenizers multilingues de modelos abiertos (p. ej. Llama, Mistral) | distintos | 32.000-250.000 | multilingue | segun modelo |

No se dispone en la informacion proporcionada de metricas comparativas frente a esos tokenizers. El autor enlaza un repositorio con resultados de 18 tokenizers en turco que serviria para esa comparacion, pero los numeros concretos no estan incluidos en esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas; cualquier expectativa de inferencia sobre pesos es incorrecta.
- La licencia no esta indicada en el repositorio, por lo que el uso comercial queda en un limbo legal hasta que el autor la declare.
- La evaluacion se limita a un conjunto de test derivado de FineWeb-2; la fertilidad en otros dominios (noticias, reseñas, textos tecnicos) puede diferir y no se ha medido de forma aislada.
- No se midieron duplicados cercanos, solo coincidencias exactas normalizadas en espacios en blanco; puede existir cierta contaminacion residual del conjunto de evaluacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion por terceros.
- El vocabulario de 128.000 entradas es grande para modelos pequenos; usarlo con arquitecturas compactas puede aumentar el coste de la capa de embeddings.
- Es un artefacto de terceros sin auditoria; conviene revisar el `tokenizer.json` antes de integrarlo en pipelines propios.

## Enlaces

- Repositorio del tokenizer: https://huggingface.co/berilanadut/beril_karma_200k_128k
- Repositorio de experimentos con 18 tokenizers: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook final (Karma 200K, 64K y 128K): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset thd-temporal: https://huggingface.co/datasets/p0uy4/thd-temporal
- Dataset Turkish-Movie-Review: https://huggingface.co/datasets/asparius/Turkish-Movie-Review
