# hexsyro/loan-default-model

## Resumen

Loan Default Detective es un conjunto de modelos de clasificacion tabular para riesgo de credito publicados por el usuario hexsyro en Hugging Face. El repositorio contiene dos artefactos entrenados con scikit-learn: un Random Forest (`RFC.joblib`) y una Regresion Logistica (`LR.joblib`), ambos orientados a predecir si un prestamo entrara en impago a partir de datos tabulares de Lending Club. No es un modelo de lenguaje ni una red neuronal profunda: es un pipeline clasico de machine learning serializado con joblib, con un tamano de repositorio de 0,3 GB.

El modelo resuelve un problema de clasificacion binaria supervisada sobre variables estructuradas (importe del prestamo, tipo de interes, historial crediticio, etc.) y su relevancia es principalmente educativa: sirve como referencia para comparar algoritmos clasicos sobre un dataset publico grande (mas de 200.000 prestamos en el conjunto de prueba). El autor declara explicitamente que su uso previsto es el aprendizaje y la comparacion de modelos, y advierte de que no debe emplearse para decisiones reales de concesion de credito.

La ficha describe un artefacto de machine learning tabular, por lo que varios campos habituales de fichas de modelos generativos (parametros, contexto, cuantizacion, tool calling) no aplican y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest y Regresion Logistica (scikit-learn) |
| Parametros totales | no disponible (no aplica; modelos clasicos, no redes neuronales) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (serializacion joblib, no cuantizable) |
| Idiomas soportados | en (etiqueta declarada; los datos son numericos y categoricos) |
| Licencia | unknown (no especificada) |
| Formato de pesos | joblib (`RFC.joblib`, `LR.joblib`) |
| Libreria | sklearn |
| Pipeline | tabular-classification |
| Tamano del repositorio | 0,3 GB |
| Numero de features | no disponible en la model card; se consulta con `model.n_features_in_` |

## Arquitectura y entrenamiento

Se trata de dos clasificadores supervisados clasicos entrenados sobre el dataset publico All Lending Club loan data de Kaggle. El preprocesado (limpieza, codificacion y escalado) no esta incluido en el repositorio: debe reproducirse con el codigo del proyecto GitHub del autor. El split fue estratificado 80/20 y se elimino la columna `recoveries` por fuga de informacion (es una variable posterior al prestamo que revela el resultado).

El Random Forest se entreno con `n_estimators=300`, `min_samples_leaf=25`, `max_features="sqrt"`, `class_weight="balanced_subsample"` y `random_state=42`. La Regresion Logistica se entreno con `C=0.1`, `max_iter=50000` y `class_weight="balanced"`. No hay datos sobre ingenieria de caracteristicas, seleccion de variables ni validacion cruzada mas alla del split indicado.

## Capacidades

- Clasificacion binaria tabular: predice impago o no impago de un prestamo a partir de variables estructuradas.
- Dos algoritmos comparables en el mismo repositorio: Random Forest (mejor ROC-AUC) y Regresion Logistica.
- Integracion directa con scikit-learn: los objetos cargados exponen la API estandar (`predict`, `predict_proba`, `n_features_in_`).
- Carga remota desde Hugging Face mediante `hf_hub_download` y `joblib.load`.
- Sin capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes.
- Sin soporte multilingue relevante: la entrada es numerica y categorica codificada.

## Casos de uso

- Docencia y aprendizaje de machine learning: comparar Random Forest frente a Regresion Logistica sobre un dataset real de mas de 200.000 prestamos, usando las metricas publicadas como referencia.
- Practicas de evaluacion de modelos: reproducir el split estratificado 80/20 y analizar el efecto del desbalanceo de clases (19,5% de impagos) con `class_weight`.
- Estudio de fuga de datos: el ejemplo de la columna `recoveries` eliminada sirve para ilustrar como detectar variables post-evento que filtran la etiqueta.
- Prototipado de pipelines de scoring: usar los modelos como linea base antes de probar gradient boosting (XGBoost, LightGBM) o redes tabulares.
- Analisis de umbrales de decision: con precision de 0,316 y recall de 0,632, el modelo permite estudiar el compromiso entre falsos positivos y falsos negativos en un contexto de riesgo.
- Demostracion de seguridad en la carga de artefactos: el propio autor advierte de que los ficheros `.joblib` pueden ejecutar codigo al cargarse, lo que lo convierte en un caso practico de gestion de riesgos en supply chain de modelos.
- Benchmark interno de infraestructura: validar flujos de descarga desde el Hub y carga en memoria de artefactos de 0,3 GB.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de prueba de 203.154 prestamos con un 19,5% de impagos:

| Modelo | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Random Forest | 0,662 | 0,316 | 0,632 | 0,421 | 0,709 |
| Logistic Regression | 0,664 | 0,316 | 0,619 | 0,418 | 0,704 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con modelos externos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: ambos modelos son scikit-learn y no requieren GPU. El Random Forest con 300 arboles y `min_samples_leaf=25` es el componente mas pesado en memoria y tiempo de prediccion.
- VRAM: no aplica; no hay requisito de GPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,3 GB y la carga en memoria es del orden de cientos de MB a pocos GB segun el numero de arboles y profundidad.
- Opciones de despliegue: carga directa con `joblib.load` en Python, servicios de inferencia basados en scikit-learn (FastAPI, BentoML, MLflow), o exportacion a ONNX si se requiere. No aplican vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. Como referencia cualitativa de la misma categoria (clasificacion tabular de riesgo de credito), las alternativas habituales serian XGBoost, LightGBM y CatBoost sobre el mismo dataset, pero no hay datos de rendimiento de esas alternativas en la informacion proporcionada para establecer una comparacion numerica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loan Default Detective (Random Forest) | no disponible | no aplica | ROC-AUC 0,709 | unknown | Hugging Face |
| Loan Default Detective (Logistic Regression) | no disponible | no aplica | ROC-AUC 0,704 | unknown | Hugging Face |
| Alternativas (XGBoost, LightGBM, CatBoost) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso previsto exclusivamente educativo y de comparacion: el autor prohibe explicitamente su uso para decisiones reales de concesion de credito.
- Precision baja: solo alrededor del 32% de los prestamos marcados como impago acaban impagando, por lo que las predicciones no deben interpretarse como un score crediticio.
- Senal predictiva modesta: ROC-AUC en torno a 0,70, lejos de lo necesario para produccion financiera.
- No se evaluo la equidad entre grupos de prestatarios (fairness), lo que impide descartar sesgos por genero, edad, region u otras variables protegidas.
- Licencia `unknown`: no hay terminos claros para uso comercial ni redistribucion; conviene contactar con el autor antes de cualquier uso fuera de lo personal o educativo.
- Dependencia del preprocesado externo: los modelos no incluyen el pipeline de limpieza, codificacion y escalado; sin el codigo del repositorio GitHub las predicciones no son validas.
- Riesgo de seguridad al cargar: los ficheros `.joblib` pueden ejecutar codigo arbitrario al deserializarse; solo deben cargarse desde fuentes de confianza.
- Idioma: la etiqueta declara `en`, pero al tratarse de datos tabulares no hay procesamiento linguistico real.
- Sin mantenimiento ni versionado documentado: el repositorio no indica versiones de scikit-learn ni de las librerias usadas, lo que puede causar incompatibilidades al cargar los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/hexsyro/loan-default-model
- Codigo en GitHub: https://github.com/hexsyro/loan-default-detective
- Dataset de entrenamiento (Kaggle): https://www.kaggle.com/datasets/wordsforthewise/lending-club
