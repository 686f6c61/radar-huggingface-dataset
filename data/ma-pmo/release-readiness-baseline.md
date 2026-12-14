# ma-pmo/release-readiness-baseline

## Resumen

Release Readiness Baseline es un modelo tabular de clasificación y regresión desarrollado por el colectivo ma-pmo, orientado a la gestión de proyectos y publicado bajo licencia CC-BY-4.0. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un conjunto de estimadores de scikit-learn (gradient boosting con calibración sigmoide, junto con regresores de referencia) que leen el estado de una release de Jira en un momento dado (14 o 28 días antes de la fecha de entrega) y estiman dos magnitudes: la probabilidad de que más de la mitad de las incidencias abiertas se retrasen y el porcentaje esperado de retraso.

El modelo resuelve un problema concreto de las revisiones go/no-go en equipos de ingeniería: cuantificar la preparación de una release con una señal calibrada en lugar de una impresión subjetiva. Se apoya en el dataset ma-pmo/jira-release-readiness y es el complemento a nivel de release del modelo ma-pmo/release-slip-baseline, que opera a nivel de incidencia individual. La versión v2, recomendada, incorpora características de release de v1 y v2 y se distribuye en formato skops con un tamaño de repositorio de 0,1 GB.

Es relevante ahora porque demuestra un patrón útil para equipos que quieren integrar señales predictivas en sus flujos de trabajo sin depender de infraestructura de GPU ni de APIs de terceros: los artefactos se cargan con skops y se ejecutan en CPU con scikit-learn, lo que facilita su despliegue en pipelines internos de CI/CD o en herramientas de gestión de proyectos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gradient boosting con calibración sigmoide (clasificador v2); regresores de referencia en v1 |
| Parámetros totales | No disponible (modelo tabular; no aplica el concepto de parámetros de red neuronal) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular; opera sobre un vector de características por release) |
| Tipos de cuantización | No disponible (no aplica; el formato skops no usa cuantización de pesos) |
| Idiomas soportados | No disponible (no procesa texto libre; consume características tabulares de Jira) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | skops (archivos `classifier_v2_k14.skops`, `classifier_v2_k28.skops`, entre otros) |

## Arquitectura y entrenamiento

El modelo es un conjunto de estimadores de scikit-learn. El clasificador v2 combina gradient boosting con calibración sigmoide aplicada sobre las características de release de las versiones v1 y v2, y produce la probabilidad de que la release se retrase mayoritariamente (`mostly_slipped`). Se distribuyen dos variantes temporales, k14 y k28, correspondientes a la lectura del estado de Jira 14 y 28 días antes de la fecha de entrega. Además de los clasificadores, el repositorio incluye clasificadores v1, regresores v1 de `slip_rate` (con recorte a [0, 1]) y los scripts de entrenamiento y evaluación (`train_readiness_v2.py`, `train_readiness.py`) junto con sus módulos importados.

El entrenamiento se realizó sobre el dataset ma-pmo/jira-release-readiness, con particiones temporales: el conjunto de test contiene releases posteriores a cualquier release de entrenamiento, lo que evita fuga de información temporal. Una decisión técnica destacable de la v2 es que el porcentaje de retraso no se estima con un regresor propio, sino con la columna `issue_risk_mean` del dataset (la media del riesgo de retraso de las incidencias planificadas, calculada por un modelo de incidencias as-of). El regresor v2 entrenado resultó peor en el 20 % más reciente de las releases de entrenamiento (MAE de 0,115 frente a 0,108 con k = 14; 0,114 frente a 0,113 con k = 28), por lo que no se distribuye. No se documentan en la información disponible detalles sobre el volumen de releases de entrenamiento ni sobre técnicas de regularización más allá de la calibración.

## Capacidades

- Clasificación binaria calibrada: estima P(que más de la mitad de las incidencias abiertas de una release se retrasen) a partir de características tabulares del estado de Jira.
- Predicción del porcentaje de retraso: mediante la columna `issue_risk_mean` recortada a [0, 1], con MAE de 0,107 (k = 14) y 0,114 (k = 28) en test.
- Dos horizontes temporales: variantes k14 y k28 para lecturas a 14 y 28 días de la fecha de entrega.
- Calibración de probabilidades: ECE de 0,045 (k = 14) y 0,030 (k = 28) en test, con buena correspondencia entre probabilidad predicha y frecuencia observada por encima de 0,5.
- Integración con el ecosistema Python: carga mediante `skops.io.load` y uso directo con `predict_proba` sobre un DataFrame de pandas.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un modelo tabular de propósito específico.
- Capacidades multilingües: no aplica, ya que no procesa lenguaje natural.

## Casos de uso

