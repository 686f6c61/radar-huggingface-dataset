# hexsyro/ride-demand-model

## Resumen

`hexsyro/ride-demand-model` es un modelo de regresión tabular basado en un Random Forest de 250 árboles, entrenado con scikit-learn para predecir la demanda horaria de bicicletas compartidas (bike-share). Lo publica el usuario hexsyro en Hugging Face como proyecto de aprendizaje orientado a demostrar el impacto del feature engineering en el rendimiento de un modelo clásico de machine learning.

No es un modelo de lenguaje ni una red neuronal profunda: se trata de un artefacto `.joblib` de aproximadamente 0,4 GB que debe cargarse con `joblib.load` y alimentarse con las features construidas por el código del repositorio de GitHub del autor, respetando el orden de columnas. Su relevancia es acotada: sirve como ejemplo reproducible de comparativa entre etapas de preprocesado (raw, encoded, scaled, engineered) y como referencia didáctica, no como componente listo para producción.

El propio autor advierte que el modelo no es adecuado para predicción real tal como está evaluado, debido a que la partición aleatoria 80/20 permite que horas vecinas aparezcan simultáneamente en entrenamiento y test, lo que infla la métrica reportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (250 árboles, scikit-learn) |
| Parametros totales | No disponible (no aplica; modelo de árboles, no red neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (no aplica; artefacto `.joblib` con pesos en coma flotante) |
| Idiomas soportados | Inglés (según metadatos de la model card) |
| Licencia | Unknown (no especificada) |
| Formato de pesos | `.joblib` (serialización de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un Random Forest de 250 árboles implementado con scikit-learn 1.4 o superior. No emplea redes neuronales, atención ni mecanismos de secuencia: opera sobre features tabulares precalculadas. Las features incluyen variables meteorológicas, codificación one-hot de clima y estación, campos de calendario, indicador de hora punta, días transcurridos desde el inicio del registro y términos de interacción y polinómicos.

El entrenamiento utiliza una partición aleatoria 80/20 con `random_state=42` sobre el Bike Demand Dataset de Kaggle publicado por huseyincenik. El autor compara cuatro etapas de preprocesado para mostrar el efecto del feature engineering sobre el RMSE de test: raw (952,5), encoded (250,2), scaled (250,0) y engineered (221,5, este modelo). No se documenta validación temporal, búsqueda de hiperparámetros, ni técnicas de regularización o calibración adicionales.

## Capacidades

- Regresión tabular: predice el número de viajes por hora a partir de features meteorológicas, temporales y de calendario.
- Feature engineering predefinido: el modelo espera un esquema concreto de columnas que debe replicarse con el código del repositorio de GitHub.
- Integración con el ecosistema scikit-learn: expone `feature_names_in_` y puede invocarse mediante `predict`.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni generación de texto.
- Sin capacidades multimodales (visión, audio) ni multilingües.
- No dispone de modo de razonamiento ni de decodificación especulativa.

## Casos de uso

- Docencia y formación en machine learning: sirve para ilustrar de forma reproducible cómo el feature engineering reduce el error de un modelo de árboles, comparando las cuatro etapas documentadas por el autor.
- Prototipado de pipelines de forecasting tabular: puede usarse como plantilla de referencia para estructurar un flujo de carga de datos, construcción de features y evaluación con RMSE.
- Benchmark interno de experimentos: útil como línea base "clásica" frente a la que comparar modelos más complejos (gradient boosting, redes tabulares) en el mismo dataset de bike-share.
- Análisis de sensibilidad a features: al ser un Random Forest con `feature_names_in_`, permite inspeccionar importancia de variables y entender qué señales meteorológicas y temporales dominan la predicción.
- Reproducción de resultados académicos: el dataset de Kaggle y el código en GitHub permiten replicar exactamente el RMSE de 221,5 con scikit-learn 1.4 o superior.
- Ejercicio de auditoría de seguridad en carga de modelos: el propio autor advierte que los `.joblib` pueden ejecutar código al cargarse, lo que convierte este artefacto en un caso práctico para discutir riesgos de deserialización.

## Benchmarks y rendimiento

| Etapa | RMSE de test (viajes) |
|---|---:|
| Raw | 952,5 |
| Encoded | 250,2 |
| Scaled | 250,0 |
| Engineered (este modelo) | 221,5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo tabular de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y no requiere GPU. El artefacto ocupa aproximadamente 0,4 GB en disco y en memoria al cargarse.
- GPU recomendadas: no aplica; no se requiere GPU para inferencia ni para entrenamiento razonable con 250 árboles sobre un dataset de tamaño moderado.
- Cabe en cualquier equipo consumer: sí, en CPU convencional con al menos 1 GB de RAM libre.
- Opciones de despliegue: carga directa con `joblib.load` tras descargar el archivo mediante `hf_hub_download`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá del número de filas a predecir y del hardware, pero para un Random Forest de 250 árboles sobre features tabulares suele ser del orden de milisegundos por lote pequeño.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hexsyro/ride-demand-model | Random Forest (250 árboles) | No aplica | No aplica | RMSE 221,5 en test aleatorio | Unknown | Hugging Face, `.joblib` |
| Gradient Boosting (XGBoost/LightGBM) sobre el mismo dataset | Árboles con boosting | No aplica | No aplica | No disponible en la información | Según librería | Librerías estándar |
| Regresión lineal con features engineered | Modelo lineal | No aplica | No aplica | No disponible en la información | Según implementación | Librerías estándar |

No se dispone de comparativas publicadas frente a alternativas concretas en la información proporcionada; las filas anteriores son categorías genéricas de modelos tabulares, no resultados medidos.

## Limitaciones y advertencias

- La partición aleatoria 80/20 permite que horas vecinas aparezcan en entrenamiento y test, por lo que el RMSE de 221,5 es optimista y no refleja rendimiento en producción.
- El modelo no ha sido evaluado sobre periodos temporales posteriores ni sobre datos fuera de la distribución del dataset original.
- El autor indica explícitamente que no es adecuado para forecasting real tal como está evaluado.
- Licencia "unknown": no hay autorización explícita de uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Los archivos `.joblib` pueden ejecutar código arbitrario al cargarse; solo deben cargarse de fuentes de confianza.
- Requiere reproducir exactamente el esquema de features del repositorio de GitHub (mismo orden de columnas) para que las predicciones sean válidas.
- Dependencia de versión: se necesita scikit-learn 1.4 o superior para reproducir el cálculo del RMSE reportado.
- Sesgos conocidos: no documentados; al tratarse de un dataset de bike-share de una ciudad concreta, el modelo no generaliza a otras ciudades ni a cambios de hábitos de movilidad.
- Riesgo de alucinación: no aplica (no es un modelo generativo), pero sí riesgo de extrapolación incorrecta fuera del rango de features visto en entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/hexsyro/ride-demand-model
- Repositorio de código: https://github.com/hexsyro/ride-demand-forecaster
- Dataset de entrenamiento: https://www.kaggle.com/datasets/huseyincenik/bike-demand-capstone-project/data
