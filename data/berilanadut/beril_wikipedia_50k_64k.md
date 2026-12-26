# berilanadut/beril_wikipedia_50k_64k

## Resumen

`beril_wikipedia_50k_64k` es un tokenizador Byte-Level BPE entrenado específicamente sobre texto en turco, no un modelo de lenguaje con pesos. Lo publica el usuario `berilanadut` dentro de una serie de experimentos de comparación de tokenizadores turcos y su propósito concreto es reducir la fertilidad (número de tokens por palabra) de los tokenizadores multilingües genéricos al segmentar idiomas de morfología aglutinante como el turco.

El depósito contiene únicamente los ficheros del tokenizador y los metadatos de entrenamiento, con una ventana de vocabulario objetivo de 64.000 tokens y un corpus de 50.000 documentos extraídos de `wikimedia/wikipedia` (configuración `20231101.tr`, split `train`, columna `text`). El valor diferencial es su evaluación controlada: sobre un conjunto fijo de 2.000 documentos y 770.088 palabras separadas por espacios procedente de una partición reservada de un experimento previo con FineWeb-2, el tokenizador obtiene una fertilidad de 1,6413 tokens por palabra y 4,66 caracteres por token.

Su relevancia ahora es práctica: al no depender de pesos, puede servir como base para entrenar modelos turcos desde cero con un vocabulario más eficiente, o para tareas de análisis de longitud de contexto y coste por token en pipelines de NLP en turco. Es un artefacto de ingeniería de vocabulario, de uso directo con la librería `transformers` mediante `AutoTokenizer`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-Level BPE (no es un modelo de lenguaje; sin pesos neuronales) |
| Parámetros totales | No disponible (artefacto de tokenizador) |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica; no disponible |
| Tipos de cuantización | No aplica; no disponible |
| Idiomas soportados | Turco (`tr`) |
| Licencia | No disponible |
| Formato de pesos | Ficheros de tokenizador compatibles con `transformers` (no incluye pesos en safetensors ni GGUF) |
| Vocabulario objetivo | 64.000 tokens |
| Método de tokenización | Byte-level BPE |
| Frecuencia mínima de merge BPE | 2 |
| Corrección de minúsculas | Byte-level BPE requiere configuración específica del texto de entrada (mencionado en especificaciones, aunque el detalle del texto de entrada no está especificado en la información disponible) |

## Arquitectura y entrenamiento

El artefacto es un tokenizador Byte-Level BPE cuyo vocabulario se induce estadísticamente a partir de 50.000 documentos de Wikipedia en turco (`wikimedia/wikipedia`, configuración `20231101.tr`, split `train`, columna `text`). El objetivo de diccionario se fija en 64.000 tokens y se aplica una frecuencia mínima de merge de 2, lo que evita que secuencias de caracteres aparecidas una sola vez entren en el vocabulario.

El proceso de entrenamiento incluye una salvaguarda anti-fuga: durante la construcción del vocabulario se descartan coincidencias exactas con el texto de test normalizado por espacios, de modo que la evaluación posterior no está contaminada por documentos vistos. La evaluación se realiza sobre un conjunto fijo de 2.000 documentos y 770.088 palabras separadas por espacios, derivado del reparto de un experimento previo con FineWeb-2, que permite comparar hasta 18 tokenizadores distintos bajo la misma referencia.

No se indica que el artefacto haya recibido entrenamiento con técnicas de alineación (RLHF, DPO) ni procedimientos de decodificación especulativa, atención lineal o arquitecturas híbridas, porque no es un modelo generativo. El depósito declara explícitamente que "este trabajo se limita al entrenamiento del tokenizador" y que no contiene pesos de modelo de lenguaje.

## Capacidades

- Segmentación de texto en turco en subpalabras mediante Byte-Level BPE, con un vocabulario de 64.000 tokens.
- Codificación y decodificación de cadenas mediante `AutoTokenizer` de `transformers`.
- Compresión eficiente de texto turco: fertilidad de 1,6413 tokens por palabra y 4,66 caracteres por token en el conjunto de evaluación documentado.
- Uso como pieza base para entrenar modelos de lenguaje en turco con un vocabulario de mayor cobertura morfológica.
- Medición de longitud de contexto y estimación de coste por token en pipelines de NLP en turco.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio (no es un modelo de lenguaje).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al turco; el vocabulario está entrenado exclusivamente con texto turco.

## Casos de uso

