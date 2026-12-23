# berilanadut/beril_karma_200k_64k

## Resumen

`beril_karma_200k_64k` es un tokenizer Byte-Level BPE entrenado específicamente sobre textos en turco, publicado por el usuario berilanadut en Hugging Face. No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizer y metadatos de entrenamiento, sin pesos de red neuronal. Su propósito es servir como pieza de tokenización para futuros modelos en turco o para evaluar la eficiencia de tokenización en ese idioma.

El tokenizer se entrenó con 200.000 documentos procedentes de cuatro fuentes: FineWeb-2 (configuración `tur_Latn`), Wikipedia en turco, un corpus temporal de noticias (`p0uy4/thd-temporal`) y reseñas de películas (`asparius/Turkish-Movie-Review`). El vocabulario objetivo es de 64.000 tokens, con una frecuencia mínima de fusión BPE de 2. La evaluación reportada sobre un conjunto de test de 2.000 documentos de FineWeb-2 arroja una fertility de 1,5238 tokens por palabra y 5,02 caracteres por token.

Es relevante porque los tokenizers genéricos multilingües suelen fragmentar el turco de forma ineficiente, y esta ficha documenta una alternativa entrenada exclusivamente en ese idioma con métricas publicadas de eficiencia de compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo de lenguaje) |
| Parametros totales | no disponible (sin pesos de modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un tokenizer) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | ficheros de tokenizer de `transformers` (vocabulario y merges); no hay safetensors ni GGUF |
| Tamano de vocabulario | 64.000 tokens objetivo |
| Frecuencia minima de merge BPE | 2 |
| Documentos de entrenamiento | 200.000 |
| Libreria | `transformers` |

## Arquitectura y entrenamiento

Se trata de un tokenizer Byte-Level BPE, es decir, un esquema de segmentación subword que parte de bytes y aplica fusiones aprendidas por frecuencia. No hay arquitectura de red neuronal, capas, atención ni parámetros entrenables en el sentido habitual: el artefacto resultante es un vocabulario más una lista ordenada de merges.

El corpus de entrenamiento combina 100.000 documentos de `HuggingFaceFW/fineweb-2` (configuración `tur_Latn`, split `train`, columna `text`), 60.000 de `wikimedia/wikipedia` (configuración `20231101.tr`), 35.000 de `p0uy4/thd-temporal` (split `finetune`, columna `news`) y 5.000 de `asparius/Turkish-Movie-Review`. Durante el entrenamiento se descartaron coincidencias exactas con el texto de test tras normalizar espacios en blanco, lo que evita contaminación directa en la evaluación. La evaluación se realizó sobre 2.000 documentos reservados de FineWeb-2 con 770.088 palabras separadas por espacios, obteniendo fertility 1,5238, 1.524 tokens por cada 1.000 palabras y 5,02 caracteres por token. El autor advierte que esta evaluación procede solo de FineWeb-2 y no representa por sí sola el rendimiento en otros tipos de texto, y que no se midió la presencia de copias cercanas.

## Capacidades

