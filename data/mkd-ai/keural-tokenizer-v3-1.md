# mkd-ai/keural-tokenizer-v3.1

## Resumen

Keural Tokenizer v3.1 es un tokenizador BPE (Byte Pair Encoding) publicado por mkd-ai bajo licencia Apache 2.0, pensado para acompañar a los checkpoints del laboratorio Keural, como el modelo Keural-Lab-1214. No es un modelo de lenguaje en sí, sino el componente de tokenizacion que define como se segmenta el texto en tokens antes de alimentar a los modelos de la familia Keural.

Su relevancia radica en que fija un vocabulario de 216.064 entradas, un tamano considerablemente mayor que el de la mayoria de tokenizadores de modelos abiertos populares (que suelen rondar entre 32.000 y 128.000 tokens). Un vocabulario de esta magnitud reduce el numero de tokens necesarios para representar texto, lo que puede traducirse en menor coste computacional y mayor longitud efectiva de contexto, aunque tambien incrementa el tamano de la matriz de embeddings.

La ficha se centra en las caracteristicas conocidas del tokenizador. La informacion publicada es escasa: no se detallan datos de entrenamiento del vocabulario, idiomas cubiertos ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (Byte Pair Encoding) |
| Parametros totales | no disponible (no aplica: es un tokenizador, no un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que lo utilice) |
| Tipos de cuantizacion | no disponible (no aplica a tokenizadores) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizador de Hugging Face (vocabulario y merges; no son pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

El tokenizador emplea BPE, un algoritmo de segmentacion subword que construye el vocabulario fusionando iterativamente los pares de simbolos mas frecuentes en un corpus de entrenamiento. El resultado es un vocabulario de 216.064 entradas, segun la model card.

No se ha publicado informacion sobre el corpus utilizado para entrenar el tokenizador, el numero de tokens procesados, la composicion del dataset ni si se aplicaron normalizaciones especificas (por ejemplo, normalizacion Unicode o pre-tokenizacion por regex). Tampoco se detalla el conjunto de tokens especiales ni si el tokenizador incluye tokens de control para chat o tool calling.

La model card muestra un ejemplo de uso con `AutoTokenizer` de la libreria `transformers`, lo que confirma compatibilidad con el ecosistema Hugging Face. El ejemplo incluye texto en latin y en hangul ("Hello, 안녕하세요"), lo que sugiere, aunque no confirma, soporte para coreano y alfabetos no latinos.

## Capacidades

- Segmentacion de texto en tokens subword mediante BPE con un vocabulario de 216.064 entradas.
- Compatible con la API `AutoTokenizer` de `transformers`, lo que permite su carga con una unica linea de codigo.
- El ejemplo de la model card incluye texto en ingles y coreano, lo que indica que el vocabulario cubre al menos esos alfabetos.
- No es un modelo generativo: no realiza generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento (son capacidades del modelo que use el tokenizador, no del tokenizador).
- No se documenta soporte multilingue mas alla del ejemplo citado.

## Casos de uso

- Integracion con checkpoints de la familia Keural: cargar el tokenizador con `AutoTokenizer.from_pretrained("mkd-ai/keural-tokenizer-v3.1")` para preprocesar texto antes de pasarlo a modelos como Keural-Lab-1214, garantizando que la segmentacion coincide con la usada en entrenamiento.
- Analisis de eficiencia de tokenizacion: medir cuantos tokens consume un texto concreto con este vocabulario de 216.064 entradas y compararlo con tokenizadores de menor tamano para estimar el ahorro en coste de inferencia y en longitud efectiva de contexto.
- Preprocesamiento en pipelines de datos: usar el tokenizador para tokenizar grandes corpus antes de entrenar o hacer fine-tuning de modelos que compartan este vocabulario.
- Estimacion de costes de API o de computo: calcular el numero de tokens de prompts y respuestas para presupuestar el uso de modelos basados en Keural.
- Investigacion sobre vocabularios grandes: analizar como un vocabulario de 216.064 entradas afecta a la compresion de texto en distintos idiomas y dominios.
- Validacion de reproducibilidad: verificar que un checkpoint Keural produce las mismas secuencias de IDs que el tokenizador de referencia, util para depurar discrepancias entre entrenamiento e inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un tokenizador, las metricas relevantes serian la tasa de compresion (tokens por caracter o por palabra) en distintos idiomas y dominios, y no se han publicado datos al respecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador BPE se ejecuta en CPU y ocupa unos pocos megabytes en memoria (el vocabulario de 216.064 entradas y las reglas de merges son estructuras de datos ligeras).
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo: si, incluidos portatiles y entornos sin GPU.
- Opciones de despliegue: `transformers` (`AutoTokenizer`); tambien puede exportarse a formatos compatibles con `tokenizers` de Hugging Face y usarse en pipelines de `vLLM`, `TGI` o `llama.cpp` si el modelo asociado lo soporta.
- Latencia y throughput estimados: no disponible; dependen del volumen de texto y del hardware, pero en CPU la tokenizacion de texto es del orden de millones de caracteres por segundo.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|
| Keural Tokenizer v3.1 (mkd-ai) | BPE | 216.064 | Apache 2.0 | Hugging Face |
| Tokenizador de Llama 3 | BPE | 128.256 | Licencia Llama 3 | Hugging Face |
| Tokenizador de Qwen2 | BPE | 151.646 | Apache 2.0 | Hugging Face |
| Tokenizador de Mistral | BPE | 32.000 | Apache 2.0 | Hugging Face |

La comparativa se limita a datos publicos de vocabulario y licencia; no se dispone de datos de compresion ni de cobertura idiomatica para establecer una comparacion de rendimiento. El vocabulario de Keural Tokenizer v3.1 es el mayor de la tabla, lo que sugiere mejor compresion pero mayor tamano de la matriz de embeddings en los modelos que lo usan.

## Limitaciones y advertencias

- La informacion publicada es minima: no se documentan idiomas soportados, corpus de entrenamiento, tokens especiales ni comportamiento con texto fuera del dominio de entrenamiento.
- Un vocabulario de 216.064 entradas aumenta el tamano de la capa de embeddings de los modelos que lo usan, lo que puede encarecer el entrenamiento y la inferencia en comparacion con vocabularios mas pequenos.
- Riesgo de segmentacion suboptima en idiomas o dominios poco representados en el corpus de entrenamiento del tokenizador; no hay datos para evaluarlo.
- La licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero el tokenizador debe usarse junto con modelos cuyas licencias pueden ser distintas (por ejemplo, la del checkpoint Keural-Lab-1214).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es 2026-12-15; se trata de un artefacto muy reciente y sin validacion comunitaria.
- No se ha verificado la compatibilidad con versiones concretas de `transformers` ni con otros ecosistemas (por ejemplo, `sentencepiece`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkd-ai/keural-tokenizer-v3.1
- Checkpoint asociado citado en la model card: https://huggingface.co/mkd-ai/Keural-Lab-1214
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
