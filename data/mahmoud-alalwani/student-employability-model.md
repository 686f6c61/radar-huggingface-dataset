# Mahmoud-ALALwani/student-employability-model

## Resumen

`student-employability-model` es un clasificador binario basado en Random Forest publicado por el usuario Mahmoud-ALALwani en Hugging Face. Su objetivo es predecir la empleabilidad de estudiantes a partir de 35 variables academicas, tecnicas y profesionales (nota media, asistencia, horas de estudio, proyectos, practicas, certificaciones, puntuacion de entrevista, etc.). No es un modelo de lenguaje: es un modelo tabular entrenado con scikit-learn y serializado en formato pickle.

El repositorio ocupa aproximadamente 0,1 GB e incluye el modelo entrenado (`student_placement_model.pkl`), la lista ordenada de caracteristicas (`student_features.pkl`), metadatos (`model_config.json`) y dependencias (`requirements.txt`). Las etiquetas de salida son dos clases codificadas como 0 y 1, cuyo significado concreto no queda definido en la model card.

Su relevancia es limitada: la ficha no documenta metricas de evaluacion, no se ha publicado informacion sobre el conjunto de entrenamiento ni sobre la procedencia de los datos, y el propio autor advierte de que las predicciones no garantizan resultados de empleo. Es util como ejemplo docente de pipeline de clasificacion tabular, pero no como base para decisiones reales sin una validacion externa exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn) |
| Parametros totales | no disponible (modelo tabular, 35 caracteristicas de entrada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos en formatos cuantizables) |
| Idiomas soportados | en, ar (segun metadatos del repo; el modelo opera sobre nombres de columnas en ingles) |
| Licencia | no disponible |
| Formato de pesos | pickle de scikit-learn/joblib (`student_placement_model.pkl`) |
| Tamano del modelo | 86,09 MiB |
| Numero de clases | 2 (codificadas como [0, 1]) |
| Version de scikit-learn | 1.2.2 |
| Version de joblib | 1.2.0 |

## Arquitectura y entrenamiento

El modelo es un `RandomForestClassifier` de scikit-learn, un ensamblado de arboles de decision entrenado mediante bagging. Recibe un vector de 35 caracteristicas tabulares que cubren datos demograficos codificados one-hot (`Gender_Male`, `Gender_Other`), rendimiento academico (`CGPA`, `Attendance_Percentage`, `Academic_Performance_*`), habilidades tecnicas (`Programming_Skill`, `Projects_Completed`, `Certifications`, `Hackathons`), experiencia profesional (`Internships`, `Interview_Score`, `Resume_Score`), habilidades blandas (`Communication_Skills`, `Teamwork`, `Problem_Solving`) y variables categoricas codificadas (`Major_*`, `University_Year_*`, `GitHub_Profile_Yes`, `LinkedIn_Profile_Yes`, `English_Proficiency_*`).

No se documenta el conjunto de datos de entrenamiento: se desconoce el numero de muestras, su origen, si es sintetico o real, el metodo de particion train/test ni si se aplico validacion cruzada o ajuste de hiperparametros. Tampoco se indica el numero de arboles, la profundidad maxima ni otros hiperparametros del bosque. No hay informacion sobre tecnicas de regularizacion, balanceo de clases ni seleccion de caracteristicas.

## Capacidades

- Clasificacion binaria tabular: asigna una de dos clases codificadas a una fila de 35 caracteristicas.
- Prediccion de empleabilidad: el objetivo declarado es estimar la probabilidad de que un estudiante sea empleable segun indicadores academicos y profesionales.
- Inferencia local con scikit-learn: requiere cargar el `.pkl` con la version exacta de scikit-learn (1.2.2) para evitar incompatibilidades.
- No soporta generacion de texto, codigo, matematicas, vision, audio ni razonamiento multi-paso.
- No soporta tool calling, function calling ni agentes.
- No soporta conversation multi-turno ni ventana de contexto: opera sobre filas estaticas.
- Multilingue solo en los metadatos del repo (en, ar); el modelo en si procesa nombres de columna en ingles y no maneja texto libre.

## Casos de uso

