# kehindeadewusi/telco-churn

## Resumen

`kehindeadewusi/telco-churn` es un modelo de clasificacion tabular binaria publicado en Hugging Face por el usuario kehindeadewusi. Su tarea es predecir la fuga de clientes (churn) en operadoras de telecomunicaciones a partir de atributos de cuenta, servicios contratados, facturacion y datos demograficos, devolviendo una etiqueta `Yes`/`No` sobre la columna `Churn Label`. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un pipeline de scikit-learn serializado con la libreria skops, cuyo estimador final es un `gradient_boosting` seleccionado mediante validacion cruzada.

El modelo esta pensado para uso educativo y para priorizar campanas de retencion en el contexto de un proyecto de bootcamp. Se entreno sobre un unico dataset estatico de Telco con aproximadamente 7.000 clientes, con un split estratificado 80/20 y un umbral de decision ajustado a 0,373 para maximizar F1. Su relevancia es limitada fuera de ese ambito: sirve como ejemplo reproducible de un pipeline completo de machine learning tabular (feature engineering, `ColumnTransformer`, busqueda de hiperparametros y umbral optimizado), pero no como solucion lista para produccion en una operadora real.

El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta. La licencia es MIT, lo que permite reutilizacion y modificacion con atribucion, aunque las limitaciones tecnicas documentadas por el autor desaconsejan decisiones automatizadas con impacto material sobre clientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn con `ColumnTransformer` y estimador `gradient_boosting` |
| Parametros totales | no disponible (modelo de arboles, no aplica el concepto de parametros de red neuronal) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (clasificacion tabular, una fila por inferencia) |
| Tipos de cuantizacion | no disponible (no aplica; serializacion skops) |
| Idiomas soportados | no disponible (no procesa texto libre; las etiquetas del dataset estan en ingles) |
| Licencia | MIT |
| Formato de pesos | skops (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un pipeline clasico de aprendizaje supervisado para datos tabulares. La entrada pasa por un `ColumnTransformer` que aplica imputacion y escalado a las columnas numericas, one-hot encoding a las nominales y ordinal encoding a las ordinales y a las columnas si/no; el resto de columnas se descarta. Sobre esa representacion se entrena un `gradient_boosting` de scikit-learn, elegido tras una criba con validacion cruzada estratificada de 5 folds y ajuste por busqueda aleatoria optimizando PR-AUC. El PR-AUC de validacion cruzada reportado para el modelo seleccionado es 0,8824, y se comparo con un ensemble de soft-voting que no resulto elegido.

Los datos provienen de un unico dataset Telco Customer de aproximadamente 7.000 clientes, con un split estratificado 80/20 sobre la variable objetivo y `random_state=42`. El umbral de decision se fijo en 0,373, optimizado para F1 mediante validacion cruzada sobre el conjunto de entrenamiento. No se documenta uso de RLHF, DPO ni tecnicas de calibracion de probabilidades; de hecho, el autor advierte explicitamente que las probabilidades no estan calibradas. No hay innovaciones arquitectonicas destacables: el valor del artefacto esta en la reproducibilidad del pipeline, no en el estimador.

## Capacidades

- Clasificacion binaria tabular: predice churn (`Yes`/`No`) a partir de atributos de cuenta, servicios, facturacion y demografia.
- Ingenieria de caracteristicas integrada en el pipeline: imputacion, escalado, one-hot y ordinal encoding aplicados de forma consistente en entrenamiento e inferencia.
- Salida de probabilidad de churn, aunque sin calibracion, por lo que debe interpretarse como puntuacion de ranking y no como probabilidad exacta.
- Umbral de decision preajustado (0,373) orientado a F1 sobre la clase minoritaria.
- Integracion directa con el ecosistema scikit-learn y skops para cargar el modelo y encadenarlo en pipelines propios.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No tiene capacidades multilingues en el sentido de procesamiento de lenguaje; opera sobre columnas estructuradas.

## Casos de uso

- Priorizacion de campanas de retencion: el modelo puntua cada cliente con una probabilidad de churn y permite ordenar la lista de contactos para que el equipo de retencion llame primero a los de mayor riesgo, usando el umbral 0,373 para decidir quien entra en la campana.
- Segmentacion analitica de cartera: aplicar el pipeline a una exportacion del CRM para agrupar clientes por riesgo y cruzar el resultado con variables de servicio o facturacion, identificando segmentos con mayor propension a irse.
- Docencia y practicas de ML tabular: sirve como ejemplo completo y reproducible de un flujo con `ColumnTransformer`, validacion cruzada estratificada, busqueda aleatoria de hiperparametros y ajuste de umbral, adecuado para un bootcamp.
- Baseline para comparaciones internas: cualquier equipo que aborde un problema de churn en telecomunicaciones puede usar este modelo como referencia minima antes de probar aproximaciones mas complejas (XGBoost, LightGBM, redes tabulares).
- Pruebas de integracion de skops: util para validar el proceso de serializacion, versionado y carga de pipelines de scikit-learn en un entorno de despliegue antes de migrar modelos propios.
- Analisis de sensibilidad de umbral: dado que el umbral esta documentado y es ajustable, permite simular el coste de falsos positivos frente a falsos negativos en una campana de retencion y elegir el punto de corte segun el presupuesto disponible.
- Prototipado de cuadros de mando: alimentar un panel interno con la puntuacion de riesgo por cliente para que los gestores de cuenta prioricen sus carteras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es el PR-AUC de validacion cruzada del modelo seleccionado (0,8824) y el umbral de decision ajustado (0,373); no se aportan valores de exactitud, precision, recall ni F1 sobre el conjunto de test en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un pipeline de arboles de scikit-learn que se ejecuta en CPU y ocupa del orden de decenas de megabytes en memoria.
- GPU recomendadas: no aplica; no requiere GPU. Cualquier CPU moderna es suficiente para inferencia por lotes sobre miles de filas.
- Cabe en cualquier consumer GPU y en cualquier equipo de sobremesa o portatil convencional, ya que no usa aceleracion por hardware.
- Opciones de despliegue: carga directa con `skops` o `joblib` en Python, servicio HTTP con FastAPI o Flask, o empaquetado en un contenedor Docker. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles de forma oficial; por la naturaleza del estimador, la inferencia por lotes sobre miles de filas es del orden de milisegundos a pocos segundos en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas. Como referencia generica de categoria, cabria comparar con otros pipelines de churn basados en gradient boosting (XGBoost, LightGBM, CatBoost) o con el propio `HistGradientBoostingClassifier` de scikit-learn, pero no se dispone de sus metricas en este contexto para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Entrenado sobre un unico dataset estatico de Telco con aproximadamente 7.000 clientes; puede no generalizar a otras operadoras, regiones o periodos temporales.
- Las metricas provienen de un unico split de test retenido, por lo que arrastran incertidumbre de muestreo.
- Las probabilidades no estan calibradas; no deben leerse como probabilidades exactas de churn.
- Clases desbalanceadas (aproximadamente 73% No / 27% Yes), de modo que la exactitud por si sola enmascara el rendimiento sobre la clase minoritaria; deben mirarse precision, recall y F1 de la clase churn.
- Usa atributos demograficos (edad, genero, ubicacion) que pueden codificar sesgos; es necesario revisar la equidad antes de cualquier uso real.
- Algunas caracteristicas, como los cargos o ingresos totales, se acumulan durante la vida del cliente y pueden derivarse en parte de la antiguedad, lo que introduce dependencias entre variables.
- El autor desaconseja explicitamente su uso para decisiones automatizadas que afecten materialmente a los clientes (denegar servicio o cambiar precios) sin revision humana.
- No es un modelo de lenguaje: no procesa texto libre, no soporta conversacion, tool calling ni agentes, y no tiene capacidades multilingues.
- La licencia MIT permite uso comercial y modificacion con atribucion, pero no exime de las advertencias tecnicas y de equidad anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kehindeadewusi/telco-churn
- Libreria skops: https://skops.readthedocs.io/
- Documentacion de scikit-learn sobre `ColumnTransformer`: https://scikit-learn.org/stable/modules/generated/sklearn.compose.ColumnTransformer.html
- Documentacion de scikit-learn sobre `GradientBoostingClassifier`: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.GradientBoostingClassifier.html
- Dataset Telco Customer Churn (referencia habitual del problema): https://www.kaggle.com/datasets/blastchar/telco-customer-churn
