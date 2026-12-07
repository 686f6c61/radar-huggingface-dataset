# Joenn2006/marketing-campaign-reach-model

## Resumen

El modelo `Joenn2006/marketing-campaign-reach-model` es un regresor tabular entrenado con scikit-learn para predecir el alcance de mercado (`market_reach`) de campanas de marketing a partir de ocho variables de entrada (gasto publicitario, precio, descuento, ano, mes, region, canal, categoria de producto y segmento de cliente). Lo desarrolla el usuario Joenn2006 y se publica en Hugging Face bajo licencia MIT, con un tamano de repositorio practicamente nulo (0,0 GB) y cero descargas en el momento de la consulta.

No se trata de un modelo de lenguaje ni de una red neuronal: es un artefacto serializado con `joblib` que contiene un `RandomForestRegressor` (seleccionado como mejor variante entre cuatro candidatos) junto con un escalador y metadatos auxiliares. Su proposito es servir de herramienta de simulacion para equipos de medios y analistas de negocio que quieran estimar el alcance de una campana antes de lanzarla, variando presupuesto, precio o descuento.

La relevancia es limitada y muy acotada: el rendimiento medido es bajo (R² de 0,2271 en el mejor caso), el dataset de entrenamiento es pequeno (5.765 filas) y el modelo esta fuertemente acoplado a `scikit-learn==1.6.1`. Resulta util como ejemplo docente o como prototipo interno, no como componente de produccion sin reentrenamiento y validacion adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Regressor (scikit-learn), con pipeline de escalado previo |
| Parametros totales | no disponible (no aplica; modelo de arboles, no red neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (entrada tabular de 8 caracteristicas, 21 columnas tras one-hot encoding) |
| Tipos de cuantizacion | no disponible (no aplica; serializacion `joblib`) |
| Idiomas soportados | en (etiquetas de la model card en ingles; los datos son numericos y categoricos) |
| Licencia | MIT |
| Formato de pesos | `joblib` (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es un `RandomForestRegressor` de scikit-learn, es decir, un ensamblado de arboles de decision con bagging. Antes de la prediccion se aplica un escalador (`scaler.joblib`) sobre las cinco variables numericas (`ad_spend`, `price`, `discount_rate`, `campaign_year`, `campaign_month`); las cuatro variables categoricas (`region`, `channel`, `product_category`, `customer_segment`) se codifican con one-hot encoding, lo que produce 21 columnas de entrada en total. No hay transformer, ni atencion, ni mecanismo de decodificacion: es un modelo puramente tabular.

El entrenamiento se realizo sobre el dataset "Marketing Campaigns Selected Performance Data", con 5.765 filas validas tras eliminar registros sin variable objetivo, y una particion 80:20 entre entrenamiento y test. Se compararon cuatro algoritmos (Random Forest, Gradient Boosting, Ridge y Linear Regression) y se selecciono Random Forest por obtener el mejor MAE, MSE, RMSE y R². No se documenta busqueda de hiperparametros, validacion cruzada, ni tecnicas de regularizacion o calibracion adicionales. Tampoco se indica el numero de arboles, la profundidad maxima ni el criterio de impureza empleados.

## Capacidades

- Prediccion de regresion continua sobre la variable `market_reach` (alcance absoluto de audiencia) a partir de 8 caracteristicas de campana.
- Manejo de variables numericas continuas y enteras (gasto, precio, descuento, ano, mes).
- Manejo de variables categoricas nominales mediante one-hot encoding (region, canal, categoria de producto, segmento de cliente).
- Simulacion de escenarios: permite variar presupuesto, precio o descuento y observar el alcance estimado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues mas alla de las etiquetas en ingles.
- No dispone de modo thinking, vision, audio ni generacion de texto.
- No incorpora explicabilidad nativa expuesta en la model card (sin importancias de variables documentadas).

## Casos de uso

- Planificacion de presupuesto publicitario: dado un gasto (`ad_spend`) propuesto y un canal concreto, el modelo devuelve una estimacion de alcance que ayuda a comparar asignaciones antes de comprometer inversion.
- Simulacion de estrategias de descuento: variando `discount_rate` y `price` se puede explorar como cambia el alcance estimado y ajustar la politica promocional en consecuencia.
- Segmentacion por region y canal: permite estimar el alcance esperado para combinaciones como "Social Media + region Norte" frente a "TV + region Este", apoyando decisiones de mix de medios.
- Analisis de estacionalidad: al incluir `campaign_year` y `campaign_month`, el modelo permite comparar el alcance esperado entre distintos meses y planificar lanzamientos.
- Priorizacion de segmentos de cliente: comparar el alcance estimado entre segmentos Premium, Standard y Budget para decidir a que publico dirigir una campana concreta.
- Prototipo docente o de evaluacion interna: sirve como ejemplo reproducible de pipeline de regresion tabular con scikit-learn, util para formar equipos o validar infraestructura de serving antes de invertir en modelos mas complejos.
- Herramienta de analisis what-if en cuadros de mando: integrable en un notebook o en una API ligera para que analistas de negocio consulten escenarios sin depender de ciencia de datos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test (particion 80:20):

| Modelo | MAE | MSE | RMSE | R² |
|---|---|---|---|---|
| Random Forest Regressor (seleccionado) | 166,82 | 48.817,33 | 220,95 | 0,2271 |
| Gradient Boosting Regressor | 168,73 | 49.511,57 | 222,51 | 0,2161 |
| Ridge Regression | 181,61 | 58.316,72 | 241,49 | 0,0767 |
| Linear Regression | 181,62 | 58.314,60 | 241,48 | 0,0768 |

No se han publicado resultados frente a modelos externos (MMLU, HumanEval, GSM8K u otros) porque no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU. El repositorio ocupa 0,0 GB, por lo que el artefacto es de pocos megabytes.
- GPU recomendadas: ninguna. Cualquier CPU moderna es suficiente; una GPU no aporta ventaja para un Random Forest de este tamano.
- Cabe en cualquier ordenador de consumo, incluidos portatiles basicos y entornos sin GPU.
- Opciones de despliegue: script Python con `joblib` y `scikit-learn==1.6.1`, notebook Jupyter, API ligera con FastAPI o Flask, o tareas batch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del modelo se espera latencia de milisegundos por prediccion en CPU, aunque no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | R² (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Joenn2006/marketing-campaign-reach-model | Random Forest (scikit-learn) | no disponible | no aplica | 0,2271 | MIT | Hugging Face |
| Gradient Boosting Regressor (mismo dataset) | Boosting de arboles | no disponible | no aplica | 0,2161 | no aplica (variante interna) | No publicado como artefacto |
| Ridge Regression (mismo dataset) | Regresion lineal regularizada | no disponible | no aplica | 0,0767 | no aplica (variante interna) | No publicado como artefacto |
| Linear Regression (mismo dataset) | Regresion lineal | no disponible | no aplica | 0,0768 | no aplica (variante interna) | No publicado como artefacto |

No se identifican en la informacion proporcionada modelos publicos comparables de la misma categoria (regresion tabular sobre datos de campanas de marketing) con los que establecer una comparacion directa.

## Limitaciones y advertencias

- Acoplamiento de entorno: serializado con `scikit-learn==1.6.1`; versiones mayores o menores pueden fallar al cargar el modelo.
- Rendimiento bajo: R² de 0,2271 implica que el modelo explica solo en torno al 23 % de la varianza del alcance; el MAE de 166,82 unidades sobre una variable de alcance absoluto limita su uso para decisiones de alto impacto.
- Validez temporal: los datos cubren un periodo concreto; cambios en comportamiento del consumidor, algoritmos de plataformas o factores macroeconomicos reduciran la precision.
- Correlacion, no causalidad: las relaciones aprendidas son matematicas, no causales; no deben interpretarse como garantia de que variar una entrada produzca el efecto predicho.
- Sesgos potenciales: al entrenarse sobre registros historicos de una unica empresa, puede heredar sesgos de asignacion de presupuesto, de seleccion de canales o de segmentacion demografica no documentados.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en el de extrapolacion: entradas fuera del rango de entrenamiento pueden producir predicciones sin sentido sin aviso.
- Cobertura limitada: solo cinco regiones, seis canales, seis categorias de producto y tres segmentos; no generaliza a valores no vistos.
- Idioma: la model card y las etiquetas estan en ingles; no hay soporte documentado en castellano.
- Uso comercial: la licencia MIT lo permite, pero no hay garantias implicitas ni soporte del autor.
- Sin mantenimiento visible: cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de comunidad o validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Joenn2006/marketing-campaign-reach-model
- Repositorio de scikit-learn (dependencia): https://scikit-learn.org
- Documentacion de `joblib`: https://joblib.readthedocs.io
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos asociados al modelo.
