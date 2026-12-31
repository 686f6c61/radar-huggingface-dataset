# codexofc/kept-embedding-v1

## Resumen

kept-embedding-v1 es un modelo de recuperación (retrieval) de tipo sparse encoder, desarrollado por codexofc (Arthur Michon), diseñado para buscar en notas técnicas de desarrolladores, runbooks y registros de decisiones. Es un fine-tuning de hotchpotch/bekko-embedding-v1-a25m (un modelo de unos 25 millones de parámetros) con una salida dispersa destilada de opensearch-project/opensearch-neural-sparse-encoding-asym-multilingual-v1, lo que le permite combinar una representación densa de 384 dimensiones con una representación dispersa de términos ponderados.

El modelo resuelve el problema concreto de recuperar notas cortas de un código base, plagadas de rutas y mensajes de error, donde decenas de notas pueden referirse al mismo módulo, e incluso cuando la pregunta se formula en francés y la nota está en inglés. Está pensado para ejecutarse en la CPU de un portátil (cuantizado en int8, 122 MB de pesos) y alimenta al proyecto kept, una memoria local para agentes de programación.

Su relevancia actual radica en que demuestra que un modelo de recuperación muy pequeño, con dos vectores (denso y disperso) y sin prefijos especiales, supera a combinaciones de modelos multilingües de 278 millones de parámetros con BM25 y con reranker en un benchmark interno de 2.550 preguntas, aunque el autor advierte de que los proyectos evaluados son ficticios y hay que leer la diferencia entre filas más que los valores absolutos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de codificación (encoder) con salida doble: vector denso y vector disperso; no disponible el detalle exacto de capas ni de atención |
| Parámetros totales | No disponible de forma explícita; el modelo base (bekko-embedding-v1-a25m) tiene unos 25 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado explícito en el tokenizador) |
| Tipos de cuantización | int8 (pesos de 122 MB); formato ONNX |
| Idiomas soportados | Inglés y francés de forma oficial; el autor indica que otros idiomas funcionan en cierta medida pero no eran objetivo |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dos grafos: `notes.onnx` y `questions.onnx`), más `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un encoder de tipo transformer orientado a feature extraction con dos cabezas de salida: una densa de 384 dimensiones y una dispersa con términos ponderados (neural sparse encoding). Además, mantiene dos grafos ONNX separados, uno para notas y otro para preguntas, lo que permite una codificación asimétrica (la consulta se codifica con `questions.onnx` y el documento con `notes.onnx`), en línea con el modelo OpenSearch del que se destila la parte dispersa. En inferencia, los scores denso y disperso se suman, con una ponderación del 0,5 para el disperso normalizado y los términos exactos contando también un poco.

El fine-tuning parte de hotchpotch/bekko-embedding-v1-a25m (licencia MIT) y la salida dispersa se destila desde opensearch-project/opensearch-neural-sparse-encoding-asym-multilingual-v1 (licencia Apache 2.0). Los datos de entrenamiento combinan notas sintéticas de desarrollador con texto web y de GitHub de licencia abierta, citándose HuggingFaceFW/fineweb, HuggingFaceFW/fineweb-2 y common-pile/github_archive. El autor afirma explícitamente que no se utilizaron datos privados ni de usuarios. No se indican el número de tokens entrenados ni si hubo RLHF o DPO.

## Capacidades

- Recuperación de notas, runbooks y registros de decisiones cortos, en inglés y francés.
- Búsqueda cross-lingüe (pregunta en francés, nota en inglés) según el propio autor.
- Representación dual: vector denso de 384 dimensiones más vector disperso de términos ponderados, combinables en una única puntuación.
- Codificación asimétrica de consulta y documento, con grafos ONNX separados.
- Ejecución en CPU de portátil con ONNX Runtime, sin necesidad de GPU.
- No requiere prefijos especiales en la entrada; los textos se truncan a 512 tokens.
- Recomendación del autor: iniciar cada pasaje con el título de la nota y un resumen de una línea.

## Casos de uso

- Memoria local para agentes de programación: el propio proyecto kept lo usa para que un agente recupere notas de un código base antes de planificar. Es adecuado porque el modelo está destilado y entrenado exactamente sobre ese tipo de documento corto, y las preguntas pueden venir en francés mientras las notas están en inglés.
- Búsqueda en runbooks y documentación operativa: con 512 tokens de contexto y codificación asimétrica, cada entrada de runbook cabe entera y se recupera con precisión dentro de bases de 400 a 500 notas por proyecto, el tamaño evaluado.
- Recuperación en registros de decisiones arquitectónicas (ADR): al combinar términos dispersos con densos, los dominios dominados por identificadores y nombres de módulo aparecen en el vector disperso y evitan falsos positivos de similitud semántica.
- Asistente de troubleshooting en CI/CD: dada una descripción de un fallo o un fragmento de mensaje de error, el modelo devuelve la nota con el remedio procedente; al correr en CPU con 6 ms por consulta y 46 ms por nota de 200 tokens en M1 Pro, puede integrarse en pipelines o herramientas de línea de comandos sin GPU.
- Búsqueda local en portátil o entorno de escritorio: 122 MB en int8 permiten empaquetar el índice con la aplicación, sin servicios externos ni envío de notas a la nube.
- Base de conocimiento reducida multilingüe (inglés/francés) para equipos pequeños: con ~420 notas por proyecto, el modelo ofrece 81,6 % de acierto en primera posición y 98,3 % en top-10 en el benchmark interno del autor.

## Benchmarks y rendimiento

Resultados sobre un benchmark interno de 2.550 preguntas sobre dos proyectos ficticios, con una nota esperada entre unas 420 por proyecto; ninguno de los proyectos se utilizó para entrenar ni para elegir el modelo.

| Búsqueda | Primera posición | Top 5 | Top 10 |
|---|---|---|---|
| granite-embedding-278m-multilingual + BM25 | 70,7 % | 91,0 % | 94,6 % |
| Lo anterior + reranker hs-rerank-1 | 73,6 % | 92,2 % | 94,6 % |
| kept-embedding-v1 | 81,6 % | 96,4 % | 98,3 % |

El margen de error en la primera columna es de aproximadamente 1,7 puntos. El autor advierte de que los proyectos son ficticios y recomienda mirar la diferencia entre filas más que los valores absolutos.

Latencia medida en Apple M1 Pro con 4 hilos: ~6 ms por pregunta y ~46 ms por nota de 200 tokens.

## Requisitos de hardware

- Inferencia en CPU: apto para CPU de portátil; el autor lo probó en un Apple M1 Pro con 4 hilos (~6 ms por pregunta, ~46 ms por nota de 200 tokens).
- VRAM estimada: no aplica en CPU; en GPU, los pesos son 122 MB en int8, por lo que 1–2 GB de VRAM bastarían para cargar los dos grafos y el tokenizador, aunque no se han publicado mediciones en GPU.
- GPU recomendadas: no hay recomendación oficial; el modelo está optimizado para CPU con ONNX Runtime. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) con ONNX Runtime podría ejecutarlo, pero no se han aportado cifras.
- Cabe en cualquier consumer GPU: sí, por tamaño de pesos.
- Opciones de despliegue: ONNX Runtime (vía Python o C++) con `notes.onnx` y `questions.onnx`, tokenizador `tokenizers`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible (solo latencias por elemento citadas arriba).

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Rendimiento interno (primera / top-10) | Observaciones |
|---|---|---|---|---|---|
| kept-embedding-v1 | ~25 M (base) | ONNX int8 (122 MB) | Apache 2.0 | 81,6 % / 98,3 % | Denso + disperso, CPU |
| granite-embedding-278m-multilingual + BM25 | 278 M (granite) + BM25 | embeddings densos + índice BM25 | no disponible en la información | 70,7 % / 94,6 % | Necesita índice BM25 adicional |
| granite-embedding-278m-multilingual + BM25 + hs-rerank-1 | 278 M + reranker | pipeline con reranker | no disponible en la información | 73,6 % / 94,6 % | Tres componentes en la cadena |
| hotchpotch/bekko-embedding-v1-a25m | ~25 M | transformer encoder | MIT | no disponible | Modelo base del fine-tuning |
| opensearch-neural-sparse-encoding-asym-multilingual-v1 | no disponible | neural sparse | Apache 2.0 | no disponible | Modelo del que se destila la salida dispersa |

La comparativa de rendimiento se limita al benchmark propio del autor sobre proyectos ficticios; no se han publicado comparaciones en benchmarks estándar de retrieval (BEIR, MTEB, etc.).

## Limitaciones y advertencias

- Idiomas: fuera de inglés y francés el rendimiento es irregular y no era objetivo declarado; el propio autor recomienda un modelo generalista para uso fuera de ese ámbito.
- Dominios no evaluados: no se ha evaluado sobre código fuente, documentos largos ni textos legales o médicos.
- Contexto truncado a 512 tokens: las notas largas se recortan, lo que puede cortar información relevante.
- El score ordena notas pero no indica si alguna responde realmente a la pregunta; para umbrales de confianza haría falta una lógica adicional.
- Evaluación sesgada: el benchmark procede de dos proyectos ficticios creados por el autor, con un solo evaluador; los valores absolutos no son extrapolables a datos reales aunque la comparación interna con línea base sí es útil.
- Sesgos: no se documenta ningún análisis de sesgos; los datos proceden de web abierta (FineWeb, FineWeb-2) y de GitHub (common-pile/github_archive), por lo que hereda sus sesgos para ese tipo de contenido.
- Riesgo de alucinación: no aplica en sentido generativo porque no produce texto; el riesgo relevante es recuperar notas irrelevantes o duplicadas.
- Licencia Apache 2.0 con avisos: el autor pide citar `NOTICE` con las atribuciones a bekko (MIT) y a OpenSearch (Apache 2.0); es necesario revisar las obligaciones de atribución antes de redistribuir el modelo.
- El modelo base es un proyecto de segundo nivel y no se han documentado pruebas de estabilidad en producción, además del número reducido de descargas y el proyecto tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codexofc/kept-embedding-v1
- Repositorio del proyecto kept: https://github.com/codexofc/kept
- Modelo base (bekko): https://huggingface.co/hotchpotch/bekko-embedding-v1-a25m
- Modelo de referencia para la salida dispersa: https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-asym-multilingual-v1
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset common-pile/github_archive: https://huggingface.co/datasets/common-pile/github_archive
- Cita del autor: @misc{kept-embedding-v1, author = {Michon, Arthur}, title = {kept-embedding-v1: a small search model for developer notes}, year = {2027}, url = {https://huggingface.co/codexofc/kept-embedding-v1}}
