# AroshN/sri-lanka-used-car-price-model

## Resumen

El modelo `AroshN/sri-lanka-used-car-price-model` es un artefacto de aprendizaje automatico supervisado para regresion tabular, entrenado para predecir el precio de anuncios de coches de segunda mano en Sri Lanka expresado en rupias de Sri Lanka (LKR). Lo desarrolla el usuario de Hugging Face AroshN y se publica bajo licencia MIT. No se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de un ensamblado (stacking/ensemble) de modelos de gradient boosting sobre caracteristicas tabulares, empaquetado con scikit-learn y serializado en formato joblib.

El problema que resuelve es acotado y de dominio muy especifico: dada una serie de atributos de un vehiculo usado (marca, modelo, ano, kilometraje, transmision, combustible, etc., segun el dataset asociado), estimar su precio de mercado en LKR. Es relevante para desarrolladores que quieran integrar una estimacion de precios en una aplicacion de compraventa de coches en Sri Lanka, y sirve como ejemplo de pipeline completo de regresion tabular publicado como artefacto reproducible junto a su dataset y su demo.

La informacion disponible es escasa: el repositorio tiene 0,0 GB de tamano reportado, 0 descargas y 0 likes, y la model card solo describe los ficheros incluidos y enlaza al dataset y a una demo en Streamlit. No se detallan hiperparametros, metricas ni composicion exacta del dataset en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado (stacking/ensemble) de modelos de gradient boosting (LightGBM, CatBoost) sobre datos tabulares, con preprocesador de scikit-learn |
| Parametros totales | no disponible (modelo tabular, no aplica el concepto de parametros de red neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no procesa secuencias de texto) |
| Tipos de cuantizacion | no aplica (artefacto joblib, no se cuantiza) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; las categorias del dataset estan presumiblemente en ingles) |
| Licencia | MIT |
| Formato de pesos | joblib (`price_model.joblib`, `preprocessor.joblib`) |

## Arquitectura y entrenamiento

La arquitectura es un ensamblado de regresion tabular. Segun las etiquetas de la model card, combina LightGBM y CatBoost dentro de un esquema de stacking, con un preprocesador independiente (probablemente ColumnTransformer de scikit-learn para codificar variables categoricas y escalar numericas). El artefacto `price_model.joblib` empaqueta preprocesador y modelo en un unico bundle listo para inferencia, y `preprocessor.joblib` es una copia independiente del preprocesador.

El entrenamiento se realizo sobre el dataset `AroshN/sri-lanka-used-car-listings`, tambien del mismo autor. No se especifican en la informacion proporcionada el numero de filas, la lista de columnas, la estrategia de validacion, los hiperparametros ni si hubo ajuste fino de los modelos base. Tampoco se documenta ninguna innovacion tecnica mas alla del propio ensamblado.

## Capacidades

- Prediccion de precios de coches usados en LKR a partir de caracteristicas tabulares del vehiculo.
- Regresion supervisada de un unico objetivo continuo (precio).
- Integracion sencilla en pipelines de Python via `joblib.load` y scikit-learn.
- Uso directo en una aplicacion Streamlit (demo enlazada por el autor).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni modo de pensamiento.
- No es un modelo de agentes.

## Casos de uso

- Tasacion automatica en portales de compraventa: cargar `price_model.joblib` con `joblib.load` y pasar las caracteristicas del anuncio para obtener un precio estimado en LKR que sirva de referencia al vendedor.
- Deteccion de anuncios fuera de precio: comparar el precio publicado con la prediccion del modelo y marcar desviaciones grandes para revision manual en un marketplace.
- Demo interactiva para usuarios finales: desplegar la demo Streamlit del autor o una equivalente para que un usuario introduzca los datos de su coche y reciba una estimacion inmediata.
- Analisis de mercado: aplicar el modelo en lote sobre el dataset de anuncios para estudiar la distribucion de precios por marca, ano y kilometraje en Sri Lanka.
- Integracion en backend de una app movil de compraventa: exponer el bundle joblib detras de un endpoint HTTP que reciba un JSON con las caracteristicas del vehiculo y devuelva el precio estimado.
- Educacion y prototipado: usar el par dataset + modelo como ejemplo reproducible de pipeline de regresion tabular con stacking para cursos o tutoriales de machine learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es tabular y de tamano reducido (repositorio de 0,0 GB reportado), por lo que se ejecuta en CPU sin GPU.
- GPU: no necesaria ni aprovechable para este tipo de artefacto.
- Cabe en cualquier equipo consumer, incluidos portatiles modestos y entornos de contenedor con poca memoria.
- Opciones de despliegue: script Python con scikit-learn y joblib, API con FastAPI o Flask, aplicacion Streamlit, o empaquetado en un contenedor Docker.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica, la inferencia de un ensamblado de gradient boosting sobre una fila es del orden de milisegundos, aunque no se aporta medicion oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AroshN/sri-lanka-used-car-price-model | Ensamblado tabular (LightGBM + CatBoost) | no disponible | no aplica | MIT | Hugging Face (0 descargas) |
| Modelos de regresion tabular genericos de scikit-learn | Regresion tabular | no aplica | no aplica | BSD-3-Clause | PyPI |
| XGBoost / LightGBM preentrenados para precios de coches | Gradient boosting tabular | no disponible | no aplica | depende del artefacto | repositorios varios |

No se dispone de modelos comparables especificos para el mercado de Sri Lanka en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo predice precios de coches usados en Sri Lanka y en LKR; fuera de ese contexto las predicciones no son fiables.
- Entrenado sobre un dataset concreto del autor; puede reflejar sesgos de la muestra (marcas, anos o rangos de precio sobrerrepresentados) y degradarse ante distribuciones distintas.
- Riesgo de predicciones erroneas ante valores atipicos o categorias no vistas durante el entrenamiento; el preprocesador puede fallar o producir codificaciones no validas.
- No se documentan metricas de error (MAE, RMSE, R2) en la informacion disponible, por lo que no es posible evaluar su calidad predictiva antes de usarlo.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantia alguna por parte del autor.
- Repositorio con 0 descargas y 0 likes y creado recientemente; no hay evidencia de uso en produccion ni de mantenimiento.
- No es un modelo de lenguaje: no debe emplearse para tareas de NLP, generacion de texto ni razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AroshN/sri-lanka-used-car-price-model
- Dataset: https://huggingface.co/datasets/AroshN/sri-lanka-used-car-listings
- Demo en Streamlit: https://huggingface.co/spaces/AroshN/sri-lanka-used-car-price-predictor
