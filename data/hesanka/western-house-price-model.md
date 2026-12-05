# Hesanka/western-house-price-model

## Resumen

El modelo `Hesanka/western-house-price-model` es un regresor tabular basado en CatBoost desarrollado por el usuario Hesanka para estimar precios de vivienda en la provincia occidental de Sri Lanka (distritos de Colombo, Gampaha y Kalutara). Se entrena a partir de anuncios inmobiliarios extraidos de ikman.lk, el portal de clasificados mas usado del pais, y predice el precio de salida (asking price) de casas en venta. No es un modelo de lenguaje: es un modelo de regresion supervisada sobre datos estructurados.

La particularidad tecnica mas relevante es el tratamiento del target: no se modela el precio bruto, sino el logaritmo del precio deflactado con el Indice de Valoracion de Suelo Residencial del Banco Central de Sri Lanka (CBSL). En el momento de servir predicciones, el resultado se reinfla al ultimo valor del indice disponible, lo que permite corregir la deriva temporal del mercado inmobiliario. Ademas, cada prediccion se explica con valores exactos de TreeSHAP, lo que aporta interpretabilidad a nivel de instancia.

El modelo se publica con artefactos auxiliares (`location_lookup.json` con coordenadas de sublocalidades y el ultimo indice por distrito, `serving_meta.json` con una banda de error del 80 % y `release.json` con el commit y metricas de la release). El repositorio ocupa 0.0 GB segun Hugging Face, lo que es coherente con un modelo CatBoost de tamano contenido. La licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CatBoost (gradient boosting sobre arboles de decision con soporte nativo de variables categoricas) |
| Parametros totales | no disponible (no aplica en el sentido de redes neuronales; numero de arboles y profundidad no declarados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; no procesa secuencias de texto) |
| Tipos de cuantizacion | no disponible (formato nativo `.cbm` de CatBoost) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; las variables categoricas estan en el dataset original) |
| Licencia | no disponible |
| Formato de pesos | `.cbm` (CatBoost binary model) |

## Arquitectura y entrenamiento

El modelo es un regresor CatBoost, una implementacion de gradient boosting sobre arboles de decision que destaca por su manejo nativo de variables categoricas mediante statisticas ordenadas (ordered target statistics) y por el uso de arboles oblivious (simetricos) como estructura base. No hay informacion publica sobre el numero de arboles, profundidad, learning rate ni hiperparametros de regularizacion empleados.

El entrenamiento se realiza sobre anuncios de ikman.lk de la provincia occidental de Sri Lanka. El target es `log(price)` deflactado con el Indice de Valoracion de Suelo Residencial del CBSL, y en serving se reinfla al ultimo valor del indice por distrito (almacenado en `location_lookup.json`). La model card menciona explicabilidad con valores exactos de TreeSHAP, lo que sugiere que el pipeline de serving calcula contribuciones por feature para cada prediccion. Tambien se publica una banda de error del 80 % en `serving_meta.json`, aunque no se detalla como se deriva (probablemente cuantiles empiricos del error en hold-out). No se documenta el volumen de datos de entrenamiento, la ventana temporal cubierta ni el esquema exacto de features.

## Capacidades

- Regresion tabular sobre variables estructuradas de inmuebles (precio de salida estimado).
- Manejo nativo de variables categoricas (distrito, sublocalidad, tipo de propiedad, etc.) sin necesidad de one-hot encoding.
- Deflactacion y reinflacion temporal del target mediante el indice CBSL, lo que permite mantener predicciones calibradas a lo largo del tiempo.
- Explicabilidad por instancia con valores exactos de TreeSHAP.
- Banda de error del 80 % publicada en `serving_meta.json` para intervalos de prediccion.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un modelo puramente predictivo sobre datos tabulares.

## Casos de uso

