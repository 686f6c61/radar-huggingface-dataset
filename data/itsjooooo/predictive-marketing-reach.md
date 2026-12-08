# itsjooooo/predictive-marketing-reach

## Resumen

Predictive Marketing Reach es un modelo de regresion tabular publicado por el usuario itsjooooo en Hugging Face, disenado para predecir el alcance de mercado (`market_reach`) de campanas de marketing en el sector retail y comercio electronico. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un artefacto de scikit-learn serializado con `joblib` que estima el numero de clientes unicos alcanzados por una campana a partir de variables como el gasto publicitario, el precio, la tasa de descuento, la region, el canal, la categoria de producto y el segmento de cliente.

El modelo se entrena sobre un dataset tabular de 6.000 filas (5.765 tras limpieza) denominado "Marketing Campaigns Selected Performance Data", con 8 caracteristicas de entrada mas un identificador y la variable objetivo. Su proposito es permitir a gestores de marketing simular escenarios de asignacion presupuestaria y segmentacion para optimizar el retorno de la inversion publicitaria.

Es relevante unicamente como ejemplo de publicacion de un pipeline de regresion clasico en Hugging Face, no como un modelo de IA generativa. El rendimiento reportado es modesto (R² de 0,2547 y MAE de 164,01), lo que indica una capacidad explicativa limitada y un uso apropiado solo en contextos exploratorios o educativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion tabular clasica (scikit-learn 1.6.1), algoritmo concreto no disponible |
| Parametros totales | no disponible (modelo no neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica (serializacion joblib) |
| Idiomas soportados | id (indonesio; etiqueta de idioma del repositorio) |
| Licencia | MIT |
| Formato de pesos | joblib (modelo, scaler, feature_names y metadata en archivos separados) |

## Arquitectura y entrenamiento

El modelo es un regresor tabular construido con scikit-learn 1.6.1. La model card no especifica el algoritmo concreto empleado (podria ser regresion lineal, ridge, random forest, gradient boosting u otro). El pipeline incluye un escalador (`scaler.joblib`) y una lista de nombres de caracteristicas (`feature_names.joblib`), lo que sugiere un preprocesamiento con codificacion de variables categoricas y escalado numerico antes de la prediccion.

El entrenamiento se realizo sobre 5.765 filas tras eliminar registros con valor objetivo vacio, a partir de un conjunto original de 6.000. Las caracteristicas de entrada son: `ad_spend`, `price`, `discount_rate`, `campaign_year`, `campaign_month` (extraidos de la fecha), `region` (North, East, West, Central, South), `channel` (Social Media, Search, Email, Affiliate, TV, Influencer), `product_category` y `customer_segment`. No se menciona el uso de validacion cruzada, ajuste de hiperparametros, tecnicas de regularizacion ni pesos por clase. La evaluacion se realizo sobre un 20% de datos de prueba.

## Capacidades

- Prediccion de regresion continua: estima el valor de `market_reach` (numero de clientes unicos alcanzados) a partir de 8 caracteristicas de entrada.
- Simulacion de escenarios de asignacion presupuestaria: permite variar `ad_spend`, `discount_rate` y segmentacion para observar el impacto estimado en el alcance.
- Procesamiento de variables categoricas: soporta regiones, canales, categorias de producto y segmentos de cliente predefinidos.
- Extraccion de caracteristicas temporales: utiliza anio y mes de la campana como entradas numericas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Planificacion de presupuesto publicitario: un gestor puede introducir distintos niveles de `ad_spend` y `discount_rate` para estimar el alcance esperado antes de comprometer gasto, usando el modelo como herramienta de simulacion rapida.
- Comparacion de canales de marketing: dado un presupuesto fijo, se puede evaluar el alcance estimado por canal (Social Media, Search, Email, Affiliate, TV, Influencer) y priorizar la inversion.
- Segmentacion por region: permite estimar el alcance en cada region (North, East, West, Central, South) para decidir donde concentrar una campana.
- Analisis de sensibilidad a descuentos: variando `discount_rate` se puede observar la relacion estimada entre profundidad de descuento y alcance, util para calibrar promociones.
- Priorizacion de categorias de producto: comparar el alcance estimado entre categorias de producto y segmentos de cliente para orientar el catalogo promocionado.
- Prototipado educativo de pipelines de regresion: sirve como ejemplo reproducible de serializacion y despliegue de un modelo scikit-learn con scaler y metadata en Hugging Face.
- Analisis exploratorio de estacionalidad: usando `campaign_month` y `campaign_year` se pueden explorar patrones temporales estimados de alcance.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| R² Score (test, 20%) | 0,2547 |
| Mean Absolute Error (MAE) | 164,01 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. El R² de 0,2547 indica que el modelo explica aproximadamente el 25,5% de la varianza del alcance, lo que supone una capacidad predictiva limitada.

## Requisitos de hardware

- VRAM: no aplica; el modelo no requiere GPU.
- CPU: cualquier procesador convencional es suficiente para inferencia; el coste computacional es minimo.
- GPU recomendadas: no aplica.
- Cabe en GPU consumer: no aplica (no usa GPU).
- Despliegue: carga mediante `joblib` en Python con scikit-learn 1.6.1; puede servirse con Flask, FastAPI, BentoML o integrarse en notebooks y scripts.
- Latencia y throughput: no disponibles; al tratarse de un regresor tabular, la inferencia es del orden de microsegundos a milisegundos por muestra en CPU.
- Almacenamiento: el repositorio ocupa 0,0 GB segun Hugging Face, por lo que los artefactos son muy ligeros.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (regresion tabular para marketing) en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento predictivo bajo: un R² de 0,2547 implica que la mayor parte de la varianza del alcance no queda explicada por las variables de entrada.
- Deriva temporal: el modelo se entrena con datos historicos; cambios en tendencias de mercado, estacionalidad extrema o algoritmos de plataformas publicitarias pueden degradar la precision.
- Correlacion no implica causalidad: la relacion entre `ad_spend` y `market_reach` es asociativa, no causal; no debe usarse para inferir el efecto causal de aumentar el gasto.
- Valores extremos: al ser un modelo de regresion, entradas fuera de rango (outliers) pueden producir estimaciones poco realistas, incluidos valores negativos de alcance.
- Cobertura limitada de categorias: las variables categoricas solo admiten los valores vistos en entrenamiento; valores nuevos requieren reentrenamiento o codificacion especifica.
- Idioma: la documentacion y el contexto del modelo estan en indonesio; no es un modelo multilingue.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no hay garantias de idoneidad para produccion.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como si lo fuera; su ambito es exclusivamente la regresion tabular.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsjooooo/predictive-marketing-reach
