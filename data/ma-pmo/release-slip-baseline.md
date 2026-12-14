# ma-pmo/release-slip-baseline

## Resumen

Release Slip Baseline es un modelo de clasificación tabular publicado por el colectivo MA-PMO que estima la probabilidad de que una incidencia abierta de Jira no llegue a la release en la que está planificada. No es un modelo de lenguaje: es un pipeline de scikit-learn basado en árboles con boosting de gradiente (`HistGradientBoostingClassifier`) envuelto en una capa de calibración isotónica, distribuido en formato skops y entrenado sobre el dataset `ma-pmo/jira-release-slip`.

El modelo se ofrece en dos configuraciones temporales, k14 y k28, que corresponden al momento en que se hace la predicción: 14 o 28 días antes de la fecha de release. La versión v2, recomendada, utiliza 29 variables derivadas del estado y el historial de la incidencia (si está en progreso, días desde el último cambio, tiempo asignado a la release, número de aplazamientos previos, tasa histórica de retrasos del proyecto) y sustituye a la v1 de 18 variables.

Su relevancia es práctica: actúa como referencia aprendida frente a las señales basadas en reglas del agente de riesgo A4 de MA-PMO, con métricas de calibración explícitas (ECE de 0,021 en k14) que permiten usar la probabilidad directamente como puntuación de riesgo en flujos de gestión de proyectos. El repositorio es de tamaño mínimo (0,0 GB) y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Árboles con boosting de gradiente (`HistGradientBoostingClassifier`) con calibración isotónica (`CalibratedClassifierCV`, 3 folds) |
| Parametros totales | no disponible (modelo de árboles; el número de parámetros no aplica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 29 variables en v2) |
| Tipos de cuantizacion | no aplica; serialización nativa skops |
| Idiomas soportados | no disponible (no procesa texto libre) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | skops (`model_v2_k14.skops`, `model_v2_k28.skops`, `model_k14.skops`, `model_k28.skops`) |
| Version de scikit-learn | 1.9 |
| Semilla | 0 |
| Variables de entrada | 29 en v2; 18 en v1 |
| Tarea | Clasificación tabular binaria (probabilidad de slip) |

## Arquitectura y entrenamiento

El modelo es un `HistGradientBoostingClassifier` de scikit-learn con calibración isotónica mediante validación cruzada de 3 folds. La partición de datos es temporal: se entrena con el 70% de releases más antiguas (hasta 2017) y se evalúa con el 30% más reciente (2017-2021), de modo que el test constituye un pronóstico sobre releases posteriores y no una división aleatoria. Los hiperparámetros de la v2 se seleccionaron por PR-AUC sobre el 20% más reciente del conjunto de entrenamiento, explorando 24 configuraciones: tasa de aprendizaje 0,03, 15 hojas, regularización L2 de 1,0, mínimo de 200 muestras por hoja para k14 y 50 para k28, y 400 iteraciones. La v1 emplea 300 iteraciones, tasa 0,05 y mínimo de 50 muestras por hoja.

La innovación principal no está en la arquitectura, sino en el diseño de variables y en la evaluación: el conjunto v2 añade 11 variables sobre las 18 de la v1 (calculadas con `features_v2.py`, incluido en el repositorio), y el autor publica intervalos bootstrap pareados sobre las mismas releases de test, además de un análisis de transferencia leave-one-organisation-out en `metrics_transfer.json`. Las variables v1 se calculan desde el historial del tracker con `ma_pmo.benchmark.features.release_features`.

## Capacidades

- Predicción de probabilidad de retraso por incidencia, con horizonte configurable de 14 o 28 días antes de la release.
- Calibración isotónica que permite interpretar la salida directamente como probabilidad y como puntuación de riesgo.
- Entrada tabular de 29 variables en v2 (18 en v1), derivadas del estado de la incidencia, su historial de cambios y el comportamiento histórico del proyecto.
- Evaluación con partición temporal, orientada a pronóstico real y no a interpolación.
- Análisis de transferencia entre organizaciones (leave-one-organisation-out) publicado junto al modelo.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto; es un clasificador tabular puro.
- No dispone de capacidades multilingües: no procesa lenguaje natural.

## Casos de uso

- Priorización de riesgos en la planificación de release: ejecutar el modelo k14 sobre todas las incidencias abiertas de un sprint para ordenar por probabilidad de slip y concentrar la revisión manual en el decil superior.
- Alertas tempranas en el seguimiento diario: con k28 se obtiene una señal con cuatro semanas de antelación, útil para reasignar alcance o recursos antes de que el retraso sea inevitable.
- Puntuación de riesgo en paneles de PMO: al estar calibrado (ECE de 0,021 en k14), la probabilidad puede agregarse por equipo o proyecto para estimar el número esperado de incidencias retrasadas.
- Baseline para modelos internos: el autor lo presenta explícitamente como referencia a superar; un equipo puede entrenar su propio modelo y comparar PR-AUC y Brier con los valores publicados.
- Detección de proyectos crónicamente optimistas: la variable de tasa histórica de retrasos del proyecto permite identificar equipos cuyo plan sistemáticamente subestima el esfuerzo.
- Integración en pipelines de CI de gestión: el script `train_model_v2.py` y el formato skops permiten reentrenar y versionar el modelo con los datos propios del tracker sin infraestructura de GPU.
- Análisis de causa raíz: la importancia de variables y las diferencias entre k14 y k28 ayudan a distinguir retrasos que se manifiestan tarde de los que ya eran visibles un mes antes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test del dataset `ma-pmo/jira-release-slip` (no verificados de forma independiente):

