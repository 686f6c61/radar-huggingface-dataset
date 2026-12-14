# elvin02/attrition-ibm-hr-logreg

## Resumen

`attrition-ibm-hr-logreg` es un clasificador binario basado en regresion logistica, publicado por el usuario `elvin02`, que estima la probabilidad de que un empleado abandone una empresa (attrition) a partir de 33 variables de recursos humanos. No es un modelo de lenguaje ni una red neuronal: es un pipeline clasico de scikit-learn (regresion logistica con `StandardScaler` y codificacion one-hot de variables categoricas) serializado con joblib.

El modelo se entrena sobre el conocido dataset publico IBM HR Analytics Employee Attrition & Performance, con 1.470 filas y 34 columnas, disponible en Kaggle. Tras el preprocesamiento, la entrada efectiva al clasificador son 46 caracteristicas. El repositorio ocupa 0,0 GB y se distribuye bajo licencia MIT.

Su relevancia es limitada fuera del ambito academico o de prototipado: sirve como ejemplo reproducible de un flujo de clasificacion tabular completo (datos, escalado, encoding, entrenamiento, serializacion y demo con Gradio), pero sus metricas (recall de 0,3404 sobre la clase positiva) indican una capacidad baja para detectar empleados en riesgo real de fuga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (clasificador lineal de scikit-learn 1.6.1) con pipeline de preprocesamiento |
| Parametros totales | no disponible (modelo lineal; coeficientes no documentados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica (pesos en joblib, sin cuantizacion) |
| Idiomas soportados | no disponible (no procesa texto libre; nombres de columnas y valores categoricos en ingles) |
| Licencia | MIT |
| Formato de pesos | joblib (artefactos `model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica binaria entrenada con scikit-learn 1.6.1. El pipeline incluye un `StandardScaler` aplicado sobre las 25 variables numericas y una codificacion one-hot de las 8 variables categoricas (`BusinessTravel`, `Department`, `EducationField`, `Gender`, `JobRole`, `MaritalStatus`, `Over18`, `OverTime`), lo que da lugar a 46 caracteristicas de entrada al clasificador. La variable objetivo es `Attrition`, con `Yes` como clase positiva (1) y `No` como clase negativa (0).

El conjunto de entrenamiento es el dataset IBM HR Analytics Employee Attrition & Performance, con 1.470 registros y 34 columnas. No se documenta en la model card el particionado train/test, la presencia de validacion cruzada, el manejo de desbalanceo de clases (el dataset original tiene una proporcion aproximada de 16:84 entre clases) ni la busqueda de hiperparametros. Tampoco se indica si se aplico regularizacion L1 o L2, ni el valor de C. Se menciona una evaluacion sobre un conjunto de test, pero sin detallar su tamano.

## Capacidades

- Clasificacion binaria tabular: predice la probabilidad de attrition de un empleado a partir de 33 variables de entrada.
- Preprocesamiento integrado: escalado de variables numericas y codificacion one-hot de categoricas mediante artefactos separados.
- Prediccion de probabilidad (`predict_proba`) y, presumiblemente, etiqueta binaria mediante umbral.
- Carga mediante `joblib.load` de cuatro artefactos: modelo, scaler, nombres de caracteristicas y metadatos.
- Demo interactiva con Gradio (`app.py`), segun la model card.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No tiene capacidades multilingues: opera sobre valores categoricos en ingles del dataset original.

## Casos de uso

- Prototipado academico de clasificacion tabular: sirve como ejemplo completo de pipeline de scikit-learn con serializacion en joblib y demo con Gradio, util para ensenar el flujo end-to-end en cursos o talleres.
- Analisis exploratorio de RRHH: permite calcular probabilidades de attrition para empleados concretos a partir de sus caracteristicas y comparar perfiles dentro de un mismo departamento, siempre como senal orientativa y no como decision final.
- Priorizacion de entrevistas de retencion: el area de RRHH puede ordenar empleados por probabilidad estimada para focalizar conversaciones de retencion, aunque el recall bajo (0,3404) limita su utilidad como filtro unico.
- Integracion en un cuadro de mando interno: el modelo puede cargarse en un script Python que lea datos de un CSV o base de datos y genere una columna de probabilidad por empleado para su visualizacion en un dashboard.
- Comparativa de modelos base: al ser un modelo lineal sencillo con metricas publicadas, puede usarse como baseline frente a modelos mas complejos (random forest, gradient boosting) en el mismo dataset.
- Demo interactiva para presentaciones: la aplicacion Gradio permite mostrar a stakeholders no tecnicos como varian las probabilidades al modificar variables como `OverTime`, `MonthlyIncome` o `YearsAtCompany`.

## Benchmarks y rendimiento

La model card reporta las siguientes metricas sobre el conjunto de test, sin especificar su tamano ni la particion utilizada:

| Metrica | Valor |
|---|---:|
| Accuracy | 0,8605 |
| Precision | 0,6154 |
| Recall | 0,3404 |
| F1-score | 0,4384 |
| ROC-AUC | 0,8109 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un clasificador lineal de scikit-learn que se ejecuta en CPU y ocupa unos pocos kilobytes en memoria.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier equipo, incluido un portatil de gama baja o una Raspberry Pi, dado el tamano del modelo y del dataset.
- Opciones de despliegue: script Python con `joblib` y `pandas`, aplicacion Gradio (`app.py`), o integracion en un servicio web propio. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en la practica, la inferencia sobre una fila es del orden de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `elvin02/attrition-ibm-hr-logreg` | Regresion logistica tabular | no disponible (lineal) | no aplica | MIT | Hugging Face |
| Random Forest sobre el mismo dataset | Ensamble de arboles tabular | no disponible | no aplica | no disponible | Requiere entrenamiento propio |
| Gradient Boosting (XGBoost, LightGBM) sobre el mismo dataset | Ensamble de arboles tabular | no disponible | no aplica | no disponible | Requiere entrenamiento propio |

No se dispone de modelos publicados comparables directamente en la informacion proporcionada; las alternativas habituales para esta tarea (random forest, gradient boosting) suelen superar a la regresion logistica en recall y F1 sobre el dataset IBM HR, pero no se aportan cifras concretas en la model card.

## Limitaciones y advertencias

- Recall bajo (0,3404): el modelo deja sin detectar aproximadamente dos tercios de los empleados que realmente abandonan la empresa, por lo que no es adecuado como unico criterio de decision.
- Precision moderada (0,6154): cerca del 38 % de las alertas positivas corresponden a falsos positivos.
- Entrenado sobre un unico dataset de 1.470 filas con distribucion de clases desbalanceada; la generalizacion a otras empresas o sectores no esta validada.
- Riesgo de sesgo: el dataset IBM HR es sintetico o anonimizado y puede contener sesgos de genero, edad o departamento que el modelo lineal reproduce.
- Las predicciones son estimaciones basadas en patrones historicos, no certezas sobre el comportamiento futuro de un empleado.
- La model card advierte explicitamente que el modelo no debe usarse como unica base para decisiones empresariales.
- Dependencia de la version de scikit-learn (1.6.1): cargar los artefactos joblib con versiones distintas puede provocar errores o comportamientos inesperados.
- No procesa texto libre ni datos no estructurados; requiere exactamente las 33 variables de entrada documentadas.
- La licencia MIT permite uso comercial, pero no exime de las obligaciones eticas y legales sobre tratamiento de datos personales de empleados (RGPD, evaluaciones de impacto, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/elvin02/attrition-ibm-hr-logreg
- Dataset en Kaggle: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
