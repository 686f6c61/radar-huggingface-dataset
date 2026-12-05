# iaac-maai/2627-t1-aim1-g08-housing-market-regime-clustering

## Resumen

Este "modelo" no es una red neuronal ni un modelo de lenguaje: es un pipeline de scikit-learn publicado en Hugging Face que combina un `StandardScaler` con un `KMeans` (k = 4) para clasificar un año concreto de un mercado inmobiliario nacional (una unidad *country-year*) en uno de cuatro regímenes de mercado: crecimiento estable y asequible, corrección de precios, meseta cara y auge de precios. Lo desarrollan Akshat Dayal, Bhavini Manot y Bo De Roeck como trabajo del curso AI Methods I del máster MaAI del IAAC (promoción 2026/27), y se distribuye con licencia MIT.

El modelo se ajustó sobre 1.210 observaciones país-año procedentes de 26 países (mayoritariamente OCDE, más Colombia, Sudáfrica, Croacia y Eslovenia) entre 1977 y 2024, derivadas del dataset de asequibilidad de la vivienda de Kaggle, probablemente originado en la International House Price Database del Dallas Fed. Trabaja con cuatro variables de entrada: crecimiento real del precio de la vivienda, crecimiento real de la renta disponible, momento de la asequibilidad y asequibilidad relativa a la media histórica del propio país.

Su relevancia es acotada y muy específica: ofrece un vocabulario común para etiquetar fases del ciclo inmobiliario entre países y décadas, algo útil para analistas de política de vivienda, bancos centrales u organismos internacionales. No es un modelo predictivo, no procesa lenguaje y no debe emplearse para pronosticar precios ni para comparar niveles de asequibilidad entre países, ya que las variables están normalizadas respecto a la historia de cada país.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: `StandardScaler` + `KMeans` (clustering no supervisado) |
| Parametros totales | no disponible (4 centroides de 4 dimensiones; no aplica el concepto de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 4 columnas por fila) |
| Tipos de cuantizacion | no disponible (artefacto `joblib` con floats de precisión nativa) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (pipeline completo serializado con joblib) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline determinista de dos etapas: estandarización z-score de las cuatro variables de entrada y K-Means con `n_clusters=4`, `n_init=10` y `random_state=42`. El logaritmo del ratio de asequibilidad se calcula fuera del pipeline, antes de la estandarización. No hay capa neuronal, atención ni mecanismo de aprendizaje profundo; el "entrenamiento" consiste en la minimización de la inercia intra-cluster sobre 1.210 filas.

Los datos provienen del dataset de asequibilidad de la vivienda de Kaggle (26 países, 1977-2024), limpiado en una fase previa del curso: se eliminaron los años de hiperinflación de Israel, Croacia y Eslovenia y los dos primeros años de cada país, pasando de 1.326 a 1.210 filas sin valores ausentes. Se añadieron dos variables en la fase de clustering: el log de la asequibilidad relativa a la media histórica del país y el momento de la asequibilidad respecto a la media de los tres últimos años. Se compararon K-Means, clustering jerárquico (Ward) y DBSCAN sobre las mismas cuatro variables estandarizadas; el acuerdo entre K-Means y Ward fue de ARI = 0,35, y DBSCAN produjo un único cluster denso más un 5 % de ruido, lo que motivó la elección de K-Means. No se emplearon técnicas de RLHF, DPO ni ajuste supervisado.

## Capacidades

- Asignación de un país-año a uno de cuatro regímenes de mercado mediante `model.predict(X)`, usando el centroide más cercano.
- Etiquetado descriptivo de fases del ciclo inmobiliario: crecimiento estable y asequible (30,1 % de los datos), corrección de precios (17,3 %), meseta cara (34,7 %) y auge de precios (17,9 %).
- Comparación de ciclos entre países y décadas con un vocabulario homogéneo.
- Entrada tabular estricta: requiere un `pandas.DataFrame` con exactamente las columnas `log_afford_vs_own_avg`, `afford_momentum_pct`, `real_hpi_change_pct` y `real_income_change_pct`.
- Sin etiqueta de ruido: toda entrada se asigna a uno de los cuatro regímenes, incluidos años atípicos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Análisis de política de vivienda en ministerios y bancos centrales: etiquetar el régimen de un año concreto (por ejemplo, "España 2006 fue un auge de precios") para contextualizar informes y notas de coyuntura con una nomenclatura consistente.
- Estudios comparados de ciclos inmobiliarios: agrupar series históricas de varios países en las mismas cuatro categorías para identificar sincronías y desfases temporales entre mercados.
- Docencia e investigación en economía urbana: usar el pipeline como ejemplo reproducible de clustering no supervisado sobre datos socioeconómicos reales, con hiperparámetros y semilla documentados.
- Construcción de indicadores de alerta temprana descriptivos: marcar años clasificados como "auge de precios" (precios reales +10,1 % anual frente a rentas +2,5 %) para revisión manual por parte de analistas, sin uso predictivo.
- Segmentación de paneles de datos para modelos posteriores: usar la etiqueta de régimen como variable categórica en análisis econométricos o como estratificación en validaciones cruzadas.
- Comunicación pública y visualización: traducir series complejas de precios y rentas a cuatro categorías interpretables para notas de prensa o dashboards institucionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas de clustering: acuerdo K-Means frente a Ward con ARI = 0,35, y un DBSCAN que colapsa en un solo cluster denso más un 5 % de ruido. No hay métricas de silueta, Davies-Bouldin ni validación externa documentadas en la información proporcionada.

