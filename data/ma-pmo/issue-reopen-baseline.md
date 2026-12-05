# ma-pmo/issue-reopen-baseline

## Resumen

Issue Reopen Baseline es un modelo de clasificación tabular publicado por el proyecto MA-PMO que estima la probabilidad de que una incidencia de Jira, en el momento en que se marca como resuelta, vuelva a abrirse en los siguientes 90 días. No es un modelo de lenguaje ni una red neuronal: se trata de un `HistGradientBoostingClassifier` de scikit-learn con calibración isotónica, entrenado sobre 25 características numéricas derivadas del rastreador de incidencias (tipo de resolución, estados por los que ha pasado, número de cambios, tasa histórica de reapertura del proyecto, etc.).

El problema que aborda es concreto y operativo: la reapertura de incidencias es un evento raro (5,2 % en el conjunto de test) que consume tiempo de ingeniería y degrada la calidad percibida del producto. El modelo no pretende predecir con precisión, sino priorizar: ordenar las resoluciones por riesgo para que la revisión humana se concentre donde aporta valor. En ese uso de ranking, el 10 % de resoluciones con mayor puntuación concentra el 28,5 % de las reaperturas reales, frente al 10 % esperable por azar.

Es relevante ahora por su carácter de referencia reproducible: el autor publica el dataset (`ma-pmo/jira-issue-reopen`), las métricas con intervalos de confianza bootstrap, el script de entrenamiento y una comparación explícita contra líneas base triviales (tasa base, tasa por grupo de resolución, tasa histórica del proyecto). El repositorio ocupa 0,0 GB y las descargas registradas son 0 en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles (`HistGradientBoostingClassifier` de scikit-learn) con calibración isotónica a 3 pliegues |
| Parametros totales | no disponible (número de árboles y hojas no publicado en la información disponible) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada tabular de 25 características numéricas) |
| Tipos de cuantizacion | no aplica; el modelo se distribuye como objeto serializado skops |
| Idiomas soportados | no disponible (no procesa texto; los nombres de instancia y metadatos del dataset están en inglés) |
| Licencia | CC BY 4.0 para los pesos del modelo; los scripts del repositorio son AGPL-3.0-or-later |
| Formato de pesos | `model.skops` (serialización skops de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario de gradient boosting sobre árboles de decisión implementado en scikit-learn (`HistGradientBoostingClassifier`), con calibración isotónica mediante validación cruzada de 3 pliegues para que las salidas `predict_proba` sean probabilidades razonablemente calibradas. La entrada son las 25 características numéricas del dataset `ma-pmo/jira-issue-reopen`; el modelo no consume texto, descripciones, comentarios ni diffs de código. El entrenamiento se realiza exclusivamente sobre el split de train.

Los datos provienen del Public Jira Dataset (Montgomery, Lüders y Maalej, Zenodo v7, DOI 10.5281/zenodo.15719919), adaptado y publicado como dataset propio bajo CC BY 4.0. El split de test cubre las primeras resoluciones entre junio de 2018 y octubre de 2021, nunca vistas en entrenamiento. La prevalencia de reapertura es del 7,6 % en train y del 5,2 % en test, lo que introduce un desplazamiento de distribución que el propio autor señala: las probabilidades tienden a salir algo altas sobre test. No se menciona uso de RLHF, DPO ni ningún otro ajuste por preferencias, algo esperable en un modelo tabular de este tipo.

La innovación técnica destacable no está en la arquitectura, sino en la metodología de evaluación: intervalos de confianza bootstrap agrupados por proyecto, comparación pareada contra la mejor línea base (tasa histórica de reapertura del proyecto) y desglose de PR-AUC por organización. El script `train_reopen.py` permite reproducir el resultado con `pip install "ma-pmo[benchmark]==0.10.0"`.

## Capacidades

- Predicción binaria calibrada: devuelve P(reapertura en 90 días) para una incidencia en el instante de su primera resolución.
- Clasificación tabular sobre 25 características numéricas del rastreador (tipo de resolución, secuencia de estados, número de cambios, tasa histórica del proyecto, entre otras).
- Ranking de riesgo: las puntuaciones permiten ordenar resoluciones y seleccionar un porcentaje superior para revisión humana.
- Calibración isotónica: las salidas se aproximan a probabilidades, con ECE de 0,019 en test.
- Inferencia local sin GPU mediante skops y scikit-learn.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No procesa texto, código, imágenes ni audio.
- No tiene capacidades multilingües: opera sobre variables numéricas, no sobre lenguaje.

## Casos de uso

- Puerta de calidad antes del cierre: integrar el modelo en el flujo de Jira para que, al marcar una incidencia como resuelta, se consulte `predict_proba` y se enrute el 10 % de mayor riesgo a una revisión de segunda persona. El modelo está diseñado exactamente para este escenario y su recall en el decil superior (28,5 %) justifica el coste de revisión.
- Priorización de auditorías de QA: en equipos con volumen alto de resoluciones, usar el ranking para decidir qué incidencias auditar cada sprint, en lugar de muestreo aleatorio.
- Señal auxiliar en dashboards de ingeniería: agregar la probabilidad media de reapertura por equipo, componente o tipo de resolución para detectar áreas con prácticas de cierre débiles.
- Investigación sobre reapertura de incidencias: el modelo sirve como línea base reproducible contra la que comparar aproximaciones que sí incorporen texto, comentarios o diffs de código.
- Filtro en pipelines de automatización de soporte: antes de cerrar automáticamente un ticket resuelto por un bot, consultar el modelo y escalar a humano si la probabilidad supera un umbral configurable.
- Estimación de carga de retrabajo: agregar las probabilidades sobre el backlog recién resuelto para anticipar cuántas incidencias volverán y dimensionar la capacidad de soporte de la siguiente iteración.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (primeras resoluciones de junio de 2018 a octubre de 2021, no vistas en entrenamiento). Prevalencia de reapertura en test: 5,2 %. Intervalos de confianza bootstrap al 95 % agrupados por proyecto.

| Scorer | PR-AUC [IC 95 %] | ROC-AUC | Brier | ECE | Recall en top 10 % |
|---|---|---|---|---|---|
| Tasa base | 0,052 | 0,500 | 0,0499 | 0,024 | 12,3 % |
| Tasa de reapertura del mismo grupo de resolución | 0,065 [0,054; 0,085] | 0,547 | 0,0496 | 0,024 | 17,1 % |
| Tasa histórica de reapertura del proyecto | 0,084 [0,066; 0,103] | 0,631 | 0,0518 | 0,015 | 20,9 % |
| Gradient boosting (este modelo) | 0,155 [0,122; 0,198] | 0,680 | 0,0476 | 0,019 | 28,5 % |

Frente a la mejor referencia (tasa histórica del proyecto), la diferencia pareada por bootstrap es de +0,071 en PR-AUC [+0,042; +0,109]. El desglose por organización muestra una horquilla amplia: PR-AUC de 0,07 en Spring y MariaDB hasta 0,42 en Qt; las organizaciones con pocas filas de test aparecen marcadas como `small` en `metrics.json`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con scikit-learn.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el modelo son únicamente parámetros de árboles.
- Despliegue: carga directa con `skops.io.load` en Python, o serialización a otros formatos compatibles con scikit-learn para servir vía FastAPI, Flask o un job por lotes.
- Latencia y throughput: no disponibles en la información proporcionada; para un gradient boosting con 25 características numéricas, el orden de magnitud esperable es de microsegundos a pocos milisegundos por fila en CPU, aunque el autor no publica cifras.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | PR-AUC (reapertura) | ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Issue Reopen Baseline (MA-PMO) | Gradient boosting calibrado | 25 características numéricas | 0,155 | 0,680 | CC BY 4.0 (pesos) / AGPL-3.0 (scripts) | Hugging Face, 0 descargas |
| Tasa histórica de reapertura del proyecto | Regla trivial | Identificador de proyecto | 0,084 | 0,631 | no aplica | Línea base incluida en la model card |
| Tasa de reapertura del grupo de resolución | Regla trivial | Grupo de resolución | 0,065 | 0,547 | no aplica | Línea base incluida en la model card |
| Tasa base | Regla trivial | Ninguna | 0,052 | 0,500 | no aplica | Línea base incluida en la model card |

No se dispone de información sobre otros modelos públicos de predicción de reapertura de incidencias con los que comparar directamente; las únicas alternativas documentadas son las líneas base del propio autor.

## Limitaciones y advertencias

- Desplazamiento de distribución: la tasa de reapertura en test (5,2 %) es inferior a la de train (7,6 %), por lo que las probabilidades tienden a salir altas. El autor recomienda recalibrar sobre datos recientes propios antes de interpretar las salidas como probabilidades.
- Sin texto ni código: no utiliza descripciones, comentarios ni diffs, que la literatura sobre bugs reabiertos identifica como señales útiles. Esto acota el techo de rendimiento alcanzable.
- Rendimiento desigual por organización: el PR-AUC por organización va de 0,07 a 0,42; en proyectos con pocos datos de test la estimación es poco fiable (marcados como `small`).
- Discriminación modesta en términos absolutos: un PR-AUC de 0,155 sobre una prevalencia del 5,2 % es útil para ranking, no para decisiones automáticas de cierre.
- Prohibición de uso para evaluar personas: el modelo no contiene características de persona y el autor prohíbe explícitamente usarlo para puntuar a quien resolvió una incidencia.
- Licencia: los pesos son CC BY 4.0, pero los scripts del repositorio son AGPL-3.0-or-later; conviene revisar la compatibilidad si se integra el código en un producto propietario.
- Sin datos de idioma ni multilingüismo: el modelo no procesa lenguaje, por lo que la ausencia de esa fila en las especificaciones no debe interpretarse como soporte universal.
- Trazabilidad de datos: los ficheros del modelo contienen solo parámetros de árboles, sin filas ni identificadores; los detalles están en `DATA_PROVENANCE.md` y `PRIVACY.md`.
- Jira es una marca de Atlassian; los nombres de instancia pertenecen a sus titulares y se usan solo para indicar la procedencia de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ma-pmo/issue-reopen-baseline
- Dataset de entrenamiento: https://huggingface.co/datasets/ma-pmo/jira-issue-reopen
- Colección MA-PMO (datasets y modelos): https://huggingface.co/collections/ma-pmo/ma-pmo-all-datasets-and-models-6b00ecf0a34e42bafa2866a6
- Repositorio de código MA-PMO: https://github.com/ma-pmo/ma-pmo-ext
- Public Jira Dataset (Zenodo v7): https://doi.org/10.5281/zenodo.15719919
- Artículo del Public Jira Dataset (MSR 2022): doi:10.1145/3524842.3528486
- Estudio sobre reapertura de bugs (Zimmermann et al., ICSE 2012): no disponible como enlace en la información proporcionada
- Estudio sobre reapertura de bugs (Shihab et al., EMSE 2013): no disponible como enlace en la información proporcionada
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