| k | Scorer | PR-AUC [IC 95%] | ROC-AUC | Brier | ECE |
|---|---|---|---|---|---|
| 14 | all slip | 0,829 [0,811; 0,847] | 0,500 | 0,171 | 0,171 |
| 14 | A4 calibrado | 0,883 [0,870; 0,896] | 0,675 | 0,133 | 0,070 |
| 14 | v1 | 0,964 [0,956; 0,970] | 0,857 | 0,103 | 0,038 |
| 14 | **v2** | **0,968** [0,961; 0,973] | **0,868** | **0,099** | **0,021** |
| 28 | all slip | 0,782 [0,761; 0,800] | 0,500 | 0,218 | 0,218 |
| 28 | A4 calibrado | 0,833 [0,814; 0,847] | 0,639 | 0,161 | 0,060 |
| 28 | v1 | 0,936 [0,908; 0,950] | 0,825 | 0,129 | 0,055 |
| 28 | **v2** | **0,943** [0,921; 0,956] | **0,838** | **0,123** | **0,020** |

Subconjuntos del test para v2: PR-AUC de 0,893 en releases informativas (10-90% de slips), 0,873 en incidencias ya en progreso y 0,964 excluyendo incidencias arrastradas de releases de entrenamiento (k14); 0,868, 0,852 y 0,942 respectivamente para k28.

Comparación pareada v2 frente a v1 sobre las mismas releases de test:

| k | PR-AUC | Brier | PR-AUC sin arrastradas |
|---|---|---|---|
| 14 | +0,004 [+0,002; +0,006] | −0,004 [−0,006; −0,002] | +0,004 [+0,002; +0,006] |
| 28 | +0,008 [+0,004; +0,014] | −0,007 [−0,008; −0,005] | +0,007 [+0,003; +0,011] |

La mejora en ranking es pequeña pero con intervalos que excluyen el cero; la ganancia principal está en calibración (ECE de 0,038 a 0,021 en k14 y de 0,055 a 0,020 en k28).

## Requisitos de hardware

- Inferencia en CPU: el modelo es un conjunto de árboles de boosting con 400 iteraciones y 15 hojas; no requiere GPU.
- VRAM estimada: 0 GB; el modelo cabe holgadamente en memoria RAM (repositorio de 0,0 GB).
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente para puntuar lotes de miles de incidencias.
- Cabe en cualquier equipo de desarrollo, portátil incluido.
- Despliegue: carga directa con `skops.io.load` en Python; integrable en servicios web, scripts por lotes o pipelines de orquestación sin servidor de inferencia especializado.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo se espera un coste de milisegundos por predicción en CPU, pero no hay cifras publicadas.
- Requiere scikit-learn 1.9 para garantizar compatibilidad de serialización.

## Comparativa con modelos similares

| Modelo | Tipo | Variables | PR-AUC k14 | ROC-AUC k14 | Brier k14 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Release Slip Baseline v2 | Gradient boosting calibrado | 29 | 0,968 | 0,868 | 0,099 | CC-BY-4.0 | Hugging Face |
| Release Slip Baseline v1 | Gradient boosting calibrado | 18 | 0,964 | 0,857 | 0,103 | CC-BY-4.0 | Hugging Face |
| A4 calibrado (MA-PMO) | Señales de reglas calibradas | no disponible | 0,883 | 0,675 | 0,133 | no disponible | MA-PMO Ext (GitHub) |
| all slip | Tasa base | 0 | 0,829 | 0,500 | 0,171 | no disponible | Referencia interna |

No se dispone de comparación con modelos de terceros para predicción de retrasos en Jira en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El entrenamiento y el test provienen de un único dataset (`ma-pmo/jira-release-slip`); la generalización a otras organizaciones se documenta solo mediante el análisis leave-one-organisation-out, cuyos resultados no se detallan en la información disponible.
- La partición temporal implica que el modelo puede degradarse si cambian las prácticas de planificación del equipo entre el periodo de entrenamiento (hasta 2021) y el momento de uso.
- El modelo no procesa texto: no lee descripciones de incidencias ni comentarios; toda la señal proviene de variables numéricas y categóricas precalculadas.
- Depende de un esquema de 29 columnas en un orden concreto (`feature_names_in_`); cualquier cambio en la extracción de variables invalida la inferencia.
- Riesgo de alucinación no aplica, pero sí de sobreconfianza si las variables de entrada se calculan con datos incompletos o desactualizados.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos exactos antes de integrarlo en un producto.
- El repositorio no registra descargas ni likes, y la documentación está parcialmente en coreano; la madurez del proyecto es baja.
- La carga con skops requiere revisar los tipos no confiables (`get_untrusted_types`) antes de deserializar, como advierte la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ma-pmo/release-slip-baseline
- Dataset: https://huggingface.co/datasets/ma-pmo/jira-release-slip
- Colección MA-PMO de datasets y modelos: https://huggingface.co/collections/ma-pmo/ma-pmo-all-datasets-and-models-6b00ecf0a34e42bafa2866a6
- Repositorio MA-PMO Ext: https://github.com/ma-pmo/ma-pmo-ext
