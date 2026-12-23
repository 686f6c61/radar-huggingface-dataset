# laveena990/academic-performance-model-a

## Resumen

`laveena990/academic-performance-model-a` es un clasificador tabular basado en HistGradientBoosting (implementado con scikit-learn y serializado con joblib) que predice el resultado academico de estudiantes (`Distinction`, `Pass`, `Fail`, `Withdrawn`) en un punto de corte de alerta temprana situado en el dia 150 del curso. Lo publica el usuario de Hugging Face laveena990 y se entrena sobre el Open University Learning Analytics Dataset (OULAD).

El modelo utiliza 56 caracteristicas sin fuga de informacion: 8 demograficas (genero, region, nivel educativo maximo, banda IMD, banda de edad, intentos previos, creditos cursados, discapacidad) y 48 conductuales derivadas del clickstream del entorno virtual de aprendizaje (VLE), de las evaluaciones TMA/CMA y del momento de matricula, todas calculadas hasta el dia 150. Extiende el benchmark de la Seccion V del articulo "Academic Performance Prediction Using Machine Learning Approaches: A Survey" (Pan et al., IEEE Transactions on Learning Technologies, 2025) anadiendo caracteristicas conductuales de alerta temprana.

Es relevante para equipos de analitica educativa que necesitan un modelo ligero, entrenado con datos reales de una universidad a distancia, que permita identificar estudiantes en riesgo antes del examen final y activar intervenciones de tutoria. El repositorio ocupa 0,0 GB (pesos muy pequenos) y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HistGradientBoosting (scikit-learn), clasificacion tabular multiclase |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (modelo tabular serializado con joblib) |
| Idiomas soportados | no disponible (no procesa texto libre; las categorias se pasan como cadenas) |
| Licencia | MIT |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular de gradiente boosting historico (HistGradientBoostingClassifier de scikit-learn). No es una red neuronal ni un transformer: opera sobre un vector de 56 caracteristicas numericas y categoricas. Las 8 caracteristicas demograficas provienen del registro del estudiante y las 48 restantes se construyen a partir del clickstream del VLE, del recuento y las puntuaciones de las evaluaciones TMA/CMA (excluyendo el examen final), de los envios tardios y del momento de matricula. Ademas se incluyen z-scores relativos al modulo, percentiles y ratios de medianas ajustados en el conjunto de entrenamiento.

El entrenamiento se realiza sobre OULAD, un dataset publico de la Open University del Reino Unido. No se especifican en la model card el numero de filas, la particion train/test, la semilla ni la configuracion de hiperparametros del estimador. La model card menciona que las caracteristicas conductuales se calculan hasta el dia 150 y que las entradas parciales se imputan con las medianas del conjunto de entrenamiento.

## Capacidades

- Clasificacion tabular multiclase en cuatro categorias: `Distinction` (0), `Pass` (1), `Fail` (2) y `Withdrawn` (3).
- Prediccion de alerta temprana con corte en el dia 150 del curso.
- Manejo de caracteristicas demograficas y conductuales heterogeneas (categoricas y numericas).
- Imputacion de caracteristicas conductuales con medianas de entrenamiento cuando faltan datos parciales.
- Punto de entrada programatico `predict_student` en el modulo `inference.py` del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.

## Casos de uso

- Sistema de alerta temprana en universidades a distancia: el modelo clasifica a cada estudiante en el dia 150 y permite priorizar tutoria sobre los casos con mayor probabilidad de `Fail` o `Withdrawn`, antes del examen final.
- Analisis de cohortes para coordinadores academicos: agregando las predicciones por modulo o region se pueden detectar asignaturas con mayor tasa de abandono y revisar el diseno de las evaluaciones TMA/CMA.
- Investigacion en analitica de aprendizaje: proporciona una linea base reproducible sobre OULAD con 56 caracteristicas y un punto de corte definido, util para comparar con modelos de aprendizaje profundo o con otras tecnicas de boosting.
- Integracion en un panel de tutores (dashboard): el resultado de `predict_student` puede mostrarse junto a las metricas del estudiante y servir de apoyo a decisiones humanas, no como decision automatica.
- Evaluacion de intervenciones: comparando predicciones antes y despues de una accion tutorial se puede medir si la intervencion reduce la probabilidad de `Withdrawn` o `Fail`.
- Prototipado rapido de pipelines de clasificacion tabular: al ser un modelo scikit-learn serializado con joblib, se puede desplegar en un servicio interno ligero sin GPU ni infraestructura de inferencia de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1, AUC ni matriz de confusion sobre OULAD, ni comparaciones numericas con los metodos del articulo de Pan et al. (2025).

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo es tabular y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en consumer GPU: si, aunque no es necesario; tambien funciona en CPU de portatil.
- Opciones de despliegue: llamada directa desde Python con scikit-learn y joblib; se puede envolver en FastAPI, Flask o un script batch; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza de HistGradientBoosting se espera inferencia por debajo del milisegundo por muestra en CPU, pero no hay medicion publicada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de modelos comparables concretos en la informacion proporcionada. Como referencia cualitativa de la misma categoria (clasificacion tabular sobre OULAD), se podrian considerar:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laveena990/academic-performance-model-a | HistGradientBoosting (scikit-learn) | no disponible | no aplica | MIT | Hugging Face |
| Modelos del benchmark de Pan et al. (2025) | Regresion logistica, arboles, random forest, boosting, redes neuronales | no disponible | no aplica | no disponible | articulo IEEE TLT |
| XGBoost / LightGBM sobre OULAD | Gradient boosting | no disponible | no aplica | Apache 2.0 / MIT | librerias estandar |

No hay metricas comparativas publicadas para esta ficha.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado con OULAD (Open University del Reino Unido); las distribuciones demograficas y la estructura del VLE pueden no transferirse a otras instituciones.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero el modelo puede producir predicciones erroneas o sobreconfiadas sobre estudiantes individuales.
- Requiere imputar las caracteristicas conductuales con medianas de entrenamiento cuando la entrada es parcial, lo que puede degradar la calidad de la prediccion.
- No debe usarse para decisiones academicas automatizadas de alto impacto sin revision de un tutor humano, segun indica la propia model card.
- La model card no documenta metricas de calibracion ni analisis de equidad por subgrupos (genero, discapacidad, banda IMD), lo que es un caveat relevante antes de produccion.
- No se especifican hiperparametros, particion de datos ni version de scikit-learn, lo que dificulta la reproducibilidad exacta.
- Licencia MIT: permite uso comercial, pero el dataset OULAD tiene sus propias condiciones de uso que deben revisarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/laveena990/academic-performance-model-a
- Articulo de referencia citado en la model card: Pan et al., "Academic Performance Prediction Using Machine Learning Approaches: A Survey", IEEE Transactions on Learning Technologies, 2025 (sin enlace directo en la informacion proporcionada).
- Dataset OULAD: no se proporciona enlace en la model card.
