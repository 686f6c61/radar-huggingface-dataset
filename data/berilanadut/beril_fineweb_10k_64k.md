# berilanadut/beril_fineweb_10k_64k

## Resumen

`beril_fineweb_10k_64k` es un tokenizer de tipo Byte-Level BPE entrenado específicamente sobre textos en turco, desarrollado por el usuario `berilanadut`. No se trata de un modelo de lenguaje con pesos, sino de un componente de tokenización pensado para ser usado junto a modelos que procesen turco, con un vocabulario objetivo de 64.000 tokens y un corpus de entrenamiento de 10.000 documentos extraídos del config `tur_Latn` del dataset `HuggingFaceFW/fineweb-2`.

El tokenizer está orientado a reducir la "fertility" (tokens por palabra) en turco, un idioma aglutinante donde los tokenizers genéricos suelen fragmentar excesivamente las palabras. Según la model card, alcanza una fertility de 1,5399 tokens por palabra sobre un conjunto de evaluación de 2.000 documentos y 770.088 palabras separadas por espacios, con una media de 4,97 caracteres por token. Es relevante para desarrolladores que entrenen o adapten modelos en turco y necesiten un tokenizer con mejor eficiencia de compresión que los vocabularios multilingües genéricos.

El repositorio contiene únicamente los archivos del tokenizer y metadatos de entrenamiento; no incluye pesos de modelo. La licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (tokenizer) |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | no disponible |
| Formato de pesos | no disponible (archivos de tokenizer de `transformers`) |

## Arquitectura y entrenamiento

Se trata de un tokenizer Byte-Level BPE, no de un modelo neuronal. El entrenamiento se realizó sobre 10.000 documentos del split `train` del config `tur_Latn` del dataset `HuggingFaceFW/fineweb-2`, usando la columna `text`. El tamaño objetivo de vocabulario es de 64.000 tokens y la frecuencia mínima de fusión BPE se fijó en 2.

Según la model card, el conjunto de test común proviene del primer experimento con FineWeb; en la versión de 32K se usaron los primeros 10.000 registros de entrenamiento, mientras que en las versiones de 64K y 128K se filtraron las coincidencias exactas con el texto de test. La evaluación se realizó sobre 2.000 documentos y 770.088 palabras separadas por espacios, reportando una fertility de 1,5399 tokens por palabra, 1.540 tokens por cada 1.000 palabras y 4,97 caracteres por token.

## Capacidades

- Tokenización de texto en turco con Byte-Level BPE.
- Vocabulario objetivo de 64.000 tokens.
- Compatible con la librería `transformers` mediante `AutoTokenizer`.
- Integración con el ecosistema de Hugging Face (`endpoints_compatible` según los tags).
- No incluye pesos de modelo ni capacidades de generación, razonamiento o visión.
- No dispone de soporte de tool calling ni de agentes, al no ser un modelo de lenguaje.
- Capacidad multilingüe limitada al turco (`tr`).

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: usar este tokenizer como vocabulario base para preentrenar o afinar modelos que trabajen con texto turco, aprovechando su menor fertility frente a tokenizers multilingües genéricos.
- Preprocesado de corpus turcos: tokenizar datasets como FineWeb-2 `tur_Latn` antes de alimentar pipelines de entrenamiento, con una media de 4,97 caracteres por token que reduce la longitud efectiva de las secuencias.
- Evaluación comparativa de tokenizers: emplear las métricas reportadas (fertility 1,5399, 1.540 tokens por 1.000 palabras) como referencia frente a otros tokenizers turcos del mismo autor.
- Reducción de coste de contexto en inferencia: al necesitar menos tokens por palabra, el mismo texto ocupa menos posiciones en la ventana de contexto de un modelo, lo que puede abaratar el procesamiento en producción.
- Análisis lingüístico y de morfología turca: inspeccionar cómo se segmentan palabras aglutinantes mediante `tokenizer.tokenize()` para estudiar la cobertura del vocabulario.
- Integración en pipelines de NLP turco existentes: sustituir tokenizers genéricos en tareas de clasificación, etiquetado o búsqueda sobre texto turco para mejorar la representación de palabras compuestas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fertility (token/palabra) | 1,5399 |
| Tokens por 1.000 palabras | 1.540 |
| Caracteres por token | 4,97 |

Estos datos provienen de la evaluación del autor sobre 2.000 documentos y 770.088 palabras del conjunto de test del primer experimento FineWeb. No se han publicado resultados comparativos con otros tokenizers en la información disponible.

## Requisitos de hardware

- Al ser un tokenizer y no un modelo de lenguaje, no requiere VRAM ni GPU para su uso en inferencia.
- El procesado de tokenización se ejecuta en CPU con coste mínimo de memoria.
- No aplica el despliegue con vLLM, llama.cpp, Ollama o TGI, ya que no hay pesos de modelo.
- La latencia y el throughput dependen únicamente del entorno de ejecución de Python y de la librería `tokenizers`/`transformers`.
- Puede ejecutarse en cualquier máquina, incluidos entornos sin aceleración hardware.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| beril_fineweb_10k_64k | 64.000 | Turco | no disponible | Hugging Face |
| Versión 32K del mismo autor | 32.000 | Turco | no disponible | Hugging Face (referenciada en la model card) |
| Versión 128K del mismo autor | 128.000 | Turco | no disponible | Hugging Face (referenciada en la model card) |
| Tokenizers multilingües genéricos | variable | Multilingüe | variable | Hugging Face |

La model card menciona que el autor ha desarrollado 18 tokenizers comparados en el repositorio `berilanadut/turkce-bpe-tokenizer-deneyleri`, pero no se dispone de sus métricas individuales en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene pesos; solo tokeniza.
- La evaluación se realizó únicamente sobre texto de FineWeb-2, por lo que el rendimiento en otros dominios (prensa, redes sociales, texto técnico) no está medido.
- La model card advierte explícitamente de que la fertility medida no representa por sí sola el rendimiento en otros tipos de texto.
- No se han medido duplicados cercanos en el conjunto de evaluación.
- La licencia no está especificada, por lo que el uso comercial queda sin garantía legal hasta que el autor la defina.
- El soporte multilingüe es inexistente: está entrenado solo para turco.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_fineweb_10k_64k
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/05_beril_fineweb_10k_64k_128k.ipynb
- Repositorio de experimentos con 18 tokenizers: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Metadatos de experimento: `metadata.json` (referenciado en la model card)
