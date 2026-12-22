# inclusionAI/LingSante-Pulse-RefineICL-2

## Resumen

LingSante-Pulse-RefineICL-2 es un modelo fundacional para datos tabulares desarrollado por inclusionAI, diseñado tanto para clasificación como para regresión sobre tablas. A diferencia de los modelos de lenguaje, no procesa texto libre sino filas de una tabla con columnas numéricas o categóricas codificadas, y predice etiquetas o valores continuos mediante aprendizaje en contexto (in-context learning): se le proporcionan ejemplos etiquetados en el propio prompt de inferencia y generaliza a filas nuevas sin reentrenamiento.

El modelo se distribuye bajo la librería `refineicl` e introduce un sistema denominado Thinking System, que adapta características y combina predicciones usando los datos de entrenamiento, junto con un modo nativo (`thinking=False`) que emplea el mismo checkpoint congelado. La evaluación publicada por el autor lo sitúa en la segunda posición de 128 en clasificación TabArena full (Elo 1999,5) y tercera de 125 en regresión (Elo 2449,4) en modo Thinking.

Su relevancia actual radica en que los modelos fundacionales tabulares permiten eliminar el ajuste manual de hiperparámetros y el entrenamiento por tarea en pipelines de AutoML, con un único checkpoint de aproximadamente 1,3 GB en formato safetensors y licencia MITNC-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional tabular con sistema Thinking (adaptación de características y combinación de predicciones) y modo nativo sobre checkpoint congelado; arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el contexto lo determina el número de filas de ejemplo suministradas en la inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en); las variables categóricas de texto deben codificarse antes de la inferencia |
| Licencia | MITNC-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (tamaño del repositorio: 1,3 GB) |

## Arquitectura y entrenamiento

La información disponible describe un modelo fundacional tabular que opera en dos modos sobre el mismo checkpoint congelado. El modo Thinking System, activado por defecto, adapta las características de entrada y combina las predicciones de varios estimadores internos utilizando los datos de entrenamiento proporcionados en contexto. El modo nativo (`thinking=False`) utiliza el backbone congelado con ocho estimadores internos. El modelo acepta un DataFrame de pandas o un array numérico bidimensional, requiere mantener el mismo orden de columnas entre entrenamiento y predicción, y trata las categorías no vistas como valores faltantes.

No se detallan en la información proporcionada el número de parámetros, la arquitectura interna (transformer u otra), el volumen de tokens o filas de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor publica un informe técnico (`refineicl-2-technical-report.pdf`) que presumiblemente cubre estos aspectos, pero su contenido no está incluido en la información disponible.

## Capacidades

- Clasificación tabular: predice probabilidades de clase (`predict_proba`) y etiquetas a partir de ejemplos etiquetados en contexto.
- Regresión tabular: predice valores continuos (`predict`) con métricas de evaluación RMSE y MAE en los ejemplos del repositorio.
- Aprendizaje en contexto (in-context learning): no requiere reentrenamiento por tarea; basta con suministrar filas etiquetadas.
- Dos modos de inferencia: Thinking System (por defecto) y modelo nativo (`thinking=False`), ambos sobre el mismo checkpoint.
- Ocho estimadores internos en el modo nativo combinados con el checkpoint suministrado.
- Manejo de valores faltantes y de categorías no vistas (tratadas como faltantes).
- Entrada mediante pandas DataFrame o array numérico bidimensional.
- No se documentan capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.

## Casos de uso

- Puntuación de riesgo crediticio: el modelo puede recibir un lote de solicitudes históricas etiquetadas (impago o no impago) y predecir la probabilidad de impago de solicitudes nuevas, aprovechando el modo clasificación con `predict_proba` y su tratamiento de categorías no vistas.
- Predicción de precios o demanda en comercio electrónico: con un conjunto de filas históricas que incluyan variables numéricas y categóricas codificadas, el modo regresión estima valores continuos para filas nuevas sin reentrenar el modelo por producto o región.
- Detección de fraude en transacciones: la clasificación binaria en contexto permite evaluar transacciones nuevas usando ejemplos etiquetados recientes, lo que facilita adaptarse a cambios de patrón sin reentrenamiento completo.
- Predicción de abandono de clientes (churn): el modelo clasifica clientes en riesgo a partir de una tabla de características de uso y contrato, con la ventaja de que el mismo checkpoint sirve para distintos conjuntos de columnas.
- Evaluación comparativa de pipelines de AutoML: los scripts de TabArena y BeyondArena incluidos en el repositorio permiten reproducir los resultados Elo publicados y comparar el modelo frente a 127 referencias en 594 splits de clasificación.
- Mantenimiento predictivo industrial: la regresión sobre variables de sensores permite estimar vida útil restante o valores de degradación, siempre que las columnas se mantengan en el mismo orden entre entrenamiento y predicción.
- Priorización de leads comerciales: la clasificación con probabilidades permite ordenar oportunidades por probabilidad de conversión usando ejemplos históricos etiquetados en contexto.

## Benchmarks y rendimiento

