# berilanadut/beril_wikipedia_50k_32k

## Resumen

`berilanadut/beril_wikipedia_50k_32k` es un tokenizer Byte-Level BPE entrenado sobre textos en turco procedentes del split `train` del config `20231101.tr` del dataset `wikimedia/wikipedia`. Lo publica el usuario `berilanadut` y su propósito es servir como pieza de tokenización para modelos de lenguaje en turco, no como un modelo generativo: el repositorio contiene únicamente los ficheros del tokenizer y los metadatos de entrenamiento, sin pesos de red neuronal.

El vocabulario objetivo es de 32.000 tokens, con una frecuencia mínima de fusión BPE de 2, y se entrenó sobre 50.000 documentos. La evaluación reportada por el autor sobre un conjunto de 2.000 documentos y 770.088 palabras separadas por espacios del corpus FineWeb-2 arroja una fertilidad de 1,7911 tokens por palabra, 1.791 tokens por cada 1.000 palabras y 4,27 caracteres por token.

Es relevante ahora porque permite comparar de forma reproducible la eficiencia de tokenización en turco frente a otros 18 tokenizers del mismo estudio, y porque un tokenizer ajustado al idioma reduce el coste de contexto y de cómputo en modelos entrenados o adaptados al turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (sin pesos de modelo) |
| Parametros totales | no disponible (no es un modelo de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica (tokenizer) |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | ficheros de tokenizer de `transformers` (tokenizer.json, tokenizer_config.json y vocabulario asociado); no incluye safetensors ni GGUF |
| Tamano de vocabulario | 32.000 tokens (objetivo) |
| Frecuencia minima de fusion BPE | 2 |
| Documentos de entrenamiento | 50.000 |
| Dataset de entrenamiento | `wikimedia/wikipedia`, config `20231101.tr`, split `train`, columna `text` |
| Libreria | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

Se trata de un tokenizer Byte-Level BPE, es decir, un esquema de subpalabras que parte de bytes y aplica fusiones BPE aprendidas por frecuencia. El entrenamiento se realizó sobre 50.000 documentos de la Wikipedia en turco (config `20231101.tr`, split `train`, columna `text`) con un tamaño de vocabulario objetivo de 32.000 y una frecuencia mínima de fusión de 2. Durante la construcción se descartaron coincidencias exactas con textos de test normalizados en cuanto a espacios, para evitar contaminación.

La evaluación se hizo sobre 2.000 documentos y 770.088 palabras separadas por espacios procedentes del experimento inicial de FineWeb-2, comparando el tokenizer frente a otros del mismo estudio (18 tokenizers en total). Los resultados son: fertilidad de 1,7911 tokens por palabra, 1.791 tokens por cada 1.000 palabras y 4,27 caracteres por token. El propio autor advierte de que esta evaluación procede de FineWeb-2 y no representa por sí sola el rendimiento en otros tipos de texto, y que no se midieron copias cercanas.

## Capacidades

- Tokenización y detokenización de texto en turco con esquema Byte-Level BPE.
- Segmentación en subpalabras con vocabulario de 32.000 tokens, adecuada para modelos de lenguaje en turco.
- Integración directa con `transformers` mediante `AutoTokenizer.from_pretrained`.
- Compatibilidad con `endpoints_compatible` según las etiquetas del repositorio.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades de agente: es exclusivamente un tokenizer.
- No dispone de modo de razonamiento ni de etiquetas think.
- Multilingüe limitado: el vocabulario está entrenado solo en turco.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco desde cero: usar este tokenizer como base para un modelo pequeño o mediano, aprovechando su vocabulario de 32.000 tokens y su fertilidad de 1,7911 tokens por palabra para reducir la longitud efectiva de las secuencias.
- Adaptación de modelos existentes al turco: sustituir el tokenizer original por este en un pipeline de preentrenamiento continuado o de ajuste fino, lo que exige reajustar la matriz de embeddings al nuevo vocabulario de 32.000 tokens.
- Evaluación comparativa de tokenizers: emplearlo como referencia en estudios de eficiencia de tokenización en turco junto a los otros 18 tokenizers del repositorio de experimentos del autor.
- Preprocesado de corpus turcos: tokenizar grandes volúmenes de texto de Wikipedia o de otros dominios para calcular estadísticas de longitud, coste de contexto o distribución de tokens antes de entrenar.
- Estimación de costes de inferencia: con 1.791 tokens por cada 1.000 palabras, permite proyectar el consumo de contexto y de cómputo de un modelo que lo utilice sobre textos turcos reales.
- Reproducción de experimentos: el notebook de entrenamiento y los metadatos publicados permiten replicar el proceso sobre el mismo config `20231101.tr` y verificar la fertilidad reportada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Fertilidad (token/kelime) | 1,7911 |
| Tokens por 1.000 palabras | 1.791 |
| Caracteres por token | 4,27 |
| Documentos de evaluacion | 2.000 |
| Palabras de evaluacion | 770.088 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el repositorio no contiene un modelo de lenguaje.

## Requisitos de hardware

- VRAM para inferencia: no aplica; un tokenizer no requiere GPU y se ejecuta en CPU con un consumo de memoria del orden de megabytes.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo, incluidos portátiles sin GPU.
- Opciones de despliegue: `transformers` (carga con `AutoTokenizer`), y cualquier runtime que consuma ficheros de tokenizer compatibles; no procede vLLM, llama.cpp, Ollama ni TGI para el tokenizer en sí, aunque puede integrarse en ellos como componente de un modelo que lo use.
- Latencia y throughput: no disponibles de forma explícita; al ser un tokenizer BPE en CPU, el coste es bajo en comparación con la inferencia de un modelo.

## Comparativa con modelos similares

No se dispone de datos de los otros 18 tokenizers del estudio del autor en la información proporcionada, por lo que no es posible construir una comparativa numérica fiable. Como referencia cualitativa, la comparación natural es con tokenizers multilingües genéricos (por ejemplo, los de familias como mBERT o XLM-R), pero sus métricas de fertilidad en turco no están en la información disponible.

| Tokenizer | Vocabulario | Idioma | Licencia | Datos disponibles |
|---|---|---|---|---|
| berilanadut/beril_wikipedia_50k_32k | 32.000 | turco | no disponible | fertilidad 1,7911; 4,27 caracteres/token |
| Otros 18 tokenizers del estudio del autor | no disponible | turco | no disponible | no disponible en esta informacion |
| Tokenizers multilingües genericos | no disponible | multilingüe | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza tareas de razonamiento; solo tokeniza.
- El entrenamiento se limita a Wikipedia en turco (50.000 documentos), por lo que el vocabulario puede estar sesgado hacia el registro enciclopédico y cubrir peor jerga, código, redes sociales o textos técnicos.
- La evaluación se realizó sobre FineWeb-2 y el autor advierte de que no representa el rendimiento en otros tipos de texto; tampoco se midieron copias cercanas.
- La licencia no está disponible, por lo que no puede confirmarse si se permite el uso comercial sin consultar al autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- El tamaño de vocabulario de 32.000 puede resultar insuficiente para dominios muy especializados o para modelos que necesiten cubrir varios idiomas.
- No se especifica la versión exacta de `tokenizers` ni los hiperparámetros completos más allá de la frecuencia mínima de fusión de 2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_wikipedia_50k_32k
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/06_beril_wikipedia_50k_32k_64k_128k.ipynb
- Comparativa de 18 tokenizers y notebooks: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadatos de la experiencia: `metadata.json` (en el repositorio del tokenizer)
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
