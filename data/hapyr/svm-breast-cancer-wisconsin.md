# Hapyr/svm-breast-cancer-wisconsin

## Resumen

`Hapyr/svm-breast-cancer-wisconsin` no es un modelo de lenguaje ni una red neuronal profunda, sino un pipeline clasico de aprendizaje supervisado publicado en Hugging Face bajo la libreria `scikit-learn`. Concretamente, encapsula un `StandardScaler` seguido de un `SVC` con kernel RBF, entrenado sobre el dataset publico Wisconsin Breast Cancer (el clasico `load_breast_cancer` de scikit-learn, originalmente de UCI). El artefacto resultante es un objeto serializado con `joblib` que se carga en Python y expone los metodos habituales de scikit-learn (`predict`, `predict_proba`).

El problema que resuelve es la clasificacion binaria tabular de tumores de mama en malignos (clase 0) o benignos (clase 1) a partir de 30 caracteristicas numericas derivadas de imagenes de aspiracion con aguja fina. No hay arquitectura transformer, ni parametros en el sentido de un LLM, ni ventana de contexto: es un modelo de ~600 vectores de soporte sobre 30 dimensiones. Su relevancia es, por tanto, educativa y de referencia: sirve como ejemplo minimo reproducible de un pipeline de clasificacion medica con metricas declaradas (accuracy y F1 ponderado de 0,9825 en test).

