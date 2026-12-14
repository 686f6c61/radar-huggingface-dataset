# javeriairfan/rainfall-prediction-pakistan

## Resumen

Rainfall Prediction for Pakistan es un modelo de clasificación tabular binaria publicado por javeriairfan en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda: es un `Pipeline` de scikit-learn cuyo estimador final es un Random Forest, empaquetado con `joblib` y entrenado para predecir si lloverá al día siguiente (precipitación acumulada igual o superior a 1 mm) en cuatro ciudades de Pakistán: Islamabad, Karachi, Lahore y Quetta.

El modelo resuelve un problema agronómico concreto: ofrecer soporte a la decisión de agricultores paquistaníes sobre si irrigar, fumigar o secar una cosecha al día siguiente. Se entrenó con datos de reanálisis de Open-Meteo Historical Weather API (ERA5) y NASA POWER (MERRA-2/CERES) para el periodo 2020-2024, cubriendo 7.304 días-ciudad y 16 variables de entrada que combinan el tiempo del día actual con el histórico de los siete días previos.

Su relevancia es limitada dentro del ecosistema de IA open source: se trata de un artefacto de tamaño mínimo (menos de 0,1 GB), sin descargas ni interacciones en el momento de redactar esta ficha, y con un alcance geográfico y funcional restringido. Resulta útil como ejemplo reproducible de pipeline tabular con validación temporal (forward-chaining) y como referencia metodológica para proyectos de predicción meteorológica a pequeña escala, no como componente de sistemas de producción generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn (ingeniería de características, recorte de outliers, imputación por mediana, escalado/one-hot y clasificador Random Forest) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada tabular de 16 características; histórico de 7 días) |
| Tipos de cuantizacion | no disponible (artefacto `joblib`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `joblib` (`rainfall_pipeline.joblib`) |
| Libreria | scikit-learn 1.9.1 (versión exacta requerida para cargar el modelo) |
| Pipeline HF | tabular-classification |
| Tamaño del repositorio | 0,0 GB (menos de 0,1 GB) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un `Pipeline` clásico de scikit-learn que encadena transformaciones de preprocesamiento (ingeniería de características, recorte de valores atípicos, imputación por mediana, escalado y codificación one-hot para la variable de ciudad) con un clasificador Random Forest como estimador final. No hay componentes neuronales, atención ni mecanismos de decodificación; el modelo opera sobre un vector de 16 características tabulares por instancia.

Los datos provienen de Open-Meteo Historical Weather API (reanálisis ERA5, licencia CC BY 4.0) y de la API diaria de NASA POWER (MERRA-2/CERES). El conjunto cubre 2020-2024 con 7.304 días-ciudad y una tasa base de lluvia del 16,7 %. La partición es estrictamente temporal: entrenamiento del 1 de enero de 2020 al 31 de diciembre de 2022, validación durante 2023 y test durante 2024, evaluado una sola vez. Se compararon líneas base (dummy estratificado y persistencia) con regresión logística, KNN, Random Forest y SVM de kernel RBF, cada uno ajustado con `RandomizedSearchCV` y validación cruzada temporal de 5 pliegues con puntuación PR-AUC. El umbral de decisión se fijó en 0,573 para maximizar F1 sobre el año de validación.

## Capacidades

- Clasificación binaria tabular: predice la probabilidad de lluvia al día siguiente a partir de 16 características meteorológicas.
- Integración con datos de reanálisis: consume variables de Open-Meteo (ERA5) y NASA POWER (nubosidad, precipitación corregida, presión, dirección del viento, entre otras).
- Uso de histórico reciente: incorpora agregados de los últimos siete días (por ejemplo, `precip_3d_sum` y `pressure_change_24h`).
- Manejo de ciudades desconocidas: si la ciudad no está entre las cuatro de entrenamiento, el pipeline aplica el efecto de ciudad nulo.
- Salida de probabilidad calibrable: `predict_proba` devuelve la probabilidad de lluvia, lo que permite ajustar el umbral según el coste de falsos positivos y falsos negativos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Planificación de riego agrícola: el agricultor consulta la probabilidad de lluvia del día siguiente antes de decidir si irrigar; el modelo es adecuado porque su umbral ajustado prioriza F1 sobre una tasa base del 16,7 % y ofrece probabilidad continua en lugar de una etiqueta rígida.
- Programación de fumigación y tratamientos fitosanitarios: si la probabilidad de lluvia supera el umbral, se pospone la aplicación para evitar que el producto se lave; la ventana de siete días de histórico ayuda a capturar la persistencia de patrones húmedos.
- Decisión de cosecha y secado: en regiones de Punjab (Lahore) o Sindh inferior (Karachi), el modelo informa sobre si conviene dejar el producto al aire o cubrirlo; su entrenamiento específico en esas ciudades reduce el sesgo geográfico.
- Investigación metodológica reproducible: sirve como plantilla de pipeline tabular con validación temporal forward-chaining y comparación de líneas base, útil en docencia o en proyectos de ciencia de datos aplicada.
- Prototipado de sistemas de alerta temprana a pequeña escala: puede integrarse en un servicio que consulte la API de Open-Meteo y ejecute el modelo diariamente, siempre como complemento y no como sustituto de los avisos oficiales del Pakistan Meteorological Department.
- Análisis de sensibilidad de variables meteorológicas: la importancia por permutación publicada (`nasa_cloud_amt`, `nasa_prectotcorr`, `precipitation_sum`, `cloud_cover_mean`) permite usar el modelo para estudiar qué señales dominan la predicción de lluvia en cada ciudad.

## Benchmarks y rendimiento

Resultados de validación (2023), con umbral 0,5 para F1:

| Modelo | F1 | ROC-AUC | PR-AUC |
|---|---|---|---|
| Random Forest | 0,590 | 0,886 | 0,625 |
| SVM (kernel RBF) | 0,492 | 0,876 | 0,601 |
| Regresión logística | 0,578 | 0,875 | 0,599 |
| K-Nearest Neighbours | 0,455 | 0,863 | 0,586 |
| Línea base: persistencia | 0,533 | 0,714 | 0,371 |
| Línea base: dummy estratificado | 0,143 | 0,480 | 0,180 |

Resultados de test (2024, retenido, evaluado una sola vez):

| Métrica | Random Forest | Línea base: persistencia |
|---|---|---|
| F1 (lluvia) | 0,586 | 0,528 |
| Precisión | 0,571 | 0,528 |
| Exhaustividad (recall) | 0,602 | 0,528 |
| ROC-AUC | 0,879 | no disponible |
| PR-AUC | 0,636 | no disponible |
| Exactitud (accuracy) | 0,857 | 0,841 |

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU y el artefacto `joblib` ocupa menos de 0,1 GB en disco.
- GPU recomendadas: ninguna; no se requiere aceleración por hardware.
- Cabe en cualquier equipo de consumo: portátil, Raspberry Pi o contenedor ligero, siempre que disponga de scikit-learn 1.9.1 y pandas.
- Opciones de despliegue: script Python con `joblib.load` y `huggingface_hub.hf_hub_download`; también puede servirse mediante FastAPI, Flask o una función serverless. No aplican vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del Random Forest y del tamaño del artefacto, se espera una latencia de milisegundos por instancia en CPU, aunque no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura geográfica | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rainfall Prediction for Pakistan (este modelo) | Random Forest en pipeline sklearn | 4 ciudades de Pakistán | 16 características tabulares, histórico de 7 días | CC BY 4.0 | Hugging Face, 0 descargas |
| Línea base de persistencia (incluida en la model card) | Regla heurística | Misma que el modelo | Precipitación del día actual | no aplica | Referencia interna del estudio |
| Servicios de predicción meteorológica operativa (por ejemplo, Open-Meteo Forecast API) | Modelos numéricos de predicción (NWP) | Global | Múltiples variables y asimilación de observaciones | Varía según proveedor | APIs públicas |
| Pakistan Meteorological Department | Predicción operativa oficial | Pakistán | Observaciones de estaciones y modelos NWP | no disponible | Servicio institucional |

No se han identificado en la información disponible otros modelos tabulares comparables publicados en Hugging Face para esta misma tarea y región.

## Limitaciones y advertencias

- Las entradas son datos de reanálisis con una rejilla de aproximadamente 25 km, no observaciones de estación; las tormentas locales pueden quedar fuera de la predicción.
- El entrenamiento cubre solo cuatro ciudades; para ubicaciones distintas el modelo aplica un efecto de ciudad nulo y su fiabilidad disminuye.
- La lluvia escasa en estación seca es más difícil de predecir que la del monzón; la model card remite al análisis de errores del cuaderno para más detalle.
- Las predicciones en vivo de la demo usan datos de pronóstico de Open-Meteo para el día actual y aproximan las entradas de NASA POWER con equivalentes de Open-Meteo, lo que introduce una discrepancia respecto al entrenamiento.
- El modelo no es un pronóstico meteorológico oficial; la model card indica explícitamente que debe consultarse al Pakistan Meteorological Department para avisos.
- Riesgo de alucinación: no aplica en el sentido de los modelos generativos, pero sí existe riesgo de sobreconfianza en probabilidades fuera del rango de entrenamiento.
- Sesgos conocidos: no se documentan sesgos específicos más allá del geográfico y del derivado de la fuente de reanálisis.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; deben citarse los trabajos de Open-Meteo, ERA5, NASA POWER y scikit-learn indicados en la model card.
- Dependencia estricta de scikit-learn 1.9.1; otras versiones pueden romper la carga del artefacto `joblib`.
- El módulo `rainfall_features` debe ser importable, ya que el pipeline lo referencia; hay que descargarlo junto con el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/javeriairfan/rainfall-prediction-pakistan
- Open-Meteo Weather API (Zippenfenig, 2023): https://open-meteo.com
- DOI de Open-Meteo: https://doi.org/10.5281/zenodo.7970649
- ERA5 global reanalysis (Hersbach et al., 2020): https://doi.org/10.1002/qj.3803
- NASA POWER Project: https://power.larc.nasa.gov
- scikit-learn (Pedregosa et al., 2011): https://scikit-learn.org
- Pakistan Meteorological Department: https://www.pmd.gov.pk
