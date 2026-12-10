# kimjihyeong/beijing-pm25-grade

## Resumen

`kimjihyeong/beijing-pm25-grade` es un clasificador tabular supervisado que predice la categoría de calidad del aire por PM2.5 (partículas finas de diámetro inferior a 2,5 micrómetros) para una hora y una estación de medición concretas en Pekín. Lo firma el usuario de Hugging Face `kimjihyeong` como proyecto de curso de aprendizaje automático y se publica bajo licencia MIT. No es un modelo de lenguaje ni una red neuronal: es un `HistGradientBoostingClassifier` de scikit-learn serializado con skops, entrenado sobre el conjunto Beijing Multi-Site Air-Quality Data (Zhang et al., 2017) alojado en el repositorio UCI.

El problema que aborda es la clasificación en cuatro niveles según los umbrales del Ministerio de Medio Ambiente de Corea del Sur: bueno (≤15 µg/m³), moderado (16–35), malo (36–75) y muy malo (≥76). La entrada son 19 variables de la misma hora (meteorología, gases contaminantes locales y medias de ciudad), y la salida es una distribución de probabilidad sobre las cuatro clases. Su relevancia es acotada: sirve como referencia didáctica de comparación entre familias de árboles de decisión (árbol único, bagging, boosting) y como ejemplo reproducible de buenas prácticas de partición temporal en series con fuerte autocorrelación.

El modelo alcanza un Macro-F1 de 0,704 y una exactitud del 72,6 % en el conjunto de test (marzo de 2016 a febrero de 2017), con solo un 1,8 % de errores a dos o más categorías de distancia. El repositorio ocupa menos de 0,1 GB y no requiere GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre árboles de decisión (`HistGradientBoostingClassifier` de scikit-learn) |
| Parametros totales | No disponible (no es una red neuronal; el modelo tiene 540 iteraciones con hasta 35 hojas por árbol) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular fija de 19 variables) |
| Tipos de cuantizacion | No aplica (modelo tabular; el artefacto es un fichero skops) |
| Idiomas soportados | Coreano (ko) e inglés (en) en la documentación; el modelo en sí no procesa texto |
| Licencia | MIT |
| Formato de pesos | `.skops` (serialización segura de scikit-learn) |

Parámetros del estimador final: `learning_rate=0.0215`, `max_leaf_nodes=35`, `min_samples_leaf=97`, `l2_regularization=0.712`, `max_iter=540`, `early_stopping=False`, `random_state=42`. Guardado con scikit-learn 1.5.0.

## Arquitectura y entrenamiento

El modelo es un gradient boosting con histogramas para clasificación multiclase (4 clases). Cada iteración añade un árbol de decisión de hasta 35 hojas construido sobre bins de las variables de entrada, con regularización L2 de 0,712 y una tasa de aprendizaje baja (0,0215) compensada con 540 iteraciones. No hay componentes neuronales, atención, ni mecanismos de decodificación: es un pipeline clásico de `fit`/`predict_proba`.

Los datos provienen del Beijing Multi-Site Air-Quality Data: 12 estaciones (8 urbanas, 4 suburbanas), del 1 de marzo de 2013 al 28 de febrero de 2017, con resolución horaria y 420.768 filas originales. Tras eliminar filas sin PM2.5 y aplicar imputación hacia delante limitada a 3 horas por estación, quedan 394.648 filas. La partición es estrictamente temporal por años: entrenamiento 2013-03 a 2015-02 (191.352 filas), validación 2015-03 a 2016-02 (102.227) y test 2016-03 a 2017-02 (101.069). El autor justifica explícitamente no usar partición aleatoria porque el 83,5 % de las horas comparten categoría con la hora anterior, lo que produciría fuga de información. La búsqueda de hiperparámetros se hizo con Optuna (TPE) sobre validación, con tres semillas (42, 1, 2), y el test se evaluó una sola vez tras reentrenar con train+validación.

La innovación metodológica destacable es la incorporación de cuatro variables de «media de ciudad» (`city_CO`, `city_NO2`, `city_SO2`, `city_O3`), calculadas como la media de las 12 estaciones en la misma hora, sin información futura. Esta adición subió el Macro-F1 de test de 0,685 a 0,704 en las tres semillas. Las 19 variables finales se agrupan en meteorología (temperatura, presión, punto de rocío, lluvia, velocidad del viento), derivadas (diferencia temperatura–punto de rocío, seno y coseno de la dirección del viento), temporales (hora, mes, día de la semana) y gases (SO2, NO2, CO, O3 locales y sus medias de ciudad).

