# nadtoka/predictive-stock-models-xgb

## Resumen

`nadtoka/predictive-stock-models-xgb` es un repositorio de modelos predictivos de acciones basados en XGBoost (gradient boosting sobre árboles de decisión) publicado por el usuario nadtoka en Hugging Face. Por su identificador, los pesos están serializados en formato joblib, la librería estándar de serialización de scikit-learn y del ecosistema Python de machine learning, y no en safetensors o GGUF.

El repositorio no es un modelo de lenguaje: no dispone de pipeline declarado, no tiene licencia indicada ni idiomas declarados, y las etiquetas disponibles se limitan a `joblib` y `region:us`. Con 2,1 GB de tamaño y 0 descargas en el momento de la consulta, se trata de un artefacto de uso probablemente personal o de investigación, no de un modelo listo para producción.

Su relevancia es limitada pero concreta: sirve como ejemplo de publicación de ensembles de gradient boosting entrenados para predicción financiera en el Hub, un caso de uso donde XGBoost sigue siendo competitivo frente a redes profundas por su robustez con datos tabulares y su bajo coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosted decision trees (XGBoost) |
| Parametros totales | no disponible (los modelos de árboles no tienen un recuento de parámetros en el sentido habitual) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada tabular de features, no secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | joblib |

## Arquitectura y entrenamiento

XGBoost es una implementación de gradient boosting por árboles de decisión que construye un ensemble aditivo de árboles, cada uno ajustado sobre el gradiente del error residual del conjunto anterior, con regularización L1 y L2 explícita sobre los pesos de las hojas y soporte para procesamiento paralelo y disperso. El identificador del repositorio sugiere que se trata de modelos predictivos aplicados a rentabilidades o precios de acciones, pero la información disponible no detalla la arquitectura concreta, el número de árboles, la profundidad máxima, la tasa de aprendizaje ni la naturaleza de las features de entrada.

Tampoco se dispone de datos sobre el entrenamiento: no consta el volumen de datos, el periodo histórico cubierto, la composición del dataset, ni si hubo validación temporal (walk-forward), ajuste de hiperparámetros o calibración. El tamaño del repositorio, 2,1 GB en joblib, sugiere un conjunto de varios modelos o un número elevado de árboles, pero no es posible confirmarlo.

## Capacidades

- Predicción sobre datos tabulares de tipo financiero, presumiblemente orientados a acciones.
- Aprendizaje supervisado con gradient boosting, adecuado para regresión y clasificación sobre features numéricas.
- Inferencia rápida en CPU, sin necesidad de GPU, dado el carácter de los modelos de árboles.
- Serialización y carga mediante joblib, compatible con scikit-learn y pipelines de Python.
- No se dispone de evidencia de capacidades de generación de texto, razonamiento simbólico, código, visión, tool calling, agentes o multilingüismo, ya que no es un modelo de lenguaje.

## Casos de uso

- Señales de trading cuantitativo: los modelos podrían generar predicciones de retorno o dirección a partir de features de mercado, integrándose en un pipeline de backtesting.
- Screener de acciones: puntuar un universo amplio de tickers cada cierre de mercado con inferencia en CPU, filtrando candidatos para revisión posterior.
- Investigación académica en finanzas empíricas: publicar artefactos reproducibles en el Hub como referencia para comparar frente a baselines lineales.
- Feature importance y análisis de factores: XGBoost permite extraer importancia de variables para entender qué indicadores dominan las predicciones.
- Gestión de riesgo como modelo auxiliar: usar la salida como una señal más en un comité de riesgo, nunca como única fuente de decisión.
- Prototipado de estrategias: por su rapidez de entrenamiento e inferencia, permite iterar sobre nuevas features antes de invertir en modelos más complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No constan métricas de validación (RMSE, MAE, precisión direccional, Sharpe fuera de muestra) ni comparaciones frente a baselines.

## Requisitos de hardware

- Inferencia en CPU: los modelos de gradient boosting corren sin GPU, por lo que el requisito principal es RAM suficiente para cargar el artefacto joblib de 2,1 GB más el overhead de serialización.
- VRAM: no aplica; no requiere GPU para inferencia estándar.
- GPU recomendadas: no aplica. Si se desea acelerar el entrenamiento, XGBoost admite entrenamiento con GPU (NVIDIA con CUDA), pero no es necesario para usar el modelo.
- Opciones de despliegue: carga directa en Python con `joblib.load` o `xgboost.Booster.load_model`; integración en APIs con FastAPI o Flask; servicios de serving como BentoML o MLflow.
- Latencia y throughput: no disponibles. Dependerá del número de árboles y de features, no determinable con la información dada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nadtoka/predictive-stock-models-xgb | XGBoost (joblib) | no disponible | no aplica | no disponible | Hugging Face |
| LightGBM (Microsoft) | Gradient boosting con Leaf-wise | no disponible | no aplica | MIT | Repositorio oficial |
| CatBoost (Yandex) | Gradient boosting con tratamiento de categóricas | no disponible | no aplica | Apache 2.0 | Repositorio oficial |
| sklearn GradientBoostingRegressor | Gradient boosting | no disponible | no aplica | BSD-3 | scikit-learn |

La comparativa se hace frente a librerías, no frente a modelos específicos con benchmarks publicados, ya que el artefacto analizado no dispone de métricas verificables.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; el uso en producción requiere confirmación explícita.
- Riesgo de sobreajuste severo: los modelos entrenados sobre series financieras sufren de no estacionariedad y cambio de régimen, y sin datos de validación fuera de muestra no se puede evaluar su capacidad real.
- Riesgo de fuga de datos: sin información del pipeline de entrenamiento no se descarta el uso de features con información futura (look-ahead bias).
- Ausencia de documentación: sin model card detallada, el usuario debe inspeccionar el joblib (por ejemplo con `joblib.load` y revisando atributos del Booster) para saber qué features espera.
- Riesgo financiero: cualquier uso en decisiones de inversión debe considerarse experimental y sujeto a asesoramiento profesional; no se asume responsabilidad por pérdidas derivadas de su uso.
- Sin benchmarks ni métricas publicadas: no es posible comparar su rendimiento objetivo con alternativas.
- Cero descargas: no hay evidencia de uso comunitario ni de revisión por pares que respalde su fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/nadtoka/predictive-stock-models-xgb
- Documentación de XGBoost: https://xgboost.readthedocs.io/
- Documentación de joblib: https://joblib.readthedocs.io/
