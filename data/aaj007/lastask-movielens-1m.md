# AAJ007/lastask-movielens-1m

## Resumen

LastAsk es un modelo de clasificación tabular muy pequeno (86 numeros en total) desarrollado por AAJ007 (A. Adarsh Jagannath) para sistemas de recomendación con feedback binario. Convierte las respuestas si/no de un usuario sobre 16 películas en pesos enteros que permiten decidir si le gustará una película nueva tras formular solo unas pocas preguntas, emitiendo además un recibo exacto que certifica que las respuestas restantes no podrían cambiar el resultado.

El modelo se entrena sobre MovieLens 1M (ratings ≥ 4 como "sí") y se implementa con NumPy en CPU. Su arquitectura es una red de dos capas: 6 estadísticas de referencia por película de pregunta → capa tanh de 12 unidades → un peso por pregunta, con un sesgo lineal. No es un transformer ni un modelo de lenguaje: es un clasificador tabular de 86 parámetros.

Su relevancia es metodológica: demuestra que un mecanismo de parada exacto ("receipt") permite reducir de 4,95 a 3,12 preguntas de media con una precisión prácticamente idéntica (71,77% frente a 71,82%), lo que lo convierte en una pieza de investigación reproducible más que en un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 2 capas (estadísticas de referencia → tanh de 12 → peso por pregunta) |
| Parametros totales | 86 numeros (matriz A 6×12, vector v 12, vector b 2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada fija de 16 preguntas) |
| Tipos de cuantizacion | No disponible; pesos exportados como JSON con escala entera |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | JSON (`lastask_ml1m_seed0.json`) + script `inference.py` |

## Arquitectura y entrenamiento

La red recibe 6 estadísticas de referencia por cada película sobre la que se pregunta (calculadas a partir de la mitad de usuarios distinta a la del usuario objetivo), las proyecta mediante una capa tanh de 12 unidades y produce un peso entero por pregunta. El sesgo tiene la forma `b[0] × media de referencia de la película objetivo + b[1]`. En total, 86 números. Las entradas nunca incluyen los ratings del usuario objetivo: solo identidades de películas y estadísticas agregadas de otro subconjunto de usuarios.

El entrenamiento se realizó el 16 de diciembre de 2026 en CPU con NumPy, mediante `study.fit` sobre el split de entrenamiento seed 0 de MovieLens 1M (ratings ≥ 4 cuentan como sí), con fuerza λ = 0,1: 800 pasos de Adam, batch 128 y pérdida logística robusta sobre la peor finalización posible tras k preguntas. La innovación técnica clave es el mecanismo de parada exacto: tras cada respuesta, el modelo puede certificar que las respuestas restantes no alterarían la decisión, lo que permite detener el interrogatorio antes de agotar las 16 preguntas. El modelo exportado reproduce exactamente los resultados del estudio (coincide con las filas seed 0 de `summary-1m.csv` y con los 400 casos de test fijos del demo).

## Capacidades

- Clasificación binaria tabular: decide si a un usuario le gustará una película nueva a partir de sus respuestas sobre otras 16.
- Parada temprana exacta: emite un recibo que certifica que las respuestas pendientes no cambiarían la decisión del modelo.
- Conversión de la salida de la red a pesos enteros mediante una escala entera, lo que garantiza reproducibilidad exacta.
- Inferencia en CPU con NumPy, sin dependencias de GPU ni de frameworks de deep learning.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No es un modelo generativo: no produce texto ni mantiene conversaciones.

## Casos de uso

- Investigación reproducible en sistemas de recomendación: el modelo sirve como referencia para validar mecanismos de parada exacta en feedback binario, ya que los pesos, el código y los 400 casos de test están publicados.
- Recomendación interactiva con mínimo esfuerzo del usuario: en un cuestionario de preferencias cinematográficas, el sistema formula de media 3,12 preguntas en lugar de 16 y obtiene una precisión del 71,77%, reduciendo la fricción en la captura de preferencias.
- Demo educativa de parada temprana: el modelo alimenta el demo público del proyecto para ilustrar cómo un recibo exacto justifica detener un interrogatorio sin perder corrección.
- Evaluación de métodos de selección de preguntas: al comparar λ = 0,1 frente a λ = 0 (4,95 preguntas, 71,82% de precisión), sirve para medir el coste en precisión de cada ahorro de preguntas.
- Prototipado de sistemas de feedback binario en dominios distintos de películas: la arquitectura de 86 parámetros es reentrenable en CPU con `study.py` sobre otros datasets de feedback binario.
- Validación de pipelines de exportación: el script `inference.py` y la escala entera permiten comprobar que una implementación reproduce bit a bit las decisiones del estudio, útil como test de integración en proyectos de recomendación.

