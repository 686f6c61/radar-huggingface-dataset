# jesjop/shop-customers-spending-score

## Resumen

`jesjop/shop-customers-spending-score` es un modelo de regresion lineal serializado con joblib, publicado por el usuario jesjop en Hugging Face. Su objetivo es predecir la puntuacion de gasto (Spending Score, en una escala de 1 a 100) de clientes de una tienda a partir de variables demograficas y socioeconomicas como edad, ingresos anuales, experiencia laboral, tamano familiar, genero y profesion. No es un modelo de lenguaje ni una red neuronal: es un artefacto de machine learning clasico entrenado sobre un unico dataset tabular de 2.000 filas (Customers.csv).

El modelo resuelve un problema de regresion supervisada con seis variables de entrada, de las cuales dos son categoricas (Gender y Profession) y se transforman mediante One-Hot Encoding. La implementacion usa `LinearRegression` de scikit-learn con `fit_intercept=True` y sin escalado de caracteristicas, lo que resulta coherente con la naturaleza del estimador pero limita la calidad del ajuste.

Su relevancia practica es escasa: los resultados de evaluacion publicados por el propio autor muestran un R² de 0,0047, un MAE de 23,68 y un RMSE de 27,83, lo que indica que el modelo apenas explica mas variabilidad que la media del target. El autor lo reconoce explicitamente y lo presenta como una demostracion inicial, no como una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion lineal (scikit-learn `LinearRegression`) |
| Parametros totales | no disponible (coeficientes + intercepto; numero exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | joblib (serializacion Python) |

## Arquitectura y entrenamiento

Se trata de un modelo de regresion lineal multiple implementado con la clase `LinearRegression` de scikit-learn. El pipeline de preprocesamiento documentado incluye imputacion de valores faltantes en la columna `Profession` con la cadena "Unknown" y codificacion One-Hot de las variables categoricas (`Gender`, `Profession`). No se aplica escalado a las variables numericas, decision que el autor justifica por el uso de regresion lineal, si bien en la practica un escalado habria facilitado la interpretacion de coeficientes y la convergencia de variantes regularizadas.

El entrenamiento se realizo sobre el dataset "Shop Customers Dataset" (archivo `Customers.csv`), compuesto por 2.000 filas. La variable objetivo es `Spending Score`, en el rango 1-100. No se documenta el uso de tecnicas de regularizacion (Ridge, Lasso), validacion cruzada, seleccion de caracteristicas ni ingenieria de variables adicional. Tampoco se especifica la particion train/test empleada para calcular las metricas publicadas, lo que impide reproducir el experimento con exactitud.

## Capacidades

- Prediccion de un valor continuo de Spending Score (1-100) a partir de seis variables tabulares de entrada.
- Manejo de variables categoricas mediante One-Hot Encoding en el pipeline asociado.
- Imputacion basica de valores ausentes en la columna `Profession` (relleno con "Unknown").
- Inferencia offline mediante carga del artefacto joblib en Python.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision, audio ni generacion de texto.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Prototipado educativo de pipelines de regresion: sirve como ejemplo minimo de como serializar un modelo de scikit-learn con joblib y publicarlo en Hugging Face, util en cursos y talleres introductorios.
- Prueba de infraestructura de inferencia tabular: permite validar el endpoint de carga de artefactos joblib, el versionado del pipeline y la integracion con un servicio de scoring antes de sustituirlo por un modelo con mejor ajuste.
- Demostracion de analisis de sesgo y calidad de datos: con un R² de 0,0047, el modelo es un caso de estudio claro sobre por que la regresion lineal sin ingenieria de variables no captura relaciones no lineales en datos de clientes.
- Baseline de comparacion: puede usarse como referencia inferior contra la que medir modelos mas elaborados (gradient boosting, random forest, redes tabulares) en el mismo dataset de 2.000 filas.
- Generacion de predicciones de relleno en entornos de test: para maquetas de dashboards o demos de producto donde la precision no es el objetivo.
- Documentacion de buenas practicas de model card: el propio autor declara las limitaciones y las metricas, lo que lo convierte en un ejemplo de transparencia para formacion interna.

## Benchmarks y rendimiento

Unicos resultados publicados por el autor en la model card, sobre un conjunto de evaluacion no especificado:

| Metrica | Resultado |
|---|---:|
| MAE | 23,6801 |
| MSE | 774,4708 |
| RMSE | 27,8293 |
| R² | 0,0047 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el artefacto ocupa 0,0 GB y se ejecuta en CPU.
- GPU recomendadas: no necesarias. Cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU (Raspberry Pi, contenedores ligeros).
- Opciones de despliegue: script Python con `joblib.load`, FastAPI o Flask para exponer un endpoint, o integracion en un pipeline de scikit-learn.
- Latencia y throughput estimados: no publicados; por la naturaleza del modelo (una multiplicacion matricial de dimension reducida) la latencia por peticion deberia ser del orden de microsegundos a milisegundos en CPU, aunque no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | R² publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jesjop/shop-customers-spending-score | Regresion lineal tabular | no disponible | no aplica | 0,0047 | MIT | Hugging Face |
| Regresion lineal con escalado y seleccion de variables | Regresion lineal tabular | no disponible | no aplica | no disponible | no aplica | Implementacion propia |
| Gradient boosting (XGBoost, LightGBM) sobre el mismo dataset | Ensemble de arboles | no disponible | no aplica | no disponible | Apache 2.0 / MIT | Librerias open source |

No se dispone de comparaciones publicadas con alternativas sobre el mismo dataset en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento predictivo muy bajo: R² de 0,0047 indica que el modelo no explica la varianza del target; el MAE de 23,68 sobre una escala de 1-100 supone un error medio cercano al 24 % del rango.
- El propio autor desaconseja su uso como base principal para decisiones de negocio.
- No se documenta la particion train/test, por lo que las metricas no son reproducibles con exactitud.
- El modelo asume relaciones lineales entre las variables de entrada y el Spending Score, supuesto probablemente inadecuado para datos de comportamiento de clientes.
- No se aplica escalado ni regularizacion, lo que puede producir coeficientes inestables ante colinealidad entre variables (por ejemplo, Age y Work Experience).
- La imputacion de `Profession` con "Unknown" puede introducir sesgo si los valores faltantes no son aleatorios.
- Riesgo de alucinacion: no aplica (no es un modelo generativo); el riesgo equivalente es la extrapolacion silenciosa fuera del dominio de entrenamiento.
- Uso comercial permitido por la licencia MIT, pero sin garantias de idoneidad ni de exactitud.
- Sin informacion sobre sesgos demograficos ni sobre la representatividad del dataset de 2.000 filas.
- El artefacto esta serializado con joblib, lo que introduce riesgo de seguridad al cargarlo desde fuentes no verificadas (joblib puede ejecutar codigo arbitrario al deserializar).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jesjop/shop-customers-spending-score
- Documentacion de scikit-learn `LinearRegression`: https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html
- Documentacion de joblib: https://joblib.readthedocs.io/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
