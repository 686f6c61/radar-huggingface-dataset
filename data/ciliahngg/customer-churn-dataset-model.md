# Ciliahngg/customer-churn-dataset-model

## Resumen

El modelo `Ciliahngg/customer-churn-dataset-model` es un clasificador binario de *machine learning* clásico, no un modelo de lenguaje. Lo desarrolla el usuario de Hugging Face Ciliahngg y su propósito es predecir la probabilidad de que un cliente abandone (churn) un servicio de suscripción, de modo que la empresa pueda aplicar estrategias de retención. Se trata de un `RandomForestClassifier` de scikit-learn serializado con joblib, entrenado sobre el *Customer Churn Dataset* de Muhammad Shahid Azeem publicado en Kaggle.

El modelo consume 12 características tabulares (7 numéricas y 5 dummies tras aplicar One-Hot Encoding con `drop_first=True` sobre las variables categóricas Gender, Subscription Type y Contract Length) y devuelve una clase binaria (0 = no churn, 1 = churn) junto con la probabilidad asociada. El conjunto de entrenamiento original constaba de 505.207 filas, de las que se conservaron 505.206 tras eliminar valores nulos, y la evaluación se hizo sobre 101.042 registros de prueba.

Su relevancia es acotada: no es un modelo fundacional ni compite en la categoría de LLM, sino un artefacto de ejemplo de un flujo de clasificación tabular con ajuste de hiperparámetros mediante `RandomizedSearchCV`. Resulta útil como referencia didáctica de un pipeline de churn prediction y como baseline reproducible, pero sus garantías de generalización fuera del dataset de Kaggle son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn), 300 árboles, `max_depth=None`, `min_samples_leaf=1` |
| Parametros totales | no disponible (300 estimadores de árbol; el número total de nodos no se documenta) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica; serialización binaria joblib |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | joblib (`.joblib`): `model_saya.joblib` y `feature_names.joblib` |
| Numero de features de entrada | 12 (7 numéricas + 5 dummies) |
| Variable objetivo | `Churn` (binaria: 0/1) |
| Tamaño del repositorio | 1,5 GB |
| Version de scikit-learn requerida | 1.6.1 |

## Arquitectura y entrenamiento

El modelo es un ensamblado de tipo *bagging* de 300 árboles de decisión sin límite de profundidad (`max_depth=None`) y con una hoja mínima de una muestra (`min_samples_leaf=1`). Cada árbol se entrena sobre una muestra bootstrap del conjunto de datos y, en cada división, considera un subconjunto aleatorio de características; la predicción final agrega por votación mayoritaria y la probabilidad se obtiene promediando las proporciones de clase de las hojas. No hay componente neuronal, atención ni representación vectorial aprendida: el "conocimiento" del modelo reside en las reglas de partición de los 300 árboles.

El entrenamiento parte de las 505.206 filas del CSV `customer_churn_dataset-testing-master.csv` tras eliminar nulos, con `CustomerID` excluido como identificador y `Churn` como etiqueta. Las variables categóricas se codificaron con One-Hot Encoding y `drop_first=True`, lo que produce las cinco dummies listadas en la model card. Los hiperparámetros se seleccionaron con `RandomizedSearchCV`, quedando la configuración (300, None, 1) como la mejor. No se aplicó escalado a las variables numéricas, decisión coherente con la invariancia de los árboles a transformaciones monótonas. No consta el uso de validación cruzada más allá de la búsqueda aleatoria, ni técnicas de calibración de probabilidades, ni balanceo de clases explícito pese al fuerte desequilibrio que sugieren las matrices de error descritas.

## Capacidades

- Clasificación binaria tabular de churn (0 = no churn, 1 = churn) sobre 12 características de cliente.
- Estimación de probabilidad de churn mediante `predict_proba`, útil para priorizar acciones de retención por umbral.
- Manejo nativo de variables numéricas sin escalado previo.
- Robustez moderada frente a valores atípicos en las numéricas, inherente a los árboles de decisión.
- Importancia de características implícita en el ensamblado (aunque no se documenta su análisis en la model card).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Priorización de campañas de retención:** el modelo puntúa a cada cliente con una probabilidad de churn; el equipo de CRM puede ordenar la cartera y destinar incentivos solo al decil de mayor riesgo, optimizando el coste de la campaña.
- **Alertas operativas en tiempo casi real:** integrado en un proceso batch nocturno, se recalcula `predict_proba` sobre la base de clientes activos y se generan alertas para el equipo de éxito del cliente cuando la probabilidad supera un umbral configurable.
- **Segmentación de cartera para análisis:** las probabilidades sirven como variable derivada en cuadros de mando de retención, permitiendo cruzar riesgo de churn con `Total Spend` o `Contract Length` para identificar segmentos de alto valor en riesgo.
- **Baseline para modelos propios:** sirve como referencia reproducible (métricas conocidas: accuracy 94 %, recall 99,83 %) contra la que comparar modelos de gradient boosting o redes tabulares desarrollados internamente.
- **Detección de clientes con señales de insatisfacción:** las variables `Support Calls` y `Payment Delay` actúan como proxies de fricción; el modelo permite cuantificar su peso combinado y activar protocolos de recuperación cuando ambas son elevadas.
- **Formación y demostración de pipelines de ML:** por su simplicidad y su model card detallada, es útil en cursos o talleres para ilustrar el ciclo completo de un problema de clasificación tabular con desequilibrio de clases.
- **Análisis de cohortes por tipo de contrato:** al incluir las dummies de `Contract Length_Monthly` y `Contract Length_Quarterly`, permite estimar cómo varía el riesgo entre modalidades de contrato y orientar políticas de migración a planes anuales.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la evaluación del autor sobre 101.042 registros de prueba:

| Metrica | Resultado |
|---|---|
| Accuracy | 94 % |
| Precision (Churn) | 90 % |
| Recall (Churn) | 99,83 % |
| F1-Score (Churn) | 94 % |

La model card desglosa además los errores absolutos: 96 clientes con churn real no detectados (falsos negativos) y 6.469 clientes etiquetados como churn sin serlo (falsos positivos). No se han publicado comparaciones con otros modelos ni resultados en conjuntos de datos externos.

## Requisitos de hardware

- **VRAM:** no requiere GPU; la inferencia es puramente CPU.
- **RAM:** el repositorio ocupa 1,5 GB y el modelo joblib debe cargarse íntegro en memoria; se recomienda al menos 4 GB de RAM libres para cargar modelo y datos, y más si se procesan lotes grandes de clientes.
- **GPU recomendadas:** ninguna; no se aprovecha de CUDA ni de aceleradores tensoriales.
- **Consumer GPU:** irrelevante; funciona en cualquier portátil convencional.
- **Opciones de despliegue:** script Python con `joblib` + `scikit-learn==1.6.1`, API REST ligera con FastAPI o Flask, tareas batch con pandas, o integración en orquestadores tipo Airflow. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- **Latencia y throughput:** no documentados. Por la naturaleza del algoritmo, la predicción sobre lotes de miles de filas es del orden de milisegundos a segundos en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ciliahngg/customer-churn-dataset-model | Random Forest (scikit-learn) | 300 árboles | no aplica | Accuracy 94 %, recall 99,83 % | no disponible | Hugging Face |
| XGBoost / LightGBM sobre el mismo dataset | Gradient boosting | no disponible | no aplica | no disponible en la informacion proporcionada | Apache 2.0 / MIT | Bibliotecas estándar |
| Regresión logística sobre el mismo dataset | Modelo lineal | no disponible | no aplica | no disponible en la informacion proporcionada | scikit-learn (BSD) | Bibliotecas estándar |

No se dispone de resultados de benchmarks de alternativas sobre este mismo conjunto de datos en la información proporcionada, por lo que la comparación cuantitativa no es posible. Cualitativamente, los métodos de gradient boosting suelen superar a Random Forest en datos tabulares con desequilibrio, y la regresión logística ofrece mayor interpretabilidad a costa de capacidad expresiva.

## Limitaciones y advertencias

- **Sesgos y desequilibrio de clases:** el recall del 99,83 % junto con 6.469 falsos positivos indica un modelo muy orientado a la clase positiva; sin balanceo explícito documentado, las probabilidades pueden estar mal calibradas y no deben interpretarse como riesgo absoluto sin recalibración.
- **Riesgo de sobreajuste:** `max_depth=None` y `min_samples_leaf=1` permiten árboles que memorizan el entrenamiento; el rendimiento en producción puede degradarse respecto al 94 % reportado.
- **Validez externa limitada:** el propio autor advierte que el modelo se entrenó con un dataset concreto y que su precisión no está garantizada en otras empresas, poblaciones o periodos temporales.
- **Ausencia de relación causal:** las predicciones reflejan correlaciones, no causas; no deben usarse para inferir que una variable provoca el churn.
- **Licencia no especificada:** al no declararse licencia, no hay autorización explícita para uso comercial; conviene contactar con el autor antes de integrarlo en producción.
- **Dependencia de versión:** requiere `scikit-learn==1.6.1`; cargar el joblib con otras versiones puede fallar o producir resultados inconsistentes.
- **Sin mantenimiento ni documentación de sesgos demográficos:** no se analiza el impacto de variables como `Gender_Male` ni se reportan métricas de equidad entre subgrupos.
- **Formato no portable a otros runtimes:** al ser joblib, no puede ejecutarse en entornos sin Python ni convertirse a ONNX sin un paso adicional de exportación no documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ciliahngg/customer-churn-dataset-model
- Dataset de origen en Kaggle: https://www.kaggle.com/datasets/muhammadshahidazeem/customer-churn-dataset
- Documentación de scikit-learn (RandomForestClassifier): https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html
- Documentación de joblib: https://joblib.readthedocs.io/
- Documentación de huggingface_hub: https://huggingface.co/docs/huggingface_hub