El autor declara que el modelo se entreno con un split 80/20 estratificado sobre las 569 muestras del dataset, con hiperparametros fijos (`C=10`, `gamma=0.01`, `kernel=rbf`) tomados de un notebook propio. El repositorio ocupa 0,0 GB (un unico fichero `.pkl` de pocos kilobytes) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: StandardScaler + SVC con kernel RBF |
| Parametros totales | no disponible (modelo no neuronal; ~600 vectores de soporte estimados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular fija de 30 features) |
| Tipos de cuantizacion | no disponible (no aplica; serializacion joblib) |
| Idiomas soportados | no disponible (modelo tabular, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pkl` (joblib) |

## Arquitectura y entrenamiento

El pipeline es intencionadamente simple: una estandarizacion de las 30 features (`StandardScaler`, ajustada sobre el conjunto de entrenamiento) seguida de una maquina de vectores de soporte con kernel gaussiano (`SVC(kernel="rbf", C=10, gamma=0.01)`). No hay capas ocultas, ni atencion, ni mecanismo de decodificacion. El entrenamiento se realizo sobre el dataset Wisconsin Breast Cancer distribuido con scikit-learn, con 569 muestras y 30 features, mediante un split estratificado 80/20 (aproximadamente 455 muestras de entrenamiento y 114 de test).

No se documenta en la model card el uso de validacion cruzada, busqueda de hiperparametros, ni tecnicas de regularizacion adicionales mas alla del propio margen blando del SVM. Tampoco se indica la semilla aleatoria del split, lo que impide reproducir exactamente las metricas declaradas. La innovacion tecnica es nula por diseno: el valor del artefacto esta en su trazabilidad y en la demo interactiva publicada en Streamlit.

## Capacidades

- Clasificacion binaria tabular: predice maligno (0) o benigno (1) a partir de 30 features numericas.
- Estimacion de probabilidad por clase mediante `predict_proba` (SVC con `probability=True` implicito en el uso documentado).
- Integracion directa con el ecosistema scikit-learn: compatible con `Pipeline`, `cross_val_score`, `GridSearchCV` y utilidades de preprocesado.
- Serializacion portable con `joblib` y descarga via `huggingface_hub`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Docencia de machine learning: usar el pipeline como ejemplo minimo reproducible de `StandardScaler + SVC` en asignaturas de reconocimiento de patrones, cargandolo con `joblib.load` y comparando resultados con el notebook original.
- Prototipado rapido de clasificadores tabulares: servir de baseline antes de probar modelos mas complejos (gradient boosting, redes densas) sobre el mismo dataset.
- Validacion de pipelines de scikit-learn: emplear el artefacto como fixture en tests de integracion que verifiquen la carga de modelos desde Hugging Face y la compatibilidad de versiones de scikit-learn.
- Demostracion interactiva en Streamlit: la demo publicada permite a un usuario introducir las 30 features y obtener una prediccion, util para talleres y charlas divulgativas.
- Benchmark de referencia en articulos o comparativas: citar las metricas declaradas (accuracy 0,9825, F1 ponderado 0,9825) como linea base en estudios sobre el dataset Wisconsin.
- Analisis de sensibilidad de hiperparametros: reentrenar con `C` y `gamma` distintos para estudiar el efecto del margen y del ancho del kernel sobre la frontera de decision en datos medicos de baja dimensionalidad.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 0,9825 | Test (20 % estratificado) |
| F1 ponderado | 0,9825 | Test (20 % estratificado) |

No se han publicado resultados adicionales (precision, recall, AUC-ROC, matriz de confusion) ni comparaciones con otros modelos en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU y ocupa del orden de kilobytes en memoria.
- GPU recomendadas: ninguna; el SVM con kernel RBF sobre 569 muestras no se beneficia de aceleracion por GPU en este tamano.
- GPU consumer: irrelevante; cualquier CPU moderna (incluso una Raspberry Pi) ejecuta la inferencia en milisegundos.
- Despliegue: `joblib` + Python, integrable en FastAPI, Flask, Streamlit (demo oficial) o como paso dentro de un pipeline de scikit-learn. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del modelo (prediccion sobre un unico vector de 30 dimensiones) se espera latencia sub-milisegundo por muestra en CPU, aunque no se aporta medicion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hapyr/svm-breast-cancer-wisconsin | SVM RBF (scikit-learn) | ~600 vectores de soporte | no aplica | Accuracy 0,9825 (test) | MIT | Hugging Face |
| Regresion logistica sobre el mismo dataset | Modelo lineal | 30 coeficientes | no aplica | no disponible | no aplica | Entrenable localmente |
| Random Forest sobre el mismo dataset | Ensamble de arboles | no disponible | no aplica | no disponible | no aplica | Entrenable localmente |
| Gradient Boosting (XGBoost/LightGBM) | Ensamble de arboles | no disponible | no aplica | no disponible | no aplica | Entrenable localmente |

No se dispone de datos publicados de benchmarks comparativos frente a estos alternativas en la informacion proporcionada; la comparativa se limita a la categoria y al tipo de modelo.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo se entrena sobre un dataset de benchmark publico y no ha sido validado con datos clinicos reales.
- No sustituye en ningun caso la evaluacion medica profesional; su uso debe restringirse a material educacional.
- Riesgo de sobreajuste al split concreto: no se documenta semilla ni validacion cruzada, por lo que las metricas pueden no ser reproducibles.
- Sesgo de dominio: las 30 features provienen de un unico centro y una unica modalidad de adquisicion de imagenes; el modelo no generalizara a otras poblaciones o equipos sin reentrenamiento.
- Dependencia de version de scikit-learn: un `.pkl` cargado con una version distinta a la usada en el entrenamiento puede fallar o producir predicciones inconsistentes.
- Sin soporte para datos faltantes: el `StandardScaler` y el `SVC` requieren un vector completo de 30 features; no hay imputacion en el pipeline.
- Licencia MIT: permite uso comercial y modificacion, pero no exime de las responsabilidades regulatorias aplicables a software sanitario.
- Ausencia de documentacion sobre calibracion de probabilidades: `predict_proba` en SVC requiere `probability=True` y su calibracion (Platt scaling interno) no se detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hapyr/svm-breast-cancer-wisconsin
- Demo interactiva en Streamlit: https://svm-breast-cancer-demo.streamlit.app/
- Dataset original en UCI: no disponible en la informacion proporcionada
- Documentacion de scikit-learn sobre SVC: no disponible en la informacion proporcionada
- Notebook de referencia (`pattern-recognition-ml/notebooks/02_breast_cancer_svm_pipeline.ipynb`): no disponible como enlace publico en la informacion proporcionada
