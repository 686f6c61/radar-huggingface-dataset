# cmuchancel/2026-24679-coffee-autogluon-regressor

## Resumen

El modelo `cmuchancel/2026-24679-coffee-autogluon-regressor` es un regresor tabular entrenado con AutoGluon Tabular para predecir el precio por onza (en dólares) de bolsas de cafe de venta minorista a partir de atributos del envase y del producto. Lo desarrolla el usuario de Hugging Face cmuchancel en el contexto de la asignatura CMU 24-679 (Homework 2), y no es un modelo de lenguaje: es un pipeline de AutoML serializado que encapsula un ensemble de modelos clasicos de machine learning tabular.

El problema que aborda es acotado: dada una serie de caracteristicas (altitud en metros sobre el nivel del mar, peso del paquete en gramos, altitud declarada, origen, procesamiento, nivel de tueste y molienda), estimar un valor continuo de precio por onza. No emplea arquitecturas neuronales de gran escala ni dispone de ventana de contexto ni de capacidades generativas; su interes es fundamentalmente docente y metodologico, como ejemplo de flujo AutoML completo con particiones fijas y evaluacion honesta.

Es relevante unicamente como referencia de buenas practicas en un entorno academico: seleccion de modelo por RMSE de validacion, uso del test solo tras la seleccion, exclusion de la variable `price_usd` para evitar fuga de objetivo y documentacion explicita de limitaciones. El conjunto de datos es muy pequeno (345 filas de entrenamiento, 5 de validacion y 6 de test), por lo que su valor practico en produccion es practicamente nulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble tabular AutoGluon (WeightedEnsemble_L2 sobre XGBoost, LightGBM, RandomForest, ExtraTrees, redes neuronales y variantes) |
| Parametros totales | no disponible (no es un modelo de parametros en el sentido de redes neuronales de gran escala) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto textual) |
| Tipos de cuantizacion | no aplica (no se distribuyen pesos en formato de cuantizacion de LLM) |
| Idiomas soportados | no disponible (no procesa texto libre; las variables categoricas son valores de origen, procesamiento, tueste y molienda) |
| Licencia | MIT |
| Formato de pesos | artefactos de AutoGluon (libreria `autogluon`); no disponible el detalle de ficheros individuales |

## Arquitectura y entrenamiento

El modelo no es un transformer ni un modelo generativo: es un pipeline de AutoGluon Tabular en tarea de regresion con metrica de seleccion RMSE y preset `medium_quality`. Durante la busqueda AutoML (presupuesto de 300 segundos, sin bagging y sin stacking adicional, `bagging_folds: 0`, `stack_levels: 0`) se evaluaron WeightedEnsemble_L2, NeuralNetTorch, XGBoost, RandomForestMSE, ExtraTreesMSE, LightGBMLarge, LightGBM, LightGBMXT y NeuralNetFastAI. El mejor modelo resulto ser `WeightedEnsemble_L2`, con hiperparametros que incluyen `use_orig_features: False`, `valid_stacker: True`, `max_base_models: 0` y semilla `model_random_seed: 0`.

Los datos provienen del dataset `ssg1/coffee-bags-tabular`, con particiones fijas sin remuestreo: 345 filas de entrenamiento (originales mas versiones aumentadas), 5 de validacion y 6 de test. Las variables numericas se convirtieron a tipo numerico y las categoricas se almacenaron como categoricas, gestionadas automaticamente por AutoGluon. Se excluyo `price_usd` para evitar fuga de objetivo (el precio por onza se deriva de precio y peso), asi como `brand`, identificadores, metadatos de aumento y la etiqueta de clasificacion `is_premium`. No se uso informacion del test para la seleccion de modelo. No consta entrenamiento con RLHF, DPO ni tecnicas de alineacion, al no tratarse de un modelo de lenguaje.

## Capacidades

- Regresion tabular: predice un valor continuo (`price_per_oz` en $/oz) a partir de siete caracteristicas de entrada.
- Manejo automatico de variables categoricas (origen, procesamiento, tueste, molienda) mediante el preprocesamiento interno de AutoGluon.
- Ensemble ponderado de modelos base heterogeneos (arboles potenciados, bosques, redes neuronales tabulares) para reducir varianza en la prediccion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.
- No dispone de modo thinking, vision, audio ni ninguna capacidad multimodal.
- No genera texto: su unica salida es una estimacion numerica de precio por onza.

## Casos de uso

