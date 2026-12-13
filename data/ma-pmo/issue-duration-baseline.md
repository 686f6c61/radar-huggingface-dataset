# ma-pmo/issue-duration-baseline

## Resumen

Issue Duration Baseline es un conjunto de cuatro modelos de regresión por cuantiles (P10, P50, P80 y P90) que estiman los días que transcurren desde el inicio del trabajo en una incidencia de Jira hasta su resolución. Lo desarrolla el proyecto MA-PMO y se distribuye a través de Hugging Face con la librería scikit-learn. No es un modelo de lenguaje: es un modelo tabular de regresión pensado para alimentar previsiones de cronograma basadas en simulación de Monte Carlo, donde cada tarea aporta una distribución de duración en lugar de una estimación puntual.

El modelo resuelve un problema concreto de gestión de proyectos: las fechas de compromiso ("estará listo el X") suelen calcularse con duraciones medias que ignoran la dispersión real. Al predecir cuantiles, permite responder preguntas del tipo "hay un 80% de probabilidad de que esta incidencia esté resuelta en N días" y agregar esas distribuciones para obtener fechas de finalización con niveles de confianza. Se entrena sobre el dataset público ma-pmo/jira-issue-duration y se publica como referencia base para investigación sobre tiempos de ciclo.

Técnicamente son cuatro `HistGradientBoostingRegressor` independientes, uno por cuantil, entrenados sobre log(1 + días) con 18 características numéricas y calibrados mediante conformal prediction de una cara. El modelo es pequeño (el repositorio ocupa 0,0 GB), se carga con skops y no requiere GPU. Su relevancia actual radica en que ofrece una línea base reproducible y calibrada para un problema ubicuo en ingeniería de software, con métricas de cobertura verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles (HistGradientBoostingRegressor de scikit-learn), cuatro modelos independientes con pérdida de cuantil |
| Parametros totales | no disponible (modelo de árboles; no aplica recuento de parámetros neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 18 características numéricas) |
| Tipos de cuantizacion | no aplica; los pesos se distribuyen en formato skops |
| Idiomas soportados | no disponible (modelo tabular, sin procesamiento de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | skops (un archivo `model_p10.skops`, `model_p50.skops`, `model_p80.skops`, `model_p90.skops`) más `metrics.json` con metadatos y calibración |

## Arquitectura y entrenamiento

Cada cuantil se modela con un `HistGradientBoostingRegressor` de scikit-learn configurado con pérdida de cuantil, entrenado sobre la transformación log(1 + días) y las 18 características numéricas del dataset ma-pmo/jira-issue-duration. Los cuatro modelos se ajustan sobre el 80% más antiguo del split de entrenamiento. El 20% más reciente de ese mismo split se reserva para calibrar cada cuantil: se calcula el desplazamiento (split conformal, una cara) que hace que la cobertura sea correcta en esa ventana y se almacena en `metrics.json` bajo `calibration.log_shift`, aplicándose antes de la transformación inversa `expm1`.

Como los cuantiles se ajustan por separado, pueden cruzarse en aproximadamente el 3% de las incidencias. Para evitarlo se aplica reordenación (rearrangement; Chernozhukov, Fernández-Val y Galichon, *Econometrica* 2010), ordenando las cuatro predicciones por fila. Las predicciones se recortan a un máximo de 365 días, que es la ventana temporal cubierta por los datos. El modelo no incorpora características de persona ni de esfuerzo: la variable objetivo son días naturales, incluyendo esperas, revisiones y fines de semana.

## Capacidades

- Predicción de cuatro cuantiles (P10, P50, P80, P90) de días hasta la resolución de una incidencia a partir de su estado al iniciarse el trabajo y del histórico del proyecto.
- Generación de fechas de compromiso con nivel de confianza ("80% probable que esté hecho antes de").
- Aporte de distribuciones por tarea para simulaciones de Monte Carlo de cronogramas.
- Línea base reproducible para investigación sobre tiempos de ciclo y planificación ágil.
- Funcionamiento en CPU, sin dependencia de GPU ni de infraestructura de inferencia neuronal.
- Integración sencilla en Python mediante `skops.io.load` y `huggingface_hub`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo tabular de regresión.

## Casos de uso

- Planificación de sprints con intervalos de confianza: para cada incidencia del backlog se obtiene su P50 y P80 de duración y se agregan para estimar cuánto trabajo cabe en un sprint con un nivel de confianza dado, en lugar de usar una media histórica.
- Fechas de entrega comprometidas: al iniciar un proyecto, se alimenta cada tarea con sus características y se calcula la fecha de finalización P80 combinando las distribuciones individuales en una simulación de Monte Carlo.
- Gestión de expectativas con stakeholders: cuando un responsable pregunta cuándo estará lista una funcionalidad, el modelo devuelve un rango P10-P90 en lugar de una fecha única, lo que permite comunicar riesgo de forma explícita.
- Detección temprana de tareas anómalamente largas: las incidencias con P80 muy superior al resto del backlog se identifican al inicio del trabajo y se pueden descomponer o priorizar antes de que se conviertan en cuello de botella.
- Investigación sobre tiempos de ciclo: sirve como referencia calibrada para comparar nuevas técnicas de predicción de duración sobre el dataset ma-pmo/jira-issue-duration, con métricas de cobertura y pinball loss reproducibles.
- Recalibración por equipo: el propio modelo documenta que la cobertura por organización varía entre el 54% y el 90%, por lo que sirve como punto de partida para ajustar la calibración con el histórico reciente de un equipo concreto.
- Análisis de capacidad y roadmap: al proyectar un conjunto de épicas con sus distribuciones de duración se obtienen escenarios P50 y P80 del roadmap, útiles para decidir contrataciones o reasignaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (trabajo iniciado entre 2018-05 y 2021-01, nunca visto en entrenamiento). La cobertura es la proporción de incidencias de test resueltas antes del cuantil predicho; la pinball loss se calcula sobre log(1 + días) y se promedia sobre los cuatro cuantiles.

| Predictor | P10 | P50 | P80 | P90 | P10-P90 contiene | Pinball loss media |
|---|---|---|---|---|---|---|
| Cuantiles de todas las duraciones de train | 7,1% | 40,4% | 74,8% | 87,9% | 81,0% | 0,487 |
| Registro histórico del propio proyecto en T (mediana, P80) | - | 41,3% | 70,4% | - | - | 0,475 |
| Modelo sin paso de calibración | 11,2% | 52,6% | 80,5% | 90,2% | 79,1% | 0,433 |
| **Modelo** | 11,2% | **51,7%** | **80,8%** | **91,0%** | **80,1%** | **0,433** |

Bootstrap emparejado por proyectos (1.000 remuestreos), diferencia modelo menos referencia en pinball loss media: frente a cuantiles de todo el train, -0,054 [-0,076, -0,034]; frente al registro histórico del proyecto en P50 y P80, -0,059 [-0,089, -0,030]. El trabajo tardó más en el periodo de test que en entrenamiento, por lo que los cuantiles históricos cubren de menos y el modelo mantiene sus objetivos. La cobertura P80 por organización varía entre el 54% (Jira Ecosystem) y el 66% (Jira), por un lado, y el 90% (MongoDB, Sakai) por otro.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU y el repositorio ocupa 0,0 GB.
- GPU: no necesaria. Cualquier CPU moderna sirve para inferencia.
- Cabe en cualquier equipo de desarrollo convencional, incluidos portátiles de gama baja.
- Despliegue: carga directa con `skops.io.load` en Python; no requiere vLLM, llama.cpp, Ollama ni TGI, que son específicos de modelos neuronales.
- Latencia y throughput: no disponibles en la información proporcionada, aunque al tratarse de gradient boosting sobre 18 características el coste por predicción es de microsegundos a milisegundos en CPU.
- Dependencias: `scikit-learn`, `skops`, `huggingface_hub`, `numpy`; para reproducir el entrenamiento, `ma-pmo[benchmark]==0.10.0`, `pandas` y `pyarrow`.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Cobertura P80 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Issue Duration Baseline (ma-pmo) | Gradient boosting por cuantiles | Tabular, 18 características, calibración conformal | 80,8% | CC-BY-4.0 | Hugging Face |
| Cuantiles históricos de train | Estadístico simple | Distribución empírica global | 74,8% | no aplica | Línea base interna |
| Registro histórico del proyecto | Estadístico simple | Mediana y P80 del propio proyecto | 70,4% | no aplica | Línea base interna |

No se dispone de información sobre otros modelos públicos comparables de predicción de duración de incidencias en la documentación proporcionada.

## Limitaciones y advertencias

- Días naturales, no esfuerzo: la predicción incluye esperas, revisiones y fines de semana, por lo que no mide carga de trabajo real.
- El "inicio" es un cambio de estado: los equipos que mueven las incidencias a *In Progress* tarde parecen más rápidos; por eso el P10 suele quedar por debajo de una hora.
- Tareas independientes: cada predicción es para una incidencia aislada; un cronograma construido a partir de ellas debe modelar dependencias y personas compartidas por su cuenta, ya que sumar extracciones independientes subestima el riesgo cuando las tareas se retrasan juntas.
- No apto para evaluar personas: no incluye características de persona y no debe usarse para calificar a quien hizo el trabajo.
- Cobertura desigual por organización: entre el 54% y el 90% según el proyecto, por lo que conviene recalibrar con las incidencias recientes del propio equipo antes de fiarse de los números.
- Ventana limitada a 365 días: las predicciones se recortan a ese máximo, el alcance de los datos.
- Riesgo de deriva temporal: el trabajo tardó más en el periodo de test que en entrenamiento; si la tendencia continúa, la calibración puede quedar desfasada.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se han documentado restricciones adicionales.
- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ma-pmo/issue-duration-baseline
- Dataset de entrenamiento: https://huggingface.co/datasets/ma-pmo/jira-issue-duration
- Colección MA-PMO de datasets y modelos: https://huggingface.co/collections/ma-pmo/ma-pmo-all-datasets-and-models-6b00ecf0a34e42bafa2866a6
- Referencia de reordenación de cuantiles: Chernozhukov, Fernández-Val y Galichon, *Econometrica* 2010 (citada en la model card; sin enlace directo en la información disponible)
