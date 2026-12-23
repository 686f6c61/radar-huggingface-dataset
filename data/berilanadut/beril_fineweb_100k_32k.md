# berilanadut/beril_fineweb_100k_32k

## Resumen

`beril_fineweb_100k_32k` es un tokenizer Byte-Level BPE entrenado específicamente sobre textos en turco del corpus FineWeb-2 (configuración `tur_Latn`). Lo publica el usuario `berilanadut` en Hugging Face dentro de una serie de experimentos comparativos con 18 tokenizers distintos. No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizer y los metadatos de entrenamiento, sin pesos de red neuronal.

El vocabulario objetivo es de 32.000 tokens, entrenado sobre 100.000 documentos turcos con una frecuencia mínima de fusión BPE de 2. En la evaluación sobre 2.000 documentos reservados (770.088 palabras separadas por espacios) obtiene una fertilitad de 1,6465 tokens por palabra y 4,65 caracteres por token, métricas que miden la eficiencia de compresión del tokenizer sobre texto turco.

Su relevancia es práctica: los tokenizers genéricos multilingües (como los de Llama o Qwen) fragmentan el turco de forma subóptima, incrementando el coste de inferencia y reduciendo el contexto efectivo. Un tokenizer dedicado con fertilitad baja reduce el número de tokens por palabra y mejora el rendimiento en tareas downstream en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (tokenizer, sin pesos de modelo) |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | ficheros de tokenizer de `transformers` (vocab, merges, tokenizer.json) |
| Tamano de vocabulario | 32.000 tokens |
| Frecuencia minima de fusion BPE | 2 |
| Documentos de entrenamiento | 100.000 (FineWeb-2, `tur_Latn`, split `train`, columna `text`) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El tokenizer emplea Byte-Level BPE, una variante de BPE que opera sobre bytes en lugar de caracteres Unicode, lo que garantiza cobertura completa de cualquier secuencia UTF-8 sin tokens `[UNK]`. El entrenamiento se realizó sobre 100.000 documentos del split `train` de `HuggingFaceFW/fineweb-2` en la configuración `tur_Latn`, con un vocabulario objetivo de 32.000 tokens y una frecuencia mínima de fusión de 2.

Durante el entrenamiento se descartaron coincidencias exactas con el texto de test normalizado en espacios, para evitar fuga de datos en la evaluación. La evaluación se hizo sobre 2.000 documentos reservados (770.088 palabras separadas por espacios), obteniendo una fertilitad de 1,6465 tokens por palabra, 1.646 tokens por cada 1.000 palabras y 4,65 caracteres por token. El autor advierte que estas métricas provienen únicamente de FineWeb-2 y no representan necesariamente el rendimiento sobre otros tipos de texto (código, redes sociales, textos técnicos), y que no se midió la presencia de copias cercanas en el conjunto de evaluación.

## Capacidades

- Tokenización y detokenización de texto en turco con cobertura completa de bytes UTF-8.
- Segmentación en subpalabras mediante BPE con vocabulario de 32.000 tokens.
- Integración directa con `AutoTokenizer` de la librería `transformers`.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No incluye capacidades de generación, razonamiento, código, visión ni tool calling: es exclusivamente un tokenizer.
- No soporta otros idiomas de forma explícita; el entrenamiento es monolingüe en turco.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco desde cero: usar este tokenizer como componente de tokenización en un pipeline de preentrenamiento sobre corpus turcos, aprovechando la fertilitad baja (1,6465 tokens/palabra) para reducir el número de tokens procesados y el coste computacional.
- Fine-tuning de modelos existentes en turco: sustituir el tokenizer multilingüe por este tokenizer especializado requiere reentrenar los embeddings, pero mejora la eficiencia de contexto efectivo en tareas turcas.
- Análisis de corpus turcos: medir la fertilitad y la distribución de tokens de un corpus para comparar su dominio con el corpus de entrenamiento del tokenizer.
- Sistemas de búsqueda y recuperación en turco: usar el tokenizer para indexar y tokenizar documentos antes de aplicar modelos de embeddings o BM25.
- Investigación sobre tokenizers: el repositorio forma parte de una comparativa de 18 tokenizers con notebooks públicos, útil como referencia metodológica para reproducir experimentos de entrenamiento de BPE.
- Preprocesado en pipelines de NLP turco: clasificación de texto, NER o análisis de sentimiento donde el tokenizer alimenta modelos entrenados específicamente con este vocabulario.
- Evaluación comparativa de eficiencia: usar las métricas publicadas (fertilitad, caracteres/token) como línea base para comparar otros tokenizers turcos en el mismo conjunto de evaluación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Fertility (token/kelime) | 1,6465 |
| Tokens por 1.000 palabras | 1.646 |
| Caracteres por token | 4,65 |
| Documentos de evaluacion | 2.000 |
| Palabras de evaluacion | 770.088 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque el repositorio no contiene un modelo de lenguaje. Las métricas anteriores son las únicas publicadas y miden exclusivamente la eficiencia de tokenización sobre FineWeb-2 en turco.

## Requisitos de hardware

- VRAM para inferencia: despreciable. Un tokenizer ocupa unos pocos megabytes en memoria (vocabulario de 32.000 tokens y ficheros de merges).
- GPU recomendadas: no aplica; el tokenizer se ejecuta en CPU.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna.
- Opciones de despliegue: cualquier entorno con `transformers` (Python), o conversión a formatos compatibles con llama.cpp/Ollama si se integra en un modelo que use este vocabulario.
- Latencia y throughput: no se han publicado mediciones; la tokenización BPE en CPU suele procesar cientos de miles de tokens por segundo, pero no hay datos específicos para este tokenizer.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `berilanadut/beril_fineweb_100k_32k` | 32.000 | Turco | no disponible | Hugging Face |
| Tokenizer de Llama 3 | 128.256 | Multilingüe | Llama 3 Community License | Hugging Face |
| Tokenizer de Qwen2.5 | 151.643 | Multilingüe | Apache 2.0 (según modelo) | Hugging Face |
| Tokenizer de Mistral | 32.000 | Multilingüe (europeo) | Apache 2.0 | Hugging Face |

La comparativa directa con tokenizers multilingües no es equivalente: este tokenizer está entrenado solo en turco y no cubre otros idiomas de forma explícita. Su ventaja es la fertilitad baja en turco (1,6465 tokens/palabra), que los tokenizers multilingües suelen superar al fragmentar palabras turcas con vocabularios más grandes pero menos especializados. No se dispone de datos comparativos publicados frente a otros tokenizers turcos específicos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde preguntas; solo tokeniza.
- Entrenado exclusivamente sobre FineWeb-2 en turco; su rendimiento en otros dominios (código, textos técnicos, redes sociales, jerga) no está medido y puede degradarse.
- La evaluación se realizó solo sobre 2.000 documentos de FineWeb-2; no se midió la presencia de copias cercanas en el conjunto de test, lo que podría inflar ligeramente las métricas.
- Licencia no disponible: no se puede asumir uso comercial libre sin consultar al autor.
- El vocabulario de 32.000 tokens es más pequeño que el de modelos modernos (128.000+), lo que puede limitar la cobertura de términos raros o préstamos en turco.
- No se han publicado métricas de rendimiento downstream (clasificación, NER, perplejidad de un LM entrenado con este tokenizer).
- Al ser un tokenizer monolingüe, no es adecuado para pipelines multilingües sin combinar con otro vocabulario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_fineweb_100k_32k
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/04_beril_fineweb_100k_32k_64k_128k.ipynb
- Comparativa de 18 tokenizers y notebooks: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadatos de la experiencia: `metadata.json` (en el repositorio)
