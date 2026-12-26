# berilanadut/beril_karma_200k_32k

## Resumen
`beril_karma_200k_32k` es un tokenizer BPE de nivel de byte (byte-level BPE) entrenado específicamente sobre texto en turco por el usuario `berilanadut`. El repositorio contiene únicamente los ficheros del tokenizer y los metadatos de entrenamiento; no incluye pesos de un modelo de lenguaje. Su función es segmentar texto turco de forma eficiente, y resulta relevante porque el turco es una lengua aglutinante con alta productividad morfológica, lo que habitualmente penaliza a los tokenizers entrenados principalmente en inglés.

El vocabulario objetivo es de 32.000 tokens y se entrenó sobre 200.000 documentos procedentes de cuatro conjuntos de datos: FineWeb-2 (`tur_Latn`, 100.000 documentos), Wikipedia en turco (60.000), un corpus de noticias (`p0uy4/thd-temporal`, split `finetune`, columna `news`, 35.000) y reseñas de cine en turco (`asparius/Turkish-Movie-Review`, 5.000). La frecuencia mínima de merge BPE es 2.

La evaluación reportada sobre un conjunto de test de 2.000 documentos (770.088 palabras separadas por espacios) arroja una fertilidad de 1,6593 tokens por palabra y 4,61 caracteres por token, métricas que permiten comparar este tokenizer con otros candidatos turcos dentro del mismo proyecto de experimentación.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (tokenizer) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tokenizer sin ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizer de `transformers` (tokenizer.json, vocabulario y merges); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento
Se trata de un tokenizer Byte-Level BPE, la variante que opera sobre bytes en lugar de caracteres Unicode, lo que garantiza cobertura de cualquier secuencia UTF-8 sin tokens desconocidos. El vocabulario objetivo es de 32.000 entradas y la frecuencia mínima de merge se fijó en 2. Durante la construcción del corpus se descartaron coincidencias exactas con el texto de test (normalizado en espacios) para evitar contaminación de la evaluación.

El corpus de entrenamiento suma 200.000 documentos distribuidos entre texto web en turco (FineWeb-2), enciclopedia (Wikipedia), noticias y reseñas de cine, lo que aporta una mezcla de registros formal, periodístico y coloquial. El autor mantiene un repositorio de experimentación con la comparación de 18 tokenizers y el notebook final que genera esta variante.

## Capacidades
- Segmentación de texto turco en subpalabras mediante byte-level BPE.
- Cobertura completa de bytes UTF-8, sin tokens desconocidos para caracteres turcos (ç, ğ, ı, İ, ö, ş, ü).
- Tokenización y detokenización reversibles mediante `AutoTokenizer` de `transformers`.
- Compatibilidad con el ecosistema `transformers` y con endpoints compatibles (etiqueta `endpoints_compatible`).
- No incluye generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: al no contener pesos de modelo, no ejecuta ninguna tarea de inferencia generativa.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso
- Preprocesado de corpus turcos para entrenamiento de modelos: el tokenizer convierte texto de FineWeb-2, Wikipedia o noticias en secuencias de IDs con una fertilidad medida de 1,6593 tokens por palabra, lo que reduce la longitud efectiva de las secuencias frente a tokenizers multilingües genéricos.
- Investigación comparativa de tokenizers: el repositorio del autor incluye la comparación de 18 tokenizers sobre el mismo test de 2.000 documentos, por lo que este modelo sirve como punto de referencia reproducible en estudios de eficiencia de tokenización.
- Cálculo de presupuestos de contexto: con 4,61 caracteres por token, permite estimar con precisión cuántos tokens ocupará un documento turco antes de enviarlo a un modelo con ventana limitada.
- Análisis morfológico y estadísticas léxicas: la segmentación en subpalabras facilita estudios sobre productividad morfológica del turco y sobre la distribución de merges BPE.
- Integración en pipelines de NLP turco: puede sustituirse el tokenizer de un modelo existente para experimentar con vocabularios específicos de dominio (noticias, reseñas) siempre que se reentrene el modelo con el nuevo vocabulario.
- Evaluación de calidad de corpus: la fertilidad por documento sirve como señal para detectar texto mal codificado, ruido o mezcla de idiomas en conjuntos de datos turcos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el repositorio no contiene pesos de modelo. La única evaluación reportada es la del tokenizer:

| Metrica | Valor |
|---|---|
| Fertilidad (token/palabra) | 1,6593 |
| Tokens por 1.000 palabras | 1.659 |
| Caracteres por token | 4,61 |
| Conjunto de evaluacion | 2.000 documentos, 770.088 palabras separadas por espacios |

## Requisitos de hardware
- VRAM para inferencia: no aplica; el tokenizer se ejecuta en CPU con un consumo de memoria del orden de unos pocos megabytes (vocabulario de 32.000 entradas).
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier equipo, incluidos portátiles y entornos sin GPU.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), integración en pipelines de `datasets` y en endpoints compatibles con la API de Hugging Face.
- Latencia y throughput: no disponibles de forma explícita; la tokenización byte-level BPE sobre vocabulario de 32.000 entradas es del orden de millones de tokens por segundo en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares
No se dispone de datos de otros tokenizers turcos en la información proporcionada (el repositorio del autor menciona una comparación de 18 tokenizers, pero no se incluyen sus resultados). Comparativa con alternativas no disponible.

| Modelo | Tipo | Vocabulario | Licencia | Datos disponibles |
|---|---|---|---|---|
| beril_karma_200k_32k | Tokenizer byte-level BPE | 32.000 | no disponible | fertilidad 1,6593; 4,61 caracteres/token |
| Alternativas turcas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto ni ejecuta tareas de inferencia; solo tokeniza.
- La licencia no está especificada en la información disponible, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- La evaluación se realizó únicamente sobre un test derivado de FineWeb-2, por lo que la fertilidad en otros dominios (noticias, reseñas, texto técnico) puede diferir; el propio autor advierte de esta limitación.
- No se midió el solapamiento con copias cercanas (near-duplicates) en el conjunto de evaluación.
- El tokenizer está entrenado solo para turco; su uso con otros idiomas no está evaluado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- Al ser un vocabulario de 32.000 tokens, no es directamente intercambiable con los tokenizers de modelos preentrenados existentes; usarlo exige reentrenar o adaptar el modelo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_karma_200k_32k
- Repositorio de experimentos con 18 tokenizers: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook final (Karma 200K y comparación de 18 tokenizers): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Metadatos de entrenamiento: https://huggingface.co/berilanadut/beril_karma_200k_32k/blob/main/metadata.json
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset p0uy4/thd-temporal: https://huggingface.co/datasets/p0uy4/thd-temporal
- Dataset Turkish-Movie-Review: https://huggingface.co/datasets/asparius/Turkish-Movie-Review
