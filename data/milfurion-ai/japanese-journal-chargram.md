# Milfurion-AI/japanese-journal-chargram

## Resumen

`japanese-journal-chargram` es un recuperador léxico (retriever) publicado por Milfurion-AI en Hugging Face y etiquetado con el pipeline `text-ranking`. Su función es emparejar títulos de artículos de investigación en japonés con sus resúmenes (abstracts) e introducciones. No es un modelo neuronal: es un índice de n-gramas de caracteres (secuencias distintas de dos a cuatro caracteres tras aplicar case folding y eliminar puntuación y espacios) con una puntuación de tipo IDF suavizada.

La relevancia del artefacto es metodológica más que de escala: demuestra que un recuperador puramente léxico, ejecutable en CPU y sin pesos entrenados, obtiene nDCG@10 de 0,94360 y 0,94373 en las tareas MTEB `NLPJournalTitleAbsRetrieval.V2` y `NLPJournalTitleIntroRetrieval.V2` (510 consultas cada una). Es un punto de referencia útil para evaluar si los modelos densos aportan realmente ventaja en corpus científicos japoneses pequeños con alto solapamiento terminológico.

El repositorio no contiene un modelo de lenguaje ni pesos en safetensors o GGUF: contiene código Python (`retriever.py`, `run_mteb.py`), resultados de evaluación y requisitos de entorno. La licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recuperador léxico basado en n-gramas de caracteres (2 a 4 caracteres) con ponderación IDF suavizada; sin red neuronal |
| Parametros totales | 0 (no requiere entrenamiento ni pesos aprendidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo generativo; indexa documentos completos sin ventana de contexto) |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene código Python e índices generados en tiempo de ejecución, no ficheros de pesos) |

## Arquitectura y entrenamiento

El método indexa secuencias distintas de dos a cuatro caracteres extraídas del texto tras normalizar mayúsculas/minúsculas y eliminar puntuación y espacios. La puntuación de una coincidencia entre consulta y documento es el logaritmo del cociente entre el tamaño de corpus suavizado y la frecuencia documental suavizada de la secuencia compartida, una variante de IDF. La implementación de referencia está en `retriever.py` y se ejecuta en CPU.

No hay entrenamiento, ajuste fino, RLHF ni DPO: el modelo no tiene parámetros aprendidos. La evaluación se realizó con MTEB 2.10.12 en ejecuciones locales autoinformadas, sobre revisiones fijadas de los datasets (`7ea085c4...` para `NLPJournalTitleAbsRetrieval.V2` y `39b53c82...` para `NLPJournalTitleIntroRetrieval.V2`). El autor advierte explícitamente de que el benchmark era visible durante el desarrollo e influyó en la selección del método, y de que el ranking usa únicamente texto de consulta y documento, sin etiquetas de relevancia. El entorno de referencia fue macOS arm64 con Python 3.12.

## Capacidades

- Recuperación de información (information retrieval) sobre texto en japonés: emparejamiento de títulos con abstracts e introducciones.
- Ranking de documentos mediante puntuación léxica IDF sobre n-gramas de caracteres de 2 a 4.
- Ejecución en CPU sin GPU y sin descarga de pesos.
- Indexación arbitraria de documentos en memoria mediante la API `Retriever.index()` y búsqueda con `Retriever.search(top_k=...)`.
- Evaluación reproducible con MTEB: el script `run_mteb.py` descarga las revisiones fijadas de los datasets y genera métricas completas, top 10 de documentos recuperados por consulta, exportación MTEB y digest SHA-256 del código del recuperador.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento: no es un modelo generativo.

## Casos de uso

- Búsqueda interna de una revista científica japonesa: indexar títulos y abstracts del archivo histórico y recuperar artículos relevantes a partir de una consulta en japonés, con coste de infraestructura nulo al ejecutarse en CPU.
- Enrutado de manuscritos a revisores: dado el título de un envío nuevo, recuperar los artículos previos más parecidos para asignar revisores con experiencia en la terminología concreta.
- Detección de duplicados y trabajos casi idénticos: comparar títulos de nuevas publicaciones contra el corpus existente mediante solapamiento de n-gramas de caracteres, útil en revistas con alto volumen de envíos.
- Construcción de conjuntos de candidatos para un reranker neuronal: usar este recuperador como primera etapa barata (recall alto sobre terminología compartida) y pasar los top-k a un modelo denso o cross-encoder para el ranking final.
- Línea base en experimentos de recuperación multilingüe: servir de referencia léxica frente a la que medir la ganancia real de embeddings japoneses en corpus científicos pequeños.
- Indexación de documentación técnica o bases de conocimiento en japonés con vocabulario muy específico (manuales, fichas de producto, normativa), donde la coincidencia exacta de términos compuestos es más fiable que la similitud semántica.
- Evaluación reproducible en CI: el script de reproducción con revisiones fijadas de datasets y digest del código permite comprobar que cambios en el recuperador no degradan el nDCG@10.

