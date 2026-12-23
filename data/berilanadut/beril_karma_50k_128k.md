# berilanadut/beril_karma_50k_128k

## Resumen

beril_karma_50k_128k es un tokenizador Byte-Level BPE entrenado específicamente sobre texto en turco por el usuario berilanadut. No se trata de un modelo de lenguaje con pesos entrenados, sino de un artefacto de tokenización que define el vocabulario y las reglas de segmentación para futuros modelos o pipelines de procesamiento de lenguaje natural en turco. El repositorio incluye los ficheros del tokenizador y metadatos del entrenamiento.

El tokenizador se entrenó sobre 50.000 documentos procedentes de dos fuentes: 25.000 de FineWeb-2 (configuración `tur_Latn`) y 25.000 de Wikipedia en turco (versión 20231101). El tamaño objetivo del vocabulario es de 128.000 tokens, con una frecuencia mínima de fusión BPE de 2. La evaluación reportada sobre un conjunto de 2.000 documentos reservados de FineWeb-2 arroja una fertilidad de 1,4453 tokens por palabra y 5,30 caracteres por token.

Su relevancia radica en que los tokenizadores especializados en turco —lengua aglutinante con morfología compleja— pueden reducir el número de tokens necesarios para representar texto frente a tokenizadores multilingües genéricos, lo que impacta directamente en el coste computacional y la longitud efectiva de contexto de cualquier modelo que lo utilice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (tokenizador, sin pesos de modelo) |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a tokenizadores) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | ficheros de tokenizador de `transformers` (no safetensors ni GGUF) |
| Tamano de vocabulario | 128.000 tokens (objetivo) |
| Frecuencia minima de fusion BPE | 2 |
| Documentos de entrenamiento | 50.000 (25.000 FineWeb-2 + 25.000 Wikipedia) |

## Arquitectura y entrenamiento

El tokenizador emplea Byte-Level BPE, una variante de Byte Pair Encoding que opera sobre bytes en lugar de caracteres Unicode, lo que garantiza cobertura de cualquier secuencia de entrada sin tokens de desconocido. El entrenamiento se realizó sobre 50.000 documentos en turco: 25.000 extraídos de FineWeb-2 (configuración `tur_Latn`, split `train`, columna `text`) y 25.000 de Wikipedia en turco (`20231101.tr`). El vocabulario objetivo se fijó en 128.000 tokens con una frecuencia mínima de fusión de 2.

Durante el entrenamiento se descartaron coincidencias exactas con el texto de test normalizado en cuanto a espacios, para evitar contaminación de la evaluación. La evaluación se llevó a cabo sobre 2.000 documentos reservados del primer experimento con FineWeb-2, que comprenden 770.088 palabras separadas por espacios. No se reporta el número total de tokens procesados durante el entrenamiento ni la composición detallada del corpus más allá de los recuentos de documentos.

## Capacidades

- Tokenización y detokenización de texto en turco con cobertura completa a nivel de byte.
- Segmentación morfológica implícita adaptada a las características aglutinantes del turco.
- Compatibilidad con la librería `transformers` mediante `AutoTokenizer`.
- Integración con endpoints compatibles (etiqueta `endpoints_compatible`).
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, al no contener pesos de modelo.
- No soporta otros idiomas de forma explícita; el entrenamiento se limitó a turco.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Preprocesamiento de corpus turcos para entrenamiento de modelos de lenguaje: el tokenizador permite convertir grandes volúmenes de texto turco en secuencias de tokens con una fertilidad de 1,4453 tokens por palabra, reduciendo la longitud de las secuencias respecto a tokenizadores multilingües genéricos.
- Construcción de pipelines de NLP en turco: integrable mediante `AutoTokenizer` en tareas de clasificación, etiquetado o análisis morfológico que requieran una segmentación eficiente del texto.
- Estimación de costes de contexto: al conocer la relación de 5,30 caracteres por token, los equipos pueden calcular con precisión cuántos tokens ocupará un documento turco antes de enviarlo a un modelo.
- Evaluación comparativa de tokenizadores: el repositorio forma parte de un estudio con 18 tokenizadores, útil para investigadores que necesiten comparar estrategias de tokenización en turco.
- Investigación en morfología computacional: la segmentación Byte-Level BPE sobre turco facilita el análisis de prefijos, sufijos y raíces en estudios lingüísticos.
- Desarrollo de modelos específicos para turco: sirve como base para entrenar modelos de lenguaje desde cero o para adaptar modelos existentes con un vocabulario optimizado para esta lengua.
- Verificación de calidad de tokenización en producción: permite auditar cómo se segmentan términos técnicos, nombres propios o neologismos turcos antes de desplegar un sistema.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fertilidad (token/palabra) | 1,4453 |
| Tokens por 1.000 palabras | 1.445 |
| Caracteres por token | 5,30 |
| Conjunto de evaluacion | 2.000 documentos de FineWeb-2, 770.088 palabras |

No se han publicado resultados de benchmarks comparativos frente a otros tokenizadores en la información disponible, aunque el repositorio de experimentos referenciado contiene resultados comparativos de 18 tokenizadores.

## Requisitos de hardware

- No requiere GPU: es un tokenizador y se ejecuta en CPU.
- VRAM estimada: 0 GB (no hay pesos de modelo que cargar).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo, incluidos portátiles y entornos sin aceleración.
- Opciones de despliegue: `transformers` (AutoTokenizer), y cualquier framework que consuma tokenizadores compatibles con Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del volumen de texto y del hardware de CPU.

## Comparativa con modelos similares

| Tokenizador | Idioma | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|
| beril_karma_50k_128k | Turco | 128.000 | no disponible | Hugging Face |
| Otros tokenizadores del estudio de 18 comparados | Turco | no disponible | no disponible | Repositorio `turkce-bpe-tokenizer-deneyleri` |
| Tokenizadores multilingües genericos (p. ej. los de modelos multilingües) | Multiples | variable | variable | Hugging Face |

No se dispone de datos comparativos detallados en la información proporcionada más allá de la existencia del estudio con 18 tokenizadores.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza tareas de razonamiento; solo tokeniza.
- La evaluación se realizó únicamente sobre texto de FineWeb-2; el rendimiento en otros dominios (p. ej. texto jurídico, médico o coloquial) no está medido.
- No se han medido duplicados cercanos en el conjunto de evaluación, lo que podría afectar a la validez de las métricas reportadas.
- La licencia no está especificada, por lo que el uso comercial queda sujeto a consulta con el autor.
- El entrenamiento se limita al turco; el comportamiento con texto en otros idiomas o con mezcla de idiomas no está documentado.
- El tamaño de vocabulario de 128.000 tokens es elevado, lo que implica matrices de embeddings grandes si se usa en modelos pequeños.
- No se reporta el número total de tokens de entrenamiento ni la distribución de longitudes de documento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_karma_50k_128k
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/08_beril_karma_50k_32k_64k_128k.ipynb
- Repositorio de experimentos con 18 tokenizadores: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadata del experimento: https://huggingface.co/berilanadut/beril_karma_50k_128k/blob/main/metadata.json
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
