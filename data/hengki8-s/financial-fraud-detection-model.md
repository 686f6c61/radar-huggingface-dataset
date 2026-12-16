# hengki8-s/financial-fraud-detection-model

## Resumen

`financial-fraud-detection-model` es un clasificador binario de tablas (tabular) desarrollado por Hengki Setiawan (Universitas Universal) como proyecto de la asignatura MN1135 - Business Data Science. No es un modelo de lenguaje: es un artefacto de machine learning clasico serializado con `joblib`, concretamente un Random Forest Classifier tuneado, que predice si una transaccion financiera es fraudulenta a partir de 21 features derivadas de datos transaccionales.

El modelo se entrena sobre un dataset sintetico de 10.000 filas y 11 columnas originales (Financial Transactions & Fraud Detection Dataset, disponible en Kaggle), con una distribucion extremadamente desbalanceada: 98,74 % de transacciones normales frente a 1,26 % de fraude. El preprocesado incluye one-hot encoding de variables categoricas y extraccion de componentes temporales (hora, dia de la semana, mes, dia).

Su relevancia practica es limitada: las metricas publicadas sobre el conjunto de prueba (2.000 transacciones) muestran un recall del 8 % y un F1 del 9 % para la clase fraude, lo que implica que el modelo deja pasar aproximadamente el 92 % de los fraudes reales. Resulta util como ejemplo docente de pipeline de clasificacion desbalanceada y como punto de partida reproducible, no como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn 1.6.1) |
| Parametros totales | no disponible (numero de arboles y profundidad no publicados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (artefacto `joblib`, sin cuantizacion) |
| Idiomas soportados | id (indonesio; etiquetas y documentacion) |
| Licencia | MIT |
| Formato de pesos | joblib (`.joblib`), acompanado de `scaler.joblib`, `feature_names.joblib` y `metadata.joblib` |

## Arquitectura y entrenamiento

Se trata de un clasificador de bosque aleatorio (Random Forest) para datos tabulares, entrenado con `scikit-learn==1.6.1` sobre Python 3.10+. El pipeline incluye estandarizacion de variables numericas mediante un `scaler` persistido por separado y one-hot encoding de las variables categoricas (`account_type`, `category`, `payment_method`, `device_type`, `currency`). El vector de entrada final tiene 21 features: `amount`, `risk_score`, `hour`, `day_of_week`, `month`, `day` y las columnas indicadoras resultantes del one-hot encoding.

El dataset de origen contiene 10.000 filas y 11 columnas originales, con 98,74 % de clase negativa y 1,26 % de clase positiva. La model card indica que el modelo fue "tuneado", pero no documenta hiperparametros, numero de arboles, profundidad maxima, estrategia de balanceo (por ejemplo, `class_weight` o sobremuestreo) ni particion de entrenamiento/validacion. Tampoco se reporta validacion cruzada ni calibracion de probabilidades. La reproducibilidad depende de las versiones exactas de `scikit-learn` y `joblib`, ya que los artefactos serializados no son compatibles entre versiones mayores.

## Capacidades

- Clasificacion binaria de transacciones financieras: devuelve `1` (fraude) o `0` (normal).
- Salida de probabilidad mediante `predict_proba`, util para umbralizar manualmente.
- Procesamiento de features tabulares numericas y categoricas previamente codificadas.
- Extraccion de patrones temporales basicos (hora, dia de la semana, mes, dia).
- Inferencia por lotes o en linea sobre filas individuales en Python.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues: las etiquetas y la documentacion estan en indonesio.

## Casos de uso

- Filtro preliminar en un payment gateway: el modelo puede puntuar cada transaccion entrante con `predict_proba` y derivar las de probabilidad alta a revision humana, actuando como primera capa de triaje sobre el flujo de transacciones en USD.
- Sistema de verificacion secundaria (OTP/SMS): la model card sugiere explicitamente combinarlo con verificacion OTP, de modo que las transacciones marcadas como sospechosas requieran confirmacion adicional del cliente.
- Analisis academico de desbalance de clases: sirve como caso reproducible para estudiar por que un accuracy del 97,9 % puede coexistir con un recall del 8 % y como afecta al F1 de la clase minoritaria.
- Prototipado de pipelines de fraude en entornos educativos: el codigo de ejemplo con `joblib.load`, `reindex` de columnas y `scaler.transform` es directamente reutilizable como plantilla de preprocesado tabular.
- Monitorizacion de riesgo por `risk_score`: el modelo puede combinarse con reglas de negocio sobre el `risk_score` para priorizar alertas en la cola de un analista de fraude.
- Evaluacion comparativa de tecnicas de balanceo: al estar documentados los datos y las metricas base, permite medir mejoras al aplicar `class_weight`, SMOTE u otros metodos frente a la linea base publicada.
- Demo de integracion en API Python: el artefacto `joblib` se puede cargar en un servicio Flask/FastAPI para exponer un endpoint de scoring, siempre que se gestione la version de `scikit-learn`.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de prueba independiente de 2.000 transacciones:

| Metrica | Valor | Comentario |
|---|---|---|
| Accuracy global | 97,90 % | Dominado por la clase mayoritaria |
| Precision (fraude) | 11,00 % | 1 de cada 9 alertas es fraude real |
| Recall (fraude) | 8,00 % | Detecta 2 de 25 fraudes reales |
| F1-score (fraude) | 9,00 % | Clase minoritaria practicamente no aprendida |
| False Positive Rate | 1,97 % | 39 falsos positivos sobre 1.975 transacciones legitimas |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un Random Forest pequeno serializado en `joblib`; el repositorio ocupa 0,0 GB, por lo que cabe holgadamente en memoria RAM convencional.
- VRAM: no requiere GPU; la inferencia es CPU-only en la practica.
- GPU recomendadas: no aplica. No hay soporte GPU documentado para el artefacto.
- Cabe en cualquier equipo consumer: portatil con 8 GB de RAM es suficiente para cargar modelo, scaler y metadata.
- Despliegue: carga directa con `joblib.load` en Python 3.10+ con `scikit-learn==1.6.1`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica, un Random Forest sobre 21 features suele resolver en microsegundos por fila, pero el dato no esta publicado.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la informacion disponible. Como referencia estructural, cualquier clasificador tabular de la misma categoria (Regresion Logistica, Gradient Boosting, XGBoost o LightGBM) sobre el mismo dataset seria directamente comparable, pero no hay datos de esos modelos en la fuente.

| Modelo | Parametros | Contexto | Rendimiento (F1 fraude) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| financial-fraud-detection-model | no disponible | no aplica | 9,00 % | MIT | Hugging Face |
| Alternativas tabulares (XGBoost, LightGBM) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Recall muy bajo (8 %): el modelo deja pasar aproximadamente el 92 % de los fraudes reales. No debe usarse como unico mecanismo de proteccion.
- Precision baja (11 %): genera falsos positivos que pueden bloquear temporalmente transacciones legitimas (1,97 % de FPR en el conjunto de prueba).
- Entrenado sobre datos sinteticos en USD: no es valido para mercados con otra moneda, pagos en efectivo offline u otros patrones de circulacion.
- Sesgo de poblacion: las relaciones aprendidas (por ejemplo, `risk_score` alto asociado a `is_fraud`) son asociativas, no causales.
- Dependencia de version: los artefactos `joblib` requieren `scikit-learn==1.6.1`; versiones distintas pueden fallar al cargar o producir predicciones inconsistentes.
- Documentacion en indonesio: la model card y las etiquetas estan en ese idioma, lo que limita su uso directo en equipos hispanohablantes sin traduccion.
- Sin informacion de hiperparametros ni de estrategia de balanceo: no es posible auditar el proceso de entrenamiento ni reproducirlo con garantias.
- Sin pipeline completo en un unico artefacto: hay que cargar cuatro ficheros (`model`, `scaler`, `feature_names`, `metadata`) y respetar el orden de columnas, lo que incrementa el riesgo de errores de integracion.
- Uso comercial permitido por la licencia MIT, pero el rendimiento publicado no justifica su despliegue en produccion sin reentrenamiento y validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/hengki8-s/financial-fraud-detection-model
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/greatcool/financial-transactions-and-fraud-detection-dataset
