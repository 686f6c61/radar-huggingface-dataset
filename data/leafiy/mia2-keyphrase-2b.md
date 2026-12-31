# leafiy/mia2-keyphrase-2b

## Resumen

Mia Keyphrase 2.0 es un modelo de extraccion de frases clave en chino desarrollado por leafiy, afinado a partir de Qwen/Qwen3.5-2B. Su objetivo es extraer, literalmente del texto original, hasta 10 frases clave ordenadas por importancia en fragmentos de hasta 500 caracteres, sin necesidad de segmentacion previa ni de vocabulario externo. El modelo resuelve un problema practico en tareas de analisis textual: obtener conceptos relevantes para tareas posteriores como LDA, BERTopic o extraccion de palabras clave.

El modelo combina dos etapas: generacion de candidatos y puntuacion/ordenacion. Si bien el flujo de trabajo es especifico para extraccion de frases clave, el repositorio incluye scripts de inferencia (`mia2_keyphrase.py`), ejemplos y utilidades de evaluacion. Con 2.213.241.664 parametros totales, un repositorio de 4.4 GB y licencia Apache 2.0, esta pensado para despliegues locales en tarjetas graficas de consumo, como acredita la medicion en una RTX 3080 de 20 GiB.

Su relevancia actual radica en que ofrece una alternativa evaluada y reproducible (con metricas detalladas, semillas de evaluacion y scripts de verificacion) para extraccion de frases clave en chino, un nicho donde la mayoria de las soluciones dependen de pipelines de NLP clasicos o de modelos genericos no especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B), con pipeline de generacion de candidatos y ordenacion |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (entrenamiento e inferencia recomendados); no se documentan otras cuantizaciones |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se presenta como un ajuste fino orientado a extraccion de frases clave. El pipeline de inferencia documentado consta de dos pasos: por un lado, la generacion de hasta 24 grupos de candidatos por fragmento; por otro, la puntuacion de cada candidato. Para la puntuacion, el modelo evalua las secuencias en el orden original del texto y en el orden inverso, combina ambas puntuaciones y las integra con la posicion de cada frase en el texto y su frecuencia de aparicion. Finalmente, selecciona las frases por turnos y elimina las que se contienen mutuamente. La model card indica que el modelo genera y puntua candidatos con los mismos pesos, y que la seleccion final se realiza de forma algoritmica.

El entrenamiento se describe con 3.704 fragmentos etiquetados; de ellos, 1.904 cuentan con dos anotaciones (una con frases recuperadas y otra con los conceptos que no deben faltar). Se generaron dos versiones de pesos (continuacion del entrenamiento y reentrenamiento desde el modelo base) y la version oficial es la media ponderada por igual de ambas, cargando un unico modelo en inferencia. Se emplearon 200 fragmentos adicionales para seleccionar los parametros de ordenacion. El entrenamiento de ordenacion comparo 58.767 frases candidatas en 3.703 fragmentos. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO mas alla de la anotacion mencionada.

## Capacidades

- Extraccion de frases clave en chino, con copia literal de fragmentos del texto original (hasta 10 frases, ordenadas por importancia).
- Extraccion de palabras clave y frases clave sin necesidad de segmentacion ni vocabulario previo.
- Generacion de texto y soporte conversacional segun los tags del repositorio (pipeline `text-generation`).
- Capacidad multimodal image-text-to-text segun los tags del Hub, aunque la model card no la explota ni la documenta.
- Integracion con `transformers` y con los scripts proporcionados (`mia2_keyphrase.py`) para extraccion y ordenacion.
- No se documentan tool calling, function calling, agentes, modo thinking ni capacidades de audio.

## Casos de uso

- Analisis de encuestas y opiniones: extraer conceptos recurrentes (por ejemplo, "收费明细", "材料费") de resenas o comentarios de clientes, ordenados por importancia, para alimentar paneles de analisis o sistemas de alertas.
- Preparacion de datos para LDA: obtener frases clave previas a un analisis de topics y usar el resultado como candidatos o como filtros de vocabulario, aprovechando que el modelo no requiere segmentacion previa.
- Preparacion de datos para BERTopic: generar frases clave para enriquecer la representacion de documentos y las etiquetas de topics derivadas de los clusters.
- Catalogacion de documentos: indexar manuales, actas o informes internos con frases clave ordenadas para mejorar la busqueda interna y el enrutado de consultas.
- Construccion de metadatos para tablas bibliograficas: generar terminos de indexacion de abstracts o articulos, que luego se guardan en un indice o en una base de datos vectorial.
- Sistemas de atencion al cliente: resumir tickets o quejas con frases clave que faciliten la clasificacion automatica y el enrutado a departamentos concretos.
- Prototipado e investigacion en NLP en chino: banco de pruebas reproducible (con `scores.jsonl`, `metrics.json`, `examples.jsonl`) para comparar estrategias de extraccion en 288 fragmentos anotados y 104 fragmentos de referencia frente a Codex.

## Benchmarks y rendimiento

La model card aporta metricas de cobertura sobre un conjunto de 300 fragmentos chinos (107 documentos; 288 con referencia, 104 comparados con Codex) y 391 palabras clave de referencia en el subconjunto comparado.

| Metrica | Mia Keyphrase 2.0 | Codex (extracion directa) |
| --- | ---: | ---: |
| Cobertura de palabras clave en top 5 | 83,89 % | 85,42 % |
| Cobertura en top 3 | 65,22 % | 68,29 % |
| Cobertura literal en top 5 | 58,82 % | 59,85 % |

