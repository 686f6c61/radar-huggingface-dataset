# moonkaa/predict-turnover-ds

## Resumen

`moonkaa/predict-turnover-ds` es un clasificador tabular binario entrenado con scikit-learn para predecir la probabilidad de que un candidato a puestos de ciencia de datos muestre tendencia a cambiar de empleo. Lo desarrolla el usuario moonkaa y se publica bajo licencia MIT. No es un modelo de lenguaje: es un pipeline de machine learning clasico serializado con joblib que consume 12 variables tabulares (ciudad, genero, nivel educativo, tamano de empresa, horas de formacion, experiencia, etc.) y devuelve una probabilidad de la clase "job change".

El modelo se apoya en un Random Forest Classifier optimizado mediante Grid Search con validacion cruzada de 5 folds, usando `class_weight=balanced`, `max_depth=None`, `min_samples_leaf=5` y `n_estimators=400`. El dataset de origen es el conocido "HR Analytics: Job Change of Data Scientists" de Kaggle, con 19.158 filas y 12 features de entrada que, tras el encoding, se expanden a 169 columnas.

Su relevancia es acotada y de nicho: sirve como ejemplo didactico de pipeline de clasificacion tabular aplicado a HR analytics y como componente de apoyo en procesos de reclutamiento, explicitamente no como base unica de decision. El repositorio ocupa 0,1 GB y la model card esta redactada en indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn) |
| Parametros totales | no disponible (400 arboles de decision; numero de nodos no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto textual) |
| Tipos de cuantizacion | no aplica (serializado con joblib) |
| Idiomas soportados | id (indonesio, segun metadatos; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (serializacion de scikit-learn 1.6.1) |

## Arquitectura y entrenamiento

El modelo es un Random Forest Classifier, un ensemble de 400 arboles de decision entrenados con bagging y seleccion aleatoria de features en cada split. La configuracion final se obtuvo mediante Grid Search con validacion cruzada de 5 folds, fijando `class_weight=balanced` para compensar el desbalance de clases, sin limite de profundidad (`max_depth=None`) y con un minimo de 5 muestras por hoja (`min_samples_leaf=5`). El preprocesado incluye encoding de las variables categoricas, que transforman las 12 features originales en 169 columnas de entrada.

Los datos de entrenamiento provienen del dataset publico "HR Analytics: Job Change of Data Scientists" de Kaggle, con 19.158 registros. No se documenta en la model card el uso de tecnicas de regularizacion adicionales, calibracion de probabilidades, RLHF ni ningun otro proceso de ajuste mas alla del Grid Search. La innovacion tecnica es minima: se trata de un pipeline estandar de clasificacion tabular supervisada.

## Capacidades

- Clasificacion binaria tabular: predice la probabilidad de que un candidato pertenezca a la clase "job change" a partir de 12 variables de perfil.
- Manejo de desbalance de clases mediante `class_weight=balanced`, orientado a priorizar la sensibilidad (recall) sobre la precision.
- Procesamiento de variables numericas, ordinales y categoricas tras encoding.
- Salida de probabilidad calibrada de forma nativa por el bosque (fraccion de votos de los 400 arboles).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No soporta function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingue: no aplica, el modelo no procesa lenguaje natural.
- Capacidad especial: ninguna (no hay modo thinking, vision ni audio).

## Casos de uso

- Triaje de candidatos en procesos de reclutamiento: el modelo puntua cada perfil con una probabilidad de job change, permitiendo priorizar entrevistas o ajustar el discurso de retencion. Es adecuado por su bajo coste computacional y su salida probabilistica interpretable.
- Analisis de cohortes de candidatos para HR analytics: se puede ejecutar en lote sobre el historico de aplicaciones para identificar segmentos con mayor propension al cambio, usando el `city_development_index` y la experiencia como variables explicativas clave.
- Segmentacion de talento en procesos de onboarding: aplicar el modelo a nuevos empleados para detectar perfiles con mayor riesgo de rotacion temprana y disenar planes de retencion personalizados.
- Priorizacion de candidatos en bolsas de empleo: integrar el score en un ATS (Applicant Tracking System) para ordenar candidaturas por probabilidad de cambio, siempre como senal complementaria a la revision humana.
- Investigacion academica y docencia: ejemplo reproducible de pipeline scikit-learn con Grid Search, encoding de categoricas y metricas de clasificacion desbalanceada, util para cursos de ML aplicado a RRHH.
- Prototipado rapido en un Gradio Space: el autor publica una demo interactiva, lo que facilita la validacion del modelo por parte de equipos de HR sin infraestructura propia.
- Analisis de sensibilidad de politicas de retencion: simular escenarios variando `training_hours` o `company_size` para estimar como cambia la probabilidad de job change en distintos perfiles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Recall | 77,38 % |
| Precision | 54,82 % |
| F1-score | 0,6418 |
| Accuracy | no disponible |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Las metricas anteriores corresponden al subset de prueba segun la model card del autor.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo corre en CPU. El repositorio ocupa 0,1 GB, por lo que la inferencia cabe holgadamente en RAM convencional (menos de 1 GB).
- GPU recomendadas: ninguna necesaria. Cualquier CPU moderna es suficiente para inferencia en lote.
- Cabe en cualquier consumer GPU y en la mayoria de entornos sin GPU (portatiles, contenedores, funciones serverless).
- Opciones de despliegue: script Python con `joblib.load` y `scikit-learn==1.6.1`, API REST con FastAPI o Flask, o el Gradio Space publicado por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo (400 arboles, 169 features) se espera latencia de milisegundos por muestra en CPU, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| moonkaa/predict-turnover-ds | Random Forest (scikit-learn) | no disponible | no aplica | MIT | Recall 77,38 %, F1 0,6418 |
| XGBoost / LightGBM sobre el mismo dataset | Gradient boosting | no disponible | no aplica | MIT / Apache 2.0 | Habitualmente superan a Random Forest en tabular, pero no hay resultados publicados en esta ficha |
| Regresion logistica sobre el mismo dataset | Modelo lineal | no disponible | no aplica | MIT | Baseline interpretable, menor recall esperado en clases desbalanceadas |

No se dispone de comparativas numericas publicadas con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Recall imperfecto (77,38 %): una parte de los candidatos con tendencia real a cambiar de empleo no se detecta (falsos negativos).
- Precision limitada (54,82 %): mas de la mitad de las predicciones positivas pueden ser falsos positivos, lo que desaconseja usar el score como criterio unico de seleccion o de trato hacia el candidato.
- El modelo captura asociaciones estadisticas, no relaciones causales; no debe interpretarse como explicacion del comportamiento del candidato.
- Sesgos potenciales derivados del dataset original: la variable `gender` y `city` pueden introducir sesgos demograficos y geograficos que no se documentan ni se corrigen en la model card.
- Dependencia estricta de la version de scikit-learn (1.6.1); cargar el joblib con otra version puede producir errores o predicciones inconsistentes.
- Ambito limitado a candidatos a ciencia de datos del dataset de Kaggle; la generalizacion a otros sectores, paises o roles no esta validada.
- La model card esta en indonesio y no documenta calibracion de probabilidades, analisis de subgrupos ni evaluacion de fairness.
- Uso comercial permitido por la licencia MIT, pero el autor restringe explicitamente el uso como base unica de decision de seleccion; conviene acompanar el score con revision humana y cumplimiento normativo (por ejemplo, RGPD en la UE).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonkaa/predict-turnover-ds
- Demo Gradio: https://huggingface.co/spaces/moonkaa/2025121026
- Dataset de origen en Kaggle: https://www.kaggle.com/datasets/arashnic/hr-analytics-job-change-of-data-scientists
