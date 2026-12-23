# Milfurion/pony-code-search

## Resumen

Pony code search es un recuperador léxico (retriever) para búsqueda de pasajes en la documentación del lenguaje de programación Pony, publicado por el usuario Milfurion en Hugging Face. No es un modelo neuronal: no tiene pesos entrenados ni requiere GPU, sino que implementa un algoritmo heurístico en Python (`retriever.py`) que combina puntuación léxica basada en IDF, conteos de términos saturados y pares de palabras adyacentes, con bonificaciones específicas para ejemplos de código Pony.

La pieza diferencial es el ajuste al dominio: los pasajes que contienen un bloque de código cercado (*fenced*) reciben un 20 % de bonificación, y cada palabra clave distinta de control de flujo o declaración de una lista fija añade otro 4 % sobre la puntuación original. El modelo se evaluó en la tarea BRIGHTPonyRetrieval del benchmark MTEB, obteniendo un nDCG@10 de 0,26543 (26,543 en la escala ×100 del Hub) sobre 112 consultas.

Su relevancia es acotada pero clara: sirve como línea base reproducible y ligera para búsqueda de código en documentación técnica, ejecutable en CPU y sin dependencias de entrenamiento, y como ejemplo de cómo una heurística bien afinada al dominio puede competir en una tarea de recuperación específica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recuperador léxico heurístico (no neuronal); sin pesos aprendidos |
| Parametros totales | 0 (no usa pesos entrenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (diseñado para pasajes cortos) |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | No aplica; implementación en Python (`retriever.py`) |

## Arquitectura y entrenamiento

El sistema no es un transformer ni un modelo de lenguaje: es un algoritmo de ranking implementado en Python puro. La puntuación combina tres componentes léxicos —inverse document frequency, conteos de términos saturados y pares de palabras adyacentes— a los que se añaden dos bonificaciones heurísticas: un 20 % si el pasaje contiene un ejemplo de Pony en bloque cercado, y un 4 % adicional por cada palabra clave distinta de control de flujo o declaración presente en una lista fija. Los valores devueltos codifican el orden de rango, no una probabilidad calibrada.

No hay entrenamiento, ajuste fino ni datos de entrenamiento: el método se diseñó manualmente y se validó contra la tarea BRIGHTPonyRetrieval de MTEB. El autor reconoce explícitamente que el benchmark estuvo visible durante el desarrollo e informó la selección del método, y que el ranking usa únicamente texto de consulta y documento sin etiquetas de relevancia. Existe un recuperador separado para documentos largos (`pony-long-bm25`) con un algoritmo distinto.

## Capacidades

- Ranking de pasajes cortos de documentación del lenguaje Pony para consultas en inglés.
- Búsqueda de código: bonifica pasajes con ejemplos de código cercados.
- Detección de palabras clave de control de flujo y declaración de Pony con bonificación aditiva.
- Puntuación léxica con IDF, saturación de términos y bigramas adyacentes.
- Ejecución en CPU sin GPU ni dependencias de aprendizaje profundo.
- Indexación y búsqueda mediante API Python (`Retriever.index`, `Retriever.search` con `top_k`).
- Reproducibilidad: script `run_mteb.py` y digest SHA-256 del código del recuperador en cada carpeta de resultados.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Búsqueda en documentación de Pony: indexar los pasajes de la documentación oficial y recuperar los fragmentos relevantes para consultas de desarrolladores, aprovechando la bonificación a ejemplos de código para priorizar pasajes accionables.
- Asistente de autocompletado en IDE o plugin de editor: dado un fragmento de consulta en lenguaje natural o código, devolver los pasajes de referencia más cercanos sin coste de GPU ni latencia de red.
- Línea base en experimentos de recuperación de código: servir como referencia léxica reproducible frente a la que comparar recuperadores neuronales en tareas tipo BRIGHT.
- Indexación local en entornos sin GPU: desplegar búsqueda sobre documentación técnica en máquinas de desarrollo o contenedores ligeros donde no hay acelerador disponible.
- Filtrado previo en pipelines RAG: usar el recuperador como primera etapa de bajo coste para preseleccionar pasajes antes de un reranker neuronal más caro.
- Evaluación y auditoría de heurísticas: el código y los resultados por consulta (top 10, métricas, export de MTEB) permiten estudiar el impacto de cada bonificación sobre el nDCG@10.
- Educación y prototipado: ejemplo didáctico de recuperación léxica con ajuste al dominio, sin necesidad de entrenar modelos.

## Benchmarks y rendimiento

| Tarea y dataset fijado | Consultas | Métrica | Score | Hub ×100 |
|---|---:|---|---:|---:|
| BrightPonyRetrieval (mteb/BRIGHT, revisión c26703e) | 112 | nDCG@10 | 0.26543 | 26.543 |

Los resultados son ejecuciones locales autoinformadas con MTEB 2.10.12. El benchmark estuvo visible durante el desarrollo e informó la selección del método. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM: 0 GB; el recuperador se ejecuta íntegramente en CPU.
- GPU recomendadas: ninguna; no requiere acelerador.
- Cabe en cualquier equipo: portátil, contenedor o máquina de desarrollo sin GPU.
- Entorno de referencia: macOS arm64 con Python 3.12 y dependencias de `requirements.txt`.
- Opciones de despliegue: uso directo como librería Python (`from retriever import Retriever`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un recuperador léxico.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pony code search (Mulfurion) | Recuperador léxico heurístico | 0 | No disponible (pasajes cortos) | nDCG@10 0.26543 en BrightPonyRetrieval | No disponible | Hugging Face |
| pony-long-bm25 (Milfurion-AI) | Recuperador léxico (BM25) para documentos largos | 0 | No disponible | No disponible | No disponible | Hugging Face |
| Recuperadores neuronales tipo embedding para código | Transformer de embeddings | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de resultados comparativos publicados frente a recuperadores neuronales en la misma tarea; la única alternativa identificada es el recuperador de documentos largos del mismo autor, con algoritmo distinto y sin métricas publicadas en esta información.

## Limitaciones y advertencias

- La heurística puede favorecer ejemplos largos que contienen palabras clave no relacionadas con la consulta.
- Está diseñada para la tarea BRIGHT de pasajes cortos; para documentos largos el autor recomienda un recuperador distinto.
- Solo soporta inglés y documentación de Pony; no es un modelo general de recuperación.
- El benchmark estuvo visible durante el desarrollo, por lo que las métricas pueden estar optimizadas para esa tarea concreta.
- No devuelve probabilidades calibradas, sino valores que codifican el orden de rango.
- La licencia no está disponible, lo que impide confirmar si el uso comercial está permitido.
- Sin pesos ni modelo entrenado: no generaliza más allá de las reglas léxicas y las listas de palabras clave codificadas.
- Los resultados publicados omiten el texto de consultas y documentos; solo se incluyen métricas, IDs de los diez primeros documentos y export de MTEB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Milfurion/pony-code-search
- Recuperador de documentos largos: https://huggingface.co/Milfurion-AI/pony-long-bm25
- Dataset BRIGHT (revisión fijada): https://huggingface.co/datasets/mteb/BRIGHT/tree/c26703e6600d97c579ee2985f16cf307db13ed85
- MTEB: https://github.com/embeddings-benchmark/mteb
- Implementación: `retriever.py` en el repositorio del modelo
- Resultados: `results/BrightPonyRetrieval/metrics.json` y `results/BrightPonyRetrieval/top10.json` en el repositorio del modelo
