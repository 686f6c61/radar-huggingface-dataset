# glenn6779/online-shoppers-purchasing-intention

## Resumen

Online Shoppers Purchasing Intention es un clasificador binario tabular desarrollado por el usuario glenn6779 y publicado en Hugging Face bajo licencia MIT. No se trata de un modelo de lenguaje ni de una red neuronal: es un `Random Forest Classifier` de scikit-learn entrenado para predecir, a partir de las métricas de navegación de una sesión web, si un visitante de un sitio de comercio electrónico completará una transacción (`Revenue = True`) o solo explorará sin comprar (`Revenue = False`).

El modelo se apoya en el dataset público Online Shoppers Purchasing Intention del repositorio UCI, compuesto por 12.330 sesiones originales (12.205 tras eliminar duplicados) y 17 variables de entrada que, tras aplicar One-Hot Encoding, se expanden a 68 características numéricas. La tarea es de clasificación binaria con clases desbalanceadas, y el autor reporta métricas orientadas a capturar la clase positiva: accuracy del 88,32 %, precision del 59,80 %, recall del 77,49 % y F1 de 67,58 % sobre un conjunto de test del 20 %.

Su relevancia es acotada y muy específica: sirve como pieza de un sistema de scoring en tiempo real para equipos de growth marketing y desarrollo de e-commerce que quieran identificar compradores potenciales durante la sesión y disparar intervenciones promocionales personalizadas. No es un modelo generativo, no procesa texto libre ni imágenes, y su ámbito de aplicación está restringido al esquema de features del dataset original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn 1.6.1) |
| Parametros totales | no disponible (número de árboles y profundidad no especificados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (no aplica; artefactos joblib) |
| Idiomas soportados | id (indonesio, según metadatos de la model card) |
| Licencia | MIT |
| Formato de pesos | joblib (modelo, scaler y lista de nombres de features en ficheros separados) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de tipo Random Forest, un conjunto de árboles de decisión entrenados con bagging y selección aleatoria de subconjuntos de features en cada división. El autor indica que se aplicó optimización de hiperparámetros, aunque no detalla la rejilla de búsqueda, el número final de estimadores, la profundidad máxima ni los criterios de poda. El preprocesado incluye estandarización de las diez columnas numéricas continuas (mediante un `StandardScaler` serializado aparte) y One-Hot Encoding de las variables categóricas nominales (`Month`, `OperatingSystems`, `Browser`, `Region`, `TrafficType`, `VisitorType`, `Weekend`), pasando de 17 features brutas a 68 columnas de entrada.

El dataset de entrenamiento es el Online Shoppers Purchasing Intention Dataset de UCI, con 12.205 sesiones tras la limpieza de duplicados. No se especifica el número de tokens (no aplica), la composición exacta del split más allá del 20 % reservado para test, ni si se aplicaron técnicas de remuestreo para mitigar el desbalanceo de clases. Tampoco se documenta ningún proceso de RLHF, DPO ni ajuste fino adicional, algo esperable en un modelo de esta naturaleza. La innovación técnica es inexistente más allá de la optimización de hiperparámetros; el valor está en el pipeline reproducible y en la serialización conjunta de modelo, scaler y nombres de features.

## Capacidades

- Clasificación binaria tabular: predice la probabilidad de compra (`predict_proba`) y la etiqueta final (`predict`) a partir de 68 features numéricas derivadas de la sesión.
- Inferencia en tiempo real sobre sesiones activas, siempre que se disponga de las métricas de navegación en el momento de la consulta.
- Integración con pipelines de scikit-learn y pandas; los artefactos se cargan con `joblib.load`.
- Reproducibilidad del preprocesado mediante el `scaler` y la lista `feature_names` serializados junto al modelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural: los idiomas declarados en los metadatos (indonesio) se refieren al idioma de la documentación, no a una capacidad del modelo.
- No dispone de modo thinking, visión, audio ni ninguna modalidad distinta de la tabular.

## Casos de uso

- Scoring de intención de compra en tiempo real: durante una sesión activa, el sistema envía las métricas de navegación al modelo y obtiene una probabilidad de compra que puede usarse para priorizar la atención del equipo de ventas o activar un chat proactivo. Es adecuado por su bajo coste computacional y su capacidad de responder en milisegundos.
- Disparo de promociones personalizadas: cuando la probabilidad supera un umbral configurable, se puede inyectar un cupón o un descuento en la propia sesión. El autor advierte que la precision del 59,80 % obliga a calibrar el valor del incentivo para no erosionar el margen.
- Segmentación de audiencias para retargeting: las probabilidades del modelo permiten construir segmentos de alta, media y baja intención y asignar presupuesto de remarketing de forma proporcional, en lugar de aplicar la misma puja a todos los visitantes.
- Priorización en colas de atención al cliente: en comercios con soporte humano limitado, el modelo ayuda a ordenar los chats entrantes según la probabilidad de conversión, de modo que los agentes atiendan primero las sesiones con mayor valor esperado.
- Análisis de embudo y atribución: ejecutando el modelo en modo batch sobre logs históricos se pueden identificar qué combinaciones de `PageValues`, `ExitRates` y tipo de visitante se asocian con compra, alimentando dashboards de analítica.
- Detección de sesiones anómalas o de bajo valor: probabilidades muy bajas combinadas con `BounceRates` altos permiten marcar tráfico de rebote para excluirlo de experimentos A/B o de informes de rendimiento.
- Prototipado rápido en entornos de investigación: al ser un artefacto joblib pequeño y con licencia MIT, es útil como baseline tabular en cursos, pruebas de concepto y comparaciones con modelos más complejos.

## Benchmarks y rendimiento

El autor publica métricas de evaluación sobre el 20 % de test, referidas a la clase positiva (`Revenue = True`):

| Metrica | Valor |
|---|---|
| Accuracy | 88,32 % |
| Precision | 59,80 % |
| Recall | 77,49 % |
| F1-Score | 67,58 % |

No se han publicado resultados comparativos con otros modelos (XGBoost, LightGBM, regresión logística) ni métricas desagregadas por clase negativa, curva ROC-AUC o matriz de confusión en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y el consumo de memoria es del orden de decenas de megabytes, aunque el tamaño exacto del artefacto joblib no se especifica.
- GPU recomendadas: ninguna; no se requiere aceleración por hardware.
- Cabe en cualquier equipo de consumo, incluidos portátiles modestos y contenedores con poca memoria, siempre que se respeten las versiones de scikit-learn y pandas indicadas.
- Opciones de despliegue: servicio Python con FastAPI o Flask, funciones serverless, o integración directa en un backend de e-commerce mediante `joblib.load` y `predict_proba`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por la naturaleza del algoritmo se espera latencia de milisegundos por petición en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Online Shoppers Purchasing Intention (este modelo) | Random Forest tabular | no disponible | no aplica | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos publicados sobre el mismo dataset o con la misma tarea que permitan una comparación rigurosa de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Precision del 59,80 %: aproximadamente el 40 % de las sesiones marcadas como compradoras potenciales son falsos positivos, por lo que las promociones de alto valor económico deben calibrarse con cuidado.
- Sesgo temporal: el dataset no recoge fluctuaciones de demanda en tiempo real (flash sales, campañas de madrugada) ni variables macroeconómicas, de modo que el modelo puede degradarse fuera del periodo de recogida de datos.
- Dependencia fuerte de `PageValues`: las sesiones de usuarios nuevos sin historial de valor de página pueden recibir predicciones poco fiables.
- Correlación, no causalidad: las relaciones aprendidas son estadísticas; el modelo no permite inferir que una intervención concreta vaya a provocar la compra.
- Ámbito restringido al esquema del dataset UCI: cualquier feature adicional, cambio de nomenclatura o nuevo tipo de evento requiere reentrenamiento y reingeniería del pipeline.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de sobreconfianza en probabilidades mal calibradas; no se documenta ninguna calibración (Platt, isotónica) en la información disponible.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.
- Caveat de producción: la versión de scikit-learn está fijada a 1.6.1; cargar el artefacto con otra versión puede producir avisos o errores de compatibilidad, por lo que conviene fijar dependencias en el entorno de despliegue.
- Idiomas: los metadatos declaran indonesio, lo que limita la documentación y el soporte para equipos hispanohablantes; el modelo en sí no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glenn6779/online-shoppers-purchasing-intention
- Dataset original en UCI: https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset
- Documentación de scikit-learn: no disponible en la información proporcionada
- Paper asociado: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
