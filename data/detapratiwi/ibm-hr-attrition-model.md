# detapratiwi/ibm-hr-attrition-model

## Resumen

El modelo `ibm-hr-attrition-model` es un clasificador binario de scikit-learn basado en regresión logística que estima la probabilidad de que un empleado abandone la empresa (attrition) a partir de su perfil laboral. Lo publica el usuario `detapratiwi` en Hugging Face bajo licencia MIT, con el objetivo declarado de servir como herramienta de apoyo para equipos de recursos humanos y analítica de personas a la hora de priorizar programas de retención. No es un modelo de lenguaje ni una red neuronal: es un pipeline tabular clásico con preprocesamiento asociado (one-hot encoding y estandarización).

El modelo se entrena sobre el conocido dataset sintético IBM HR Analytics Employee Attrition & Performance, que contiene 1.470 registros y 35 columnas originales, reducidas a 44 características tras el preprocesamiento. La tarea es de clasificación binaria con fuerte desbalanceo (16,12% de positivos), y el autor reporta un F1 de 0,4444 para la clase positiva, con un ROC-AUC de 0,8014 sobre el conjunto de prueba de 294 filas. El repositorio es de tamaño prácticamente nulo (0,0 GB) y no registra descargas ni interacciones en el momento de la consulta.

Su relevancia es limitada en el ecosistema actual de IA generativa: se trata de un artefacto didáctico o de demostración de un flujo de trabajo de ML tabular, no de un modelo fundacional. Resulta útil como referencia de cómo empaquetar un modelo clásico con sus transformadores y metadatos para reproducibilidad, pero sus métricas y el origen sintético de los datos limitan seriamente su uso en producción real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística (scikit-learn), pipeline tabular con StandardScaler y one-hot encoding |
| Parametros totales | no disponible (coeficientes del modelo lineal; el autor no reporta el número exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica (pesos en joblib, precisión float64 por defecto de scikit-learn) |
| Idiomas soportados | no disponible (el modelo no procesa texto libre; las categorías están en inglés) |
| Licencia | MIT |
| Formato de pesos | joblib (modelo, scaler, lista de features y metadatos) |

## Arquitectura y entrenamiento

La arquitectura es una regresión logística con penalización L2 y `C=1`, seleccionada mediante `GridSearchCV` con validación cruzada estratificada de 5 particiones y puntuación F1. El pipeline incluye un `StandardScaler` ajustado sobre 23 columnas numéricas y una codificación one-hot con `drop_first=True` sobre las columnas categóricas, dando lugar a 44 características finales. El conjunto de datos se divide en 80% entrenamiento (1.176 filas) y 20% prueba (294 filas) con estratificación y semilla fija (`random_state=42`).

El entrenamiento se realiza sobre el dataset sintético IBM HR Analytics, generado por científicos de datos de IBM y ampliamente utilizado en tutoriales. No hay información sobre técnicas de aumento de datos, remuestreo o calibración de probabilidades más allá del ajuste de hiperparámetros. Tampoco se documenta ningún proceso de validación externa ni de análisis de equidad, lo que constituye una limitación relevante dado el dominio sensible de aplicación.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de attrition a partir de 30 variables de entrada (edad, departamento, rol, ingresos, satisfacción, horas extra, antigüedad, etc.).
- Salida probabilística: devuelve una probabilidad de clase positiva con umbral por defecto de 0,5, lo que permite ordenar empleados por riesgo.
- Preprocesamiento empaquetado: incluye `scaler.joblib`, `feature_names.joblib` y `metadata.joblib` para reproducir la transformación exacta de las entradas.
- Integración con scikit-learn: compatible con `predict`, `predict_proba` y el ecosistema estándar de Python para pipelines.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.
- Capacidades multilingües: no aplica; las categorías de entrada están definidas en inglés y el modelo no procesa lenguaje natural.

## Casos de uso

- Priorización de programas de retención: el equipo de personas puede ordenar a los empleados por probabilidad estimada de salida y concentrar entrevistas de permanencia y revisiones de carga en el 20% superior, que según el autor captura 28 de los 47 casos reales de salida en el conjunto de prueba.
- Análisis exploratorio de factores de riesgo: al ser un modelo lineal, los coeficientes permiten interpretar qué variables (por ejemplo, horas extra o baja satisfacción) empujan la probabilidad hacia arriba, útil en talleres con responsables de recursos humanos.
- Prototipado rápido de analítica de personas: sirve como línea base reproducible para comparar con modelos más complejos (gradient boosting, random forest) en un proyecto interno.
- Docencia y formación: ejemplo completo de empaquetado de modelo, scaler y metadatos para enseñar buenas prácticas de reproducibilidad en ML tabular.
- Validación de pipelines de datos: permite comprobar que un proceso ETL que alimenta las 30 variables produce entradas compatibles con el esquema esperado.
- Simulación de escenarios contrafactuales a nivel agregado: modificando variables como `OverTime` o `StockOptionLevel` en lotes de empleados se pueden estimar variaciones relativas de riesgo, siempre con cautela y sin uso individual automatizado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 0,8639 |
| Precision (clase Yes) | 0,6400 |
| Recall (clase Yes) | 0,3404 |
| F1-score (clase Yes) | 0,4444 |
| ROC-AUC | 0,8014 |
| Matriz de confusion (umbral 0,5) | TN = 238, FP = 9, FN = 31, TP = 16 |

El autor señala que un modelo naíf que siempre predice "No" alcanza un accuracy de 0,8401, por lo que la accuracy no es una métrica fiable dado el desbalanceo. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU y ocupa menos de unos pocos megabytes en memoria.
- GPU recomendadas: no aplica; no se requiere GPU para inferencia ni entrenamiento.
- Cabe en cualquier equipo consumer: cualquier CPU moderna puede ejecutar la inferencia en milisegundos para lotes pequeños.
- Opciones de despliegue: serialización joblib cargada desde Python con scikit-learn 1.6.1, servicio REST con FastAPI o Flask, o integración en un notebook o script de lote.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del modelo lineal y el tamaño del repositorio (0,0 GB), la inferencia por fila es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| detapratiwi/ibm-hr-attrition-model | Regresión logística tabular | no disponible | no aplica | F1 0,4444; ROC-AUC 0,8014 | MIT | Hugging Face |
| Alternativas de gradient boosting (XGBoost, LightGBM) sobre el mismo dataset | Árboles boosted | no disponible | no aplica | no disponible en la información proporcionada | según implementación | Bibliotecas estándar |
| Random forest sobre el mismo dataset | Ensemble de árboles | no disponible | no aplica | no disponible en la información proporcionada | según implementación | Bibliotecas estándar |

No se dispone de resultados publicados de modelos comparables en la información proporcionada; la comparación anterior es estructural y no de rendimiento.

## Limitaciones y advertencias

- El dataset es sintético y generado por IBM; los patrones aprendidos no reflejan necesariamente poblaciones reales de empleados.
- El rendimiento en la clase positiva es bajo (recall 0,3404, F1 0,4444): el modelo deja escapar a la mayoría de empleados que realmente se van cuando se usa el umbral por defecto.
- Riesgo de sesgos: el dataset incluye variables sensibles como `Gender`, `MaritalStatus` y `Age`, y no se documenta ningún análisis de equidad ni mitigación; su uso en decisiones laborales podría incurrir en discriminación.
- El autor declara explícitamente que el modelo no debe usarse para tomar decisiones de empleo de forma automática; es una herramienta de priorización, no un sistema de decisión.
- Dependencia estricta de la versión de scikit-learn (1.6.1) y del esquema exacto de 44 características; cualquier cambio en el orden o codificación invalida las predicciones.
- No hay información sobre calibración de probabilidades, validación temporal ni generalización fuera del dataset original.
- Licencia MIT permite uso comercial, pero la responsabilidad legal y ética del uso en contextos de recursos humanos recae en el implementador.
- Sin descargas ni validación comunitaria: no existen reportes independientes que confirmen las métricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/detapratiwi/ibm-hr-attrition-model
- Dataset original (IBM HR Analytics Employee Attrition & Performance): https://raw.githubusercontent.com/shantanu1109/IBM-HR-Analytics-Employee-Attrition-and-Performance-Prediction/main/DATASET/IBM-HR-Analytics-Employee-Attrition-and-Performance.csv
- Documentación de scikit-learn: https://scikit-learn.org/stable/
- Documentación de joblib: https://joblib.readthedocs.io/
