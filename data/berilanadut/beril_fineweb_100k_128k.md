# berilanadut/beril_fineweb_100k_128k

## Resumen

`beril_fineweb_100k_128k` es un tokenizer Byte-Level BPE entrenado específicamente para turco por el usuario `berilanadut`. No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizer y los metadatos de entrenamiento, sin pesos de red neuronal. El objetivo es ofrecer una tokenización más eficiente para turco que la de tokenizers multilingües genéricos, reduciendo el número de tokens necesarios para representar texto en ese idioma.

El tokenizer se entrenó sobre 100.000 documentos del split `train` de la configuración `tur_Latn` del dataset `HuggingFaceFW/fineweb-2`, con un vocabulario objetivo de 128.000 tokens y una frecuencia mínima de merge BPE de 2. La evaluación reportada sobre un conjunto de 2.000 documentos reservados (770.088 palabras separadas por espacios) arroja una fertility de 1,4208 tokens por palabra, 1.421 tokens por cada 1.000 palabras y 5,39 caracteres por token.

Su relevancia es práctica: cualquier pipeline de NLP en turco (fine-tuning, inferencia, preprocesado) puede beneficiarse de una tokenización más compacta, pero conviene tener claro que este artefacto no permite generar texto ni realizar tareas de modelado por sí solo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica: sin pesos de modelo) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica a un tokenizer) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizer de `transformers` (no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

Se trata de un tokenizer Byte-Level BPE, la variante que opera sobre bytes en lugar de caracteres Unicode, lo que evita tokens de fallback para símbolos poco frecuentes. El vocabulario objetivo es de 128.000 tokens y la frecuencia mínima de merge BPE se fijó en 2.

El corpus de entrenamiento son 100.000 documentos del split `train` de `HuggingFaceFW/fineweb-2`, configuración `tur_Latn`, columna `text`. Durante el entrenamiento se descartaron coincidencias exactas con el texto de test normalizado en espacios, para evitar contaminación. La evaluación se realizó sobre 2.000 documentos reservados en el primer experimento de FineWeb-2, con 770.088 palabras separadas por espacios.

No hay información sobre normalización adicional, pre-tokenización, política de caracteres especiales ni sobre el resto de hiperparámetros del entrenamiento más allá de los citados.

## Capacidades

- Tokenización y detokenización de texto en turco con codificación byte-level BPE.
- Vocabulario de 128.000 tokens, adecuado para reducir la fertility en turco frente a tokenizers multilingües de vocabulario menor.
- Compatible con la librería `transformers` mediante `AutoTokenizer`.
- Uso como componente en pipelines de entrenamiento e inferencia de modelos de lenguaje en turco.
- No incluye pesos de modelo: no genera texto, no razona, no hace tool calling ni soporta agentes.
- No tiene capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de modelos: el tokenizer permite convertir grandes volúmenes de texto en secuencias de IDs con una fertility de 1,4208 tokens por palabra, lo que reduce la longitud efectiva de las secuencias y el coste computacional del entrenamiento.
- Fine-tuning de modelos de lenguaje en turco: al sustituir el tokenizer original por uno específico de turco se puede mejorar la eficiencia de tokens por palabra, aunque requiere reentrenar los embeddings del modelo base.
- Cálculo de métricas de tokenización en investigación: útil para comparar la eficiencia de distintos tokenizers sobre el mismo corpus de evaluación turco (fertility, tokens por 1.000 palabras, caracteres por token).
- Sistemas de búsqueda y recuperación léxica en turco: la tokenización byte-level BPE facilita la construcción de índices invertidos y el emparejamiento de términos con morfología aglutinante.
- Análisis de coste de APIs de inferencia: permite estimar cuántos tokens consumirá un texto turco antes de enviarlo a un proveedor, usando la ratio de 1.421 tokens por cada 1.000 palabras como referencia.
- Clasificación de texto y etiquetado de secuencias en turco: sirve como capa de tokenización para modelos downstream de tamaño pequeño o mediano entrenados desde cero.
- Evaluación comparativa de tokenizers: el repositorio forma parte de un conjunto de 18 tokenizers comparados en el proyecto `turkce-bpe-tokenizer-deneyleri`, por lo que es útil como referencia en estudios de tokenización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque el artefacto no es un modelo de lenguaje. Los únicos datos de evaluación disponibles son métricas de tokenización:

| Metrica | Valor |
|---|---|
| Fertility (token/palabra) | 1,4208 |
| Tokens por 1.000 palabras | 1.421 |
| Caracteres por token | 5,39 |
| Documentos de evaluacion | 2.000 |
| Palabras de evaluacion | 770.088 |

El autor advierte que la evaluación procede de FineWeb-2 y no representa por sí sola el rendimiento en otros tipos de texto, y que no se midieron copias cercanas en el conjunto de test.

## Requisitos de hardware

- VRAM para inferencia: no aplica; un tokenizer no requiere GPU ni memoria de acelerador.
- GPU recomendadas: no aplica.
- Cabe en cualquier CPU, incluso en entornos sin GPU.
- Despliegue: se carga con `transformers` (`AutoTokenizer.from_pretrained`) en cualquier entorno Python; también puede exportarse a formatos compatibles con otras librerías, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles; dependen del hardware y del volumen de texto, pero al ser un tokenizer BPE puro el coste es bajo en CPU.

## Comparativa con modelos similares

| Tokenizer | Idioma principal | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|
| `berilanadut/beril_fineweb_100k_128k` | Turco | 128.000 | no disponible | Hugging Face |
| Tokenizer de `HuggingFaceFW/fineweb-2` (referencia del dataset) | Multilingüe | no disponible en esta ficha | no disponible | Hugging Face |
| Tokenizers de modelos multilingües tipo XLM-R / mT5 | Multilingüe | 250.000 aprox. (según modelo) | según modelo base | Hugging Face |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada; el autor remite a su repositorio `turkce-bpe-tokenizer-deneyleri`, donde se comparan 18 tokenizers, pero los resultados de esa comparación no se incluyen en esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas de NLP por sí solo; solo tokeniza.
- La licencia no está declarada en la información disponible, por lo que el uso comercial queda sin garantía explícita hasta que el autor la concrete.
- El entrenamiento se limita a 100.000 documentos de FineWeb-2 en turco; el dominio y el registro del corpus condicionan la eficiencia de la tokenización fuera de ese tipo de texto.
- La evaluación se hizo sobre un conjunto derivado del mismo dataset, por lo que la fertility reportada puede no trasladarse a otros dominios (jurídico, técnico, conversacional, etc.).
- No se midieron copias cercanas en el conjunto de evaluación, según el propio autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Al ser un tokenizer específico de turco, no está pensado para otros idiomas y su uso en textos multilingües puede degradar la eficiencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_fineweb_100k_128k
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/04_beril_fineweb_100k_32k_64k_128k.ipynb
- Repositorio de experimentos comparativos: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadatos de la experiencia: `metadata.json` (referenciado en la model card del repositorio)