## Capacidades

- Clasificación tabular multiclase en cuatro categorías de PM2.5 con probabilidades calibradas vía `predict_proba`.
- Predicción horaria a partir de 19 variables numéricas de la misma hora, sin necesidad de histórico explícito (aunque el autor señala que esto limita la captura de acumulación).
- Manejo de relaciones no lineales con umbrales marcados: la probabilidad de «muy malo» pasa del 2 % con CO ≤500 al 48 % en el rango 800–1200 y al 97 % por encima de 3000.
- Generalización razonable entre estaciones: Macro-F1 por estación entre 0,660 (Changping) y 0,730 (Wanliu).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni multimodalidad: es un clasificador tabular puro.
- No procesa texto ni lenguaje natural; los idiomas declarados (ko, en) se refieren únicamente a la documentación de la model card.
- Serialización segura mediante skops, con verificación de tipos no confiables antes de la carga.

## Casos de uso

- Docencia y comparación de familias de árboles: el repositorio incluye scripts (`experiment.py`, `seed_check.py`, `city_station.py`) que reproducen la comparación entre árbol único, bagging, random forest, AdaBoost, gradient boosting y XGBoost, con métricas de validación y test por semilla. Útil como material de prácticas.
- Referencia de partición temporal en series autocorrelacionadas: el diseño train/val/test por años sirve como plantilla para evitar fuga de información en problemas donde la variable objetivo persiste entre horas consecutivas.
- Prototipado de sistemas de alerta de calidad del aire: el modelo puede integrarse en un pipeline que reciba lecturas horarias de una estación y emita una categoría con probabilidad asociada, siempre que se disponga de las 12 estaciones para calcular las medias de ciudad.
- Análisis de importancia de variables en contaminación atmosférica: la model card documenta la importancia por permutación (CO con 0,265, punto de rocío con 0,078), lo que permite estudiar qué señales dominan la predicción y por qué.
- Estudio de la relación CO–PM2.5 por estación y temporada: el modelo y los datos permiten reproducir el análisis de correlación (0,79 global, 0,86 en invierno, 0,59 en verano) y su impacto en el error.
- Base para experimentos de clasificación ordinal: el autor propone como mejora predecir el valor continuo de PM2.5 por regresión y luego discretizar, o usar clasificación ordinal; el modelo actual sirve como línea base para esas variantes.
- Evaluación de estrategias de imputación: el pipeline aplica imputación hacia delante limitada a 3 horas; el repositorio permite medir el efecto de esa decisión sobre el rendimiento final.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test temporal (2016-03 a 2017-02), media de tres semillas cuando se indica:

| Modelo | Val (Macro-F1) | Test (Macro-F1) |
|---|---|---|
| Árbol único sin poda | 0,559 | 0,577 |
| Árbol único con pre-poda (profundidad 6) | 0,620 | 0,623 |
| Árbol único con post-poda (α 0,0004) | 0,617 | 0,619 |
| Bagging (300 árboles) | 0,659 | 0,678 |
| Random Forest (300 árboles) | 0,662 | 0,681 |
| AdaBoost | 0,659 | 0,668 |
| Gradient Boosting (HistGradientBoosting) | 0,667 | 0,685 |
| XGBoost | 0,667 | 0,687 |
| Gradient Boosting + medias de ciudad (19 variables) | 0,694 | 0,704 |

Métricas detalladas del modelo final en test:

| Métrica | Valor |
|---|---|
| Macro-F1 | 0,704 |
| Exactitud | 72,6 % |
| F1 por clase (bueno, moderado, malo, muy malo) | 0,80 / 0,57 / 0,60 / 0,85 |
| Sensibilidad de «muy malo» | 82,6 % |
| Errores a dos o más categorías | 1,8 % |
| Errores en la categoría adyacente (sobre el total de errores) | 93,4 % |
| Macro-F1 por estación | 0,660 (Changping) a 0,730 (Wanliu); media suburbana 0,690, media urbana 0,711 |
| Exactitud en horas cercanas a umbral (±20 %) | 57 % |
| Exactitud en el resto de horas | 82 % |

