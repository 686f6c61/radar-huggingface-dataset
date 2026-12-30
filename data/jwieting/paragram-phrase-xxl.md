# jwieting/paragram-phrase-xxl

## Resumen

Paragram-Phrase XXL es un modelo de embeddings de frases y oraciones desarrollado por John Wieting, publicado junto al articulo *Towards Universal Paraphrastic Sentence Embeddings* (ICLR 2016, oral). Su arquitectura es deliberadamente simple: una capa `WordEmbeddings` de 300 dimensiones seguida de un pooling de media sobre los tokens de la frase. El modelo se entrena para que las parafrasis queden proximas en el espacio vectorial, de modo que la similitud coseno entre embeddings aproxima la similitud semantica.

Su relevancia tecnica radica en el resultado central del articulo: la media de vectores de palabra, entrenada de la forma adecuada sobre datos de parafrasis a gran escala, supera a arquitecturas basadas en LSTM en tareas de similitud semantica fuera de dominio. El modelo se entrena sobre la seccion de frases completa de PPDB XXL (9.123.575 pares unicos de frases durante 10 epocas), inicializado desde los embeddings PARAGRAM-SL999, con un vocabulario de 57.403 tipos de palabra.

El artefacto publicado contiene unicamente la variante de media de palabras; las arquitecturas de proyeccion, DAN, RNN, iRNN y LSTM descritas en el articulo se publicaron solo como codigo de entrenamiento. El modelo es compatible con la libreria `sentence-transformers` y esta pensado para benchmarks de similitud semantica y recuperacion de parafrasis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Media de vectores de palabra (`WordEmbeddings` + pooling de media) |
| Parametros totales | 57.403 tipos de palabra x 300 dimensiones (17,22 M de parametros en la matriz de embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el pooling de media no tiene ventana fija; depende de la longitud de la frase de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (compatible con sentence-transformers) |

Tamano del repositorio: 0,2 GB. Dimension del embedding de salida: 300.

## Arquitectura y entrenamiento

La arquitectura consiste en una tabla de embeddings de palabras de 57.403 entradas y 300 dimensiones, inicializada desde PARAGRAM-SL999, seguida de un pooling de media enmascarado (suma enmascarada dividida por el numero de tokens reales). No hay capas recurrentes, atencionales ni transformer: cada frase se representa como el promedio de los vectores de sus tokens, incluido un vector dedicado `UUUNKKK` para tokens fuera de vocabulario.

El entrenamiento parte de los datos de PPDB XXL: 10 epocas sobre 9.123.575 pares unicos de frases de la seccion de frases. Los hiperparametros se seleccionaron primero en PPDB XL (3.033.753 pares, tambien 10 epocas) y el modelo final se entreno en XXL. La funcion objetivo es una perdida basada en margen sobre la similitud coseno: un par de parafrasis debe ser mas similar entre si que cualquiera de sus miembros respecto a un ejemplo negativo, con un margen delta. Los negativos se extraen del mini-batch actual, con muestreo MAX en el que el negativo es el candidato mas similar.

El preprocesado de entrenamiento es parte integral del modelo y no esta especificado en el articulo: conversion a minusculas dos veces, tokenizacion PTB de CoreNLP 3.4.1 realizada offline, separacion de puntuacion en tokens propios, eliminacion global de `#` en tokens de mas de un caracter, y mapeo de tokens OOV al vector `UUUNKKK` en lugar de descartarlos. El pipeline de `sentence-transformers` no reproduce estas reglas por defecto, por lo que el autor documenta funciones de preparacion (`prepare()`, `ptb_tokenize_approx()`) para reproducir los numeros del articulo.

## Capacidades

- Generacion de embeddings de frases y oraciones de 300 dimensiones aptos para similitud coseno.
- Similitud semantica y similitud de frases (pipeline `sentence-similarity`).
- Deteccion y recuperacion de parafrasis.
- Representacion de frases cortas y medianas mediante media de vectores de palabra.
- Compatibilidad con la libreria `sentence-transformers` y con cualquier benchmark que acepte el formato de `average_word_embeddings_glove.6B.300d`.
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en catalogo corto: el modelo genera embeddings de 300 dimensiones para consultas y documentos; la similitud coseno ordena resultados sin necesidad de GPU, adecuado para colecciones de decenas de miles de frases en ingles.
- Deduplicacion de textos: comparar frases o titulos mediante similitud coseno para eliminar duplicados y casi duplicados en corpus de entrenamiento o bases de conocimiento.
- Recuperacion de parafrasis para aumento de datos: localizar frases similares dentro de un corpus para construir pares de entrenamiento o validar consistencia de etiquetas.
- Clasificacion de textos por similitud a prototipos: representar cada clase con una frase prototipo y asignar la clase de mayor similitud coseno; coste de inferencia muy bajo por ser una media de vectores.
- Clustering de opiniones o tickets: agrupar frases por similitud semantica para descubrir temas recurrentes en resenas o solicitudes de soporte.
- Sistemas de recomendacion basados en contenido: vectorizar descripciones de articulos y calcular vecinos mas cercanos para sugerir items relacionados.
- Linea base reproducible en investigacion: evaluar metodos de embeddings de frases contra un modelo de media de palabras conocido y bien documentado, con reglas de preprocesado explicitas.
- Filtrado de baja latencia en pipelines de recuperacion: primera etapa de recuperacion en CPU antes de un reranker mas costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el resultado cualitativo del articulo de que la media de vectores de palabra supera a LSTMs en similitud semantica fuera de dominio, pero no incluye cifras numericas por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (57.403 x 300 x 4 bytes, aproximadamente 69 MB de pesos, mas el vocabulario y el tokenizador); el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: no requiere GPU; ejecuta en CPU sin problemas. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU; tambien en contenedores con memoria muy limitada.
- Opciones de despliegue: `sentence-transformers` (via `SentenceTransformer`), exportacion a ONNX y ejecucion con `optimum` o `onnxruntime`, y uso directo de la matriz de embeddings con NumPy si se reimplementa el pooling. No hay soporte documentado para vLLM, llama.cpp u Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por la naturaleza del calculo (una suma y una division por token), el coste es proporcional al numero de tokens de la frase y no al numero de parametros.

## Comparativa con modelos similares

| Modelo | Arquitectura | Dimension | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| jwieting/paragram-phrase-xxl | Media de vectores de palabra | 300 | No disponible | BSD-3-Clause | Entrenado en PPDB XXL; requiere preprocesado especifico |
| sentence-transformers/average_word_embeddings_glove.6B.300d | Media de vectores de palabra | 300 | No disponible | No disponible en la informacion proporcionada | Mismo formato de arquitectura; el autor indica que son intercambiables en `sentence-transformers` |
| PARAGRAM-SL999 | Media de vectores de palabra | 300 | No disponible | No disponible en la informacion proporcionada | Inicializacion de paragram-phrase-xxl; referencia del propio autor |

No se dispone en la informacion proporcionada de cifras de rendimiento comparadas entre estos modelos ni de otros alternativas de la misma categoria.

## Limitaciones y advertencias

- El pipeline estandar de `sentence-transformers` descarta tokens desconocidos, mientras que el modelo original los mapea al vector `UUUNKKK` y los promedia. Omitir `prepare()` cambia la funcion calculada: en el peor caso medido por el autor, la similitud coseno con el vector correcto baja a 0,171.
- El tokenizador por defecto de `WordEmbeddings.from_text_file()` aplica una lista de 386 stop words (318 palabras funcionales en ingles mas todos los signos de puntuacion ASCII) que se eliminan silenciosamente; para un modelo que es una media de tokens esto altera el resultado. El artefacto publicado tiene `stop_words` vaciado.
- La tokenizacion de entrenamiento se hizo con CoreNLP 3.4.1 (PTB, `americanize=true`, `strictTreebank3=true`); `ptb_tokenize_approx()` es solo una aproximacion.
- Entrada vacia: la implementacion original produce NaN por division por cero; el paquete devuelve un vector de ceros. Ninguna de las dos salidas es significativa: filtrar cadenas vacias antes de codificar.
- Solo ingles: el vocabulario de 57.403 tipos de palabra y el vector `UUUNKKK` compartido penalizan el rendimiento en otros idiomas.
- Sin capacidad de generacion, razonamiento ni comprension de contexto largo: es un modelo de representacion de frases, no un modelo de lenguaje.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud coseno puede dar puntuaciones altas entre frases con solapamiento lexico y significado distinto.
- No se han publicado mediciones de sesgo en la informacion disponible.
- Licencia BSD-3-Clause: permite uso comercial, modificacion y redistribucion con atribucion y sin aval del autor; revisar los terminos de las fuentes de datos de PPDB para usos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/jwieting/paragram-phrase-xxl
- Articulo: *Towards Universal Paraphrastic Sentence Embeddings* (ICLR 2016, oral), arXiv:1511.08198 (https://arxiv.org/abs/1511.08198)
- Modelo base de inicializacion: PARAGRAM-SL999 (referenciado en la model card, sin URL en la informacion proporcionada)
- Dataset de entrenamiento: PPDB XXL (referenciado en la model card, sin URL en la informacion proporcionada)
- Libreria: sentence-transformers (https://www.sbert.net)
