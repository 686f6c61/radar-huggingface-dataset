# iaac-maai/2627-t1-aim1-g07-king-county-house-typology-clustering

## Resumen

Este "modelo" es en realidad un pipeline de scikit-learn (`StandardScaler` + `KMeans`, k=4) publicado en Hugging Face por el equipo 7 del curso AI Methods I del máster MaAI del IAAC (2026/27). No es un modelo de lenguaje ni una red neuronal: es un agrupamiento no supervisado que asigna una vivienda unifamiliar del condado de King (Washington) a uno de cuatro tipos constructivos (bungalós de posguerra, casas de mediados de siglo con sótano, viviendas compactas nuevas de dos plantas y grandes casas suburbanas premium) a partir de nueve variables físicas del edificio.

El interés es práctico y de nicho: permite a arquitectos, planificadores o municipios describir un parque residencial en tipologías reconocibles, por ejemplo para priorizar qué tipo de vivienda abordar primero en un programa de rehabilitación energética. Se entrenó sobre 21.418 ventas de vivienda unifamiliar en King County entre mayo de 2014 y mayo de 2015, procedentes del dataset público "House Sales in King County, USA" (licencia CC0).

Es relevante ahora como ejemplo reproducible de un flujo completo de ciencia de datos (limpieza, ingeniería de features, comparación de algoritmos, elección de k) empaquetado como artefacto `joblib` listo para inferencia. Su alcance es deliberadamente limitado: no predice precios, no evalúa propiedades individuales y no generaliza fuera de su área y periodo de entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: `StandardScaler` + `KMeans` (clustering no supervisado) |
| Parametros totales | No aplica (algoritmo de partición; 4 centroides en 9 dimensiones) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (entrada tabular de 9 columnas por fila) |
| Tipos de cuantizacion | No disponible (no aplica a un modelo de clustering) |
| Idiomas soportados | No aplica (entrada numérica; documentación en inglés) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (pipeline completo serializado con joblib) |

## Arquitectura y entrenamiento

El artefacto es un `Pipeline([("scale", StandardScaler()), ("kmeans", KMeans(n_clusters=4, n_init=10, random_state=42))])`. La entrada son nueve features numéricas en un orden fijo: `log_sqft_living`, `log_sqft_lot`, `floors`, `bedrooms`, `bathrooms`, `has_basement`, `grade`, `condition` y `age`. Las dos primeras exigen que el usuario calcule el log10 de la superficie habitable y de la parcela antes de llamar a `predict`, porque ambas distribuciones están fuertemente sesgadas a la derecha. El escalado se aplica dentro del pipeline.

El entrenamiento usó 21.418 viviendas unifamiliares tras eliminar 18 filas con valores imposibles y quedarse con la última venta de las 177 casas vendidas dos veces. Se añadieron `age`, `has_basement` y los logaritmos de superficies. El precio, la localización, el frente al agua, las vistas y la reforma se reservaron solo para interpretar los clústeres. Se comparó K-Means con clustering jerárquico (Ward) sobre una muestra aleatoria de 5.000 casas con k=4, obteniendo un ARI de 0,63: tres grupos coinciden casi uno a uno y Ward divide de forma distinta las casas nuevas grandes. La elección de k se exploró entre 2 y 10, con silueta baja y plana (0,21–0,26).

## Capacidades

- Asignación de una vivienda unifamiliar a uno de cuatro tipos constructivos mediante `predict`, que devuelve el número de clúster (0–3) más cercano al centroide.
- Descripción agregada de un parque residencial: proporción de cada tipología en un barrio o municipio.
- Segmentación interpretable con medianas documentadas por clúster (superficie, edad, plantas, baños, presencia de sótano, grado).
- No hay etiqueta de ruido: toda vivienda recibe un clúster.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No soporta lenguaje natural: la entrada es exclusivamente tabular numérica.

## Casos de uso

