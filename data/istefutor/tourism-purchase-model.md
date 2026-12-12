# istefutor/tourism-purchase-model

## Resumen

Tourism Purchase Model es un modelo de clasificación tabular publicado por el usuario istefutor en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda de gran escala: se trata de un pipeline de scikit-learn cuyo estimador final es un clasificador XGBoost, serializado con joblib y empaquetado con la etiqueta de pipeline `tabular-classification`. Su propósito es predecir la compra de un paquete turístico general a partir de variables históricas de clientes, presumiblemente en un contexto de marketing o CRM turístico.

El modelo se ha seleccionado mediante una búsqueda en rejilla (grid search) con validación cruzada estratificada de cinco particiones, optimizando la métrica F1. La model card reporta métricas de test concretas: accuracy de 0,8656, precisión de 0,6290, recall de 0,7358, F1 de 0,6783 y ROC-AUC de 0,8921, con un mejor F1 de validación cruzada de 0,6812. Estos valores sugieren un clasificador razonablemente discriminativo en términos de ranking (ROC-AUC cercano a 0,89) pero con margen de mejora en la frontera de decisión, dado el desequilibrio implícito entre precisión y recall.

La relevancia de esta ficha es limitada en el contexto de la IA generativa: no hay información sobre arquitectura de red, tamaño de parámetros, contexto, idiomas ni licencia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño declarado de 0,0 GB, lo que sugiere un artefacto pequeño y sin documentación adicional más allá del README. Se trata, por tanto, de un modelo de nicho para clasificación tabular supervisada, no de un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn con clasificador XGBoost (gradient boosting sobre árboles) |
| Parametros totales | no disponible (modelo basado en árboles; no aplica el recuento de parámetros neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (serialización joblib; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa texto de forma nativa) |
| Licencia | no disponible |
| Formato de pesos | joblib (serialización de pipeline scikit-learn) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de scikit-learn cuyo estimador final es XGBoost, un algoritmo de gradient boosting sobre árboles de decisión. Este tipo de modelo construye un conjunto aditivo de árboles débiles que corrigen secuencialmente los errores residuales del conjunto anterior, optimizando una función de pérdida diferenciable. Es una elección habitual en datos tabulares por su robustez ante escalas heterogéneas, valores ausentes y relaciones no lineales, y por su buen equilibrio entre rendimiento y coste computacional frente a redes neuronales profundas.

El entrenamiento se ha llevado a cabo mediante una búsqueda en rejilla con validación cruzada estratificada de cinco particiones, seleccionando la configuración que maximiza F1. La model card no especifica el número de muestras, la composición del dataset, el conjunto de hiperparámetros explorados, el preprocesado aplicado (codificación de categóricas, imputación, escalado) ni si hubo ajuste de umbral de decisión. Tampoco se documenta ninguna innovación técnica adicional, como calibración de probabilidades, técnicas de desbalanceo (SMOTE, class weighting) o decodificación especulativa, que no aplican a este tipo de modelo. La etiqueta objetivo representa compras históricas de paquetes turísticos generales.

## Capacidades

- Clasificación binaria tabular: predice la probabilidad de compra de un paquete turístico a partir de variables de cliente y campaña.
- Salida de probabilidad calibrada de forma nativa por XGBoost (probabilidad de la clase positiva), apta para ordenar prospectos por propensión.
- Manejo implícito de relaciones no lineales e interacciones entre variables tabulares, sin ingeniería de características explícita.
- Robustez ante valores ausentes en XGBoost (mecanismo de dirección por defecto en los nodos), aunque la model card no lo confirma explícitamente.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: no procesa texto libre de forma nativa.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Priorización de prospectos en campañas de marketing turístico: el modelo puntúa cada cliente con una probabilidad de compra, permitiendo ordenar las listas de contacto y concentrar el esfuerzo comercial en el decil superior de propensión. Es adecuado porque el ROC-AUC de 0,8921 indica una buena capacidad de ranking.
- Segmentación de cartera de clientes: agrupando las probabilidades predichas en tramos (alto, medio, bajo), el equipo de CRM puede diseñar acciones diferenciadas por segmento y medir la conversión por tramo.
- Optimización de presupuesto de campañas: con una precisión de 0,6290 y un recall de 0,7358, el modelo permite ajustar el umbral de decisión según el coste relativo de un falso positivo (contacto innecesario) frente a un falso negativo (venta perdida).
- Scoring previo a la llamada comercial: integrado en el CRM, el modelo puede puntuar en tiempo de inferencia cada lead entrante y enrutarlo al equipo adecuado; la inferencia con XGBoost sobre joblib es de baja latencia y no requiere GPU.
- Análisis de sensibilidad de campañas: mediante importancia de características y valores SHAP sobre el pipeline, el equipo de negocio puede identificar qué variables (canal, antigüedad, historial) empujan la compra y rediseñar la oferta.
- Validación de hipótesis en experimentación: como baseline de clasificación en un A/B test de nuevas ofertas turísticas, comparando la tasa de conversión observada frente a la predicha por el modelo.
- Filtrado de leads en formularios web: descartar automáticamente los leads con probabilidad muy baja de compra antes de que lleguen a un comercial, reduciendo el coste operativo del equipo de ventas.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de test y de validación cruzada reportadas en la model card. No se han publicado comparaciones con modelos alternativos.

| Metrica | Valor |
|---|---|
| Accuracy | 0,8656 |
| Precision | 0,6290 |
| Recall | 0,7358 |
| F1 | 0,6783 |
| ROC-AUC | 0,8921 |
| Mejor F1 en validación cruzada (5-fold) | 0,6812 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: XGBoost sobre joblib no requiere GPU; un único núcleo moderno es suficiente para latencias de milisegundos por muestra en lotes pequeños.
- VRAM estimada: 0 GB en CPU; si se despliega con `gpu_hist` o `device=cuda`, el modelo cabe holgadamente en cualquier GPU con 4 GB o más, dado el tamaño reducido del repositorio (0,0 GB declarados).
- GPU recomendadas: no se requiere GPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente si se desea aceleración opcional.
- Cabe en cualquier GPU consumer, e incluso en entornos sin GPU (contenedores, funciones serverless).
- Opciones de despliegue: serialización joblib cargada con `joblib.load` en Python; servicio REST con FastAPI o Flask; empaquetado en contenedor Docker; integración en pipelines de scikit-learn con `Pipeline`. No aplican vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica, XGBoost sobre datos tabulares suele ofrecer latencias sub-milisegundo por fila en CPU para modelos de este tamaño, pero no hay medición publicada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia conceptual de la misma categoría (clasificación tabular con gradient boosting), podrían considerarse alternativas genéricas como LightGBM, CatBoost o un `RandomForestClassifier` de scikit-learn, pero no hay datos de rendimiento de este modelo frente a ellas en el mismo dataset, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tourism Purchase Model (XGBoost) | no aplica | no aplica | F1 0,6783; ROC-AUC 0,8921 | no disponible | Hugging Face (0 descargas) |
| LightGBM | no disponible | no aplica | no disponible | no disponible | no disponible |
| CatBoost | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir permiso para uso comercial; es imprescindible contactar con el autor antes de desplegarlo en producción.
- Sin documentación del dataset: se desconoce el número de muestras, la distribución de clases, el periodo temporal y la procedencia geográfica, lo que impide evaluar la representatividad y el riesgo de sesgo.
- Riesgo de sobreajuste al contexto original: un ROC-AUC de 0,89 en test con un F1 de 0,68 sugiere un problema de desbalanceo de clases y un umbral de decisión posiblemente no optimizado; el rendimiento puede degradarse en poblaciones distintas.
- Deriva de datos (data drift): al tratarse de un modelo entrenado sobre comportamiento histórico de compra, los cambios en el mercado turístico, la estacionalidad o las campañas invalidan las predicciones con el tiempo; requiere reentrenamiento periódico y monitorización.
- Sin información sobre sesgos: no se documenta el tratamiento de variables sensibles (edad, género, nacionalidad) ni auditorías de equidad, lo que supone un riesgo en decisiones de marketing dirigido.
- Sin soporte de texto libre ni multilingüe: solo consume las variables tabulares con las que fue entrenado; cualquier cambio en el esquema de entrada rompe la inferencia.
- Repositorio sin tracción: 0 descargas y 0 likes, sin issues ni discusión pública, lo que reduce la confianza en su mantenimiento y soporte.
- Sin garantías de calibración probabilística: las probabilidades de XGBoost pueden no estar calibradas; si se usan para decisiones de negocio con umbrales, conviene aplicar calibración (Platt, isotónica) y validarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istefutor/tourism-purchase-model
- Perfil del autor: https://huggingface.co/istefutor
- Documentación de scikit-learn: https://scikit-learn.org/stable/
- Documentación de XGBoost: https://xgboost.readthedocs.io/
- Documentación de joblib: https://joblib.readthedocs.io/
