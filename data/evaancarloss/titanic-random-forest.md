# EvaanCarloss/titanic-random-forest

## Resumen

`titanic-random-forest` es un clasificador tabular basado en Random Forest, implementado con scikit-learn por el autor EvaanCarloss. Resuelve un problema binario de clasificación: predecir la supervivencia de pasajeros del naufragio del Titanic, dentro del marco de la competición clásica de Kaggle "Titanic - Machine Learning from Disaster". No es un modelo de lenguaje ni una red neuronal: es un ensamblado de árboles de decisión entrenado sobre un dataset tabular de pequeñas dimensiones.

El modelo emplea únicamente cuatro atributos (`Pclass`, `Sex`, `SibSp`, `Parch`) y aplica one-hot encoding sobre la variable `Sex` mediante `pd.get_dummies()`, generando las columnas binarias `Sex_female` y `Sex_male`. El pipeline completo se documenta en un notebook de Jupyter junto con un script de inferencia e interfaz Gradio (`app.py`).

Su relevancia es fundamentalmente didáctica y de referencia: sirve como línea base reproducible para la competición del Titanic y como ejemplo mínimo de despliegue de un modelo tabular con interfaz web. La accuracy declarada por el autor en el public score de Kaggle es de 0,77511, un valor coherente con los baselines habituales de este dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn), ensamblado de árboles de decisión |
| Parametros totales | no disponible (no aplica; modelo no neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 4 atributos) |
| Tipos de cuantizacion | no disponible (no aplica a scikit-learn) |
| Idiomas soportados | no disponible (la model card declara pt y en, sin relevancia para la tarea) |
| Licencia | MIT |
| Formato de pesos | no disponible (artefacto de scikit-learn, presumiblemente pickle/joblib; no se especifica) |

## Arquitectura y entrenamiento

El modelo es un `RandomForestClassifier` de scikit-learn, es decir, un ensamblado de árboles de decisión entrenados sobre submuestras bootstrap del dataset con selección aleatoria de atributos en cada división. No hay fases de preentrenamiento, ajuste fino ni RLHF/DPO: el entrenamiento se realiza directamente sobre el conjunto `train.csv` de la competición del Titanic.

El preprocesamiento se limita a la selección de cuatro atributos (`Pclass`, `Sex`, `SibSp`, `Parch`) y a la codificación one-hot de `Sex`. No se documenta en la información disponible el número de árboles, la profundidad máxima, el criterio de impureza ni el resto de hiperparámetros del bosque, ni tampoco si se aplicó validación cruzada o búsqueda de hiperparámetros. Tampoco se especifica el tamaño del conjunto de entrenamiento más allá del propio dataset del Titanic.

## Capacidades

- Clasificación binaria tabular: predice supervivencia (0/1) a partir de cuatro atributos del pasajero.
- Inferencia interactiva mediante una interfaz Gradio incluida en `app.py`.
- Pipeline reproducible end-to-end: notebook de análisis exploratorio, entrenamiento y generación de `submission.csv`.
- Generación de ficheros de submission en el formato exigido por Kaggle.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento.
- No es un modelo generativo: no produce texto.

## Casos de uso

- Línea base para la competición del Titanic: permite obtener rápidamente un public score de referencia (0,77511) contra el que comparar modelos más elaborados.
- Material didáctico de machine learning: el notebook sirve para ilustrar un flujo completo de preprocesamiento, entrenamiento y evaluación sobre datos tabulares.
- Demostración de despliegue con Gradio: `app.py` ejemplifica cómo exponer un modelo scikit-learn mediante una interfaz web para pruebas manuales.
- Prueba de pipelines de submission en Kaggle: genera `submission.csv` con el formato correcto, útil para validar el flujo de envío antes de usar modelos más complejos.
- Ejercicio de ingeniería de atributos: punto de partida para experimentar con nuevas variables (tarifa, edad, título extraído del nombre) y medir su impacto en accuracy.
- Referencia en docencia y tutoriales: modelo pequeño y de ejecución trivial en CPU que no requiere GPU ni infraestructura especial.
- Validación de infraestructura de serving de modelos tabulares: al ser un artefacto ligero, permite probar endpoints de inferencia sin coste de cómputo significativo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Tabular Classification | Titanic - Machine Learning from Disaster | Accuracy | 0,77511 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta íntegramente en CPU.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier equipo consumer: el coste de memoria es del orden de kilobytes a pocos megabytes, dependiendo del número de árboles (no especificado).
- Opciones de despliegue: ejecución local con Python y scikit-learn; interfaz Gradio mediante `app.py`; no aplican vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; para un bosque de este tamaño sobre cuatro atributos, la inferencia por muestra es del orden de microsegundos en CPU, aunque no se aporta medición oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Atributos de entrada | Accuracy (Titanic) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| titanic-random-forest | Random Forest (scikit-learn) | 4 | 0,77511 (declarada) | MIT | Hugging Face |
| Regresión logística | Modelo lineal | variable | no disponible | no aplica | implementación estándar |
| Gradient boosting (XGBoost/LightGBM) | Ensamblado de árboles con boosting | variable | no disponible | no aplica | librerías open source |

No se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación numérica de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo solo utiliza cuatro atributos, lo que descarta información potencialmente predictiva como edad, tarifa, puerto de embarque o cabina.
- La accuracy de 0,77511 está declarada por el autor y marcada como no verificada; no debe tomarse como resultado auditado.
- No se documentan hiperparámetros, semilla aleatoria ni protocolo de validación, lo que dificulta la reproducibilidad exacta.
- Riesgo de sobreajuste al dataset del Titanic, que es muy pequeño y con distribución específica; no generaliza a otros dominios tabulares.
- No es un modelo de lenguaje: no admite prompts, contexto, tool calling ni generación de texto; cualquier uso fuera de la clasificación tabular de pasajeros del Titanic carece de sentido.
- La model card declara idiomas pt y en, pero esta etiqueta es irrelevante para la tarea y no implica capacidades lingüísticas.
- Licencia MIT: permite uso comercial y modificación, pero el modelo se distribuye sin garantías y el dataset del Titanic tiene sus propias condiciones de uso en Kaggle.
- El formato exacto de los pesos no se especifica; para producción habría que serializar y versionar el artefacto de scikit-learn explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvaanCarloss/titanic-random-forest
- Repositorio GitHub (según la model card): https://github.com/CarlosEduDev/titanic-random-forest
- Competición Kaggle Titanic - Machine Learning from Disaster: https://www.kaggle.com/c/titanic
