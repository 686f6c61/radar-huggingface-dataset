# Milfurion/pony-long-bm25

## Resumen

Pony Long BM25 es un sistema de recuperación de información (retriever) orientado a documentación de programación, publicado por el usuario Milfurion en Hugging Face bajo el pipeline `text-ranking`. No es un modelo neuronal con pesos entrenados: se trata de una implementación léxica basada en BM25 con una heurística adicional de emparejamiento de firmas de funciones, pensada para ejecutarse en CPU sin descargar pesos ni requerir GPU.

Su relevancia radica en que demuestra una mejora medible sobre una línea base puramente léxica en la tarea BRIGHT Pony Long: al emparejar tipos capitalizados de las firmas de funciones con los títulos de las páginas de documentación, la tasa de aciertos en primera posición pasa de 25 a 39 sobre 112 consultas, y Recall@1 sube de 0,03671 a 0,05085. El proyecto está especializado en el lenguaje Pony y en inglés, y su implementación cabe en un único archivo `retriever.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recuperador léxico BM25 (k1 = 1,2; b = 0,75) con emparejamiento heurístico de firmas de funciones mediante expresiones regulares |
| Parametros totales | No aplica (no es un modelo neuronal; sin pesos entrenados) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo generativo; indexa documentos completos) |
| Tipos de cuantizacion | No aplica (índice disperso construido en tiempo de ejecución) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | No aplica (código Python; índice construido a partir de los documentos suministrados) |

## Arquitectura y entrenamiento

El sistema no entrena ningún modelo. Construye un índice disperso a partir de los documentos proporcionados por el usuario en el momento de la indexación, usando BM25 sobre identificadores en minúsculas y pares de palabras adyacentes (bigramas), con ponderación logarítmica de la frecuencia de términos en la consulta.

Sobre esa base léxica añade una segunda señal: detecta declaraciones de funciones, constructores y comportamientos al estilo de Pony en la consulta, extrae los nombres de tipo capitalizados (ignorando argumentos genéricos y el signo de párrafo final de los encabezados) y los compara con el título o la primera línea de cada documento. El emparejamiento otorga una bonificación proporcional a la mejor puntuación léxica: un tipo anotado directamente en un argumento aporta peso 1, un tipo interno 0,5, y los tipos de retorno reciben el 40 % del peso correspondiente, con un tope combinado de 1 por nombre. Los identificadores de documento solo se usan para desempatar.

## Capacidades

- Recuperación y ranking de documentos de documentación de programación (pipeline `text-ranking`).
- Búsqueda léxica BM25 sobre texto y títulos, con bigramas y ponderación logarítmica de la frecuencia de términos.
- Emparejamiento de firmas de funciones Pony con encabezados de páginas de API.
- Ejecución íntegra en CPU, sin GPU, sin acceso a red y sin descarga de pesos.
- Indexación dinámica de documentos aportados por el usuario (cada documento con ID único, texto y título opcional).
- Modo línea base léxica pura mediante `Retriever(signatures=False)`.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Búsqueda en documentación de la biblioteca estándar de Pony: indexar las páginas de `stdlib.ponylang.io` y resolver consultas que incluyan una firma de función para localizar la página de API correspondiente, aprovechando el emparejamiento de tipos con encabezados.
- Asistente de autocompletado en editores: dado un fragmento de código con una llamada a función, recuperar el documento de referencia más relevante en CPU y sin latencia de red, útil en entornos sin GPU.
- Indexación local de repositorios pequeños: construir el índice en memoria a partir de archivos Markdown o docstrings y consultarlo en herramientas de línea de comandos.
- Evaluación reproducible de recuperadores: servir como línea base léxica en experimentos con MTEB/BRIGHT, ya que incluye scripts de reproducción y verificación (`run_mteb.py`, `verify.py`).
- Filtrado previo en pipelines RAG: actuar como primera etapa de recuperación barata en CPU antes de un reordenador neuronal, reduciendo el número de candidatos a puntuar.
- Búsqueda en documentación técnica de un lenguaje concreto en entornos aislados (air-gapped), donde no se permite descargar modelos ni acceder a la red.
- Análisis de consultas con firmas de tipo: detectar qué tipos aparecen en una consulta de código para priorizar páginas de API en un motor de búsqueda interno.

## Benchmarks y rendimiento

Resultados locales autodeclarados con MTEB 2.10.12 sobre la tarea completa `BrightPonyLongRetrieval` (subset por defecto, split long, 577 documentos candidatos, 112 consultas):

| Metodo | Recall@1 | Hit rate@1 | nDCG@10 | Recall@10 |
|---|---:|---:|---:|---:|
| BM25 con bigramas (línea base) | 0,03671 | 0,22321 | 0,20901 | 0,23235 |
| BM25 con emparejamiento de firmas | 0,05085 | 0,34821 | 0,22723 | 0,23134 |

El autor indica que la puntuación principal oficial de MTEB es 0,05085 de Recall@1, mostrada como 5,085 en el Hub. El Recall@10 disminuye ligeramente con el emparejamiento de firmas. No se reclama verificación independiente en el Hub.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier máquina con Python 3.12; el entorno de evaluación fue macOS arm64 con Python 3.12.13.
- Despliegue: uso directo como módulo Python (`from retriever import Retriever`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de pesos.
- Latencia y throughput: no disponibles; el coste depende del tamaño del corpus indexado y del número de consultas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en BrightPonyLongRetrieval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pony Long BM25 | Recuperador léxico BM25 + heurística | No aplica | No disponible | Recall@1 0,05085 | No disponible | Hugging Face (Milfurion/pony-long-bm25) |
| BM25 con bigramas (línea base del propio autor) | Recuperador léxico BM25 | No aplica | No disponible | Recall@1 0,03671 | No disponible | Incluido en el repositorio |
| Recuperadores neuronales de MTEB/BRIGHT | Modelos de embeddings | No disponible | No disponible | No disponible en la información proporcionada | No disponible | No disponible |

No se dispone de datos de otros recuperadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Evaluación no ciega: el benchmark BRIGHT Pony Long estuvo visible durante el desarrollo del método, por lo que los resultados pueden estar sobreajustados a esa tarea.
- Tarea pequeña: 577 documentos candidatos y 112 consultas; los resultados podrían no transferirse a otros lenguajes o corpus.
- El analizador de firmas usa expresiones regulares y puede fallar con firmas multilínea, tipos de función anidados y encabezados no convencionales.
- Especializado en Pony e inglés; no hay evidencia de funcionamiento en otros lenguajes o dominios.
- No es un modelo generativo: no responde preguntas ni genera texto, solo ordena documentos.
- Licencia no disponible; conviene aclararla antes de cualquier uso comercial o redistribución.
- Las puntuaciones solo son comparables dentro de una misma consulta.
- El índice se construye en memoria a partir de los documentos; no se documenta persistencia ni escalado a corpus grandes.
- Sin verificación independiente en el Hub: los resultados son autodeclarados.

## Enlaces

- Hugging Face: https://huggingface.co/Milfurion/pony-long-bm25
- Dataset BRIGHT en MTEB: https://huggingface.co/datasets/mteb/BRIGHT?leaderboard_task_id=BrightPonyLongRetrieval#leaderboard
- Revisión fijada de BRIGHT: https://huggingface.co/datasets/mteb/BRIGHT/tree/c26703e6600d97c579ee2985f16cf307db13ed85
- MTEB 2.10.12 (tarea BRIGHT): https://github.com/embeddings-benchmark/mteb/blob/2.10.12/mteb/tasks/retrieval/eng/bright_v1_1_retrieval.py
- Paper BRIGHT (Su et al., ICLR 2025): https://openreview.net/forum?id=ykuc5q381b
- Proyecto BRIGHT: https://brightbenchmark.github.io/
- Paper MTEB (Muennighoff et al., EACL 2023): https://aclanthology.org/2023.eacl-main.148/
- Repositorio MTEB: https://github.com/embeddings-benchmark/mteb
- Lenguaje Pony: https://www.ponylang.io/
- Documentación de la biblioteca estándar de Pony: https://stdlib.ponylang.io/
