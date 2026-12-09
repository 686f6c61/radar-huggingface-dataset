# HUWUH6/churn-prediction

## Resumen

`HUWUH6/churn-prediction` es un modelo de clasificacion binaria supervisada orientado a la prediccion de abandono de clientes (churn) en el sector bancario. Lo publica el usuario HUWUH6 en Hugging Face y se distribuye como artefacto de scikit-learn serializado con joblib, no como pesos de red neuronal. El modelo se entrena sobre el dataset `Churn_Modelling.csv` (10.000 filas, 10 caracteristicas predictoras) y estima la probabilidad de que un cliente cierre su relacion con la entidad financiera.

Tecnicamente es un `RandomForestClassifier` encapsulado en un `Pipeline` de scikit-learn que encadena imputacion de valores ausentes, codificacion de variables categoricas y estandarizacion de variables numericas. Los hiperparametros finales son `n_estimators=100`, `max_depth=10`, `min_samples_leaf=5` y `class_weight='balanced'`, seleccionados mediante Grid Search con validacion cruzada.

Su relevancia es limitada en el ecosistema de IA generativa: no es un modelo de lenguaje ni soporta inferencia sobre texto libre. Es un ejemplo tipico de modelo tabular clasico publicado en Hugging Face, util como referencia para pipelines de retencion de clientes, pero con un repositorio de 0 GB, cero descargas y cero likes en el momento de la consulta. No dispone de model card en castellano ni de licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (conjunto de arboles de decision) dentro de un Pipeline de scikit-learn |
| Parametros totales | no disponible (no aplica; modelo basado en arboles, no en pesos densos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entrada tabular de 10 caracteristicas) |
| Tipos de cuantizacion | no disponible (no aplica; serializacion joblib) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | joblib (`.joblib`), cargado con `joblib.load` |

## Arquitectura y entrenamiento

El modelo es un `RandomForestClassifier` de scikit-learn con 100 estimadores, profundidad maxima 10 y minimo de 5 muestras por hoja. Se integra en un `Pipeline` que aplica, en orden, imputacion de valores faltantes, codificacion de variables categoricas (`Geography`, `Gender`) y estandarizacion de variables numericas (`CreditScore`, `Age`, `Tenure`, `Balance`, `NumOfProducts`, `HasCrCard`, `IsActiveMember`, `EstimatedSalary`). La clase positiva (`Exited`) se pondera con `class_weight='balanced'` para compensar el desbalance tipico del churn bancario, donde la tasa de abandono suele ser minoritaria.

El entrenamiento se realiza sobre `Churn_Modelling.csv`, un dataset de 10.000 registros con 10 caracteristicas de entrada y una variable objetivo binaria. No se documenta el numero de tokens (no aplica), la composicion del dataset mas alla del nombre del fichero, ni si hubo tecnicas de aumentacion o validacion adicionales. La seleccion de hiperparametros se hizo con Grid Search y validacion cruzada, alcanzando un F1 de 0,6247 en la mejor configuracion. No hay innovaciones tecnicas destacables: es un flujo clasico de ML tabular sin componentes de deep learning, atencion ni decodificacion especulativa.

## Capacidades

- Clasificacion binaria tabular: predice si un cliente abandonara el servicio (`Exited` = 0 o 1) a partir de 10 caracteristicas numericas y categoricas.
- Preprocesamiento integrado: el Pipeline gestiona imputacion, codificacion y escalado, por lo que acepta datos crudos con valores ausentes en las columnas numericas.
- Manejo de desbalance de clases: `class_weight='balanced'` ajusta los pesos para mejorar el recall sobre la clase minoritaria.
- Interpretabilidad basica: al ser un bosque aleatorio, permite extraer importancias de caracteristicas y analizar contribuciones por arbol.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- Sin modo thinking, vision, audio ni generacion de texto.

## Casos de uso

- Retencion proactiva en banca: el modelo puntua a cada cliente con una probabilidad de churn y el equipo de CRM prioriza campanas de retencion sobre el segmento de mayor riesgo, usando el recall de 0,6830 como referencia para no dejar escapar clientes que se van.
- Segmentacion de cartera: aplicar el modelo a la base completa de clientes para generar un ranking de riesgo y asignar presupuesto de retencion de forma proporcional, aprovechando la precision de 0,5697 para evitar gastar en falsos positivos.
- Analisis de cohortes: ejecutar el pipeline sobre subconjuntos por `Geography` o `NumOfProducts` para identificar que segmentos concentran mayor probabilidad de abandono y disenar acciones especificas.
- Monitorizacion de deriva: reentrenar periodicamente el bosque con datos recientes y comparar la distribucion de probabilidades predichas para detectar cambios en el comportamiento de los clientes, tal como recomienda la propia model card.
- Integracion en scoring batch: cargar el `.joblib` en un job programado (por ejemplo, semanal) que lea la tabla de clientes desde un almacen de datos y escriba las predicciones en una tabla de salida para su consumo por herramientas de BI.
- Prototipado de modelos de churn: servir como baseline reproducible para comparar contra alternativas como XGBoost o regresion logistica antes de invertir en un sistema de produccion mas complejo.
- Educacion y demos: ejemplo didactico de pipeline de scikit-learn con Grid Search, util en cursos de ML aplicado a banca.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el conjunto de evaluacion:

| Metrica | Valor |
|---|---:|
| Accuracy | 0,8305 |
| Precision | 0,5697 |
| Recall | 0,6830 |
| F1-Score | 0,6212 |
| F1 en Grid Search CV (mejor) | 0,6247 |

No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y su huella en memoria es de unos pocos megabytes al cargar el `.joblib`.
- GPU recomendadas: ninguna; no se requiere aceleracion por hardware.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna; incluso en entornos con 1 GB de RAM o menos.
- Opciones de despliegue: script Python con `joblib.load` y `predict`, servicio REST con FastAPI o Flask, o integracion en pipelines de datos (Airflow, Prefect) para scoring batch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en la practica, un bosque de 100 arboles con profundidad 10 sobre lotes pequenos responde en el orden de milisegundos por prediccion en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se puede indicar que, por categoria (clasificacion tabular de churn), alternativas habituales serian XGBoost, LightGBM o regresion logistica, pero no se aportan datos de rendimiento de esas alternativas en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HUWUH6/churn-prediction | no aplica (arboles) | no aplica | F1 0,6212 | no disponible | Hugging Face |
| Alternativas (XGBoost, LightGBM, regresion logistica) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenar sobre un dataset bancario concreto, puede heredar sesgos demograficos presentes en `Geography`, `Gender` y `Age`.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las predicciones son estimaciones probabilisticas y pueden ser erroneas; la propia model card advierte que no garantizan que el cliente abandone.
- Limitaciones de contexto o idioma: no procesa texto ni lenguaje natural; solo acepta las 10 caracteristicas tabulares especificadas.
- Restricciones de licencia: la licencia no esta declarada en el repositorio, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin validacion externa; el modelo card esta en indonesio y no hay documentacion en castellano; no se especifican semillas, versiones de scikit-learn ni el split exacto de evaluacion, lo que dificulta la reproducibilidad; el rendimiento (F1 0,6212) es moderado y requeriria validacion sobre datos reales antes de desplegar.
- El modelo debe reevaluarse y actualizarse periodicamente, segun indica el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HUWUH6/churn-prediction
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
