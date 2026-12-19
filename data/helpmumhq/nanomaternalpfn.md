# HelpMumHQ/nanoMaternalPFN

## Resumen

nanoMaternalPFN es una familia de modelos fundacionales tabulares ligeros desarrollada por HelpMum Africa, orientada a la predicción con pocas etiquetas (few-label prediction) en investigación de salud materna y perinatal. Se trata de una red ajustada por datos previos (prior-data fitted network, PFN): durante el preentrenamiento aprende a través de tareas de clasificación sintéticas y, en inferencia, recibe un pequeño conjunto de filas etiquetadas de la tarea objetivo para predecir las etiquetas de filas nuevas usando ese contexto como referencia, sin actualizar sus pesos.

La familia incluye configuraciones Tiny, Small y Base. Este repositorio publica los dos checkpoints de la variante Tiny v2, que comparten arquitectura y se diferencian en la mezcla de tareas sintéticas de preentrenamiento: Generic emplea un prior generalista y Mix70 una mezcla con un 70% de tareas informadas por datos maternos. Cada checkpoint tiene 356.547 parámetros y ocupa 1,45 MB en disco, lo que lo sitúa en un régimen de despliegue extremadamente ligero, apto para CPU.

Su relevancia radica en la combinación de tamaño mínimo, licencia permisiva Apache-2.0 y un enfoque de clasificación tabular que compite con TabPFN v2 en precisión sobre benchmarks retrospectivos de salud materna, con una ventaja de aproximadamente 11 veces en velocidad de inferencia y menor consumo de memoria en CPU de un solo hilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Prior-data fitted network (PFN) con backbone que alterna feature attention y row attention |
| Parametros totales | 356.547 por checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; el contexto es un conjunto de filas etiquetadas (16–64 registros en la evaluacion) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en precision estandar) |
| Idiomas soportados | No disponible (modelo tabular, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt); tamano de fichero 1,45 MB por checkpoint |

## Arquitectura y entrenamiento

Cada celda de entrada se codifica combinando su valor con un indicador de ausencia (missingness indicator). Las variables numéricas se estandarizan con estadísticas calculadas a partir del contexto etiquetado. El backbone alterna dos mecanismos de atención: feature attention, que modela relaciones entre variables dentro de una misma fila, y row attention, que permite a cada fila de consulta atender al contexto etiquetado. Una cabeza de clasificación devuelve puntuaciones para las clases presentes en el contexto.

El preentrenamiento se realiza sobre tareas de clasificación sintéticas. Los dos checkpoints publicados difieren únicamente en la composición de esas tareas: Tiny Generic v2 usa un prior generalista y Tiny Mix70 v2 usa un 70% de tareas informadas por datos maternos y un 30% de tareas genéricas. El modelo soporta clasificación binaria y de tres clases. Los pesos permanecen congelados entre tareas, lo que elimina la necesidad de reentrenamiento por cada nuevo problema tabular.

## Capacidades

- Clasificación tabular binaria y de tres clases con pocas filas etiquetadas (few-label).
- Manejo explícito de valores ausentes mediante indicadores de missingness por celda.
- Estandarización automática de variables numéricas usando estadísticas del contexto etiquetado.
- Predicción de probabilidades por clase en el orden de `model.classes_`.
- Aprendizaje en contexto (in-context learning) con pesos congelados: no requiere ajuste fino por tarea.
- Ejecución en CPU sin GPU, con huella de memoria reducida.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Predicción de diabetes gestacional: se proporcionan 16–64 registros etiquetados de pacientes con variables clínicas y el modelo puntúa nuevas filas; su tamaño permite integrarlo en cuadernos de investigación y validaciones retrospectivas sin infraestructura GPU.
- Estimación de riesgo de parto prematuro: el checkpoint Mix70, entrenado con un 70% de tareas maternas, está orientado a este tipo de outcomes y puede usarse para ranking de riesgo en cohortes retrospectivas.
- Predicción de bajo peso al nacer: clasificación binaria sobre tablas de registros estructurados, con evaluación de calibración (Brier score, ECE15) antes de cualquier uso como información de riesgo individual.
- Benchmarking metodológico de PFN: comparar el comportamiento de Tiny Generic v2 frente a Tiny Mix70 v2 y TabPFN v2 en tareas tabulares con presupuestos de etiquetas variables.
- Prototipado de apoyo a la decisión supervisado por clínico: generar puntuaciones que un profesional revise junto con la historia del paciente, la exploración y otras pruebas, siempre como señal auxiliar y no como diagnóstico.
- Investigación en salud pública con recursos limitados: el modelo cabe en 283 MiB de pico de memoria y 6,01 ms por predicción en CPU x86-64 de un solo hilo, lo que facilita su uso en entornos con hardware modesto.
- Evaluación de calibración y transporte de modelos: estudiar cómo se degradan las puntuaciones al cambiar de cohorte o de tamaño de contexto etiquetado, usando las tablas de evidencia publicadas.

