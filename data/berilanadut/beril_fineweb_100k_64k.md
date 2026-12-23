# berilanadut/beril_fineweb_100k_64k

## Resumen

`beril_fineweb_100k_64k` es un tokenizer de tipo Byte-Level BPE entrenado específicamente para turco por el usuario berilanadut. No se trata de un modelo de lenguaje con pesos, sino de un componente de tokenización que define cómo se segmenta el texto turco en tokens antes de alimentar cualquier modelo. El autor lo publica como un repositorio de tokenizer dentro de la librería `transformers`, con los ficheros de vocabulario y la metadata de entrenamiento.

El tokenizer se entrenó sobre 100.000 documentos del subconjunto `tur_Latn` del split `train` del dataset `HuggingFaceFW/fineweb-2`, con un tamaño de vocabulario objetivo de 64.000 tokens y una frecuencia mínima de merge BPE de 2. La evaluación reportada sobre un conjunto de 2.000 documentos y 770.088 palabras separadas por espacios arroja una fertility de 1,5132 tokens por palabra y 5,06 caracteres por token.

Su relevancia radica en que los tokenizers genéricos multilingües (como los de familias tipo Llama o Qwen) suelen fragmentar el turco de forma ineficiente por su morfología aglutinante; un tokenizer dedicado con vocabulario de 64k puede reducir el número de tokens por palabra y, con ello, el coste computacional y la longitud efectiva de contexto consumida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (tokenizer, sin pesos de modelo) |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizer) |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | ficheros de tokenizer de `transformers` (vocabulario y merges); no hay safetensors ni GGUF |
| Tamano de vocabulario | 64.000 tokens (objetivo) |
| Frecuencia minima de merge | 2 |
| Documentos de entrenamiento | 100.000 (fineweb-2, config `tur_Latn`, split `train`, columna `text`) |

## Arquitectura y entrenamiento

El componente es un tokenizer Byte-Level BPE, es decir, parte de una representación a nivel de byte y aplica fusiones BPE iterativas para construir el vocabulario. El entrenamiento se realizó sobre 100.000 documentos del corpus `HuggingFaceFW/fineweb-2` en la configuración `tur_Latn`, con un objetivo de vocabulario de 64.000 tokens y un umbral mínimo de frecuencia de merge de 2. Durante el proceso se descartaron coincidencias exactas con el texto de test normalizado en espacios, para evitar contaminación entre entrenamiento y evaluación.

La evaluación se realizó sobre 2.000 documentos reservados en el primer experimento de FineWeb-2, con 770.088 palabras separadas por espacios. Los resultados reportados son: fertility de 1,5132 tokens por palabra, 1.513 tokens por cada 1.000 palabras y 5,06 caracteres por token. El propio autor advierte que estas métricas provienen de FineWeb-2 y no representan por sí solas el rendimiento en otros tipos de texto, y que no se midió la presencia de copias cercanas.

## Capacidades

- Tokenización de texto turco con Byte-Level BPE y vocabulario de 64.000 tokens.
- Segmentación eficiente de una lengua aglutinante, con fertility reportada de 1,5132 tokens por palabra.
- Integración directa con `transformers` mediante `AutoTokenizer`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: es exclusivamente un tokenizer.
- No incluye modo de razonamiento ni etiquetas think.
- Soporte multilingüe limitado al turco; no se declaran otros idiomas.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco desde cero: usar este tokenizer como base para preentrenar un modelo pequeño o mediano con un vocabulario adaptado a la morfología turca, reduciendo la longitud de las secuencias frente a tokenizers multilingües genéricos.
- Fine-tuning de modelos existentes con vocabulario turco: sustituir el tokenizer original por este en pipelines de adaptación al turco, siempre que se reentrene la capa de embeddings del modelo.
- Medición comparativa de eficiencia de tokenización: emplear las métricas de fertility y caracteres por token como referencia en estudios sobre compresión de texto turco frente a otros tokenizers (por ejemplo, los 18 tokenizers comparados por el autor en su repositorio de experimentos).
- Preprocesamiento de corpus turcos para análisis lingüístico: tokenizar grandes volúmenes de texto de FineWeb-2 u otras fuentes para calcular estadísticas de vocabulario, frecuencia de subpalabras o longitud media de secuencia.
- Construcción de datasets tokenizados para investigación: generar versiones tokenizadas de corpus turcos que sirvan como entrada a experimentos de modelado o a estudios de escalado.
- Evaluación de sesgos de tokenización: analizar cómo el tokenizer segmenta nombres propios, sufijos y palabras compuestas turcas para detectar posibles fragmentaciones problemáticas antes de desplegar un modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fertility (token/palabra) | 1,5132 |
| Tokens por 1.000 palabras | 1.513 |
| Caracteres por token | 5,06 |
| Documentos de evaluacion | 2.000 |
| Palabras de evaluacion | 770.088 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque este repositorio no contiene pesos de modelo.

## Requisitos de hardware

- VRAM para inferencia: no aplica; un tokenizer no requiere GPU ni memoria de acelerador para funcionar.
- GPU recomendadas: no aplica.
- Cabe en cualquier consumer GPU o incluso en CPU: el coste es de milisegundos por secuencia.
- Opciones de despliegue: carga directa con `transformers` (`AutoTokenizer.from_pretrained`), o exportación a otros formatos de tokenizer compatibles con servidores de inferencia (vLLM, TGI) cuando se use junto a un modelo.
- Latencia y throughput: no disponibles de forma explícita; en la práctica, la tokenización de textos de longitud media es despreciable frente al coste de la inferencia del modelo.

## Comparativa con modelos similares

| Tokenizer | Idioma principal | Tamano de vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|
| beril_fineweb_100k_64k | Turco | 64.000 | no disponible | Hugging Face (berilanadut) |
| Tokenizer de Llama 3 | Multilingue | 128.256 | Llama 3 Community License | Hugging Face (meta-llama) |
| Tokenizer de Qwen2.5 | Multilingue | ~151.000 | Apache 2.0 (segun familia) | Hugging Face (Qwen) |
| Tokenizer de Mistral / Mixtral | Multilingue | 32.000 | Apache 2.0 | Hugging Face (mistralai) |

No se dispone de métricas comparativas publicadas entre este tokenizer y los anteriores en el material proporcionado; la comparación se limita a parámetros estructurales.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene pesos; cualquier expectativa de inferencia generativa es incorrecta.
- La evaluación se realizó únicamente sobre FineWeb-2; el rendimiento en otros dominios (jurídico, técnico, conversacional) no está medido.
- No se midió la presencia de copias cercanas entre entrenamiento y evaluación, lo que podría inflar ligeramente las métricas reportadas.
- La licencia no está declarada en la información disponible; antes de un uso comercial es necesario contactar con el autor o consultar el repositorio.
- El soporte lingüístico se limita al turco; no se garantiza un comportamiento adecuado con otros idiomas.
- El vocabulario de 64.000 tokens es un compromiso: puede ser insuficiente para dominios muy especializados o excesivo para modelos muy pequeños.
- La metadata de entrenamiento (frecuencia mínima de merge de 2) puede producir tokens de baja frecuencia que aumenten el tamaño del vocabulario sin mejorar la compresión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_fineweb_100k_64k
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/04_beril_fineweb_100k_32k_64k_128k.ipynb
- Comparativa de 18 tokenizers y notebooks: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadata de la experiencia: metadata.json (referenciado en la model card del repositorio)