- Tokenización y detokenización de texto en turco con esquema Byte-Level BPE.
- Segmentación subword con vocabulario de 64.000 tokens, orientada a reducir el número de tokens por palabra en turco.
- Integración directa con `transformers` mediante `AutoTokenizer.from_pretrained`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento: al no contener pesos de modelo, ninguna de esas capacidades aplica.
- No se documenta soporte multilingüe más allá del turco; el entrenamiento se limita a corpus en turco.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: usar este tokenizer como componente de tokenización en un pipeline de preentrenamiento o fine-tuning, aprovechando su fertility de 1,5238 tokens por palabra para reducir la longitud efectiva de las secuencias y el coste de cómputo.
- Análisis de eficiencia de tokenización: comparar este tokenizer frente a alternativas multilingües (por ejemplo, tokenizers de modelos generalistas) midiendo tokens por palabra y caracteres por token sobre corpus propios en turco.
- Procesamiento de noticias en turco: el corpus incluye 35.000 documentos de noticias, por lo que el vocabulario cubre terminología periodística; útil en pipelines de indexación, resumen o clasificación de noticias.
- Análisis de reseñas de películas: los 5.000 documentos de reseñas aportan vocabulario coloquial y de opinión, adecuado para tareas de análisis de sentimiento o extracción de opiniones en turco.
- Sistemas de búsqueda y recuperación: tokenizar consultas y documentos en turco con un vocabulario específico del idioma para construir índices invertidos o representaciones dispersas.
- Investigación sobre tokenizers: el autor publica 18 tokenizers comparados y los notebooks de entrenamiento, lo que permite reproducir experimentos y estudiar el efecto del tamaño de vocabulario y la composición del corpus en la eficiencia de tokenización.
- Preprocesamiento en pipelines de NLP en producción: sustituir tokenizers genéricos por uno especializado en turco para reducir el número de tokens enviados a un modelo posterior y, con ello, latencia y coste por petición.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fertility (token/palabra) | 1,5238 |
| Tokens por 1.000 palabras | 1.524 |
| Caracteres por token | 5,02 |
| Conjunto de evaluacion | 2.000 documentos de FineWeb-2, 770.088 palabras separadas por espacios |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el repositorio no contiene un modelo de lenguaje. Tampoco se publican métricas comparativas frente a otros tokenizers en la información proporcionada, aunque el autor enlaza un repositorio con la comparación de 18 tokenizers.

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo de lenguaje; el tokenizer es un artefacto de CPU que ocupa del orden de unos pocos megabytes en memoria (vocabulario de 64.000 tokens más merges).
- GPU recomendadas: no aplica; la tokenización se ejecuta en CPU.
- Cabe en cualquier equipo, incluidos portátiles sin GPU y entornos contenedorizados de recursos mínimos.
- Opciones de despliegue: carga mediante `transformers` (`AutoTokenizer`); puede servirse a través de endpoints compatibles con la librería. No aplica vLLM, llama.cpp, Ollama ni TGI, que requieren pesos de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del volumen de texto y de la implementación de tokenización empleada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. El autor enlaza un repositorio con resultados de 18 tokenizers en turco, pero los valores concretos de esas alternativas no están incluidos en la información disponible. Como referencia estructural, la comparación relevante sería frente a tokenizers multilingües de modelos generalistas (vocabularios de 128.000 o 256.000 tokens) y frente a otros tokenizers específicos de turco, atendiendo a vocabulario, fertility y composición del corpus; no obstante, no se dispone de cifras para completar la tabla.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza tareas de razonamiento; cualquier uso que requiera predicciones necesita un modelo adicional.
- La evaluación se limita a 2.000 documentos de FineWeb-2; el propio autor advierte que no representa el rendimiento en otros dominios (noticias, reseñas, Wikipedia) y que no se midió la presencia de copias cercanas en el conjunto de test.
- El entrenamiento se restringe al turco; el comportamiento con texto en otros idiomas, con código o con mezclas de idiomas no está documentado.
- La licencia no está especificada en la información disponible, por lo que el uso comercial no puede darse por permitido sin consultar al autor.
- El repositorio no incluye pesos de modelo, por lo que no hay garantías de calidad asociadas a un modelo entrenado con este tokenizer.
- El vocabulario objetivo de 64.000 tokens es relativamente grande para un solo idioma; conviene verificar en el caso de uso concreto si el ahorro en tokens compensa el tamaño de la matriz de embeddings del modelo que lo utilice.
- No se documentan sesgos del vocabulario ni cobertura de dominios especializados (jurídico, médico, técnico) más allá de los corpus citados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_karma_200k_64k
- Notebook de entrenamiento del tokenizer: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Comparativa de 18 tokenizers y todos los notebooks: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadatos de la experiencia: `metadata.json` (en el repositorio del tokenizer)
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset thd-temporal: https://huggingface.co/datasets/p0uy4/thd-temporal
- Dataset Turkish-Movie-Review: https://huggingface.co/datasets/asparius/Turkish-Movie-Review
