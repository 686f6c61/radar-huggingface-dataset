# berilanadut/beril_wikipedia_50k_64k

## Resumen

`beril_wikipedia_50k_64k` es un tokenizer de tipo Byte-Level BPE entrenado sobre 50.000 documentos en turco extraídos del conjunto de datos `wikimedia/wikipedia` (configuración `20231101.tr`, split `train`). Lo publica el usuario `berilanadut` en Hugging Face bajo la librería `transformers` y está pensado específicamente para tokenizar texto en turco con una eficiencia razonablemente alta.

No es un modelo de lenguaje: el propio autor indica en la model card que el trabajo se limita al entrenamiento del tokenizer y que no contiene pesos de un modelo de lenguaje. Su relevancia radica en que el turco es un idioma aglutinante y morfológicamente rico, por lo que los tokenizers genéricos multilingües suelen fragmentar en exceso las palabras turcas; un tokenizer entrenado específicamente sobre este idioma puede reducir el número de tokens por palabra y, con ello, el coste computacional y la longitud efectiva consumida del contexto.

El vocabulario objetivo es de 64.000 tokens, con una frecuencia mínima de fusión BPE de 2. Se publica junto con su metadata de entrenamiento y una evaluación sobre un conjunto de test de 2.000 documentos y 770.088 palabras separadas por espacios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (tokenizer, no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica: tokenizer) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: tokenizer) |
| Tipos de cuantizacion | no disponible (no aplica: tokenizer) |
| Idiomas soportados | turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | archivos de tokenizer de `transformers` (no se especifica el formato exacto) |

## Arquitectura y entrenamiento

Se trata de un tokenizer Byte-Level BPE entrenado con la librería `transformers` sobre el conjunto `wikimedia/wikipedia`, configuración `20231101.tr`, split `train`, columna `text`, con 50.000 documentos. El tamaño objetivo de vocabulario es de 64.000 tokens y la frecuencia mínima de fusión BPE se fijó en 2.

Durante el entrenamiento se descartaron coincidencias exactas con el texto de test normalizado en espacios en blanco, para evitar contaminación entre entrenamiento y evaluación. La evaluación se realizó sobre 2.000 documentos y 770.088 palabras separadas por espacios, procedentes de una partición reservada en un experimento previo con FineWeb-2.

Los resultados reportados por el autor son:

| Metrica | Valor |
|---|---|
| Fertility (token/kelim) | 1,6413 |
| Tokens por cada 1.000 palabras | 1.641 |
| Caracteres por token | 4,66 |

El propio autor advierte de que esta evaluación procede de FineWeb-2 y no representa por sí sola el rendimiento en otros tipos de texto, y que no se midieron copias cercanas.

## Capacidades

- Tokenización de texto en turco con Byte-Level BPE.
- Segmentación en subpalabras con un vocabulario de 64.000 tokens.
- Manejo de bytes arbitrarios gracias al esquema byte-level, lo que evita tokens de tipo desconocido (UNK) ante caracteres fuera del vocabulario.
- Integración directa con `AutoTokenizer` de `transformers`.
- No incluye generación de texto, razonamiento, código, matemáticas, visión ni audio: no es un modelo de lenguaje.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento ni de etiquetas think.
- Capacidad multilingüe: no disponible; está entrenado y etiquetado únicamente para turco.

## Casos de uso

- Preprocesado de corpus en turco para entrenar modelos de lenguaje: el tokenizer se usaría como paso previo para convertir texto de Wikipedia turca en secuencias de IDs antes de entrenar un modelo desde cero, aprovechando su vocabulario de 64.000 tokens ajustado al idioma.
- Reducción de la longitud de secuencia en pipelines existentes: al sustituir un tokenizer multilingüe genérico por uno específico de turco con fertility de 1,6413 tokens por palabra, se reduce el número de tokens por documento y, con ello, el coste de entrenamiento e inferencia.
- Construcción de datasets tokenizados para fine-tuning: permite pre-tokenizar grandes volúmenes de texto turco una sola vez y reutilizar los IDs en múltiples experimentos, ahorrando tiempo de preprocesado.
- Evaluación comparativa de tokenizers: el repositorio asociado incluye 18 tokenizers comparados, por lo que este tokenizer sirve como referencia para medir fertility y caracteres por token frente a alternativas en turco.
- Análisis morfológico aproximado: la segmentación en subpalabras BPE puede utilizarse para estudiar cómo se descomponen las palabras aglutinantes turcas en prefijos, raíces y sufijos.
- Sistemas de búsqueda y recuperación léxica en turco: la tokenización consistente facilita la construcción de índices invertidos o representaciones dispersas sobre documentos en turco.
- Integración en servicios de NLP desplegados con `transformers`: cualquier pipeline que necesite tokenizar turco (clasificación, NER, resumen) puede cargar este tokenizer mediante `AutoTokenizer.from_pretrained`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje en la información disponible. El autor solo reporta métricas de eficiencia del tokenizer:

| Metrica | Valor |
|---|---|
| Fertility (token/kelim) | 1,6413 |
| Tokens por cada 1.000 palabras | 1.641 |
| Caracteres por token | 4,66 |

No hay datos de MMLU, HumanEval, GSM8K ni de ningún otro benchmark de modelo, porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; un tokenizer no requiere GPU y puede ejecutarse en CPU con un consumo de memoria del orden de megabytes.
- GPU recomendadas: no aplica; no se necesita GPU para tokenizar.
- Cabe en cualquier equipo, incluidos portátiles y entornos sin GPU.
- Opciones de despliegue: la librería `transformers` mediante `AutoTokenizer`; también puede exportarse a otros formatos compatibles con tokenizers BPE, aunque el autor no documenta conversiones.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada sobre otros tokenizers de turco (parámetros, vocabulario, fertility, licencia). El autor enlaza un repositorio con la comparación de 18 tokenizers, pero los resultados concretos de esa comparación no están incluidos en la información disponible.

| Modelo | Tipo | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beril_wikipedia_50k_64k | Tokenizer Byte-Level BPE | 64.000 | turco | no disponible | Hugging Face |
| Alternativas de turco | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas de razonamiento, código o matemáticas.
- Entrenado únicamente con 50.000 documentos de Wikipedia en turco, por lo que su vocabulario puede estar sesgado hacia el registro enciclopédico y no cubrir bien jerga, redes sociales, código o dominios técnicos.
- La evaluación se realizó sobre un conjunto derivado de FineWeb-2; el autor advierte de que no representa el rendimiento en otros tipos de texto y que no se midieron copias cercanas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producción.
- Sin descargas ni likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El repositorio se creó y actualizó en diciembre de 2026 según los metadatos; no hay historial de mantenimiento posterior.
- Al ser un tokenizer, cualquier cambio de vocabulario implica reentrenar los embeddings del modelo que lo utilice; no es intercambiable sin más con el tokenizer original de un modelo preentrenado.

## Enlaces

- [Hugging Face: berilanadut/beril_wikipedia_50k_64k](https://huggingface.co/berilanadut/beril_wikipedia_50k_64k)
- [Notebook de entrenamiento del tokenizer](https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/06_beril_wikipedia_50k_32k_64k_128k.ipynb)
- [Repositorio con la comparativa de 18 tokenizers y todos los notebooks](https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri)
- [Metadata de la experiencia](metadata.json)
- [Dataset wikimedia/wikipedia](https://huggingface.co/datasets/wikimedia/wikipedia)
