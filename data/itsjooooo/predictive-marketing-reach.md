# itsjooooo/predictive-marketing-reach

## Resumen

Predictive Marketing Reach es un modelo de regresion tabular desarrollado por el usuario itsjooooo y publicado en Hugging Face. Su objetivo es predecir el alcance de mercado (`market_reach`), es decir, el numero estimado de clientes unicos alcanzados por una campana de marketing en retail y comercio electronico. Esta pensado para que responsables de marketing y toma de decisiones simulen escenarios de asignacion de presupuesto publicitario (`ad_spend`), tasas de descuento (`discount_rate`) y segmentos de producto y cliente.

No es un modelo de lenguaje ni una red neuronal profunda: se trata de un estimador de regresion clasico de scikit-learn (version 1.6.1) serializado con `joblib`, entrenado sobre un conjunto tabular de 6.000 filas (5.765 tras eliminar filas con el objetivo vacio) con 8 caracteristicas de entrada. El rendimiento reportado es modesto: R² de 0,2547 y MAE de 164,01 sobre un conjunto de test del 20 %. Su relevancia es limitada y practica: sirve como ejemplo de pipeline de regresion tabular reproducible, no como solucion de produccion de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion tabular clasica de scikit-learn (tipo de estimador concreto no disponible) |
| Parametros totales | No disponible (modelo no neuronal; no aplica el concepto de parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (etiqueta `language: en` en la model card; la metadata de Hugging Face indica `id`) |
| Licencia | MIT |
| Formato de pesos | `joblib` (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es un regresor tabular construido con scikit-learn 1.6.1. La model card no especifica el algoritmo concreto (por ejemplo, regresion lineal, bosque aleatorio, gradient boosting o red neuronal MLP); solo indica que se trata de una tarea de regresion y que se acompaña de un `scaler` para normalizar las variables de entrada. Las 8 caracteristicas de entrada son `ad_spend`, `price`, `discount_rate`, `campaign_year`, `campaign_month`, `region`, `channel`, `product_category` y `customer_segment` (la model card lista 9 filas en la tabla de features aunque menciona 8 caracteristicas principales, lo que sugiere que las variables de fecha se derivan de una unica columna original).

El entrenamiento se realizo sobre el dataset "Marketing Campaigns Selected Performance Data", con 6.000 filas antes del preprocesado y 5.765 tras eliminar registros con el objetivo ausente. Se aplico una division 80/20 para entrenamiento y test. No se documenta el uso de tecnicas de regularizacion, validacion cruzada, seleccion de hiperparametros ni ajuste de sesgo; tampoco se menciona ningun tipo de refinamiento posterior al entrenamiento.

## Capacidades

- Prediccion de regresion continua: estima el numero de clientes unicos alcanzados (`market_reach`) a partir de variables de campana.
- Simulacion de escenarios: permite variar `ad_spend`, `discount_rate`, `region`, `channel`, `product_category` y `customer_segment` para explorar el impacto en el alcance.
- Manejo de variables categoricas y numericas: la model card indica que requiere codificacion y escalado previos mediante el `scaler` incluido.
- Sin soporte de tool calling, function calling ni agentes: es un modelo tabular, no un modelo de lenguaje.
- Sin capacidades multilingues, de vision, audio ni modo de razonamiento extendido.
- Carga sencilla en Python mediante `joblib.load`, con artefactos separados para modelo, escalador, nombres de caracteristicas y metadatos.

## Casos de uso

- Planificacion de presupuesto publicitario: introduciendo distintos valores de `ad_spend` y `discount_rate` para una region y canal concretos, el modelo devuelve una estimacion de alcance que ayuda a comparar asignaciones antes de lanzar la campana.
- Priorizacion de canales de marketing: fijando presupuesto y segmento, se pueden evaluar canales alternativos (redes sociales, busqueda, email, afiliacion, television, influencers) para identificar cual predice mayor alcance.
- Analisis de sensibilidad a descuentos: variando `discount_rate` de forma controlada se observa la respuesta estimada del alcance, util para decidir si un descuento adicional justifica el coste.
- Segmentacion de clientes: comparando `customer_segment` y `product_category` se estima que combinaciones de producto y publico generan mayor alcance esperado.
- Prototipado de pipelines de marketing analytics: sirve como referencia reproducible de un flujo completo (carga con `joblib`, escalado, prediccion) para equipos que quieran montar su propio modelo tabular.
- Evaluacion academica o didactica: por su simplicidad y su licencia MIT, es adecuado como ejemplo de regresion con metricas R² y MAE en cursos o talleres de ciencia de datos aplicada a marketing.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| R² (conjunto de test, 20 %) | 0,2547 |
| MAE (conjunto de test) | 164,01 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible. El R² de 0,2547 indica que el modelo explica aproximadamente el 25 % de la varianza del objetivo, lo que sugiere un ajuste bajo para uso en produccion sin mejoras.

## Requisitos de hardware

- VRAM: no aplica; es un modelo tabular de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: si, en CPU, con requisitos de memoria minimos (del orden de megabytes para los artefactos `joblib`).
- Opciones de despliegue: carga directa en Python con `joblib`; puede envolverse en una API (FastAPI, Flask) o integrarse en un pipeline de datos. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; en modelos tabulares de este tamano suelen ser del orden de milisegundos por prediccion en CPU, pero no hay datos publicados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- Rendimiento bajo: un R² de 0,2547 y un MAE de 164,01 indican capacidad predictiva limitada; no es adecuado para decisiones de negocio de alto impacto sin validacion adicional.
- Deriva temporal: el modelo se entreno sobre un dataset historico concreto; cambios en tendencias de mercado, estacionalidad o algoritmos de plataformas publicitarias pueden degradar la precision.
- Correlacion frente a causalidad: la relacion positiva entre `ad_spend` y `market_reach` es asociativa, no causal; no debe interpretarse como que aumentar el gasto garantiza mayor alcance.
- Predicciones fuera de rango: al ser un regresor, puede producir valores negativos o poco realistas ante entradas atipicas fuera del dominio de entrenamiento.
- Inconsistencia de idioma: la model card declara `en` pero la metadata de Hugging Face indica `id`; conviene verificar el idioma real de los datos.
- Dependencia de version: el modelo se construyo con scikit-learn 1.6.1; versiones distintas pueden provocar incompatibilidades al cargar los artefactos `joblib`.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, la ausencia de documentacion sobre el dataset original limita la evaluacion de riesgos de datos.
- Sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de soporte o actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/itsjooooo/predictive-marketing-reach
