# kritik2430/alphadefect-steel-defect-detection

## Resumen

AlphaDefect es un modelo de clasificación tabular orientado a la detección de defectos en bobinas de acero laminado en caliente. Lo publica el usuario kritik2430 en Hugging Face y se desarrolló en el marco del hackathon de IA de Tata Steel. El modelo puntúa cada bobina con un indicador de "defecto alfa" (fractura o rechazo por forma) a partir de 49 sensores anonimizados del tren de laminación (`X1` a `X49`), resolviendo un problema clásico de clasificación binaria con fuerte desbalanceo de clases.

No es un modelo de lenguaje ni una red neuronal: es un pipeline completo de scikit-learn serializado en un único objeto `joblib` que empaqueta ingeniería de características físicas, preprocesado, selección de variables y un ensemble de cinco algoritmos de gradient boosting y bosques aleatorizados. Su relevancia radica en que integra todo el flujo de producción en un solo artefacto reproducible, con calibración de probabilidades y umbral optimizado para F1, algo poco habitual en publicaciones de este tipo.

El conjunto de entrenamiento es pequeño (1.419 bobinas, de las cuales solo 73 son defectuosas), lo que convierte el problema en un caso extremo de clases minoritarias y condiciona tanto el rendimiento alcanzable como las precauciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos tabulares: LightGBM, XGBoost, CatBoost, random forest y extra trees, combinados por rank blend ponderado por rendimiento |
| Parametros totales | no disponible (no aplica; modelos de árboles) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular de 49 características) |
| Tipos de cuantizacion | no aplica (serialización joblib) |
| Idiomas soportados | no disponible (no aplica; entrada numérica) |
| Licencia | MIT |
| Formato de pesos | joblib (`alphadefect_model.joblib`) con código fuente en `src/alphadefect` |

## Arquitectura y entrenamiento

El pipeline encadena varias etapas. Primero aplica ingeniería de características basada en física del proceso: ratios de reducción, flujo másico, fricción, par y potencia, y tensión del looper. Después realiza un preprocesado con imputación KNN, winsorización y escalado por cuantiles y robusto. Sobre esa base construye 50 características seleccionadas mediante SHAP, a las que añade características de manifold (PCA, KMeans, IsolationForest y LOF).

El núcleo predictivo son cinco modelos (LightGBM, XGBoost, CatBoost, random forest y extra trees) reentrenados sobre las 1.419 bobinas completas. La combinación final es un rank blend ponderado por rendimiento, seguido de un calibrador isotónico y un umbral óptimo de F1, ambos derivados de predicciones out-of-fold. El entrenamiento se validó con validación cruzada de 5 particiones sobre un conjunto con solo 73 positivos, lo que implica una señal estadística limitada por clase.

## Capacidades

- Clasificación binaria tabular de bobinas de acero en caliente a partir de 49 sensores.
- Salida de puntuación de defecto (`defect_score`), probabilidad calibrada (`defect_probability`), etiqueta binaria (`defect_flag`) y probabilidad por modelo individual (`p_<model>`).
- Ingeniería de características físicas integrada, sin necesidad de preprocesar manualmente las señales del tren de laminación.
- Manejo explícito de desbalanceo de clases mediante calibración y umbral ajustado a F1.
- Detección de anomalías auxiliar mediante IsolationForest y LOF como características del manifold.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador tabular puro.

## Casos de uso

- Control de calidad en línea en un tren de laminación en caliente: el modelo puntúa cada bobina al final del proceso y activa una alerta cuando `defect_flag` es positivo, permitiendo desviar la bobina a inspección antes del envío.
- Priorización de inspección manual: dado el bajo recall (0,45), se puede usar `defect_probability` como ranking para que los inspectores revisen primero las bobinas con mayor puntuación, optimizando el tiempo del personal.
- Análisis de causas raíz: combinando las características SHAP seleccionadas con las señales de proceso, se pueden identificar combinaciones de parámetros (tensión del looper, par, flujo másico) asociadas a mayor riesgo de defecto.
- Monitorización de deriva del proceso: al ejecutar el modelo de forma periódica sobre lotes nuevos, la evolución de la distribución de `defect_probability` sirve como indicador temprano de cambios en el comportamiento del tren.
- Prototipado rápido en entornos de investigación: el pipeline completo en un único `joblib` permite reproducir el experimento del hackathon y servir de línea base para mejoras con más datos.
- Integración en pipelines de datos industriales: la API `AlphaDefectModel.load(path)` y `model.predict(coils)` facilita su inclusión en un job programado que lea CSV de bobinas y escriba resultados en un sistema MES o base de datos.

## Benchmarks y rendimiento

Resultados de validación cruzada de 5 particiones sobre 1.419 bobinas (73 defectuosas), según la model card:

| Modelo | PR-AUC | ROC-AUC |
|---|---|---|
| LightGBM | 0,427 | 0,867 |
| XGBoost | 0,417 | 0,864 |
| CatBoost | 0,425 | 0,895 |
| Random forest | 0,405 | 0,888 |
| Extra trees | 0,410 | 0,893 |
| **Ensemble** | **0,451** | **0,895** |

En el umbral de flag (F1 óptimo out-of-fold): precisión 0,49, recall 0,45, F1 0,47. No se han publicado comparaciones con otros modelos externos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU.
- GPU recomendadas: no aplica; los modelos de árboles no se benefician de GPU en este pipeline.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el modelo es un joblib de tamaño reducido.
- Despliegue: Python con `scikit-learn==1.7.2`, `lightgbm==4.6.0`, `xgboost==3.2.0`, `catboost==1.2.10`, `numpy==2.2.6`, `pandas==2.3.3` y `huggingface_hub`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; para un clasificador de este tamaño se espera latencia de milisegundos por bobina en CPU, pero no hay medición publicada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el propio ensemble supera a cada uno de sus componentes individuales en PR-AUC (0,451 frente a 0,405-0,427) y en ROC-AUC (0,895, empatado con CatBoost). No hay datos para comparar con soluciones externas de detección de defectos en acero.

## Limitaciones y advertencias

- Entrenado con datos anonimizados de un único molino; el significado real de los sensores `X1`-`X49` es inferido, no documentado, lo que limita la transferibilidad a otras plantas.
- Conjunto de entrenamiento muy pequeño y fuertemente desbalanceado (73 positivos de 1.419), lo que produce alta varianza en las métricas y riesgo de sobreajuste.
- Rendimiento modesto en el umbral operativo: F1 de 0,47, con precisión 0,49 y recall 0,45; no es adecuado como único criterio de rechazo automático.
- El pickle requiere versiones exactas de las librerías indicadas; cambios de versión pueden romper la carga.
- Las características de manifold se ajustaron usando las bobinas de test del hackathon como pool de referencia, lo que introduce una fuga de información respecto a un escenario de producción real.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de entrenamiento.
- Riesgo de alucinación no aplica; el riesgo principal es la clasificación errónea por deriva de datos o cambios en el proceso.

## Enlaces

- Hugging Face: https://huggingface.co/kritik2430/alphadefect-steel-defect-detection
- Código y documentación completa: https://github.com/kriti1730-30/alphadefect-steel-defect-detection
