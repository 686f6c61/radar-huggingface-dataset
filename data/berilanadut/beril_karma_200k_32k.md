# berilanadut/beril_karma_200k_32k

## Resumen

`beril_karma_200k_32k` es un tokenizer de tipo Byte-Level BPE entrenado específicamente para turco por el usuario `berilanadut`. No se trata de un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizer y los metadatos de entrenamiento, sin pesos de red neuronal. Su propósito es ofrecer una tokenización eficiente para textos en turco, un idioma con morfología aglutinante que suele penalizar los tokenizers entrenados mayoritariamente en inglés.

El tokenizer se entrenó sobre 200.000 documentos procedentes de cuatro fuentes: FineWeb-2 (configuración `tur_Latn`, 100.000 documentos), Wikipedia en turco (60.000), el dataset `p0uy4/thd-temporal` (35.000 documentos del split `finetune`, columna `news`) y `asparius/Turkish-Movie-Review` (5.000 documentos). El vocabulario objetivo es de 32.000 tokens y la frecuencia mínima de fusión BPE se fijó en 2.

Es relevante porque publica métricas de evaluación reproducibles (fertility de 1,6593 tokens por palabra y 4,61 caracteres por token sobre un conjunto de test de 2.000 documentos de FineWeb-2) y porque forma parte de una serie comparativa de 18 tokenizers turcos documentados en un repositorio de experimentos. Resulta útil para quien necesite entrenar o ajustar modelos en turco con un tokenizer propio y quiera comparar su eficiencia de compresión frente a alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (sin pesos neuronales) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que use el tokenizer) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (`tr`) |
| Licencia | No disponible |
| Formato de pesos | Ficheros de tokenizer de `transformers` (vocabulario y merges); no hay safetensors ni GGUF |
| Tamano de vocabulario | 32.000 tokens objetivo |
| Frecuencia minima de merge BPE | 2 |
| Documentos de entrenamiento | 200.000 |

## Arquitectura y entrenamiento

El tokenizer emplea Byte-Level BPE, una variante de BPE que opera sobre bytes en lugar de caracteres Unicode, lo que garantiza cobertura de cualquier secuencia de entrada sin tokens desconocidos. El vocabulario objetivo es de 32.000 tokens y se aplicó una frecuencia mínima de fusión de 2. Durante el entrenamiento se descartaron coincidencias exactas con el texto de test normalizando los espacios en blanco, una práctica que evita fuga de datos entre entrenamiento y evaluación.

Los datos de entrenamiento combinan cuatro corpus: 100.000 documentos de FineWeb-2 en turco latino, 60.000 artículos de Wikipedia en turco, 35.000 documentos de noticias de `p0uy4/thd-temporal` y 5.000 reseñas de películas de `asparius/Turkish-Movie-Review`. No se menciona el uso de RLHF, DPO ni ningún otro ajuste posterior, ya que no hay modelo de lenguaje asociado.

La evaluación se realizó sobre 2.000 documentos reservados del experimento inicial de FineWeb-2, con un total de 770.088 palabras separadas por espacios. Las métricas publicadas son: fertility de 1,6593 tokens por palabra, 1.659 tokens por cada 1.000 palabras y 4,61 caracteres por token.

## Capacidades

- Tokenización y detokenización de texto en turco con cobertura completa a nivel de byte.
- Segmentación morfológica implícita mediante BPE, adecuada para las flexiones y sufijos del turco.
- Integración directa con la librería `transformers` mediante `AutoTokenizer`.
- Compatible con endpoints de inferencia (`endpoints_compatible` según los tags del repositorio).
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente, al no contener pesos de modelo.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco desde cero: el tokenizer sirve como componente de tokenización para un LM propio, con un vocabulario de 32.000 tokens que equilibra cobertura y tamaño de embedding.
- Ajuste fino de modelos multilingües existentes: sustituir el tokenizer original por este para mejorar la eficiencia de codificación en turco antes de reentrenar los embeddings.
- Análisis de eficiencia de tokenización: usar las métricas de fertility publicadas para comparar este tokenizer con alternativas turcas dentro de un pipeline de evaluación.
- Preprocesamiento de corpus turcos para clasificación de texto, análisis de sentimiento o resumen, donde una tokenización más compacta reduce la longitud efectiva de las secuencias.
- Investigación en morfología computacional del turco: estudiar cómo BPE con 32.000 tokens segmenta sufijos y raíces en distintos dominios (noticias, Wikipedia, reseñas).
- Construcción de pipelines de datos para fine-tuning supervisado: tokenizar grandes volúmenes de texto turco antes de alimentar un trainer de `transformers`.
- Evaluación comparativa de tokenizers: el repositorio de experimentos del autor incluye 18 tokenizers con resultados comparables, útil para seleccionar el más adecuado a un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque el repositorio no contiene un modelo de lenguaje. Las únicas métricas disponibles son de tokenización:

| Metrica | Valor |
|---|---:|
| Fertility (tokens/palabra) | 1,6593 |
| Tokens por 1.000 palabras | 1.659 |
| Caracteres por token | 4,61 |

Estas métricas se midieron sobre 2.000 documentos reservados de FineWeb-2 con 770.088 palabras. El autor advierte que la evaluación procede de FineWeb-2 y no representa por sí sola el rendimiento en otros tipos de texto, y que no se midieron copias cercanas.

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo; el tokenizer ocupa unos pocos megabytes en disco y memoria.
- GPU recomendadas: no aplica; la tokenización se ejecuta en CPU.
- Cabe en cualquier equipo, incluidos portátiles sin GPU.
- Opciones de despliegue: `transformers` (carga con `AutoTokenizer`), y cualquier pipeline que consuma tokenizers de Hugging Face. No aplica vLLM, llama.cpp, Ollama ni TGI como servidores de modelo, aunque el tokenizer puede integrarse en ellos si se combina con un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del hardware y del volumen de texto.

## Comparativa con modelos similares

No se dispone de datos detallados de otros tokenizers turcos en la información proporcionada. El autor referencia un repositorio con 18 tokenizers comparados, pero no se incluyen sus métricas en esta ficha.

| Tokenizer | Vocabulario | Documentos de entrenamiento | Fertility | Licencia |
|---|---:|---:|---:|---|
| beril_karma_200k_32k | 32.000 | 200.000 | 1,6593 | No disponible |
| Otros tokenizers turcos del repositorio del autor | No disponible | No disponible | No disponible | No disponible |
| Tokenizers multilingües genéricos (p. ej. de modelos multilíngües) | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas; solo tokeniza.
- La evaluación se limita a FineWeb-2; el rendimiento en otros dominios (noticias, reseñas, Wikipedia) no está medido de forma independiente.
- No se midieron copias cercanas en el conjunto de evaluación, por lo que la fertility publicada podría estar ligeramente optimista.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- El tokenizer está entrenado solo para turco; su uso con otros idiomas puede degradar la eficiencia de tokenización.
- Al ser un repositorio con 0 descargas y 0 likes, no hay evidencia comunitaria de uso ni validación externa.
- No se especifica la versión de `tokenizers` ni los ficheros exactos incluidos, más allá de los tags del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_karma_200k_32k
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/09_beril_karma_200k_32k.ipynb
- Repositorio de experimentos con 18 tokenizers: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadatos de entrenamiento: `metadata.json` (en el repositorio del tokenizer)
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset thd-temporal: https://huggingface.co/datasets/p0uy4/thd-temporal
- Dataset Turkish-Movie-Review: https://huggingface.co/datasets/asparius/Turkish-Movie-Review