- Docencia y evaluacion de pipelines AutoML: sirve como ejemplo reproducible de un flujo completo (particiones fijas, seleccion por validacion, evaluacion en test) para asignaturas de machine learning, dado que documenta metrica, presupuesto y modelos evaluados.
- Prototipado de regresion tabular en notebooks: permite ilustrar como AutoGluon gestiona variables categoricas y numericas sin ingenieria manual, con un presupuesto de computo de 300 segundos en CPU.
- Analisis de sensibilidad al precio por atributos de producto: con un dataset ampliado, el mismo esquema podria explorar como varian las estimaciones al modificar altitud, peso o nivel de tueste, aunque el modelo actual no es fiable fuera de su distribucion.
- Referencia de prevencion de fuga de datos: el model card documenta la exclusion de `price_usd` por derivacion directa del objetivo, lo que lo convierte en un caso de estudio util sobre leakage en problemas de regresion.
- Base para comparativas de frameworks AutoML: al listar los modelos evaluados y el ganador, permite contrastar el comportamiento de AutoGluon frente a otros frameworks en tareas tabulares de regresion con pocos datos.
- Ejercicio de cuantificacion de incertidumbre: incorpora un intervalo bootstrap aproximado al 95 % para RMSE (0,111 a 0,918 $/oz), util como ejemplo de comunicacion de incertidumbre con muestras de test minimas.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| RMSE (test) | 0,650 $/oz | Sobre 6 muestras de test |
| MAE (test) | 0,447 $/oz | Sobre 6 muestras de test |
| Intervalo bootstrap 95 % para RMSE | 0,111 a 0,918 $/oz | Semilla 24679 |
| Metrica de seleccion | RMSE de validacion | Sobre 5 muestras de validacion |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Los resultados proceden de un test de 6 muestras, por lo que la incertidumbre es muy elevada y no deben interpretarse como una estimacion robusta del rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el entrenamiento se realizo en Google Colab con runtime de CPU y sin GPU CUDA disponible.
- GPU recomendadas: no se requiere GPU; el modelo es un ensemble tabular que se ejecuta en CPU.
- Cabe en cualquier equipo consumer: el coste computacional es minimo, con un presupuesto de entrenamiento de 300 segundos en CPU.
- Opciones de despliegue: carga mediante la libreria `autogluon` (AutoGluon Tabular) en Python; puede servirse detras de una API propia, pero no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cmuchancel/2026-24679-coffee-autogluon-regressor | Ensemble tabular AutoGluon (regresion) | no disponible | no aplica | RMSE 0,650 $/oz en test (n=6) | MIT | Hugging Face |
| Modelos AutoGluon Tabular genericos | Ensemble tabular AutoML | no disponible | no aplica | Depende del dataset | Apache 2.0 (AutoGluon) | Codigo abierto |
| XGBoost / LightGBM ajustados manualmente | Arboles potenciados | no disponible | no aplica | Depende del dataset | Apache 2.0 / MIT | Codigo abierto |
| Regresion lineal multiple | Modelo lineal | no disponible | no aplica | No disponible para este dataset | no aplica | Codigo abierto |

No se dispone de comparaciones publicadas con alternativas sobre el mismo dataset, por lo que la tabla es orientativa en cuanto a categoria de modelo y no a resultados medidos.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset es geografica y temporalmente limitado; el modelo puede reflejar sesgos de la tienda, region o marcas presentes en los datos originales.
- Riesgo de sobreajuste y de generalizacion: con 345 filas de entrenamiento (incluyendo aumentos que no representan productos nuevos) y solo 5 de validacion y 6 de test, las estimaciones de rendimiento son muy inestables.
- Alucinacion: no aplica en el sentido de modelos generativos, pero las predicciones pueden ser arbitrariamente erroneas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: no aplica, al no procesar texto ni secuencias.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; se recomienda verificar la licencia del dataset de origen (`ssg1/coffee-bags-tabular`), ya que el autor indica que sigue la del dataset.
- Caveat para produccion: los precios del cafe cambian con el tiempo, por lo que el modelo no debe tratarse como un estimador general ni permanente de precio justo de mercado.
- El modelo fue creado con fines academicos y no ha pasado por validacion externa ni auditoria de calidad.
- El autor declara el uso de ChatGPT como copiloto de programacion y para redactar el model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cmuchancel/2026-24679-coffee-autogluon-regressor
- Dataset de origen: https://huggingface.co/datasets/ssg1/coffee-bags-tabular
- Documentacion de AutoGluon Tabular: https://auto.gluon.ai/stable/index.html
- Repositorio de AutoGluon: https://github.com/autogluon/autogluon
