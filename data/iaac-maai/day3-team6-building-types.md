# iaac-maai/day3-team6-building-types

## Resumen

`iaac-maai/day3-team6-building-types` es un modelo de agrupamiento (clustering) no supervisado publicado en Hugging Face por el equipo formado por Chloe Hraibeh, Jeff El Khoury y Luca Obejdeanu en el marco del curso AI Methods I del máster MaAI del IAAC (2026/27). No es un modelo de lenguaje: es un pipeline de scikit-learn que asigna edificios existentes de Seattle a una de cuatro tipologías físicas de edificio utilizando únicamente su forma y su antigüedad (número de plantas, superficie por planta, año de construcción y proporción de aparcamiento).

El problema que resuelve es operativo: un equipo municipal que prepara un programa de rehabilitación energética necesita agrupar un parque inmobiliario grande en unas pocas categorías manejables para redactar un paquete de medidas por tipo y decidir por cuál empezar. El modelo se ajustó con KMeans sobre 3.211 edificios del informe de benchmarking energético de Seattle de 2016, tras imputación por mediana, transformación log10 de plantas y superficie por planta, y estandarización.

Es relevante ahora como ejemplo didáctico de segmentación aplicada al entorno construido y por su advertencia explícita de alcance: las tipologías explican solo el 6 % de las diferencias en logaritmo del consumo energético, de modo que el modelo sirve para clasificar formas edificatorias, no para predecir energía. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: imputación por mediana + log10 (plantas y superficie por planta) + StandardScaler + KMeans |
| Parametros totales | no disponible (no es una red neuronal; KMeans con n_clusters=4 sobre 4 variables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponibles (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (pipeline completo serializado con joblib) |

## Arquitectura y entrenamiento

El modelo es un `KMeans` con `n_clusters=4`, `n_init=10` y `random_state=42`, envuelto en un `Pipeline` de scikit-learn que aplica, en este orden, imputación por mediana de valores ausentes, log10 sobre `number_of_floors` y `gfa_per_floor_m2`, y `StandardScaler` sobre las cuatro columnas de entrada. No requiere un asignador aparte: KMeans asigna edificios nuevos con `.predict()`, sin etiqueta de ruido, de modo que todo edificio recibe uno de los cuatro tipos. El artefacto guardado (`model.joblib`) contiene el pipeline completo ya ajustado.

Los datos de entrenamiento proceden del 2016 Building Energy Benchmarking de Seattle (dominio público, City of Seattle), con 3.211 edificios no residenciales y multifamiliares de más de 20.000 pies cuadrados (unos 1.860 m2). Las características usadas son solo forma y edad; energía, emisiones, proporción de gas, puntuación ENERGY STAR, uso y localización se reservaron para validar los clústeres a posteriori. La superficie total se excluyó porque, tras el logaritmo, es la suma de plantas y superficie por planta. Se aplicó PCA sobre las cuatro columnas escaladas (37 %, 30 %, 19 % y 13 % de la varianza) y t-SNE para inspección visual. El entorno de referencia es Python 3.12, scikit-learn 1.9.1, pandas 3.0.6, numpy 2.5.3, scipy 1.18.1 y joblib 1.6.0.

## Capacidades

- Agrupamiento no supervisado de edificios en cuatro tipologías físicas a partir de cuatro variables numéricas.
- Asignación de edificios nuevos a un tipo mediante `.predict()`, sin reentrenamiento.
- Imputación automática de valores ausentes con la mediana del conjunto de entrenamiento.
- Interpretabilidad directa: cada clúster tiene nombre, tamaño, medianas de forma y perfil en desviaciones estándar.
- Validación externa con variables no usadas en el ajuste (uso, emisiones, proporción de gas, localización).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Segmentación de un parque inmobiliario municipal para un programa de rehabilitación: el modelo clasifica cada edificio en uno de los cuatro tipos y permite redactar un paquete de medidas por tipo (por ejemplo, envolvente y climatización para bloques de vivienda recientes frente a cubiertas y ventilación para naves de una planta).
- Priorización de intervenciones por emisiones: los tipos 1 y 3 concentran el 33 % y las mayores emisiones por m2 (12,4 kg CO2e/m2), lo que permite decidir por qué tipología empezar con datos objetivos.
- Análisis exploratorio de un registro edificatorio: aplicar el pipeline a un CSV con las cuatro columnas produce etiquetas de tipo listas para cruzar con consumos, usos o distritos.
- Docencia y prototipado rápido: al ser un pipeline de scikit-learn de pocos kilobytes, sirve como ejemplo reproducible de clustering aplicado al entorno construido en cursos de ciencia de datos.
- Comunicación con agentes no técnicos: los nombres de clúster ("recent apartment blocks", "large one storey sheds", "buildings with built-in parking", "pre-war low-rise") facilitan presentar resultados a planificadores urbanos.
- Filtro previo en estudios energéticos: usar el tipo como variable de estratificación antes de muestrear edificios para auditorías detalladas, dado que los tipos no predicen consumo pero sí describen forma y época.
- Detección de edificios atípicos: aunque el modelo siempre asigna un tipo, comparar la distancia al centroide permite señalar edificios que no encajan en ninguna categoría (centros de datos, torres muy altas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta únicamente métricas de validación cualitativa y descriptiva: los tipos explican el 6 % de las diferencias en logaritmo del consumo energético, y la validación con columnas no vistas muestra coherencias como el 80 % de uso multifamiliar en el clúster 0, el 82 % en el grupo "Other" del clúster 1, el 41 % de proporción de gas en el clúster 3 y el mayor consumo del clúster 2 (168 kWh/m2).

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU. El artefacto `model.joblib` ocupa unos pocos kilobytes y el repositorio completo 0,0 GB.
- CPU: cualquier procesador moderno es suficiente; la inferencia es una transformación de cuatro columnas y una asignación a cuatro centroides.
- GPU recomendadas: ninguna. No hay soporte ni beneficio de CUDA.
- Cabe en cualquier equipo, incluidos portátiles de gama baja y entornos en la nube de un solo núcleo.
- Despliegue: Python con scikit-learn y joblib (versiones de referencia: scikit-learn 1.9.1, pandas 3.0.6, numpy 2.5.3, scipy 1.18.1, joblib 1.6.0); también puede servirse tras una API mínima (FastAPI, Flask) o integrarse en un notebook.
- Latencia y throughput: no disponibles de forma medida; por la naturaleza del cálculo (cuatro operaciones vectoriales y una asignación KMeans) la latencia por edificio es del orden de microsegundos y el throughput de miles de edificios por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| iaac-maai/day3-team6-building-types | KMeans (sklearn) sobre 4 variables | 4 centroides | no aplica | Explica 6 % de la varianza en log energía | MIT | Hugging Face, 0 descargas |
| KMeans estándar de scikit-learn | Algoritmo genérico | configurable | no aplica | Depende del dataset | BSD-3 | Incluido en scikit-learn |
| DBSCAN / HDBSCAN | Clustering por densidad | configurable | no aplica | Detecta ruido y formas no esféricas | BSD-3 | scikit-learn / hdbscan |
| Modelos de predicción energética (p. ej. regresión sobre UrbanLand) | Supervisado | variable | no aplica | Orientado a predecir consumo, no a tipificar | variable | no disponible |

La comparación con modelos de lenguaje o de predicción energética no es pertinente: este artefacto es un agrupador específico de un dataset concreto y su valor comparativo reside en la reproducibilidad del pipeline y en la validación externa de los clústeres, no en métricas de precisión frente a alternativas.

## Limitaciones y advertencias

- No predice el consumo energético de un edificio: los tipos explican solo el 6 % de las diferencias en logaritmo del consumo.
- No debe usarse para clasificar, ordenar o juzgar propietarios o edificios concretos.
- Entrenado solo con Seattle y el año 2016; no es extrapolable a otras ciudades ni a otros años sin reajuste.
- Solo cubre edificios de más de 20.000 pies cuadrados (unos 1.860 m2); los edificios pequeños quedan fuera del dominio.
- Asigna siempre uno de los cuatro tipos, incluso a edificios muy distintos de los del entrenamiento (centros de datos, torres muy altas), sin señal de incertidumbre ni etiqueta de ruido.
- Posibles sesgos derivados del registro municipal: solo incluye edificios sujetos al benchmarking y excluye los 165 marcados como no conformes.
- Dependencia de versiones concretas de scikit-learn, pandas, numpy, scipy y joblib; cargar el `.joblib` con versiones distintas puede fallar o alterar resultados.
- Licencia MIT permite uso comercial, pero el modelo es un trabajo de curso sin garantías de mantenimiento ni soporte.
- No procesa texto ni imágenes; no tiene capacidades multilingües ni de agente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/iaac-maai/day3-team6-building-types
- Dataset agrupado en Hugging Face: https://huggingface.co/datasets/iaac-maai/day3-team6-seattle-building-types
- Repositorio GitHub del análisis completo: https://github.com/iaac-maai/6-day3-assignment
- Repositorio GitHub de limpieza de datos (Day 1): https://github.com/iaac-maai/6-day1-assignment
- Dataset original en Kaggle (City of Seattle): https://www.kaggle.com/datasets/city-of-seattle/sea-building-energy-benchmarking
