# berilanadut/beril_wikipedia_50k_32k

## Resumen

`beril_wikipedia_50k_32k` es un tokenizer byte-level BPE entrenado específicamente para turco por el usuario berilanadut, publicado en Hugging Face el 23 de diciembre de 2026. No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizer y su metadata de entrenamiento, sin pesos de red neuronal. Su vocabulario objetivo es de 32.000 tokens y se entrenó sobre 50.000 documentos del split `train` de la configuración `20231101.tr` del dataset `wikimedia/wikipedia`, con una frecuencia mínima de fusión BPE de 2.

El interés de este vocabulario radica en su eficiencia de tokenización sobre turco: en un conjunto de evaluación de 2.000 documentos y 770.088 palabras separadas por espacios procedente de un experimento previo con FineWeb-2, obtiene una fertility de 1,7911 tokens por palabra, 1.791 tokens por cada 1.000 palabras y 4,27 caracteres por token. Estos valores lo sitúan como un candidato razonable para preentrenar o ajustar modelos turcos con un vocabulario más compacto que los tokenizers multilingües genéricos.

El repositorio se acompaña de un espacio de experimentos (`turkce-bpe-tokenizer-deneyleri`) con 18 tokenizers comparados y un notebook final sobre una mezcla de 200.000 documentos con vocabularios de 64K y 128K. La publicación no incluye licencia declarada ni resultados de benchmarks de modelos, ya que no hay modelo que evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica: sin pesos de modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (el tokenizer no define ventana de contexto) |
| Tipos de cuantizacion | no aplica (artefacto no cuantizable) |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | ficheros de tokenizer para `transformers` (no se especifican formatos alternativos como GGUF o safetensors) |

Datos adicionales del tokenizer:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario objetivo | 32.000 tokens |
| Algoritmo | Byte-level BPE |
| Frecuencia minima de fusion | 2 |
| Documentos de entrenamiento | 50.000 |
| Dataset | `wikimedia/wikipedia`, config `20231101.tr`, split `train`, columna `text` |
| Fertility (token/palabra) | 1,7911 |
| Tokens por 1.000 palabras | 1.791 |
| Caracteres por token | 4,27 |
| Biblioteca | `transformers` (`AutoTokenizer`) |

## Arquitectura y entrenamiento

El artefacto es un tokenizer byte-level BPE, es decir, un vocabulario construido mediante fusiones iterativas de pares de bytes sobre texto codificado en UTF-8. El entrenamiento utilizó 50.000 documentos de la Wikipedia turca (configuración `20231101.tr`), con un tamaño de vocabulario objetivo de 32.000 tokens y una frecuencia mínima de fusión de 2, lo que permite incorporar pares relativamente poco frecuentes en el corpus.

Según la model card, durante el entrenamiento se excluyeron coincidencias exactas con el texto de test tras normalizar los espacios en blanco, una medida para evitar fuga de datos hacia el conjunto de evaluación. La evaluación se realizó sobre 2.000 documentos y 770.088 palabras separadas por espacios reservados en el primer experimento con FineWeb-2. El autor advierte explícitamente de que esta evaluación procede de FineWeb-2 y no representa por sí sola el rendimiento sobre otros tipos de texto, y que no se midieron copias cercanas (near-duplicates) en el corpus de entrenamiento.

No hay información sobre normalización Unicode adicional, pre-tokenización específica, tokens especiales, bytes de reserva ni política de tokens de relleno más allá de lo que contiene `metadata.json` en el repositorio.

## Capacidades

- Tokenización y detokenización de texto turco con codificación byte-level BPE.
- Segmentación subword con un vocabulario de 32.000 tokens, orientada a reducir la longitud de las secuencias en turco (lengua aglutinante con morfología rica).
- Integración directa con `transformers` mediante `AutoTokenizer.from_pretrained`.
- Compatibilidad con la etiqueta `endpoints_compatible` declarada en los tags del repositorio.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: el repositorio no contiene pesos de modelo.
- No dispone de modo de pensamiento ni de etiquetas think, al no ser un modelo generativo.

## Casos de uso

