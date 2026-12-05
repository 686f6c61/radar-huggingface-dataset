# iaac-maai/2627-t1-aim1-g03-mumbai-rent-mlp

## Resumen

El modelo `2627-t1-aim1-g03-mumbai-rent-mlp` es un perceptrón multicapa (MLP) de regresión tabular desarrollado por el grupo 03 del programa MaAI (IAAC, curso 2026-2027, asignatura AI Methods I) para estimar el alquiler mensual anunciado de viviendas en Mumbai a partir de ocho características de la propiedad. No es un modelo de lenguaje: es un regresor de red neuronal entrenado desde cero, sin preentrenamiento, que predice un valor continuo en rupias indias (INR) al mes.

El modelo resuelve un problema acotado de regresión sobre datos inmobiliarios del dataset público de Harshal Honde, limpiado a 18.846 filas del subconjunto de Mumbai. Su relevancia es fundamentalmente académica y metodológica: sirve para comparar una red neuronal frente al Random Forest del mismo grupo sobre el mismo problema y partición de datos, y demuestra que en este caso ambos modelos quedan prácticamente empatados.

Arquitectura muy compacta (23 → 64 → 32 → 1, ReLU) con 3.649 parámetros entrenables, entrenada en CPU con PyTorch 2.14.1. No dispone de ventana de contexto, capacidades lingüísticas ni generación de texto; sus entradas son columnas numéricas y categóricas preprocesadas con scikit-learn.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP: 23 → 64 → 32 → 1, activación ReLU, dropout 0 |
| Parámetros totales | 3.649 (todos entrenables) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto textual) |
| Tipos de cuantización | no disponible (no se documentan; el modelo es de 3.649 parámetros y se distribuye en `model.pt`) |
| Idiomas soportados | no disponible (no procesa texto libre) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch), más `scaler.joblib` (pipeline de preprocesado) y `config.json` |

## Arquitectura y entrenamiento

La red es un MLP de tres capas densas con activación ReLU y salida escalar única. La capa de entrada tiene 23 dimensiones: ocho variables originales (área, número de habitaciones, baños, balcones, amueblado, orientación, ubicación y tipo de propiedad) transformadas mediante imputación por mediana o moda, estandarización de numéricas y one-hot encoding de categóricas. Todo el preprocesado se ajusta únicamente sobre filas de entrenamiento y se empaqueta en `scaler.joblib`, que contiene el pipeline completo de scikit-learn, no solo un escalador numérico. La salida se multiplica por 100.000 y se recorta a cero.

El entrenamiento usa Adam con tasa de aprendizaje 0,001, lotes de 256 y error cuadrático medio sobre el alquiler dividido entre 100.000. Se compararon configuraciones con dropout 0 y 0,2; la validación seleccionó dropout 0 y la época 28, con parada temprana tras 25 épocas sin mejora y un máximo de 250. La partición es 15.076 filas de entrenamiento externo y 3.770 de test (semilla 42), con 12.060 y 3.016 para ajuste y validación respectivamente. El encoder de ajuste tiene 22 entradas y el reajuste final sobre todas las filas de entrenamiento introduce una categoría adicional, dando lugar al modelo final de 23 entradas. El entrenamiento se ejecutó en CPU con dos hilos de PyTorch.

## Capacidades