## Benchmarks y rendimiento

Resultados del benchmark emparejado con 471 extracciones de ocho tareas retrospectivas y siete cohortes fuente, con 16–64 registros etiquetados por extracción (medias por cohorte fuente):

| Modelo | Accuracy ↑ | AUROC ↑ |
|---|---:|---:|
| Tiny Generic v2 | 74,52% | 0,6914 |
| Tiny Mix70 v2 | 75,09% | 0,6867 |
| TabPFN v2, estimador unico | 76,63% | 0,6873 |

Coste de inferencia en CPU x86-64 de un solo hilo bajo PyTorch:

| Metrica | Tiny Generic v2 | TabPFN v2 (estimador unico) |
|---|---:|---:|
| Tiempo por prediccion en caliente | 6,01 ms | 66,38 ms |
| Memoria pico | 283 MiB | 527 MiB |

La ventaja de velocidad es de aproximadamente 11 veces. El estudio reporta además AUROC, accuracy, Brier score y ECE15 por tarea y tamano de contexto en las tablas de evidencia del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está diseñado para ejecutarse en CPU.
- Memoria pico medida en CPU: 283 MiB (Tiny Generic v2) frente a 527 MiB de TabPFN v2 en el mismo benchmark.
- GPU recomendadas: no disponibles ni necesarias; el ejemplo oficial usa `device="cpu"`.
- Cabe en cualquier GPU de consumo y en equipos sin GPU, dado su tamano de 1,45 MB por checkpoint.
- Opciones de despliegue: paquete Python `nanomaternalpfn` instalado desde el repositorio de GitHub, con descarga de pesos vía `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 6,01 ms por predicción en caliente en CPU x86-64 de un solo hilo; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (benchmark) | AUROC (benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tiny Generic v2 | 356.547 | 16–64 filas etiquetadas en la evaluacion | 74,52% | 0,6914 | Apache-2.0 | Pesos PyTorch en Hugging Face |
| Tiny Mix70 v2 | 356.547 | 16–64 filas etiquetadas en la evaluacion | 75,09% | 0,6867 | Apache-2.0 | Pesos PyTorch en Hugging Face |
| TabPFN v2 (estimador unico) | No disponible | No disponible | 76,63% | 0,6873 | No disponible en la informacion | No disponible en la informacion |

La comparativa se limita a los tres modelos presentes en la tabla de evaluación del autor. No se dispone de datos de configuraciones Small y Base de nanoMaternalPFN ni de otros modelos tabulares en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints se evaluaron únicamente en benchmarks retrospectivos; el estudio respalda el ranking de outcomes en esos benchmarks, no el uso clínico directo.
- El despliegue clínico exige validación específica para el outcome, la población y el flujo de trabajo concretos.
- No debe usarse para diagnóstico médico ni como sistema diagnóstico autónomo.
- El rendimiento varía según la tarea y el tamaño del contexto etiquetado; las medias por cohorte ocultan esa variabilidad.
- La calibración de las puntuaciones debe validarse en la población y el entorno de cuidado previstos antes de usarlas como estimaciones de riesgo individual.
- El modelo no procesa texto ni imágenes: solo tablas estructuradas con columnas coincidentes entre contexto y consulta.
- No se documentan sesgos específicos más allá de la advertencia general sobre validación poblacional.
- Licencia Apache-2.0 permisiva para uso comercial, sin restricciones adicionales documentadas en la model card.
- El repositorio de Hugging Face figura con 0 descargas y 2 likes en el momento de la consulta, y el tamano del repo se reporta como 0,0 GB pese a los checkpoints de 1,45 MB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HelpMumHQ/nanoMaternalPFN
- Codigo y evidencia de evaluacion: https://github.com/HELPMUMCHATBOT/nanoMaternalPFN
- Articulo de investigacion: https://arxiv.org/abs/2612.13471
- Sumas de verificacion SHA-256: https://huggingface.co/HelpMumHQ/nanoMaternalPFN/blob/main/SHA256SUMS
- Pesos Tiny Generic v2: https://huggingface.co/HelpMumHQ/nanoMaternalPFN/resolve/main/tiny_generic.best.inference.pt
- Pesos Tiny Mix70 v2: https://huggingface.co/HelpMumHQ/nanoMaternalPFN/resolve/main/tiny_mixture.best.inference.pt
- Tablas de evidencia: https://github.com/HELPMUMCHATBOT/nanoMaternalPFN/tree/main/results/evidence
- Metricas por tarea y presupuesto de etiquetas: https://github.com/HELPMUMCHATBOT/nanoMaternalPFN/blob/main/results/evidence/focused/x86_metrics_by_task_budget.csv
