# Milfurion-AI/pony-code-search

## Resumen

Pony code search es un recuperador léxico para búsqueda de fragmentos de documentación del lenguaje de programación Pony, publicado por Milfurion-AI en Hugging Face bajo el pipeline `text-ranking`. No es un modelo neuronal: se trata de un algoritmo heurístico implementado en Python (`retriever.py`) que combina puntuación léxica basada en IDF, saturación de frecuencias de términos y bigramas adyacentes, junto con bonus por la presencia de ejemplos de código cercados y por palabras clave de control de flujo o declaración. No requiere entrenamiento ni pesos aprendidos y se ejecuta en CPU.

El modelo está orientado a la tarea BRIGHT de recuperación de código (subconjunto Pony), donde reporta un nDCG@10 de 0,26543 sobre 112 consultas. Su relevancia radica en que demuestra que una heurística bien diseñada, sin parámetros aprendidos, puede servir como línea base reproducible y ligera para recuperación de documentación técnica en dominios muy específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recuperador léxico heurístico (IDF, saturación de términos, bigramas, bonus por bloque de código y palabras clave) |
| Parametros totales | 0 (sin pesos aprendidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la longitud de los pasajes indexados) |
| Tipos de cuantizacion | No aplica (no hay pesos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | No aplica; implementación en Python (`retriever.py`) |

## Arquitectura y entrenamiento

El sistema no emplea una arquitectura de red neuronal. Se trata de un recuperador léxico que puntúa pasajes cortos de documentación de Pony combinando varias señales: una puntuación léxica con IDF (inverse document frequency), conteos de términos saturados y pares de palabras adyacentes; un bonus del 20 % cuando el pasaje contiene un ejemplo de Pony en bloque cercado; y un incremento del 4 % del score original por cada palabra clave distinta de control de flujo o declaración presente, tomada de una lista fija.

No existe fase de entrenamiento ni ajuste con datos etiquetados. La evaluación publicada corresponde a ejecuciones locales de MTEB 2.10.12 sobre la tarea BrightPonyRetrieval (112 consultas), con el benchmark visible durante el desarrollo, lo que el autor reconoce explícitamente. El script `run_mteb.py` permite reproducir los resultados descargando las revisiones fijadas del dataset.

## Capacidades

- Recuperación y ranking de pasajes cortos de documentación del lenguaje Pony.
- Puntuación léxica con IDF, saturación de frecuencias y bigramas adyacentes.
- Bonus automático por presencia de ejemplos de código en bloque cercado.
- Bonus adicional por palabras clave de control de flujo o declaración.
- Ejecución en CPU sin dependencias de GPU ni pesos descargables.
- Indexación y búsqueda mediante API Python (`Retriever.index`, `Retriever.search`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda en documentación de Pony: indexar los pasajes de la documentación oficial y recuperar los fragmentos más relevantes para una consulta en lenguaje natural, aprovechando el bonus por ejemplos de código para priorizar pasajes con sintaxis ilustrativa.
- Línea base reproducible en experimentos de recuperación de código: servir como referencia léxica frente a la que comparar recuperadores neuronales o densos en tareas tipo BRIGHT.
- Asistente de consulta offline para desarrolladores: desplegar un buscador local en CPU dentro de un IDE o herramienta CLI que no requiera conexión ni GPU.
- Enrutamiento previo en pipelines RAG: usar el recuperador como primera etapa de filtrado barato antes de un reordenador neuronal, reduciendo el número de candidatos a puntuar.
- Evaluación de heurísticas de ranking: comparar el efecto de los bonus por bloque de código y palabras clave frente a variantes sin ellos en el mismo conjunto de consultas.
- Indexación de fragmentos técnicos en dominios pequeños: aplicar el mismo esquema léxico a documentación de APIs o lenguajes con vocabulario acotado donde los modelos densos no aportan ventaja.

## Benchmarks y rendimiento

| Tarea y dataset fijado | Consultas | Métrica | Score | Hub ×100 |
|---|---:|---|---:|---:|
| BrightPonyRetrieval (mteb/BRIGHT, rev. c26703e) | 112 | nDCG@10 | 0.26543 | 26.543 |

Los resultados son ejecuciones locales autodeclaradas con MTEB 2.10.12. El benchmark estuvo visible durante el desarrollo e influyó en la selección del método. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM: 0 GB; el recuperador se ejecuta íntegramente en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Entorno de referencia: macOS arm64 con Python 3.12.
- Despliegue: ejecución directa del módulo `retriever.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pony code search | Recuperador léxico heurístico | 0 | No disponible | No disponible | Hugging Face (Milfurion-AI) |
| pony-long-bm25 | Recuperador BM25 para documentos largos | 0 | No disponible | No disponible | Hugging Face (Milfurion-AI) |
| Recuperadores densos MTEB (p. ej. modelos de embedding) | Transformer | No disponible | No disponible | Variable | Hugging Face |

La comparativa se limita a alternativas léxicas del mismo autor y a la categoría genérica de recuperadores densos; no se dispone de cifras comparativas de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que la heurística puede favorecer ejemplos largos que contengan palabras clave no relacionadas con la consulta.
- Está diseñado específicamente para la tarea BRIGHT de pasajes cortos; para documentos largos el autor remite a un recuperador separado (`pony-long-bm25`).
- El benchmark fue visible durante el desarrollo, por lo que los resultados pueden estar optimizados respecto a esa tarea concreta.
- Solo soporta inglés y documentación del lenguaje Pony; no es un recuperador generalista.
- La licencia no está disponible, lo que impide confirmar si el uso comercial está permitido.
- No hay pesos ni modelo entrenado: no puede adaptarse mediante fine-tuning ni usarse para generación de texto.
- Riesgo de falsos positivos por coincidencia léxica sin comprensión semántica de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Milfurion-AI/pony-code-search
- Recuperador para documentos largos: https://huggingface.co/Milfurion-AI/pony-long-bm25
- Dataset BRIGHT (revisión fijada): https://huggingface.co/datasets/mteb/BRIGHT/tree/c26703e6600d97c579ee2985f16cf307db13ed85
- MTEB: https://github.com/embeddings-benchmark/mteb
