# ferirstnd/used-car-price-prediction

## Resumen

`ferirstnd/used-car-price-prediction` es un modelo de regresion tabular publicado en Hugging Face por el usuario ferirstnd. No se trata de un modelo de lenguaje ni de una red neuronal: es un pipeline de scikit-learn basado en una regresion Ridge con `alpha=10.0`, serializado con joblib, que estima el precio de mercado (en USD) de vehiculos de segunda mano a partir de siete caracteristicas tabulares (marca, modelo, ano, cilindrada, kilometraje, combustible y transmision).

El modelo se entrena sobre el dataset publico "Car Price Prediction" de Kaggle, compuesto por 1.000 registros de vehiculos con una division 80/20 (800 filas de entrenamiento y 200 de test, `random_state=42`). La variable objetivo `Price` es continua y oscila entre 6.704,95 y 41.780,50 USD en el conjunto de datos. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es limitada y muy acotada: sirve como linea base interpretable para tasacion automatica de vehiculos dentro de la distribucion de entrenamiento (marcas Audi, BMW, Ford, Honda y Toyota, anos 2000-2021), no como componente generativo. La licencia no esta declarada en la informacion disponible, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion Ridge (regresion lineal con regularizacion L2), `alpha=10.0`, sobre pipeline de scikit-learn con escalado y variables dummy |
| Parametros totales | no disponible (los coeficientes dependen del numero de features tras one-hot encoding; no se publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto de tokens) |
| Tipos de cuantizacion | no aplica (pesos en joblib, sin cuantizacion) |
| Idiomas soportados | no disponible (las categorias del dataset estan en ingles: `Petrol`, `Diesel`, `Automatic`, etc.) |
| Licencia | no disponible |
| Formato de pesos | joblib (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es una regresion Ridge, es decir, una regresion lineal con penalizacion L2 sobre los coeficientes, con hiperparametro `alpha=10.0` (valor "tuned" segun la model card, aunque no se documenta el procedimiento de busqueda). El pipeline incluye un `StandardScaler` para las variables numericas (`Year`, `Engine Size`, `Mileage`) y codificacion one-hot para las categoricas (`Make`, `Model`, `Fuel Type`, `Transmission`), gestionada mediante el objeto `metadata.joblib` que separa columnas categoricas y numericas. El artefacto se guardo con `scikit-learn==1.6.1`, requisito de entorno explicito en la model card.

El entrenamiento se realizo sobre 800 filas del dataset de Kaggle, con 7 features de entrada y 1 objetivo continuo. No se documenta numero de tokens (no aplica), composicion del dataset mas alla de los rangos indicados, ni procesos de RLHF/DPO (no aplica a un modelo supervisado clasico). Tampoco se describe validacion cruzada, busqueda de hiperparametros ni analisis de residuos. La innovacion tecnica es nula por diseno: se trata de una linea base estadistica interpretable.

## Capacidades

- Regresion tabular supervisada: predice un precio continuo en USD a partir de siete campos estructurados.
- Inferencia por lotes o individual mediante `model.predict` sobre un `DataFrame` con el esquema exacto de features.
- Interpretabilidad directa de coeficientes (signo y magnitud de cada feature sobre el precio), propia de un modelo lineal regularizado.
- Preprocesado integrado: escalado de numericas y expansion one-hot de categoricas encapsulados en artefactos separados.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Tasacion preliminar en concesionarios: dado un vehiculo con marca, modelo, ano, cilindrada, kilometraje, combustible y transmision, el modelo devuelve un precio de referencia en USD con un MAE de 1.807,72 USD en test, util como primera cifra antes de la inspeccion fisica.
- Valoracion de trade-in en portales de compraventa: integrado como endpoint de scikit-learn detras de un formulario web, permite generar una horquilla orientativa instantanea para el usuario.
- Filtro de anuncios sospechosos: comparar el precio publicado de un anuncio con la prediccion del modelo y marcar desviaciones superiores a un umbral (por ejemplo, 2 x RMSE) para revision manual.
- Analitica de depreciacion por marca y ano: usando los coeficientes del modelo Ridge se puede cuantificar el efecto marginal de cada ano de antiguedad y cada 10.000 millas sobre el precio, alimentando informes de mercado.
- Baseline en proyectos de ML internos: sirve como referencia minima contra la que comparar modelos no lineales (gradient boosting, random forest) antes de invertir en ingenieria de features.
- Docencia y prototipado rapido: ejemplo reproducible de pipeline completo (escalado, one-hot, Ridge, serializacion joblib) para cursos de regresion tabular.
- Simulacion de escenarios "que pasaria si": variar el kilometraje o el ano manteniendo el resto de campos para estimar el impacto en la tasacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (n = 200):

| Metrica | Valor |
|---|---|
| RMSE | 2.232,75 USD |
| MAE | 1.807,72 USD |
| MSE | 4.985.169,20 |
| R² | 0,8178 |

No se han publicado comparaciones con otros modelos (random forest, gradient boosting, XGBoost) sobre el mismo split en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: ninguna; no se requiere aceleracion por hardware.
- Cabe en cualquier consumer GPU y en CPU de un solo nucleo para inferencia individual.
- Opciones de despliegue: script Python con `joblib` + `scikit-learn==1.6.1`, API REST con FastAPI o Flask, o servicio gestionado que soporte artefactos joblib. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no publicados. Por la naturaleza del modelo (una multiplicacion matriz-vector sobre un numero reducido de features) se espera latencia de microsegundos a milisegundos en CPU, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Features de entrada | Metrica publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ferirstnd/used-car-price-prediction | Ridge (alpha=10.0) | 7 tabulares | R² 0,8178; MAE 1.807,72 USD | no disponible | Hugging Face |
| Alternativas de regresion tabular (Random Forest, Gradient Boosting, XGBoost) sobre el mismo dataset | Ensemble de arboles | 7 tabulares | no disponible | no disponible | no disponible |
| Modelos de valoracion de vehiculos comerciales (p. ej. APIs de tasacion tipo Kelley Blue Book, AutoScout24) | Propietarios, no publicos | Decenas de features (estado, historial, equipamiento) | no disponible | propietaria | APIs de pago |

No se dispone de comparaciones directas publicadas con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El dataset carece de indicadores de estado fisico (historial de accidentes, mantenimiento, desgaste de neumaticos y frenos, nivel de equipamiento), que explican el ~18,2% de varianza no capturada segun el autor.
- Valido unicamente para la distribucion de entrenamiento: marcas Audi, BMW, Ford, Honda y Toyota, anos 2000-2021. Extrapolar a marcas de lujo, exoticas o anos posteriores exige reentrenamiento.
- Las categorias `Model A` a `Model E` son genericas y no corresponden a modelos reales de vehiculo, lo que limita la aplicabilidad practica directa.
- Los coeficientes reflejan correlaciones estadisticas, no relaciones causales de valoracion de ingenieria.
- Riesgo de predicciones poco fiables fuera del rango de las features numericas (cilindrada 1,0-4,5 L, kilometraje 56-199.867 millas, precio 6.704,95-41.780,50 USD).
- Licencia no declarada: no se puede asumir permiso para uso comercial sin confirmacion del autor.
- Dependencia estricta de `scikit-learn==1.6.1`; otras versiones pueden fallar al deserializar el joblib.
- El snippet de la model card contiene un identificador de repositorio distinto (`ysmttan/used-car-price-prediction`) y nombres de variables en indonesio; conviene verificar las rutas reales de los artefactos antes de integrarlo.
- Sin mantenimiento documentado ni metricas de calibracion; sin descargas ni likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ferirstnd/used-car-price-prediction
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/amjadzhour/car-price-prediction/data
- Documentacion de scikit-learn (Ridge): https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html
- Documentacion de joblib: https://joblib.readthedocs.io/
