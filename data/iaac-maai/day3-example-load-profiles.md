# iaac-maai/day3-example-load-profiles

## Resumen

`iaac-maai/day3-example-load-profiles` es un modelo de clustering no supervisado publicado por el equipo del curso AI Methods I del IAAC (Institute for Advanced Architecture of Catalonia) como ejemplo resuelto de la asignatura. No es un modelo de lenguaje: es un pipeline de scikit-learn (`Normalizer` con norma L1 seguido de `KMeans` con k=4) que clasifica un día completo de consumo eléctrico residencial (24 valores horarios en kW) en uno de cuatro perfiles típicos de uso diario.

El modelo se entrenó con 1.411 días completos medidos en una única vivienda en Sceaux (cerca de París) entre diciembre de 2006 y noviembre de 2010, procedentes del dataset público Individual Household Electric Power Consumption de Hebrail y Berard (UCI). La normalización L1 hace que el agrupamiento dependa exclusivamente de la forma de la curva diaria (reparto porcentual del consumo por hora) y no del volumen total, lo que permite identificar patrones como "día laborable con casa vacía" o "nadie en casa".

Su relevancia es doble: por un lado, sirve como plantilla de cómo documentar un modelo de clustering con model card completa; por otro, demuestra una aplicación práctica de aprendizaje no supervisado al entorno construido, como etiquetar días en datos de contadores para detectar periodos de vacaciones o cuantificar días con vivienda vacía.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: `Normalizer(norm="l1")` + `KMeans(n_clusters=4, n_init=10, random_state=42)` |
| Parámetros totales | No aplica (modelo de clustering, no paramétrico en el sentido de redes neuronales); 4 centroides x 24 dimensiones |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica; la entrada es un vector fijo de 24 características (una por hora) |
| Tipos de cuantización | No aplica |
| Idiomas soportados | No disponible (modelo numérico, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (pipeline completo de scikit-learn, 8 KB) |

## Arquitectura y entrenamiento

El modelo es un pipeline de dos etapas de scikit-learn. Primero, un `Normalizer(norm="l1")` divide cada fila (día) por la suma de sus 24 valores, de modo que cada característica representa la fracción del consumo diario correspondiente a esa hora. Después, un `KMeans` con `n_clusters=4`, `n_init=10` y `random_state=42` agrupa los días en cuatro centroides. No se aplica `StandardScaler` porque las 24 columnas comparten unidad (kW). El pipeline se serializó con joblib en un único archivo de 8 KB, con versiones de referencia scikit-learn 1.9.1, pandas 3.0.6, numpy 2.5.3 y Python 3.12.3.

Los datos de entrenamiento provienen de aproximadamente 2 millones de lecturas por minuto de `Global_active_power`, agregadas a promedios horarios (una hora se marca como ausente si tiene menos de 45 minutos válidos) y después a filas diarias, conservando solo los 1.411 días con las 24 horas completas. La elección de k no está respaldada por métricas internas: el silhouette score es bajo en todo el rango (0,13 con k=2 y 0,10 con k=4) y la curva del codo no muestra un quiebre claro, porque los hábitos diarios forman un continuo. Se eligió k=4 por interpretabilidad. La estabilidad se evaluó con el adjusted Rand index: ARI medio de 0,98 (mínimo 0,96) con 10 semillas aleatorias y ARI medio de 0,85 (mínimo 0,45) con 10 submuestras aleatorias del 80% de los días.

## Capacidades

- Agrupamiento no supervisado de días completos de consumo eléctrico en cuatro perfiles: día laborable con casa ocupada por la mañana (33,5% de los días), día completo en casa (26,3%), día laborable con casa vacía (25,6%) y día sin nadie en casa (14,7%).
- Detección de la forma de la curva diaria independientemente del consumo total, gracias a la normalización L1.
- Etiquetado de nuevos días mediante `model.predict(X)`, donde `X` es un `pandas.DataFrame` con exactamente 24 columnas `h00`…`h23`, sin valores ausentes y no negativos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo numérico de clustering.
- No predice el volumen de consumo diario; solo la forma de la curva.

## Casos de uso

- Etiquetado de días en datos de contadores inteligentes: aplicar `model.predict` sobre los perfiles horarios de una vivienda para clasificar cada día en uno de los cuatro perfiles y construir series temporales de ocupación.
- Detección de periodos de vacaciones: el clúster 3 ("nadie en casa") concentra el 55% de los días de agosto y el 28% de los de julio; un aumento sostenido de días asignados a ese clúster puede señalar ausencias prolongadas.
- Cuantificación de días con vivienda vacía para gestión energética: contar los días laborables asignados al clúster 2 ("casa vacía") permite estimar cuántos días al año son candidatos a reducir la consigna de calefacción durante el día.
- Segmentación de días para tarifas o programas de demanda: separar días laborables con picos en 7:00 y 21:00 de días con consumo continuo facilita diseñar estrategias de desplazamiento de carga.
- Docencia y formación: el modelo sirve como ejemplo resuelto de pipeline de clustering con model card completa para estudiantes de aprendizaje automático aplicado al entorno construido.
- Validación de calidad de datos de contadores: días cuya curva no encaja bien en ningún perfil pueden revisarse como posibles anomalías de medición o cambios de hábitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Como métricas propias del modelo se documentan el silhouette score (0,13 con k=2 y 0,10 con k=4) y la estabilidad mediante adjusted Rand index (0,98 de media con 10 semillas; 0,85 de media con submuestras del 80%).

## Requisitos de hardware

- VRAM: no aplica; el modelo es un pipeline de scikit-learn de 8 KB que se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier equipo consumer: el archivo `model.joblib` ocupa 8 KB y la inferencia sobre 1.411 días es trivial en CPU.
- Opciones de despliegue: carga directa con `joblib.load` en Python 3.12 con scikit-learn 1.9.1, pandas 3.0.6 y numpy 2.5.3; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza del modelo (KMeans con 4 centroides sobre vectores de 24 dimensiones), el coste de inferencia es despreciable.

## Comparativa con modelos similares

| Modelo | Tarea | Algoritmo | Número de grupos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iaac-maai/day3-example-load-profiles | Clustering de perfiles diarios de consumo eléctrico | Normalizer L1 + KMeans | 4 | MIT | Hugging Face |
| Alternativas de clustering de perfiles de carga | Clustering de curvas de carga | KMeans, GMM, jerárquico, etc. | Variable | Variable | No disponible en la información proporcionada |

No se dispone de información sobre modelos comparables concretos en la documentación facilitada.

## Limitaciones y advertencias

- Entrenado con datos de una única vivienda en Sceaux (Francia) entre 2006 y 2010; no generaliza a otros tipos de edificio (oficinas, escuelas, comercios) ni a distritos completos, aunque el modelo forzará igualmente cualquier entrada a uno de los cuatro perfiles.
- No cubre viviendas con equipamiento muy distinto (carga de coche eléctrico nocturna, bombas de calor, fotovoltaica en cubierta), ya que esas curvas no estaban en los datos.
- No predice el consumo total diario: solo agrupa por la forma de la curva.
- No debe usarse para tomar decisiones sobre una vivienda o sus ocupantes concretos.
- El silhouette score es bajo en todo el rango de k y no existe un número natural de clústeres; la elección de k=4 responde a criterios de interpretabilidad, no a una separación clara de los datos.
- La estabilidad frente a submuestras es menor (ARI mínimo de 0,45 con submuestras del 80%), por lo que los límites entre perfiles pueden variar con datos nuevos.
- Requiere exactamente 24 columnas `h00`…`h23` sin valores ausentes y no negativos; no hay tratamiento de valores faltantes en el pipeline.
- Licencia MIT: permite uso comercial, pero el modelo es un ejemplo docente y no está validado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/day3-example-load-profiles
- Dataset con el clúster de cada día: https://huggingface.co/datasets/iaac-maai/2627-t1-aim1-example-daily-load-profiles
- Repositorio GitHub del curso (notebook `Day_3/docs/application_of_unsupervised_learning.ipynb`): https://github.com/iaac-maai/2627-t1-aim1-course
- Dataset original en UCI: https://archive.ics.uci.edu/dataset/235/individual+household+electric+power+consumption
- Dataset original en Kaggle: https://www.kaggle.com/datasets/uciml/electric-power-consumption-data-set
- Imagen de los cuatro perfiles: https://huggingface.co/iaac-maai/2627-t1-aim1-example-load-profile-clustering/resolve/main/load_profiles.png