- Entrenamiento desde cero de modelos de lenguaje en turco: usar este tokenizador como componente de vocabulario para un LLM turco, aprovechando que su fertilidad de 1,6413 tokens por palabra reduce el número de tokens necesario por documento respecto a tokenizadores multilingües. Es adecuado porque el vocabulario se ha inducido solo sobre texto turco.
- Estimación de presupuesto de contexto: tokenizar documentos turcos con `AutoTokenizer` para medir cuántos tokens ocupa cada documento y decidir truncados o ventanas de entrada antes de enviar datos a un modelo generativo. Se apoya en la relación documentada de 4,66 caracteres por token.
- Preprocesado de corpus para clasificación de texto y búsqueda: usar el tokenizador en el pipeline de tokenización de un modelo de clasificación turco o de un índice semántico, donde un vocabulario de 64.000 tokens proporciona cobertura suficiente para morfemas turcos.
- Análisis contrastivo de tokenizadores: replicar la metodología del autor con el mismo conjunto de evaluación de 2.000 documentos y 770.088 palabras para comparar este vocabulario frente a alternativas en un caso de uso de selección de tokenizador.
- Investigación de eficiencia de vocabulario: estudiar el compromiso entre tamaño de diccionario (50.000, 64.000, 128.000 tokens) y fertilidad, dado que el autor publica experimentos comparativos con 18 tokenizadores.
- Formación y demos didácticas: mostrar el efecto del Byte-Level BPE en una lengua aglutinante con el ejemplo de uso incluido en la model card, útil en cursos de NLP.

## Benchmarks y rendimiento

| Métrica | beril_wikipedia_50k_64k |
|---|---|
| Fertilidad (tokens/palabra) | 1,6413 |
| Tokens por cada 1.000 palabras | 1.641 |
| Caracteres por token | 4,66 |
| Conjunto de evaluación | 2.000 documentos y 770.088 palabras separadas por espacios (partición reservada de FineWeb-2) |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje. Los únicos datos de rendimiento disponibles son las métricas de tokenización anteriores.

## Requisitos de hardware

- No se requiere GPU para su uso: el tokenizador ejecuta en CPU y los ficheros del depósito ocupan únicamente lo propio de un vocabulario de 64.000 tokens.
- Para entrenar un modelo con este vocabulario, el hardware dependerá del tamaño del modelo resultante, no del tokenizador (no disponible).
- Opciones de despliegue: cualquiera que cargue tokenizadores de `transformers`, incluidos `vLLM`, `TGI` y `llama.cpp` en su capa de tokenización, así como uso directo con `AutoTokenizer.from_pretrained`.
- Latencia y throughput del tokenizador no publicados; al ser una operación lineal sobre el texto, no suele ser un cuello de botella frente a la inferencia del modelo.
- No existen requisitos de VRAM específicos del tokenizador.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Método | Idioma | Licencia | Referencia de evaluación |
|---|---|---|---|---|---|
| beril_wikipedia_50k_64k | 64.000 | Byte-level BPE | Turco | No disponible | Fertilidad 1,6413 over 770.088 palabras |
| Otros tokenizadores de la serie del autor (hasta 18 comparados) | 50.000-128.000 (según experimento) | Byte-level BPE | Turco | No disponible | No disponible en la información proporcionada |
| Tokenizadores multilingües genéricos (p. ej. los de modelos grandes) | No disponible | No disponible | Multilingüe | No disponible | No disponible en la información proporcionada |

La información detallada de las comparaciones del autor (18 tokenizadores) está enlazada pero no se incluye en los datos proporcionados, por lo que no se dispone de cifras concretas para el resto de alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no contiene pesos; cualquier expectativa de inferencia generativa es incorrecta.
- La evaluación de fertilidad procede de una única partición de FineWeb-2; la propia model card advierte de que no representa el rendimiento en otros tipos de texto.
- No se han medido duplicados cercanos ni coincidencias aproximadas en el conjunto de evaluación; solo se descartaron coincidencias exactas con el texto de test normalizado por espacios.
- La licencia no está disponible en la información proporcionada, lo que impide confirmar los términos de uso comercial; debe consultarse con el autor antes de integrarlo en productos.
- Vocabulario entrenado solo con Wikipedia en turco: puede tener cobertura pobre en jerga técnica, código, dominios especializados o lenguas vecinas.
- Idiomas soportados limitados a turco; no hay pruebas de transferencia a otras lenguas.
- Al tratarse de un experimento individual, el depósito declara que "este trabajo se limita al entrenamiento del tokenizador" y no ofrece garantías de mantenimiento ni soporte.
- El vocabulario es sensible al preprocesado del texto (normalización de espacios y minúsculas); mezclar convenciones de texto entre entrenamiento e inferencia puede degradar la fertilidad.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/berilanadut/beril_wikipedia_50k_64k)
- [Dataset wikimedia/wikipedia](https://huggingface.co/datasets/wikimedia/wikipedia)
- [Resultados comparativos de 18 tokenizadores y notebook final](https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri)
- [Notebook final: comparación Karma 200K y 18 tokenizadores](https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb)
- [Metadatos de entrenamiento](https://huggingface.co/berilanadut/beril_wikipedia_50k_64k/blob/main/metadata.json)