Datos adicionales reportados:
- En 288 fragmentos con referencia, el modelo cubre 893 de 1.080 palabras clave (82,69 %) en top 5.
- El ordenamiento por modelo incrementa la cobertura de 864 a 893 palabras clave respecto a una linea base basada solo en frecuencia y posicion (+29).
- En comparacion por fragmento (top 5) frente a Codex: 58 empates, Mia gana en 21 y Codex en 25.
- Rendimiento: 3,57 fragmentos por segundo en una RTX 3080 de 20 GiB, 138.296 caracteres en 84,12 s en 300 fragmentos; pico de VRAM de 11,32 GiB; mediana de 0,43 s por fragmento tras el calentamiento.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el propio autor reporta 11,32 GiB de pico de VRAM en BF16 para el flujo completo de extraccion y ordenacion sobre fragmentos de hasta 500 caracteres.
- GPU recomendadas: NVIDIA con soporte BF16. La RTX 3080 (20 GiB) es la referencia medida por el autor. No se publican resultados en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, con al menos ~12 GiB de VRAM libres para el pipeline completo; en tarjetas con menos memoria no se documenta una alternativa cuantizada.
- Despliegue: los scripts incluidos (`python mia2_keyphrase.py examples.jsonl predictions.jsonl`) con `transformers` 5.17.0, Python 3.13, PyTorch 2.14.0 y CUDA 13.0. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,57 fragmentos/s en RTX 3080 (300 fragmentos), mediana de 0,43 s por fragmento tras calentamiento; el calculo excluye la carga del modelo, la cola y la red.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Mia Keyphrase 2.0 (`leafiy/mia2-keyphrase-2b`) | 2,21 B | no disponible | Extraccion de frases clave en chino; pipeline de candidatos + ordenacion | Apache 2.0 | Hugging Face y ModelScope |
| Codex (extractor directo, como referencia del autor) | no disponible | no disponible | Extraccion directa de frases clave con LLM general | no disponible | no aplica como modelo comparable |
| Qwen/Qwen3.5-2B (modelo base) | no disponible en la informacion | no disponible | Modelo general text-generation | no disponible en la informacion | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos especializados de extraccion de frases clave en chino. El unico punto de comparacion cuantitativo disponible es el sistema Codex usado por el autor como referencia, con coberturas ligeramente superiores (+1,53 puntos en top 5 y +3,07 en top 3) pero sin documentacion publica sobre su configuracion ni su coste.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan evaluaciones de sesgo; el modelo esta entrenado sobre un corpus chino de 300-3.704 fragmentos, con lo que la cobertura de generos y dominios es limitada.
- Riesgo de alucinacion: la extraccion es literal (copia fragmentos del texto), lo que reduce el riesgo de invencion de terminos, pero la seleccion de frases clave puede omitir conceptos importantes o elegir candidatos irrelevantes dependiendo del dominio.
- Contexto y longitud: el script incluido esta disenado para fragmentos de hasta 500 caracteres; no se documenta comportamiento fuera de ese limite. La longitud maxima de contexto del modelo base no se especifica.
- Idioma: unicamente chino. No hay soporte documentado de otros idiomas.
- Comportamiento no determinista: la model card advierte de que la tarjeta grafica y el tamano de lote afectan al muestreo, por lo que los resultados pueden variar entre entornos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse antes de produccion.
- Rendimiento: el modelo queda ligeramente por debajo de Codex en las metricas del autor (83,89 % vs 85,42 % en top 5); es una alternativa local y reproducible, no una mejora sobre sistemas de referencia mas potentes.
- Entrenamiento: el autor describe 3.704 fragmentos de entrenamiento y 200 de ajuste de ordenacion; no publica composicion del dataset, licencias de los datos ni detalles de filtrado.

## Enlaces

- Hugging Face: https://huggingface.co/leafiy/mia2-keyphrase-2b
- ModelScope: https://modelscope.cn/models/leafiy2/mia2-keyphrase-2b
- Repositorio en Hugging Face (script de inferencia `mia2_keyphrase.py`): https://huggingface.co/leafiy/mia2-keyphrase-2b/blob/main/mia2_keyphrase.py
- Ejemplos (`examples.jsonl`): https://huggingface.co/leafiy/mia2-keyphrase-2b/blob/main/examples.jsonl
- Salidas de ejemplo (`example_outputs.jsonl`): https://huggingface.co/leafiy/mia2-keyphrase-2b/blob/main/example_outputs.jsonl
- Puntuaciones por fragmento (`scores.jsonl`): https://huggingface.co/leafiy/mia2-keyphrase-2b/blob/main/scores.jsonl
- Metricas agregadas (`metrics.json`): https://huggingface.co/leafiy/mia2-keyphrase-2b/blob/main/metrics.json
- Parametros de decodificacion (`decoding.json`): https://huggingface.co/leafiy/mia2-keyphrase-2b/blob/main/decoding.json
- Sumas de verificacion (`SHA256SUMS`): https://huggingface.co/leafiy/mia2-keyphrase-2b/blob/main/SHA256SUMS
- Script de resumen (`summarize.py`): https://huggingface.co/leafiy/mia2-keyphrase-2b/blob/main/summarize.py
- Licencia (`LICENSE`): https://huggingface.co/leafiy/mia2-keyphrase-2b/blob/main/LICENSE.txt