## Requisitos de hardware

- No requiere GPU: el artefacto es un pipeline de scikit-learn con cuatro centroides de cuatro dimensiones.
- VRAM estimada: inapropiado el concepto; el modelo cabe en unos pocos kilobytes en memoria RAM.
- CPU: cualquier procesador moderno es suficiente; la inferencia es una operación de distancia euclídea sobre cuatro dimensiones.
- Cabe en cualquier equipo de consumo, incluidos portátiles de gama baja y entornos en la nube de nivel gratuito.
- Despliegue: carga directa con `joblib.load()` en Python 3.14 con scikit-learn 1.9.0, pandas 3.0.3, numpy 2.4.6 y joblib 1.5.3; también puede servirse mediante FastAPI o un script batch. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma publicada; por la naturaleza del cálculo, la latencia por fila es del orden de microsegundos y el throughput depende únicamente del preprocesado de pandas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iaac-maai/2627-t1-aim1-g08-housing-market-regime-clustering | K-Means (k = 4) sobre 4 variables | 4 centroides | no aplica | MIT | Hugging Face |
| iaac-maai/day2-group8-affordability | Modelo del mismo equipo orientado a predicción de asequibilidad | no disponible | no aplica | no disponible | Hugging Face |
| Clustering jerárquico (Ward) sobre las mismas variables | Alternativa evaluada en la model card | no aplica | no aplica | no aplica | Implementación en scikit-learn |
| DBSCAN sobre las mismas variables | Alternativa evaluada en la model card | no aplica | no aplica | no aplica | Implementación en scikit-learn |

## Limitaciones y advertencias

- No es un modelo predictivo: los regímenes describen un año, no anticipan el siguiente; la model card excluye explícitamente el pronóstico de precios y las decisiones de inversión.
- No permite comparar niveles de asequibilidad entre países: las variables son relativas a la historia de cada país y los índices subyacentes no son comparables entre sí.
- Ámbito exclusivamente nacional: no se ajustó con datos de ciudades, regiones ni propiedades individuales.
- Cobertura limitada a 26 países con historia suficiente; países fuera del entrenamiento o con pocos años de datos no son utilizables, ya que la variable principal requiere una media histórica de referencia.
- Sensibilidad a la ingeniería de variables: el logaritmo de la asequibilidad relativa debe calcularse fuera del pipeline, y un error en ese paso invalida la asignación de régimen.
- Acuerdo moderado con Ward (ARI = 0,35) y colapso de DBSCAN en un único cluster: la estructura de cuatro grupos es una elección de modelado, no una propiedad inequívoca de los datos.
- Sin etiqueta de ruido: años atípicos se fuerzan a uno de los cuatro regímenes, lo que puede producir etiquetas engañosas en episodios extremos.
- Dependencia de versiones concretas de librerías (scikit-learn 1.9.0, pandas 3.0.3, numpy 2.4.6, Python 3.14); la carga del `joblib` puede fallar o comportarse de forma distinta con otras versiones.
- Licencia MIT para el artefacto, pero el dataset subyacente se distribuye con CC BY-SA 4.0, lo que impone obligaciones de atribución y compartir igual sobre los datos derivados.
- Riesgo de sesgo por la composición del panel: predominio de países OCDE y exclusión de años de hiperinflación, lo que puede infrarepresentar dinámicas de mercados emergentes.
- Sin validación externa ni benchmarks publicados; el uso en producción requeriría una evaluación propia de la estabilidad de los clusters.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g08-housing-market-regime-clustering
- Dataset etiquetado: https://huggingface.co/datasets/iaac-maai/day3-group8-housing-market-regimes
- Repositorio GitHub del análisis completo: https://github.com/iaac-maai/Group08_Day03_AI-Methods
- Notebook de aprendizaje no supervisado: https://github.com/iaac-maai/Group08_Day03_AI-Methods/blob/main/notebook/unsupervised_learning.ipynb
- Repositorio de limpieza de datos (Day 1): https://github.com/iaac-maai/Group8-day1-assignment
- Dataset original en Kaggle: https://www.kaggle.com/code/tolstoyjustin/forecasting-housing-affordability-to-2035/input
- Modelo de predicción de asequibilidad del mismo equipo: https://huggingface.co/iaac-maai/day2-group8-affordability