## Benchmarks y rendimiento

| Tarea y dataset fijado | Consultas | Métrica | Puntuación | Hub ×100 |
|---|---:|---|---:|---:|
| NLPJournalTitleAbsRetrieval.V2 | 510 | nDCG@10 | 0,94360 | 94,360 |
| NLPJournalTitleIntroRetrieval.V2 | 510 | nDCG@10 | 0,94373 | 94,373 |

Datos autoinformados de ejecuciones locales con MTEB 2.10.12. El benchmark era visible durante el desarrollo. Las dos tareas emplean material relacionado y los resultados reflejan solapamiento terminológico en un corpus científico pequeño; el autor indica que pueden diferir en paráfrasis u otros géneros. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no procede aplicarlos a un recuperador léxico.

## Requisitos de hardware

- VRAM: 0 GB; el recuperador se ejecuta íntegramente en CPU.
- GPU recomendadas: no aplica; no requiere GPU. Cualquier CPU sirve.
- Cabe en cualquier equipo, incluidos portátiles y contenedores sin acelerador.
- Entorno de referencia: Python 3.12, macOS arm64; dependencias declaradas en `requirements.txt`.
- Despliegue: uso directo como biblioteca Python (`from retriever import Retriever`). No hay integración publicada con vLLM, llama.cpp, Ollama ni TGI, ya que no existen pesos de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. El coste dominante será el tamaño del índice en memoria (n-gramas de 2 a 4 caracteres por documento) y el número de documentos indexados.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| japanese-journal-chargram | Recuperador léxico de n-gramas de caracteres | 0 (sin pesos) | No aplica | nDCG@10 0,9436 / 0,9437 en las dos tareas MTEB citadas (autoinformado) | No disponible | Hugging Face, código Python |
| BM25 (implementaciones estándar) | Recuperador léxico por términos | 0 | No aplica | No disponible en la información proporcionada | Variable según implementación | Amplia |
| Recuperadores densos japoneses (p. ej. modelos de embeddings para MTEB ja) | Transformer bi-encoder | No disponible | No disponible | No disponible en la información proporcionada | Variable | Hugging Face |

No se dispone de datos comparativos verificados en la información proporcionada; la comparación con alternativas concretas requiere ejecutar las mismas tareas MTEB con revisiones fijadas.

## Limitaciones y advertencias

- Resultados autoinformados y obtenidos con el benchmark visible durante el desarrollo: existe riesgo de sesgo de selección del método hacia estas dos tareas concretas.
- Las dos tareas de evaluación usan material relacionado y un corpus científico pequeño; el rendimiento puede caer con paráfrasis, sinónimos no compartidos o géneros distintos (noticias, conversación, texto informal).
- Recuperador puramente léxico: no captura similitud semántica ni relaciones entre términos que no compartan n-gramas de caracteres.
- Soporte limitado al japonés; no hay evaluación en otros idiomas.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- El repositorio no incluye pesos ni un modelo entrenado; no es sustituible por un LLM en tareas generativas.
- Los resultados publicados omiten el texto de consultas y documentos, lo que limita la auditoría independiente de los aciertos y errores.
- Las estadísticas auxiliares indefinidas se almacenan como `null` en los ficheros de métricas; conviene revisar el JSON antes de agregar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Milfurion-AI/japanese-journal-chargram
- Dataset NLPJournalTitleAbsRetrieval.V2: https://huggingface.co/datasets/mteb/NLPJournalTitleAbsRetrieval.V2/tree/7ea085c4107e8554f92409193358790fe40516f8
- Dataset NLPJournalTitleIntroRetrieval.V2: https://huggingface.co/datasets/mteb/NLPJournalTitleIntroRetrieval.V2/tree/39b53c8298ce1948d2a4caaa55fee5b34eeb647e
- MTEB: https://github.com/embeddings-benchmark/mteb
