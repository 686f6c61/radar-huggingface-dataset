# abdullah-7/tawseel-one-lgbm-recommender

## Resumen

Tawseel One LGBM Recommender es un modelo de clasificacion tabular basado en LightGBM, desarrollado por el usuario abdullah-7 en el marco del proyecto de fin de carrera "Tawseel One", una plataforma de reparto multiparte (clientes, comercios, repartidores y panel de control) de la Facultad de Tecnologias de la Informacion de la Universidad de Ciencia y Tecnologia de Yemen. El modelo estima la probabilidad de interaccion de un cliente con un articulo o comercio y ordena las recomendaciones resultantes, actuando como componente de un sistema de recomendacion para una aplicacion de delivery.

No es un modelo de lenguaje ni una red neuronal profunda: se trata de un clasificador binario de gradient boosting sobre caracteristicas tabulares (zona, distancia, hora, dia de la semana, categoria de articulo, precio, valoracion del comercio, tiempo medio de preparacion, gasto medio del cliente y afinidad de categoria). El artefacto se distribuye como un fichero `joblib` que empaqueta el modelo y la lista de columnas de entrada, y se entrena con un conjunto de datos sintetico de 16.000 filas. Es relevante como ejemplo de pipeline de ranking ligero y desplegable en produccion para entornos de recomendacion con recursos limitados, aunque su rendimiento predictivo es modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles de decision (LightGBM), clasificacion binaria |
| Parametros totales | no disponible (numero de arboles y hojas no especificado en la model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (no aplica a modelos tabulares de este tipo) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | MIT |
| Formato de pesos | joblib (`tawseel_lgbm_rec_model.joblib`) |
| Libreria | lightgbm |
| Pipeline | tabular-classification |
| Tamano del repositorio | 0.0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El modelo emplea LightGBM, un algoritmo de gradient boosting sobre arboles de decision con crecimiento leaf-wise, orientado a datos tabulares. La tarea formulada es de clasificacion binaria para estimar la probabilidad de interaccion, que despues se usa para ordenar las recomendaciones (learning-to-rank implicito mediante el score de probabilidad). El artefacto guardado en `joblib` contiene dos claves: `model` (el clasificador entrenado) y `feature_cols` (la lista ordenada de columnas que deben alimentarse al modelo).

El entrenamiento se realizo sobre un conjunto de datos sintetico denominado `tawseel_one_recs_synthetic.csv` con 16.000 filas. Las caracteristicas de entrada cubren tres bloques: ubicacion y distancia (`zone_id`, `store_zone`, `distance_km`), temporalidad (`hour_of_day`, `day_of_week`, `is_weekend`) y atributos de articulo, comercio y cliente (`item_category`, `item_price`, `store_rating`, `avg_prep_mins`, `user_avg_order_value`, `category_affinity`). No se documenta en la model card el numero de arboles, la profundidad, la tasa de aprendizaje, el esquema de validacion cruzada ni si hubo calibracion de probabilidades o ajuste de hiperparametros.

## Capacidades

- Clasificacion binaria tabular: estima la probabilidad de interaccion de un cliente con un articulo o comercio.
- Ranking de recomendaciones: el score de probabilidad sirve para ordenar candidatos y construir listas de recomendacion.
- Procesamiento de caracteristicas categoricas y numericas propias de un sistema de delivery (zonas, categorias, precios, tiempos de preparacion, valoraciones).
- Modelado de senales temporales basicas (hora del dia, dia de la semana, fin de semana).
- Modelado de afinidad de cliente mediante la caracteristica `category_affinity` y el gasto medio por pedido.
- No soporta generacion de texto, razonamiento, codigo, vision ni audio.
- No soporta tool calling, function calling ni agentes multi-paso.
- Capacidades multilingues: no aplica al modelo en si; las etiquetas de idioma (ar, en) reflejan el contexto del proyecto, no procesamiento de lenguaje natural.

## Casos de uso

- Recomendacion de articulos en la pantalla de inicio de una app de delivery: el modelo puntua cada par cliente-articulo con las caracteristicas de zona, hora y afinidad de categoria, y la aplicacion ordena los resultados por probabilidad para mostrar un feed personalizado.
- Recomendacion de comercios cercanos: usando `zone_id`, `store_zone`, `distance_km` y `store_rating`, el sistema prioriza comercios con alta probabilidad de interaccion y buena valoracion dentro de la zona del cliente.
- Reordenacion de resultados de busqueda: tras recuperar candidatos con un motor de busqueda o filtros por categoria, el modelo reordena la lista con el score de LightGBM para mejorar la relevancia percibida.
- Personalizacion por franja horaria: las caracteristicas `hour_of_day`, `day_of_week` e `is_weekend` permiten adaptar las recomendaciones a patrones temporales (por ejemplo, comida a mediodia o cena por la noche).
- Priorizacion de comercios con tiempos de preparacion bajos: integrando `avg_prep_mins` y `distance_km`, el ranking puede favorecer opciones con menor tiempo estimado de entrega.
- Sistema de recomendacion en frio para usuarios nuevos: con `user_avg_order_value` y `category_affinity` inicializados de forma conservadora, el modelo puede generar recomendaciones base mientras se acumula historial.
- Segmentacion y analisis de demanda: los scores agregados por zona y categoria sirven para estudiar que combinaciones de articulo y zona tienen mayor probabilidad de interaccion.

## Benchmarks y rendimiento

La model card publica dos metricas de evaluacion:

| Conjunto | Metrica | Valor |
|---|---|---|
| Validacion | ROC-AUC | 0,6877 |
| Test | ROC-AUC | 0,6782 |

No se han publicado resultados de benchmarks adicionales (precision, recall, F1, NDCG, MAP) en la informacion disponible. No se han publicado comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo LightGBM tabular, la inferencia se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: no aplica; el modelo no necesita aceleracion por GPU.
- Cabe en cualquier equipo: si, incluidos portatiles y contenedores con poca memoria, dado que el artefacto es un fichero `joblib` de tamano reducido (el repositorio figura como 0.0 GB en los metadatos).
- Opciones de despliegue: carga directa con `joblib` en Python, servicio HTTP con FastAPI o Flask, o integracion en un pipeline de datos existente. No aplica vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En la practica, la inferencia de LightGBM sobre lotes tabulares suele ser de milisegundos por lote en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia generica de la categoria, cabria comparar con otros clasificadores tabulares de gradient boosting (XGBoost, CatBoost) o con modelos de ranking como LambdaMART, pero no hay datos de rendimiento de este modelo frente a ellos en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos (16.000 filas): el rendimiento en datos reales de produccion puede degradarse de forma significativa y no esta validado.
- ROC-AUC de 0,68 en test: el poder discriminativo es moderado; las probabilidades no deben interpretarse como estimaciones calibradas de interaccion real.
- No se documenta calibracion de probabilidades, validacion cruzada ni analisis de sesgos.
- Riesgo de sobreajuste a la distribucion del dataset sintetico y a las categorias y zonas incluidas en el; no hay informacion sobre manejo de categorias no vistas.
- Las etiquetas de idioma (ar, en) no implican procesamiento de lenguaje natural: el modelo no entiende texto ni responde a prompts.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion, sin garantia.
- El modelo no incluye informacion sobre versionado, reproducibilidad del entrenamiento ni scripts de entrenamiento en la model card.
- Para produccion seria necesario reentrenar con datos reales, monitorizar deriva de datos y validar el ranking con metricas de ordenacion (NDCG, MAP) ademas de ROC-AUC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah-7/tawseel-one-lgbm-recommender
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