## Benchmarks y rendimiento

| Modelo | Preguntas medias (de 16) | Precision |
|---|---|---|
| Este modelo (λ = 0,1, parada robusta) | 3,12 | 71,77% |
| Modelo ordinario, misma seed (λ = 0) | 4,95 | 71,82% |
| Media sobre seeds 0-2 (estudio) | 2,81 | 71,89% |
| Lectura de las 16 preguntas (estudio) | 16 | 72,09% |

Los resultados de la primera y segunda fila corresponden al split de test seed 0 y coinciden con las filas seed 0 de `summary-1m.csv`. La media sobre seeds 0-2 (2,81 preguntas, 71,89%) frente a leer las 16 (72,09%) muestra una pérdida de 0,20 puntos de precisión a cambio de reducir las preguntas en más de un 80%.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo son 86 números en JSON y se ejecuta en CPU con NumPy.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna, incluidos dispositivos de gama baja.
- Opciones de despliegue: ejecución directa con Python y NumPy mediante `inference.py`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; el coste por inferencia es despreciable al tratarse de una red de 86 parámetros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (MovieLens 1M, seed 0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LastAsk (este modelo) | 86 | 16 preguntas fijas | 71,77% con 3,12 preguntas | MIT | Pesos JSON + `inference.py` en HF |
| LastAsk λ = 0 (misma seed) | 86 | 16 preguntas fijas | 71,82% con 4,95 preguntas | MIT | No se conservaron los pesos; se reconstruye con `study.py 1m` |
| LastAsk seeds 1 y 2 | 86 | 16 preguntas fijas | 71,89% de media (seeds 0-2) | MIT | No se conservaron los pesos; se reconstruyen con `study.py 1m` |
| Modelos LastAsk 100K | No disponible | 16 preguntas fijas | No disponible | MIT | No se conservaron los pesos; se reconstruyen con `study.py` |

No se dispone de comparativas con otros modelos de recomendación externos en la información proporcionada.

## Limitaciones y advertencias

- Una sola seed y un solo dataset: los modelos de seeds 1 y 2, los de 100K y el modelo λ = 0 se evaluaron en el estudio pero no se conservaron sus pesos.
- Para usar el modelo con películas nuevas es necesario descargar MovieLens 1M bajo los términos de GroupLens; los ratings no se redistribuyen en el repositorio.
- El recibo de parada es exacto respecto a los pesos de este modelo: certifica que las respuestas restantes no cambiarían la decisión, no que la decisión sea correcta.
- La precisión del 71,77% implica un margen de error considerable en la recomendación binaria; no es adecuado como único criterio en producción.
- Es un modelo de investigación: no hay garantías de mantenimiento, soporte ni actualizaciones.
- No procesa texto ni lenguaje natural; las entradas son identidades de películas y estadísticas agregadas.
- Posibles sesgos heredados de MovieLens 1M (sesgo de selección de usuarios y películas del dataset original).
- Licencia MIT para el modelo, pero MovieLens tiene sus propios términos de uso que deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AAJ007/lastask-movielens-1m
- Repositorio GitHub del proyecto: https://github.com/AdarshJ173/lastask
- Commit de exportación: https://github.com/AdarshJ173/lastask/commit/6bcce67a14df6dfbfd1f34f50100971a11981885
- Demo en vivo: https://adarshj173.github.io/lastask/demo/
- Dataset de resultados: https://huggingface.co/datasets/AAJ007/lastask-bitcut-results
- Space del demo: https://huggingface.co/spaces/AAJ007/lastask-demo
- Adaptadores de fase 2 (test fallido, no usar): https://huggingface.co/AAJ007/bitcut-qwen2.5-0.5b-gsm8k-adapters
- Términos de MovieLens 1M: https://grouplens.org/datasets/movielens/1m/
- Estadísticas del demo: https://github.com/AdarshJ173/lastask/blob/6bcce67a14df6dfbfd1f34f50100971a11981885/docs/demo/model.json