No se han publicado comparaciones con otros modelos de la literatura sobre el mismo conjunto en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un gradient boosting con 540 iteraciones y 35 hojas por árbol; cabe holgadamente en memoria RAM convencional y no requiere GPU.
- VRAM estimada: 0 GB (no usa GPU).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente para latencias de milisegundos por fila.
- Cabe en cualquier equipo de consumo: portátil, Raspberry Pi o contenedor de bajo perfil.
- Opciones de despliegue: carga directa con `skops.io` en Python (scikit-learn 1.5.0), o exportación a otros runtimes si se convierte el artefacto. No hay soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles de forma explícita en la model card; por la naturaleza del estimador, se espera del orden de microsegundos a pocos milisegundos por predicción en CPU, pero no se aporta medición.
- Requisito operativo: para calcular las cuatro variables de media de ciudad se necesita acceso a las mediciones de las 12 estaciones en la misma hora, lo que condiciona el despliegue en entornos con una sola estación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Macro-F1 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `kimjihyeong/beijing-pm25-grade` | Gradient boosting tabular | 540 iteraciones, 35 hojas | No aplica (19 variables) | 0,704 | MIT | Hugging Face |
| XGBoost (misma comparación del autor) | Gradient boosting tabular | No disponible | No aplica | 0,687 | Apache 2.0 (librería) | Repositorio del autor |
| Random Forest (misma comparación del autor) | Bagging de árboles | 300 árboles | No aplica | 0,681 | MIT (scikit-learn) | Repositorio del autor |
| Gradient Boosting sin medias de ciudad | Gradient boosting tabular | No disponible | No aplica | 0,685 | MIT (scikit-learn) | Repositorio del autor |

Las alternativas comparadas son variantes del mismo estudio, no modelos externos independientes. No se dispone de comparación con modelos publicados por terceros sobre el mismo conjunto y partición.

## Limitaciones y advertencias

- Proyecto académico: el propio autor indica explícitamente que no debe usarse para decisiones reales de salud ni para sistemas de alerta.
- Entrenado solo con datos de Pekín entre 2013 y 2017; no se ha validado en otras ciudades, países ni periodos posteriores.
- El rendimiento se estanca en torno al 70 % de Macro-F1 y las diferencias entre modelos de boosting son del orden de la variabilidad entre semillas; el cuello de botella es la información de entrada, no el algoritmo.
- El 36 % de las horas de test están a menos del 20 % de un umbral de categoría, y en esas horas la exactitud cae al 57 % frente al 82 % del resto. Los errores en frontera son el modo de fallo dominante.
- Solo usa variables de la misma hora: no captura la acumulación de contaminantes a lo largo de varias horas, lo que limita la predicción en episodios persistentes.
- Peor rendimiento en verano, cuando la correlación entre gases y PM2.5 se debilita (CO 0,59, NO2 0,27 frente a valores invernales más altos).
- Las medias de ciudad requieren datos simultáneos de las 12 estaciones; en despliegues con una sola estación no se pueden calcular y el modelo pierde parte de su ventaja (el rendimiento sin ellas baja a 0,685).
- Los hiperparámetros finales se encontraron con 27 variables y se reutilizaron para el modelo de 19; la selección se evaluó sobre una única validación anual (holdout), sin validación cruzada temporal.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de predicciones confiadas pero erróneas cerca de los umbrales, dado que `predict_proba` puede devolver probabilidades altas en zonas ambiguas.
- Sesgos conocidos: la distribución de clases está desequilibrada (muy malo 39,1 %, bueno 19,5 %), lo que se refleja en un F1 de 0,57 para la clase moderada, la más difícil.
- Licencia MIT: permite uso comercial, pero el origen de los datos (UCI, CC BY 4.0) impone atribución y el modelo no está validado para producción.
- Dependencia de scikit-learn 1.5.0 para la carga del artefacto skops; versiones distintas pueden requerir reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kimjihyeong/beijing-pm25-grade
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kimjihyeong/beijing-pm25-grade-demo
- Conjunto de datos original (UCI ML Repository, Beijing Multi-Site Air-Quality Data): https://archive.ics.uci.edu/ml/datasets/Beijing+Multi-Site+Air-Quality+Data
- Referencia del dataset: Zhang, S. et al. (2017), «Cautionary Tales on Air-Quality Improvement in Beijing», Proceedings of the Royal Society A.
- Documentación de scikit-learn sobre `HistGradientBoostingClassifier`: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.HistGradientBoostingClassifier.html
- Documentación de skops: https://skops.readthedocs.io/
