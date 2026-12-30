# jwieting/paraphrase-at-scale-fr

## Resumen

`jwieting/paraphrase-at-scale-fr` es un codificador de frases parafrástico para francés publicado por John Wieting (autor principal del artículo *Paraphrastic Representations at Scale*, arXiv:2104.15114) y distribuido en el Hub con la librería `sentence-transformers`. Su objetivo es mapear frases con significado equivalente a vectores cercanos en un espacio común, de modo que la similitud semántica se reduzca a una búsqueda por coseno. La tarea del pipeline es `sentence-similarity` y el modelo esta etiquetado únicamente para el idioma francés (`fr`).

Su rasgo diferencial es la simplicidad extrema de la arquitectura: una única tabla de embeddings de 1.024 dimensiones sobre vocabulario SentencePiece de 73.224 piezas, seguida de un simple *mean pooling*. No hay capas de transformer ni encoder que ejecutar: el paso hacia delante es una consulta (*lookup*) y una media. Segun la model card, esta formulacion ligera supera a codificadores mucho mas pesados en similitud semantica fuera de dominio y permite codificar miles de frases por segundo en CPU.

El modelo se entreno sobre 6,46 millones de pares bilingues francés-inglés (checkpoint de la epoca 25). El repo tiene un tamano de 0,3 GB, acumula 0 descargas y 0 likes en el momento de la consulta, y se publica bajo licencia BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Media de embeddings de palabras (tabla SentencePiece + mean pooling); sin encoder transformer |
| Parametros totales | No disponible en la informacion proporcionada; el estado completo es el tensor `embedding.weight` de 73.224 x 1.024 (unos 75 M de valores) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el pooling es sobre el conjunto de tokens supervivientes de la frase; no se documenta limite) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Francés (`fr`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | No disponible de forma explicita; el repo se distribuye para `sentence-transformers` con el tokenizador SentencePiece en el propio repositorio |

## Arquitectura y entrenamiento

La arquitectura es deliberadamente trivial, segun la model card: una tabla de embeddings de palabras entrenada sobre piezas SentencePiece (73.224 entradas) con dimensionalidad 1.024 y *mean pooling* sobre las piezas supervivientes. No hay capas de atencion ni encoder: el modelo carga un unico tensor, `embedding.weight`. El tokenizador es SentencePiece con *lowercasing* aplicado antes y despues de la tokenizacion, y la tokenizacion de Moses esta desactivada (`args.tokenize=0`).

El entrenamiento emplea 6,46 millones de pares bilingues francés-inglés y el checkpoint liberado corresponde a la epoca 25. La regla de preprocesado critica es el tratamiento de fuera de vocabulario: las piezas desconocidas se descartan por completo (`zero_unk=1`), de modo que no contribuyen ni vector ni denominador en la media; si el resultado queda vacio se recurre a la fila unica `UUUNKKK`. El vocabulario entregado es un superconjunto del de SentencePiece (73.224 filas frente a 50.000 piezas), por lo que muchas filas son inalcanzables con el tokenizador distribuido y se mantienen por fidelidad de bytes con la release original.

El repositorio empaqueta `paraphrase_sp.py` (un archivo de unas cien lineas, con `sentencepiece` como unica dependencia) y exige `trust_remote_code=True` para cargarse. La card reporta que el repo se reconstruyo desde el checkpoint original y coincide exactamente con el encoder original en 2.009 frases reales: desviacion absoluta maxima y media de 0,000e+00 y coseno minimo por vector de 1,000000000000.

## Capacidades

- Codificacion de frases en vectores densos de 1.024 dimensiones para similitud semantica y recuperacion de parafrases.
- Deteccion de equivalencia de significado entre frases en francés, puntuando por coseno.
- Bilinguismo en el entrenamiento: el modelo se entreno con pares francés-inglés, aunque el pipeline y la etiqueta de idioma son de francés.
- Inferencia muy rapida en CPU (miles de frases por segundo segun la card), al consistir solo en consulta de embeddings y media.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision ni audio.
- No dispone de modo de razonamiento (*thinking*) ni etiquetas think.

## Casos de uso

- Recuperacion de parafrases en corpus franceses: dado un conjunto de frases, generar embeddings y recuperar por coseno los vecinos mas cercanos; la simplicidad del modelo lo hace viable para indexar millones de frases con memoria limitada.
- Deduplicacion de contenido: identificar documentos o preguntas duplicadas en un archivo francés agrupando embeddings con un umbral de similitud, util cuando el sesgo de similitud semantica importa mas que la precision en tareas de generacion.
- Clustering de opiniones o encuestas en frances: agrupar respuestas abiertas por significado usando distancias coseno sobre vectores de 1.024 dimensiones, sin necesidad de GPUs.
- Similitud en busqueda semantica de bajo coste: servicio de busqueda sobre frases francesas cortas con inferencia puramente en CPU y latencia baja, indicada cuando no se dispone de aceleradores.
- Filtrado de pares de traduccion o pares de entrenamiento: puntuar la equivalencia semantica entre frases francesas (y potencialmente con contrapartes inglesas) para limpiar datasets.
- Sistemas de recomendacion de contenido textual: calcular la similitud entre descripciones o titulares franceses y las preferencias del usuario mediante vectores precalulados.
- Modulo de features de bajo coste en pipelines de NLP: servir embeddings por lotes en entornos sin GPU, aprovechando que el repo solo requiere `sentencepiece` y la libreria `sentence-transformers`.

## Benchmarks y rendimiento

| Benchmark | Paper | Este artefacto | Diferencia |
|---|---|---|---|
| Tatoeba (tasa de error ×100) | 5,4 | 5,30 | -0,10 |

La cifra de Tatoeba es la media de las dos direcciones de recuperacion, medida sobre 1.000 pares de frases en los datos v1 de Artetxe y Schwenk y encodificada a traves del repositorio empaquetado, no del codigo original. La card indica que Tatoeba esta genuinamente apartado del entrenamiento y que SemEval 2017 no tiene pista para este idioma, por lo que Tatoeba es el unico numero publicado comparable; la coincidencia es de 0,1, que a 1.000 pares de frases equivale a una o dos frases sobre 2.000 decisiones de recuperacion. No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: la model card afirma que el modelo codifica miles de frases por segundo en CPU; el unico tensor es de unos 75 M de valores float, en el orden de cientos de MB.
- GPU: no es necesaria; el modelo no requiere un acelerador para sus casos de uso. No se dispone de datos especificos sobre A100, H100 u otras.
- VRAM estimada: no disponible de forma explicita; el tamano del repo es de 0,3 GB y los pesos cargados caben con holgura en cualquier GPU consumer, aunque su uso natural es CPU.
- Despliegue: integrable mediante `sentence-transformers` con `trust_remote_code=True`; el codigo cargado es `paraphrase_sp.py` y la unica dependencia adicional es `sentencepiece`. No se documentan opciones de despliegue con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: miles de frases por segundo en CPU segun la card; no se proporcionan mediciones de latencia concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark Tatoeba (error ×100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jwieting/paraphrase-at-scale-fr` | ~75 M valores en una tabla de 73.224 x 1.024 | No disponible | 5,30 (este artefacto) | BSD-3-Clause | Hub de Hugging Face |
| Codificadores cruzados y embedding de referencia para similitud semantica (tipos Artetxe y Schwenk) | No disponible en la informacion proporcionada | No disponible | Comparados en el paper, sin cifra detallada en la informacion | No disponible en la informacion | No disponible |
| Otros modelos `sentence-transformers` para frances | No disponible en la informacion proporcionada | No disponible | No disponible | Variable segun modelo | Hub de Hugging Face |

No se ha proporcionado informacion suficiente para comparar con alternativas concretas de forma numerica; la unica comparacion documentada es contra el propio paper y los trabajos citados en el mismo.

## Limitaciones y advertencias

- Al ser una media de embeddings de palabras, el modelo no modela orden de palabras ni sintaxis: frases con las mismas palabras y significados distintos pueden quedar cerca.
- Riesgo de falsos positivos en similitud semantica por la naturaleza bolsa de palabras de la representacion; la card no reporta analisis de sesgos.
- La regla de descartar fuera de vocabulario cambia la funcion respecto a implementaciones habituales que mapean a un vector `unk`; replicar el preprocesado exacto es imprescindible para obtener los resultados publicados.
- El vocabulario tiene 73.224 filas frente a 50.000 piezas de SentencePiece: muchas filas son inalcanzables con el tokenizador distribuido.
- Solo soporta frances; no se documenta multilingue.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio (`paraphrase_sp.py`) al cargar el modelo.
- La descarga principal original (`phontron.com/data/paraphrase-at-scale.zip`) devolvia una pagina de error HTML y el Internet Archive no la capturo; los pesos se reconstruyeron de una copia local del archivo del 2021-05-12.
- No se documentan resultados de benchmarks adicionales ni evaluaciones de sesgo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jwieting/paraphrase-at-scale-fr
- Paper: *Paraphrastic Representations at Scale* — https://arxiv.org/abs/2104.15114
- Codigo de entrenamiento: https://github.com/jwieting/paraphrastic-representations-at-scale
- Cita: Wieting, Gimpel, Neubig y Berg-Kirkpatrick, "Paraphrastic Representations at Scale", EMNLP: System Demonstrations, 2022.