- Regresión tabular: predice un valor continuo de alquiler mensual en INR a partir de ocho características de la propiedad.
- Manejo de variables mixtas: numéricas estandarizadas y categóricas codificadas one-hot dentro del pipeline.
- Imputación integrada de valores ausentes (mediana para numéricas, moda para categóricas).
- Salida acotada a cero mediante recorte, evitando predicciones negativas de alquiler.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Comparación metodológica MLP frente a Random Forest: el modelo está diseñado explícitamente para contrastar su MAE (38.008 INR/mes) con el del bosque aleatorio del mismo grupo (38.045 INR/mes) sobre idéntica partición, útil en docencia y experimentación reproducible.
- Exploración de escenarios de presupuesto de vivienda: un investigador puede introducir descripciones manuales de propiedades (área, habitaciones, baños, etc.) y obtener una estimación preliminar para comparar alternativas, tal como documenta la model card.
- Docencia de pipelines de regresión: sirve como ejemplo completo de preprocesado con scikit-learn, serialización con joblib y entrenamiento en PyTorch con parada temprana.
- Análisis de sensibilidad de características: al ser una red pequeña, permite estudiar cómo varía la predicción al modificar área o número de habitaciones manteniendo el resto constante.
- Reproducción de experimentos académicos: la revisión fijada (`1b628c61c956fdd97543c1f21e258d023a041109`) y el SHA-256 del snapshot de datos permiten replicar los resultados.
- Estudio de casos de fallo en datos inmobiliarios: los mayores errores (anuncios con combinaciones de área y alquiler atípicas) sirven para ilustrar problemas de calidad de datos en datasets de anuncios.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (3.770 filas):

| Modelo | MAE (INR/mes) | RMSE (INR/mes) | R² |
|---|---:|---:|---:|
| Baseline de mediana | 67.123,75 | 140.522,95 | -0,0955 |
| Random Forest (día 2) | 38.044,93 | 82.899,45 | 0,6187 |
| MLP (día 4) | 38.008,45 | 82.594,83 | 0,6215 |

La diferencia de MAE entre MLP y Random Forest es de aproximadamente 36 INR/mes, lo que el propio autor califica como insuficiente para afirmar una ventaja práctica. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 3.649 parámetros y se ejecuta en CPU sin problema.
- GPU recomendadas: no requiere GPU; el entrenamiento documentado se realizó en CPU con dos hilos de PyTorch.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo cargando `model.pt`, `scaler.joblib` y `config.json`; también puede exportarse a TorchScript u ONNX para servir en producción.
- Latencia y throughput: no disponibles de forma explícita; los tiempos medidos se registran en `../reports/evaluation.json` del repositorio del proyecto, no incluidos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MAE (INR/mes) | R² | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| MLP Mumbai rent (este modelo) | 3.649 | no aplica | 38.008,45 | 0,6215 | MIT | Hugging Face |
| Random Forest del mismo grupo | no disponible | no aplica | 38.044,93 | 0,6187 | no disponible | Repositorio del proyecto |
| Baseline de mediana | 0 | no aplica | 67.123,75 | -0,0955 | no aplica | Referencia interna |

No se conocen otros modelos públicos comparables de regresión de alquiler específicos para Mumbai en la información disponible.

## Limitaciones y advertencias

- Entrenado solo con datos históricos de anuncios de Mumbai; no validado para valoraciones actuales ni para otras ciudades.
- No apto para decisiones de elegibilidad de vivienda, concesión de préstamos ni decisiones sobre personas, según indica el propio autor.
- Sesgo derivado de los anuncios: los alquileres anunciados pueden no reflejar los precios de cierre reales.
- Calidad de datos dudosa en algunas filas: el mayor error corresponde a un anuncio de 655 ft² con alquiler de 2.500.000 INR/mes, lo que sugiere entradas erróneas en el dataset original.
- Tiende a subestimar anuncios caros y a sobreestimar propiedades inusualmente grandes.
- La unidad de área (ft²) no está verificada en consistencia.
- El modelo no procesa texto libre ni tiene capacidades generativas; cualquier uso fuera de regresión tabular es inadecuado.
- Licencia MIT permite uso comercial, pero la falta de validación externa desaconseja su uso en producción sin reentrenamiento y validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g03-mumbai-rent-mlp
- Repositorio del proyecto: https://github.com/iaac-maai/2627-t1-aim1-g03-neural-networks
- Dataset de origen (Kaggle, Harshal Honde): https://www.kaggle.com/datasets/harshalhonde/property-rental-listings-dataset
- Revisión fijada: `1b628c61c956fdd97543c1f21e258d023a041109`
