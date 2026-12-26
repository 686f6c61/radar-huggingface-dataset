# berilanadut/beril_fineweb_10k_32k

## Resumen

`beril_fineweb_10k_32k` es un tokenizador Byte-Level BPE entrenado para turco por el usuario `berilanadut`. No es un modelo de lenguaje: el repositorio contiene exclusivamente los ficheros del tokenizador y metadatos de entrenamiento, sin pesos de red neuronal. Su propósito es servir como pieza base para entrenar o adaptar modelos en turco con una segmentación de subpalabras eficiente.

Se entrenó sobre 10.000 documentos del split `train` del dataset `HuggingFaceFW/fineweb-2` en la configuración `tur_Latn`, con un tamaño de vocabulario objetivo de 32.000 tokens y una frecuencia mínima de fusión BPE de 2. La evaluación reportada por el autor se realizó sobre 2.000 documentos reservados del primer experimento FineWeb-2 y 770.088 palabras separadas por espacios.

El interés actual reside en la medición de eficiencia de segmentación: fertility de 1,6729 tokens por palabra y 4,58 caracteres por token sobre ese corpus de evaluación. Es una métrica relevante para estimar costes de contexto y cómputo en modelos turcos, aunque el autor advierte que no representa por sí sola el rendimiento sobre otros tipos de texto.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-Level BPE (no es un modelo neuronal) |
| Parámetros totales | no disponible (no contiene pesos de modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizador compatibles con `transformers` (`AutoTokenizer`); no hay safetensors ni GGUF |
| Tamaño de vocabulario | 32.000 tokens |
| Frecuencia mínima de fusión BPE | 2 |
| Datos de entrenamiento | `HuggingFaceFW/fineweb-2`, config `tur_Latn`, split `train`, columna `text`, 10.000 documentos |
| Métricas de evaluación | Fertility 1,6729 token/palabra; 1673 tokens por 1000 palabras; 4,58 caracteres/token |

## Arquitectura y entrenamiento

El tokenizador emplea Byte-Level BPE, un esquema que parte de bytes en lugar de caracteres Unicode y aplica fusiones iterativas según frecuencia en el corpus. El vocabulario objetivo es de 32.000 tokens y se fijó una frecuencia mínima de fusión de 2, lo que descarta pares de bytes o subpalabras que aparecen menos de dos veces en los 10.000 documentos de entrenamiento.

El corpus procede de `HuggingFaceFW/fineweb-2`, configuración `tur_Latn`, split `train`, columna `text`. Según la model card, el fichero de test común proviene del primer experimento FineWeb, y en la versión de 32K se usaron los primeros 10.000 registros de entrenamiento; en las variantes de 64K y 128K se filtraron coincidencias exactas con el texto de test. La evaluación se hizo sobre 2.000 documentos reservados y 770.088 palabras separadas por espacios, obteniendo fertility 1,6729, 1673 tokens por cada 1.000 palabras y 4,58 caracteres por token.

## Capacidades

- Segmentación de texto turco en subpalabras mediante Byte-Level BPE con vocabulario de 32.000 tokens.
- Codificación y decodificación de cadenas de texto turco mediante `AutoTokenizer` de `transformers`.
- Manejo a nivel de bytes, lo que permite representar cualquier secuencia UTF-8 sin tokens de fallback desconocidos.
- Compatible con `add_special_tokens=False` para inspeccionar la tokenización cruda del texto.
- No incluye capacidades de generación, razonamiento, código, visión, tool calling, agentes ni modo de pensamiento, al no contener pesos de modelo.
- No disponible: soporte multilingüe más allá del turco; el autor solo documenta `tr`.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: el tokenizador sirve como base para preentrenar o afinar modelos desde cero con un vocabulario ajustado al turco, evitando la fragmentación excesiva de vocabularios multilingües genéricos.
- Estimación de costes de contexto: con 4,58 caracteres por token medidos en el corpus de evaluación, se puede calcular cuántos tokens ocupará un texto turco antes de definir la longitud de contexto de un modelo.
- Análisis de eficiencia de tokenizadores turcos: las métricas de fertility (1,6729) permiten comparar esta variante de 32K con las de 64K y 128K del mismo proyecto y con otros tokenizadores turcos.
- Investigación sobre preprocesado lingüístico del turco: útil para estudiar cómo la aglutinación del turco afecta al número de subpalabras por palabra y al tamaño de vocabulario óptimo.
- Evaluación de conjuntos de datos en turco: permite medir la longitud en tokens de corpus propios y decidir si el vocabulario de 32K es adecuado frente a alternativas mayores.
- Integración en pipelines de NLP turco existentes: al ser compatible con `transformers`, se puede cargar con `AutoTokenizer.from_pretrained` para tokenizar datos de entrenamiento o evaluación sin cambios en el código del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el repositorio no contiene un modelo de lenguaje. La única evaluación reportada es la de eficiencia de tokenización sobre 2.000 documentos reservados y 770.088 palabras:

| Metrica | Valor |
|---|---|
| Fertility (tokens/palabra) | 1,6729 |
| Tokens por 1.000 palabras | 1673 |
| Caracteres por token | 4,58 |

## Requisitos de hardware

- VRAM para inferencia: no disponible; no hay pesos de modelo neuronal que cargar.
- GPU recomendadas: no aplica; el tokenizador se ejecuta en CPU.
- Cabida en GPU de consumo: no aplica; no requiere GPU.
- Opciones de despliegue: `transformers` (`AutoTokenizer.from_pretrained`). No aplica vLLM, llama.cpp, Ollama ni TGI, porque no hay modelo que servir.
- Latencia y throughput: no disponibles; dependen del volumen de texto y del hardware de CPU empleado, y no se publican medidas.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar con otros tokenizadores turcos concretos. El propio proyecto menciona comparaciones con 18 tokenizadores y variantes de 64K y 128K en el repositorio de experimentos, pero no se detallan sus resultados.

| Tokenizador | Vocabulario | Fertility | Licencia | Disponibilidad |
|---|---|---|---|---|
| beril_fineweb_10k_32k | 32.000 | 1,6729 | no disponible | Hugging Face (0 descargas, 0 likes) |
| Variantes 64K y 128K del mismo proyecto | 64.000 / 128.000 | no disponible | no disponible | Hugging Face (referenciadas en la model card) |
| Otros tokenizadores turcos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No contiene pesos de modelo: no sirve para inferencia de lenguaje, generación de texto ni ninguna tarea que requiera una red neuronal.
- La licencia no está indicada en la información disponible; antes de un uso comercial o de producción debe confirmarse con el autor.
- Las métricas de fertility y caracteres por token se midieron únicamente sobre texto de FineWeb-2 `tur_Latn`; el autor advierte que no representan por sí solas el rendimiento en otros tipos de texto (dominios técnicos, jurídicos, redes sociales, etc.).
- No se ha medido explícitamente la presencia de duplicados cercanos en el conjunto de evaluación, según indica la model card.
- Vocabulario limitado a 32.000 tokens: en textos turcos muy especializados o con abundante terminología extranjera puede producir una segmentación más fragmentada que variantes de 64K o 128K.
- Sin información sobre sesgos: no se documenta la composición interna de FineWeb-2 más allá de config y split, ni se analizan sesgos del corpus.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026: no hay evidencia de uso o validación comunitaria.
- Compatibilidad declarada con `endpoints_compatible` en las etiquetas, pero al no ser un modelo de lenguaje no puede exponerse como endpoint de inferencia de texto.

## Enlaces

- Hugging Face: https://huggingface.co/berilanadut/beril_fineweb_10k_32k
- Repositorio de experimentos de tokenizadores turcos: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook final del proyecto (Karma 200K y comparación de 18 tokenizadores): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