Resultados publicados por el autor en TabArena (revisión b43f499) y BeyondArena, comparando los modos Native y Thinking sobre el mismo grupo de referencias:

| Benchmark | Tarea | Splits | Native Elo | Native rank | Thinking Elo | Thinking rank |
|---|---|---:|---:|---:|---:|---:|
| TabArena full | Clasificación | 594 | 1942,1 | 6/128 | 1999,5 | 2/128 |
| TabArena full | Regresión | 222 | 2329,6 | 7/125 | 2449,4 | 3/125 |
| BeyondArena core2k | Clasificación | 1446 | 1420,3 | 5/55 | 1471,6 | 4/55 |
| BeyondArena core2k | Regresión | 554 | 1440,5 | 6/54 | 1556,7 | 4/54 |
| TabArena Lite | Clasificación | 38 | 2021,6 | 3/128 | 2058,6 | 2/128 |
| TabArena Lite | Regresión | 13 | 2446,1 | 9/125 | 2584,5 | 7/125 |
| BeyondArena Lite | Clasificación | 98 | 1439,6 | 5/55 | 1530,0 | 4/55 |
| BeyondArena Lite | Regresión | 44 | 1468,7 | 6/54 | 1543,4 | 5/54 |

El autor indica además que la versión Thinking obtiene 2012,69 Elo frente a las 122 referencias del informe y 1999,5 frente a las 127 referencias de la revisión b43f499, en ambos casos en segunda posición sobre los mismos 594 splits de clasificación de TabArena. BeyondArena Lite utiliza el primer split de cada dataset de las ejecuciones core2k.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,3 GB en safetensors, por lo que los pesos en precisión de carga caben holgadamente en GPUs de consumo, aunque el consumo real depende del tamaño de la tabla de contexto y del número de estimadores internos.
- GPU recomendadas: no se especifican modelos concretos; los scripts de evaluación permiten fijar `CUDA_VISIBLE_DEVICES` y `CPUSET` y soportan ejecución paralela distribuida en varias GPU para ejecuciones grandes.
- GPU de consumo: no se confirma ni descarta; los 1,3 GB de pesos sugieren viabilidad en GPUs de consumo, pero no hay dato publicado.
- Entorno de despliegue: Linux, Python 3.12, `uv`, controlador compatible con CUDA 12.8, instalación editable del paquete `refineicl` junto a los pesos; los lanzadores de benchmark gestionan su propio entorno.
- Opciones de despliegue adicionales (vLLM, llama.cpp, Ollama, TGI): no disponibles; el modelo se usa mediante la librería `refineicl`.
- Latencia y throughput: no disponibles.
- Recursos adicionales: el autor advierte de que BeyondArena en regresión requiere almacenamiento temporal considerable.

## Comparativa con modelos similares

La información proporcionada no incluye una comparativa directa con otros modelos fundacionales tabulares; los benchmarks publicados comparan el modelo frente a referencias de TabArena y BeyondArena por rango y Elo, pero sin listar sus nombres ni especificaciones.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingSante-Pulse-RefineICL-2 | no disponible | no disponible (filas en contexto) | Elo 1999,5 (2/128) en TabArena full clasificación (Thinking) | MITNC-1.0 | Hugging Face, librería `refineicl` |
| Alternativas de TabArena/BeyondArena | no disponible | no disponible | 127 y 54 referencias en los rankings, sin datos individuales en la información disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse con datos tabulares, puede heredar sesgos de los conjuntos de entrenamiento no especificados.
- Riesgo de alucinación: en un modelo tabular el riesgo se traduce en predicciones mal calibradas o erróneas cuando los datos de contexto son escasos o poco representativos; no hay evaluación de calibración publicada en la información disponible.
- Idiomas: solo inglés; las variables categóricas de texto deben codificarse previamente y las categorías no vistas se tratan como valores faltantes.
- Restricciones de licencia: MITNC-1.0 (etiquetada como `other`), cuyos términos completos están en el archivo LICENSE del repositorio y no se detallan en la información disponible; conviene revisarlos antes de uso comercial.
- Requisito de consistencia de columnas: las columnas deben mantenerse en el mismo orden entre entrenamiento y predicción.
- Dependencia de la versión de TabArena: los resultados publicados corresponden a la revisión b43f499; cambios en la versión de referencia pueden alterar los Elo.
- Repositorio reciente y con pocas señales de adopción: 0 descargas y 1 like en el momento de la consulta, lo que limita la evidencia externa sobre su robustez en producción.
- No se documentan cuantizaciones ni soporte para runtimes estándar de inferencia (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2
- Evaluación TabArena: https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2/blob/main/benchmarks/tabarena/README.md
- Evaluación BeyondArena: https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2/blob/main/benchmarks/beyondarena/README.md
- Resultados CSV: https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2/blob/main/benchmarks/results.csv
- Informe técnico: https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2/blob/main/refineicl-2-technical-report.pdf
- Integración TabArena: https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2/blob/main/integrations/tabarena/README.md
- Repositorio TabArena (revisión b43f499): https://github.com/autogluon/tabarena/tree/b43f4990856110825842ad238f8f0274f456ef21