- Prototipado academico de modelos tabulares: sirve como ejemplo reproducible de pipeline de clasificacion con scikit-learn para cursos de machine learning, ya que incluye features, modelo y requirements en un unico repo.
- Analisis exploratorio de cohortes universitarias: aplicar el modelo sobre un CSV de estudiantes para observar que variables (CGPA, internships, interview score) correlacionan con la clase positiva, siempre con fines exploratorios y no decisorios.
- Ejercicio de auditoria de modelos: util en formacion sobre sesgos y riesgos, porque incluye variables sensibles codificadas (`Gender_Male`, `Gender_Other`) sin documentacion sobre su tratamiento.
- Demo de despliegue de modelos pickle: permite practicar el empaquetado de un modelo scikit-learn en un microservicio (FastAPI, Flask) y la gestion de versiones de dependencias.
- Comparacion de tecnicas de clasificacion: puede usarse como baseline Random Forest frente a regresion logistica, XGBoost o LightGBM sobre datos tabulares de educacion.
- Generacion de datos sinteticos de prueba: el esquema de 35 caracteristicas sirve para construir CSVs de ejemplo y validar pipelines de ingesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que las metricas de evaluacion no han sido documentadas y que no se hacen afirmaciones de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (modelo tabular de CPU; no usa GPU).
- GPU recomendadas: no aplica; el modelo se ejecuta en CPU con numpy y scikit-learn.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,1 GB y el modelo serializado 86,09 MiB en disco; la RAM necesaria en inferencia es del orden de cientos de MB.
- Opciones de despliegue: carga directa con `joblib.load` o `pickle.load` en Python 3 con scikit-learn 1.2.2, joblib 1.2.0, numpy 1.26.4, scipy 1.11.4 y pandas 2.1.4; tambien encapsulado en FastAPI o Flask.
- Latencia y throughput estimados: no disponibles; para un Random Forest tabular de este tamano se espera inferencia por lotes en CPU en el orden de milisegundos por fila, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Contexto | Licencia | Disponibilidad | Metricas publicadas |
|---|---|---|---|---|---|---|
| student-employability-model (Mahmoud-ALALwani) | Random Forest (scikit-learn) | 35 caracteristicas tabulares | no aplica | no disponible | Hugging Face (0 descargas, 0 likes) | no |
| RandomForestClassifier de scikit-learn (por defecto) | Random Forest | depende del dataset | no aplica | BSD-3-Clause (scikit-learn) | PyPI | no aplica (no es un modelo preentrenado) |
| XGBoost / LightGBM sobre datos tabulares de educacion | Gradient boosting | depende del dataset | no aplica | Apache 2.0 / MIT | ampliamente disponible | requiere entrenamiento propio |
| Regresion logistica (baseline tabular) | Modelo lineal | depende del dataset | no aplica | BSD (scikit-learn) | PyPI | no aplica |

No se conocen modelos publicados en Hugging Face especificamente orientados a prediccion de empleabilidad estudiantil con los que comparar directamente; la comparativa es por categoria tecnica (clasificacion tabular con arboles).

## Limitaciones y advertencias

- Sin licencia declarada: no se especifica el termino legal de uso, lo que impide asumir permiso para uso comercial o redistribucion.
- Sin metricas: no hay precision, recall, F1, AUC ni matriz de confusion; no es posible evaluar si el modelo supera a un clasificador trivial.
- Sin documentacion del dataset: se desconoce si los datos son reales o sinteticos, su tamano, su distribucion y si el modelo puede generalizar fuera del conjunto de entrenamiento.
- Riesgo de alucinacion no aplica, pero si de predicciones no calibradas: un Random Forest sin evaluacion publicada puede producir clasificaciones espurias.
- Variables sensibles: el modelo incluye `Gender_Male` y `Gender_Other` como caracteristicas, lo que puede inducir discriminacion por genero si se usa en decisiones reales; no se documenta ningun analisis de equidad.
- Significado de las clases sin definir: las etiquetas 0 y 1 no se explican en la model card, por lo que la interpretacion del resultado es ambigua.
- Riesgo de incompatibilidad de pickle: cargar el `.pkl` con una version distinta de scikit-learn (no 1.2.2) puede fallar o producir resultados incorrectos.
- Advertencia explicita del autor: las predicciones no son garantia de empleo y el uso real requiere verificar el significado de las clases y el rendimiento del modelo.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mahmoud-ALALwani/student-employability-model
- Documentacion de scikit-learn RandomForestClassifier: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html
- Documentacion de joblib: https://joblib.readthedocs.io/
- Paper original de Random Forests (Breiman, 2001): https://link.springer.com/article/10.1023/A:1010933404324