- Valoracion automatica de inmuebles (AVM) para portales inmobiliarios: dado un anuncio con distrito, sublocalidad, superficie, numero de habitaciones y demas features, el modelo devuelve un precio de salida estimado y una banda de error del 80 %, util para detectar anuncios fuera de mercado.
- Herramienta de apoyo a tasadores y agentes inmobiliarios: la salida de TreeSHAP permite explicar al cliente por que el modelo estima un precio determinado (contribucion de cada feature), lo que es requisito habitual en procesos de tasacion asistida.
- Deteccion de anomalias y fraude en anuncios: comparar el precio publicado con la prediccion del modelo y su banda de error permite marcar listings sospechosos (precios muy por debajo o por encima del rango esperado).
- Analisis de mercado para inversores: agregando predicciones sobre un conjunto de anuncios se pueden construir series de precios implicitas por distrito y sublocalidad, corregidas por el indice CBSL.
- Priorizacion de leads en portales: ordenar inmuebles por desviacion respecto al precio estimado para dirigir esfuerzos comerciales hacia oportunidades con mayor margen aparente.
- Investigacion academica sobre mercados inmobiliarios emergentes: el modelo y sus artefactos (lookup de localizaciones, indice por distrito, metadatos de release) sirven como baseline reproducible para estudios sobre Sri Lanka.
- Integracion en pipelines de scoring batch: al ser un `.cbm` de CatBoost, se puede cargar con la libreria `catboost` en Python y ejecutar en lotes sin GPU, con latencia de milisegundos por instancia.

## Benchmarks y rendimiento

Metricas publicadas en la model card:

| Metrica | Valor |
|---|---|
| MAPE, hold-out aleatorio (2022-23) | 26.7 % |
| Median APE, hold-out | 17.7 % |
| R² (log price), hold-out | 0.837 |
| MAPE, out-of-time nov 2025 - ene 2026 | 34.2 % |
| MAPE, out-of-time oct - dic 2026 | 32.3 % |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: CatBoost es eficiente en CPU y el modelo cabe holgadamente en memoria RAM (el repositorio ocupa 0.0 GB, por lo que el `.cbm` es de tamano reducido; no se declara el tamano exacto del fichero).
- GPU: no es necesaria para inferencia; CatBoost puede usar GPU para entrenamiento, pero no se documenta el hardware empleado.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Despliegue: carga directa con `CatBoostRegressor().load_model("model.cbm")` en Python; tambien se puede exportar a otros formatos soportados por CatBoost (ONNX, PMML) si se necesita servir fuera del ecosistema Python.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo (arboles de decision) se espera latencia de milisegundos por instancia en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, la categoria de modelos equivalentes seria la de regresores tabulares de gradient boosting (XGBoost, LightGBM, CatBoost) entrenados sobre datos inmobiliarios locales; sin embargo, no se han publicado comparaciones directas con este modelo concreto.

## Limitaciones y advertencias

- Cobertura geografica restringida a la provincia occidental de Sri Lanka (Colombo, Gampaha, Kalutara); no es extrapolable a otras regiones sin reentrenamiento.
- Dependencia de la calidad y actualizacion de los anuncios de ikman.lk: sesgo de seleccion hacia inmuebles publicados en ese portal.
- Error out-of-time notablemente superior al de hold-out aleatorio (32-34 % MAPE frente a 26.7 %), lo que indica deriva temporal y sugiere precaucion en produccion a medida que pasa el tiempo desde la ultima release.
- MAPE del 26.7 % en hold-out implica errores absolutos considerables en inmuebles de alto valor; el modelo no es adecuado para tasaciones formales sin supervision humana.
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor.
- No hay informacion sobre sesgos por sublocalidad, tipo de propiedad ni segmento de precio; la banda del 80 % mitiga parcialmente este riesgo pero no lo elimina.
- El modelo no procesa texto libre ni imagenes: requiere un pipeline previo de extraccion y normalizacion de features.
- La fecha de creacion del repositorio (2026-12-05) y las metricas out-of-time de oct-dic 2026 sugieren un contexto temporal que conviene verificar contra la fecha real de publicacion.
- No se documenta el esquema de features ni el preprocesado, lo que dificulta la reproducibilidad fuera del codigo del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hesanka/western-house-price-model
- Repositorio de CatBoost: https://github.com/catboost/catboost
- Documentacion de CatBoost: https://catboost.ai/docs/
- Portal de anuncios de origen (ikman.lk): https://ikman.lk
- Indice de Valoracion de Suelo Residencial del CBSL: https://www.cbsl.gov.lk
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