- Preentrenamiento de modelos turcos desde cero: usar este tokenizer como base para un LM de 32K de vocabulario, con menor fragmentación que vocabularios multilingües de 100K o más y, por tanto, secuencias más cortas para el mismo texto.
- Ajuste fino de modelos existentes con adaptación de vocabulario: sustituir o ampliar el vocabulario de un modelo turco para reducir la fertility y aumentar la eficiencia por token en tareas de generación.
- Investigación en morfología turca: analizar cómo el BPE segmenta sufijos aglutinantes y comparar la fertility obtenida (1,7911) con la de otros tokenizers del espacio `turkce-bpe-tokenizer-deneyleri`.
- Evaluación comparativa de tokenizers: replicar el protocolo de 2.000 documentos y 770.088 palabras para medir tokens por palabra y caracteres por token frente a alternativas de 64K y 128K.
- Sistemas de búsqueda y recuperación léxica en turco: tokenizar consultas y documentos con un vocabulario coherente con el corpus de entrenamiento para indexación y análisis de frecuencias.
- Pipelines de procesamiento de corpus: normalizar y tokenizar grandes volúmenes de texto turco en tareas de filtrado, deduplicación o estadísticas previas al entrenamiento.
- Prototipado docente o de laboratorio: disponer de un tokenizer pequeño (32K) y reproducible para explicar el funcionamiento de BPE byte-level sobre una lengua aglutinante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la información disponible, ya que el repositorio no contiene un modelo de lenguaje. Las únicas métricas reportadas son de tokenización:

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Fertility (token/palabra) | 1,7911 | 2.000 documentos FineWeb-2, 770.088 palabras |
| Tokens por 1.000 palabras | 1.791 | 2.000 documentos FineWeb-2, 770.088 palabras |
| Caracteres por token | 4,27 | 2.000 documentos FineWeb-2, 770.088 palabras |

No hay comparación numérica publicada en la información proporcionada frente a otros tokenizers; el autor remite al espacio `turkce-bpe-tokenizer-deneyleri`, donde se comparan 18 tokenizers.

## Requisitos de hardware

- Al no contener pesos de modelo, no requiere VRAM para inferencia: los ficheros del tokenizer ocupan del orden de kilobytes a unos pocos megabytes.
- Puede ejecutarse íntegramente en CPU, sin GPU.
- No se requieren GPU recomendadas (A100, H100, RTX 4090 u otras) para su uso como tokenizer.
- Cabe en cualquier equipo, incluidos portátiles de gama baja y entornos de contenedor sin acelerador.
- No aplica despliegue con vLLM, TGI, llama.cpp ni Ollama como modelo; sí puede cargarse desde `transformers` o integrarse en pipelines de tokenización de esos mismos sistemas cuando se use junto a un modelo real.
- Latencia y throughput: no disponibles. La tokenización byte-level BPE en CPU suele procesar miles de documentos por segundo, pero no se han publicado mediciones para este repositorio.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar con tokenizers concretos (por ejemplo, vocabularios turcos de 64K o 128K, o tokenizers multilingües). El autor referencia un espacio con 18 tokenizers comparados, pero sus resultados no se incluyen aquí.

| Tokenizer | Vocabulario | Documentos de entrenamiento | Fertility (token/palabra) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beril_wikipedia_50k_32k | 32.000 | 50.000 (wikipedia 20231101.tr) | 1,7911 (FineWeb-2) | no disponible | Hugging Face |
| Tokenizers de `turkce-bpe-tokenizer-deneyleri` (18 variantes) | 64K, 128K y otros | 200K en la mezcla final según el titulo del notebook | no disponible | no disponible | Hugging Face |
| Tokenizers multilingües genericos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no puede usarse para tareas de inferencia directa.
- No se declara licencia en el repositorio; el uso comercial queda sin marco explícito y debe consultarse con el autor antes de adoptarlo en producción.
- El entrenamiento se limita a Wikipedia turca, de estilo enciclopédico; la fertility sobre otros registros (redes sociales, prensa, documentación técnica, código) no está medida.
- La evaluación se realizó sobre documentos de FineWeb-2 y no sobre el dominio de entrenamiento; el autor advierte de que no representa otros tipos de texto.
- No se midieron copias cercanas en el corpus de entrenamiento, por lo que la deduplicación efectiva no está verificable.
- El filtrado de coincidencias exactas con texto de test se aplicó tras normalizar espacios en blanco; puede no cubrir coincidencias parciales.
- Solo cubre turco; no se ha evaluado su comportamiento sobre texto en otros idiomas o mezclado.
- El tamaño de vocabulario de 32.000 puede ser insuficiente para dominios muy especializados (terminología médica, jurídica o técnica) y provocar mayor fragmentación fuera de Wikipedia.
- Repositorio sin descargas ni "likes" en el momento de la consulta, publicado el 23 de diciembre de 2026 y actualizado el mismo día: proyecto muy reciente y sin validación comunitaria.

## Enlaces

- [Hugging Face: berilanadut/beril_wikipedia_50k_32k](https://huggingface.co/berilanadut/beril_wikipedia_50k_32k)
- [Dataset wikimedia/wikipedia](https://huggingface.co/datasets/wikimedia/wikipedia)
- [Espacio de experimentos: turkce-bpe-tokenizer-deneyleri](https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri)
- [Notebook final: 11_beril_karma_200k_64k_128k_final.ipynb](https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb)
- [Metadata de entrenamiento (metadata.json)](https://huggingface.co/berilanadut/beril_wikipedia_50k_32k/blob/main/metadata.json)