- Priorización de rehabilitación energética: clasificar el parque de viviendas de un municipio en las cuatro tipologías y calcular qué porcentaje son bungalós de posguerra (29,8 % en los datos de entrenamiento), candidatos habituales a mejora de envolvente.
- Análisis de stock residencial para planes urbanísticos: describir la mezcla tipológica de un área y compararla con la media del condado para detectar desequilibrios.
- Estudios académicos de morfología residencial: usar los centroides como referencia reproducible en trabajos sobre tipologías de vivienda unifamiliar en el área de Seattle.
- Segmentación previa a modelos predictivos: asignar tipología como variable categórica antes de entrenar modelos de consumo, precio o riesgo, siempre con cautela porque el precio no fue entrada.
- Herramienta docente: ejemplo completo y reproducible de pipeline de clustering con limpieza, ingeniería de features y comparación de algoritmos para cursos de ciencia de datos.
- Comunicación con stakeholders no técnicos: traducir estadísticas de superficies y antigüedad a cuatro etiquetas comprensibles ("bungaló de posguerra", "casa premium suburbana") para informes y presentaciones.
- Filtrado de carteras inmobiliarias: etiquetar listados unifamiliares de King County por tipología para agrupar inventario en un portal o CRM interno.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo K-Means vs Ward (ARI, muestra de 5.000 casas, k=4) | 0,63 |
| Silueta para k=2–10 | 0,21–0,26 (baja y plana) |
| Tamaño del conjunto de entrenamiento | 21.418 viviendas |

No se han publicado resultados de benchmarks comparativos con otros modelos de clustering en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el pipeline es trivial (escalado + distancia a 4 centroides en 9 dimensiones); funciona en cualquier portátil sin GPU.
- VRAM estimada: 0 GB; no requiere GPU.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier equipo consumer, incluidos Raspberry Pi y entornos serverless de mínimos recursos.
- Despliegue: Python 3.11.12 con scikit-learn 1.9.1, pandas 3.0.6, numpy 2.4.6 y joblib 1.6.0; se puede servir con FastAPI, Flask o como función en un notebook.
- Latencia y throughput: no publicados; por la naturaleza del algoritmo, la inferencia por lotes de decenas de miles de filas es cuestión de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | k | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Team 7, IAAC MaAI) | K-Means sobre 9 features | 4 | Tabla de 9 columnas | MIT | Hugging Face + GitHub |
| Clustering jerárquico Ward del mismo estudio | Ward | 4 | Mismas 9 features | No especificada | Solo en el repositorio del análisis |
| Modelos de predicción de precio sobre el mismo dataset (p. ej. regresiones públicas en Kaggle) | Supervisado (regresión) | No aplica | Features del dataset King County | Variable | Kaggle |

No se dispone de comparativas publicadas frente a otros pipelines de clustering de tipologías de vivienda en la información proporcionada.

## Limitaciones y advertencias

- Sesgo geográfico y temporal: entrenado solo con viviendas unifamiliares de King County vendidas entre 2014 y 2015; no generaliza a otras regiones, países ni a construcciones muy posteriores.
- Excluye apartamentos, bloques adosados y edificios comerciales o de uso mixto.
- No predice precio ni valora propiedades: el precio no fue entrada y los clústeres no son bandas de precio.
- No debe usarse para juzgar la calidad de una propiedad concreta ni para tomar decisiones sobre propietarios individuales.
- Entradas fuera de los rangos de entrenamiento (superficie habitable 370–13.540 sqft, parcela 520–1.651.359 sqft, plantas 1–3,5, dormitorios 1–10, baños 0,5–8, grado 3–13, condición 1–5, edad −1–115) reciben un clúster, pero sin significado fiable.
- La silueta baja (0,21–0,26) indica fronteras difusas entre clústeres; no conviene tratarlos como categorías naturales indiscutibles.
- El usuario debe calcular los logaritmos de superficie antes de predecir y respetar el orden exacto de las nueve columnas.
- Dependencia de versiones concretas de scikit-learn, pandas, numpy y joblib; cargar el `joblib` con versiones muy distintas puede fallar o alterar resultados.
- Licencia MIT: permite uso comercial, pero sin garantías; el dataset de origen es CC0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g07-king-county-house-typology-clustering
- Repositorio GitHub del análisis completo: https://github.com/iaac-maai/group7_day3_assignment
- Dataset con los clústeres: https://huggingface.co/datasets/iaac-maai/day3-group7-king-county-house-typologies
- Dataset original (Kaggle): https://www.kaggle.com/datasets/harlfoxem/housesalesprediction