- Revisión go/no-go de releases: antes de una reunión de aprobación, el equipo carga el clasificador k14 o k28, calcula `p_mostly_slipped` sobre el estado actual de Jira y usa la probabilidad calibrada como señal objetiva para decidir si se mantiene la fecha o se replanifica.
- Planificación de capacidad y comunicación a stakeholders: con `expected_slip_rate` (vía `issue_risk_mean`) se puede estimar qué fracción del alcance comprometido llegará tarde y anticipar la comunicación a producto o dirección con una cifra respaldada por datos.
- Priorización de releases en un portfolio: ejecutando el modelo sobre todas las releases activas de una organización se obtiene un ranking de riesgo que permite concentrar esfuerzos de QA y gestión en las más comprometidas.
- Automatización en pipelines de CI/CD: al ser un artefacto skops cargable en CPU, el modelo puede ejecutarse como paso programado (por ejemplo, un job diario) que publique la probabilidad de retraso en un panel interno o en el propio ticket de release.
- Investigación y reproducción metodológica: los scripts de entrenamiento y evaluación incluidos, junto con `metrics_v2.json`, permiten reproducir los resultados y adaptar el enfoque a otros sistemas de seguimiento de incidencias.
- Comparación de horizontes temporales: usando conjuntamente k14 y k28 se puede analizar cómo evoluciona el riesgo de una release en las dos semanas previas a la entrega y detectar deterioros tardíos.
- Formación de equipos de PMO: sirve como ejemplo documentado de cómo convertir datos de Jira en una señal calibrada, con intervalos de confianza bootstrap y comparación pareada entre versiones del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (split de test, releases posteriores a las de entrenamiento; métricas no verificadas de forma independiente).

Clasificador de "release mostly made it":

| k | Modelo | PR-AUC [IC 95 %] | ROC-AUC | Brier | ECE |
|---|---|---|---|---|---|
| 14 | Tasa base | 0,132 | 0,50 | 0,120 | 0,070 |
| 14 | Clasificador v1 | 0,516 [0,419; 0,618] | 0,89 | 0,084 | 0,048 |
| 14 | Clasificador v2 | 0,586 [0,485; 0,690] | 0,91 | 0,077 | 0,045 |
| 28 | Tasa base | 0,182 | 0,50 | 0,154 | 0,066 |
| 28 | Clasificador v1 | 0,627 [0,542; 0,715] | 0,88 | 0,100 | 0,036 |
| 28 | Clasificador v2 | 0,667 [0,587; 0,749] | 0,90 | 0,094 | 0,030 |

Estimación del porcentaje de retraso:

| k | Método | MAE [IC 95 %] | Spearman | R² |
|---|---|---|---|---|
| 14 | Proporción marcada A4 | 0,180 [0,167; 0,194] | 0,41 | −0,11 |
| 14 | Regresor v1 | 0,129 [0,121; 0,139] | 0,69 | 0,39 |
| 14 | `issue_risk_mean` (v2) | 0,107 [0,098; 0,116] | 0,76 | 0,53 |
| 28 | Proporción marcada A4 | 0,186 [0,174; 0,198] | 0,37 | −0,06 |
| 28 | Regresor v1 | 0,128 [0,119; 0,136] | 0,72 | 0,45 |
| 28 | `issue_risk_mean` (v2) | 0,114 [0,106; 0,122] | 0,77 | 0,56 |

Diferencias pareadas v2 frente a v1 (bootstrap sobre las mismas releases de test, IC 95 %):

| k | MAE del porcentaje de retraso (`issue_risk_mean` − regresor v1) | PR-AUC de "made it" (clasificador v2 − v1) |
|---|---|---|
| 14 | −0,023 [−0,030; −0,016] | +0,071 [+0,018; +0,120] |
| 28 | −0,014 [−0,021; −0,008] | +0,040 [+0,009; +0,067] |

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con scikit-learn.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier equipo consumer: el repositorio completo ocupa 0,1 GB y los artefactos skops individuales son de tamaño reducido.
- Opciones de despliegue: scripts de Python con `skops.io.load` y `predict_proba`, integración en jobs programados, servicios internos o notebooks; no aplican vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza del estimador (gradient boosting sobre un vector de características por release) la inferencia es de milisegundos por release en CPU, aunque el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Horizonte | PR-AUC (k = 14) | ROC-AUC (k = 14) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ma-pmo/release-readiness-baseline (v2) | Clasificador tabular de release | 14 y 28 días | 0,586 | 0,91 | CC-BY-4.0 | Hugging Face |
| ma-pmo/release-slip-baseline | Modelo de riesgo a nivel de incidencia | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Tasa base del dataset | Referencia trivial | 14 y 28 días | 0,132 (k = 14); 0,182 (k = 28) | 0,50 | No aplica | Incluida en la evaluación del autor |

No se dispone de información sobre otros modelos comparables de terceros para esta tarea concreta en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con datos de Jira de una organización concreta (ma-pmo) y puede no generalizar a otros equipos, flujos de trabajo o convenciones de etiquetado de incidencias.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las predicciones son estimaciones estadísticas y pueden ser erróneas; no deben usarse como única base para decisiones de negocio.
- Limitaciones de calibración: por debajo de 0,5 la curva de fiabilidad es ruidosa porque cada bin contiene entre 1 y 17 releases; esas probabilidades deben interpretarse con cautela.
- Dependencia temporal: el modelo asume que la relación entre el estado de Jira y el retraso se mantiene estable; cambios en procesos, plantillas o políticas de planificación pueden degradar su rendimiento.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia al redistribuir el modelo o trabajos derivados.
- Caveat de producción: el formato skops requiere revisar los tipos no confiables con `get_untrusted_types` antes de cargar el artefacto, tal como advierte la propia model card.
- Idiomas: no disponible, ya que el modelo no procesa texto; cualquier dependencia lingüística recae en las características tabulares de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ma-pmo/release-readiness-baseline
- Dataset: https://huggingface.co/datasets/ma-pmo/jira-release-readiness
- Modelo complementario a nivel de incidencia: https://huggingface.co/ma-pmo/release-slip-baseline
- Colección de datasets y modelos de MA-PMO: https://huggingface.co/collections/ma-pmo/ma-pmo-all-datasets-and-models-6b00ecf0a34e42bafa2866a6
