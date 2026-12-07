# dilvenka/bank-personal-loan-prediction

## Resumen

`dilvenka/bank-personal-loan-prediction` es un modelo de clasificación binaria tabular entrenado para predecir la probabilidad de que un cliente bancario acepte una oferta de préstamo personal. Lo desarrolla el usuario de Hugging Face `dilvenka` y se distribuye bajo licencia MIT. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un artefacto serializado con `joblib` que contiene un clasificador de scikit-learn junto con el escalador y las utilidades de preprocesado necesarias para la inferencia.

El modelo resuelve un problema clásico de segmentación de campañas de marketing bancario: identificar, a partir de datos demográficos y de comportamiento financiero, qué clientes tienen mayor propensión a contratar un préstamo. Se entrenó sobre el dataset público "Bank Personal Loan Modelling" de Kaggle, con 5.000 filas tras limpieza y 12 variables de entrada, y declara una precisión global del 98,70% sobre un conjunto de prueba estratificado de 1.000 filas.

Su relevancia es limitada al ámbito de la analítica tabular aplicada: no dispone de arquitectura transformer, contexto, capacidades generativas ni soporte multilingüe. Es un artefacto de tamaño despreciable (0,0 GB) pensado para integrarse en un pipeline de scoring batch o en un servicio de inferencia ligero, no para tareas de IA generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador tabular de scikit-learn serializado con joblib (algoritmo concreto no especificado en la model card) |
| Parametros totales | no disponible (modelo tabular, no neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 12 caracteristicas tabulares) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | indonesio (metadatos y documentacion); las variables de entrada son numericas y categoricas codificadas |
| Licencia | MIT |
| Formato de pesos | joblib (artefactos `model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El artefacto es un modelo de aprendizaje supervisado para clasificación binaria sobre datos tabulares. La model card no especifica el algoritmo concreto (regresión logística, random forest, gradient boosting u otro), por lo que este dato debe considerarse no disponible. El pipeline incluye un `StandardScaler` ajustado sobre las variables numéricas (`Age`, `Experience`, `Income`, `CCAvg`, `Mortgage`) y codificación one-hot y ordinal para las categóricas (`Education`, `Family`, `Securities Account`, `CD Account`, `Online`, `CreditCard`). Se descartaron el identificador único y el código postal para evitar sobreajuste.

El entrenamiento se realizó sobre 5.000 filas del dataset público de Kaggle, con una división estratificada que reserva 1.000 filas para prueba. El conjunto presenta un fuerte desbalance de clases (90,4% negativos frente a 9,6% positivos), lo que condiciona la interpretación de las métricas: la exactitud del 98,70% debe leerse junto con el recall de la clase minoritaria (0,95) y su F1 (0,93). No se documenta en la información disponible el uso de técnicas de remuestreo, ponderación de clases, validación cruzada ni ajuste de hiperparámetros.

## Capacidades

- Clasificación binaria tabular: predice si un cliente acepta (1) o rechaza (0) una oferta de préstamo personal.
- Entrada estructurada: consume 12 características numéricas y categóricas codificadas, en el orden exacto definido por `feature_names.joblib`.
- Preprocesado empaquetado: incluye el escalador y los metadatos de columnas numéricas, lo que simplifica la integración en producción.
- Inferencia batch o por registro: el ejemplo de la model card opera sobre un `DataFrame` de pandas con una o varias filas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, visión, audio ni modo thinking.
- Capacidad multilingüe: no aplica; la salida es una etiqueta binaria y la documentación está en indonesio.

## Casos de uso

- Segmentación de campañas de préstamos personales: puntuar la base de clientes y priorizar los contactos con mayor probabilidad de aceptación, reduciendo el coste por conversión de la campaña.
- Scoring previo a la llamada comercial: integrar el modelo en el CRM para que el agente vea una probabilidad de aceptación antes de iniciar el contacto y ajuste el argumentario.
- Filtrado de listas de marketing: descartar clientes con probabilidad muy baja de contratación para no saturar canales y preservar la reputación de marca.
- Análisis de propensión por segmentos: agrupar las predicciones por nivel educativo, familia o uso de banca online para diseñar ofertas diferenciadas.
- Validación de hipótesis de negocio: usar el modelo como referencia rápida para comprobar si una nueva campaña supera la propensión base estimada por el clasificador.
- Prototipado de pipelines de ML tabular: servir como ejemplo reproducible de serialización con joblib y despliegue ligero en un endpoint de scoring.
- Enriquecimiento de dashboards de marketing: exponer la probabilidad por cliente en herramientas de BI para seguimiento semanal de la campaña.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.000 filas de prueba estratificadas:

| Metrica | Clase 0 (no acepta) | Clase 1 (acepta) | Media macro | Media ponderada |
|---|---|---|---|---|
| Precision | 0,99 | 0,92 | 0,96 | 0,99 |
| Recall | 0,99 | 0,95 | 0,97 | 0,99 |
| F1-score | 0,99 | 0,93 | 0,96 | 0,99 |
| Exactitud global | — | — | 0,9870 (98,70%) | — |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU: innecesaria; cualquier CPU moderna es suficiente para la inferencia.
- Cabe en cualquier equipo de consumo: el repositorio ocupa 0,0 GB y los artefactos joblib son de tamaño reducido.
- Despliegue: Python con `scikit-learn` 1.6.1 y `joblib`, tal como indica el autor; puede servirse mediante Flask, FastAPI o integrarse en un job batch.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica, la inferencia de un clasificador tabular de este tamaño suele ser de milisegundos por registro, aunque no se aporta medición oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dilvenka/bank-personal-loan-prediction | Clasificador tabular (scikit-learn + joblib) | no disponible | no aplica | MIT | Hugging Face |
| Alternativas de clasificación tabular con gradient boosting (XGBoost, LightGBM, CatBoost) | Modelos tabulares | no disponible | no aplica | Licencias propias de cada librería | Librerías open source |
| Regresión logística con preprocesado equivalente | Modelo lineal tabular | no disponible | no aplica | MIT / BSD segun implementacion | scikit-learn |

No se dispone de benchmarks comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Dependencia de la población: el modelo se entrenó con datos históricos de una región concreta; las correlaciones aprendidas pueden no trasladarse a otras geografías o periodos.
- Desbalance de clases severo (9,6% positivos): aunque las métricas declaradas son altas, conviene validar el comportamiento en producción con datos propios y vigilar falsos negativos y falsos positivos.
- Riesgo de sobreajuste no descartado: la model card no documenta validación cruzada ni ajuste de hiperparámetros, por lo que el 98,70% podría no generalizar.
- Compatibilidad estricta de versión: el autor advierte que el modelo se guardó con scikit-learn 1.6.1 y que otras versiones pueden provocar errores de deserialización.
- Idiomas: la documentación está en indonesio y las variables de entrada son numéricas o codificadas; no hay soporte lingüístico adicional.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución y las condiciones del dataset original de Kaggle.
- No es un modelo generativo: no debe emplearse para texto, razonamiento, código ni tareas fuera del scoring tabular.
- Sesgos potenciales: al tratarse de datos demográficos y financieros históricos, puede reflejar sesgos de la población de entrenamiento en variables como edad, educación o ingresos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dilvenka/bank-personal-loan-prediction
- Dataset de origen en Kaggle: https://www.kaggle.com/datasets/itsmesunil/bank-loan-modelling
