# iaac-maai/day4-group3-ai_methods_MumbaiRentals

## Resumen

El modelo `iaac-maai/day4-group3-ai_methods_MumbaiRentals` es un perceptrón multicapa (MLP) de regresión tabular entrenado desde cero para estimar el alquiler mensual anunciado de propiedades en Mumbai (India) a partir de ocho características del inmueble. Lo desarrolla el grupo 03 del curso IAAC MaAI 2026–2027 (Term 1, AI Methods I, Track A1), formado por Ahmed Belahcen, Nandini Rathod, Sanjana Kiran y Akanksha Dhumal, como parte de la asignación 04 sobre redes neuronales.

El objetivo declarado es comparar el rendimiento de una red neuronal frente al Random Forest del grupo entrenado sobre el mismo problema y los mismos datos. La arquitectura es muy compacta (23 → 64 → 32 → 1, con activación ReLU), con 3.649 parámetros entrenables y sin modelo preentrenado. El contexto de aplicación es la investigación sobre vivienda y la generación de escenarios presupuestarios preliminares, no la tasación real de alquileres.

Se trata de un artefacto académico de alcance limitado: no es un modelo de lenguaje, no procesa texto libre ni imágenes, y su única salida es un valor continuo en rupias por mes. Su relevancia es metodológica (demostrar el flujo completo de entrenamiento, selección y evaluación de una red neuronal tabular) más que práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 23 → 64 → 32 → 1, activación ReLU, dropout 0 |
| Parametros totales | 3.649 (todos entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` de PyTorch) |
| Idiomas soportados | no aplica (entrada tabular con categorías en inglés) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch), más `scaler.joblib` y `config.json` |

## Arquitectura y entrenamiento

La red es un perceptrón multicapa completamente conectado con dos capas ocultas de 64 y 32 neuronas, activación ReLU y una neurona de salida lineal. La entrada tiene 23 dimensiones tras el preprocesamiento: variables numéricas estandarizadas (área en pies cuadrados, número de habitaciones, baños y balcones) y variables categóricas codificadas one-hot (amueblado, orientación, ubicación y tipo de propiedad). La salida se multiplica por 100.000 y se recorta a cero para devolver rupias por mes. El pipeline completo de preprocesamiento (imputación por mediana/moda, estandarización y one-hot) está empaquetado en `scaler.joblib` y ajustado únicamente sobre las filas de entrenamiento.

Los datos provienen del *Property Rental Listings Dataset* de Harshal Honde en Kaggle (declarado CC BY 4.0), del que el grupo limpió el subconjunto de Mumbai hasta 18.846 filas. La partición es de 15.076 filas de entrenamiento externo y 3.770 de test (semilla 42); la selección de modelo usa 12.060 filas de ajuste y 3.016 de validación. El entrenamiento emplea Adam con tasa de aprendizaje 0,001, lotes de 256 y error cuadrático medio sobre el alquiler dividido entre 100.000. Se compararon dropout 0 y 0,2; la validación seleccionó dropout 0 y la época 28, tras lo cual se reentrenó una red nueva sobre todas las filas de entrenamiento durante exactamente 28 épocas. El hardware fue CPU con dos hilos de PyTorch.

## Capacidades

- Regresión tabular: estima un valor continuo de alquiler mensual en INR a partir de ocho características del inmueble.
- Manejo de variables numéricas y categóricas mediante un pipeline de preprocesamiento empaquetado y reproducible.
- Inferencia determinista y ligera: 3.649 parámetros permiten ejecución en CPU con latencia mínima.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Comparación metodológica de algoritmos: sirve como referencia neuronal frente a un Random Forest sobre el mismo conjunto de datos, útil en docencia o en experimentos de selección de modelo tabular.
- Exploración de escenarios presupuestarios de vivienda: un investigador puede introducir descripciones manuales de propiedades (área, habitaciones, baños, amueblado) y obtener una estimación preliminar para comparar alternativas.
- Prototipado de pipelines de preprocesamiento: el archivo `scaler.joblib` ejemplifica cómo empaquetar imputación, escalado y codificación one-hot en un único objeto reutilizable.
- Docencia de redes neuronales tabulares: el modelo ilustra el ciclo completo de entrenamiento con early stopping, selección por validación y reentrenamiento final.
- Análisis de errores y sesgos en datos inmobiliarios: los casos de fallo documentados (propiedades con área o alquiler atípicos) sirven para estudiar la calidad del dataset de origen.
- Benchmark de infraestructura de inferencia en CPU: por su tamaño mínimo, permite medir latencias base y comparar frameworks de despliegue ligero.

## Benchmarks y rendimiento

| Modelo | MAE (INR/mes) | RMSE (INR/mes) | R² |
|---|---:|---:|---:|
| Baseline de mediana | 67.123,75 | 140.522,95 | -0,0955 |
| Random Forest (día 2) | 38.044,93 | 82.899,45 | 0,6187 |
| MLP (día 4) | 38.008,45 | 82.594,83 | 0,6215 |

La diferencia de MAE entre el MLP y el Random Forest es de aproximadamente 36 INR/mes, lo que el propio autor califica de resultado equivalente y no de ventaja significativa. Ambos modelos superan claramente al baseline de mediana.

## Requisitos de hardware

- VRAM: no aplica; el modelo se entrenó y ejecuta en CPU.
- GPU recomendadas: ninguna necesaria; cualquier CPU convencional es suficiente.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Despliegue: PyTorch en CPU con dos hilos; el pipeline requiere `model.pt`, `scaler.joblib` y `config.json`.
- Entorno de referencia: Python 3.12.14, PyTorch 2.14.1+cpu, scikit-learn 1.9.1, NumPy 2.5.4, pandas 3.1.0 y joblib 1.6.0.
- Latencia y throughput: no se publican cifras concretas; por el tamaño del modelo se espera latencia de milisegundos por muestra en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE (INR/mes) | R² | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| MLP Mumbai Rentals (este) | 3.649 | no aplica | 38.008,45 | 0,6215 | MIT | Hugging Face |
| Random Forest (día 2, mismo grupo) | no disponible | no aplica | 38.044,93 | 0,6187 | no disponible | Referenciado en la model card |
| Baseline de mediana | 0 | no aplica | 67.123,75 | -0,0955 | no aplica | Referencia estadística |

No se dispone de comparación con modelos de regresión tabular de terceros sobre este mismo conjunto de datos.

## Limitaciones y advertencias

- El modelo no está validado para tasaciones de alquiler actuales, otras ciudades, elegibilidad de vivienda, concesión de préstamos ni decisiones sobre personas.
- Sesgo geográfico: solo cubre Mumbai y la columna de ubicación es constante en esa ciudad.
- Calidad de datos dudosa en el origen: hay propiedades con combinaciones de área y alquiler atípicas (por ejemplo, 655 ft² con 2.500.000 INR/mes o 10.000 ft² con 200.000 INR/mes) que generan errores grandes.
- Tiende a subestimar anuncios caros y a sobreestimar propiedades inusualmente grandes.
- La consistencia de unidades del área no está verificada.
- El modelo se entrenó sobre anuncios históricos, por lo que puede reflejar patrones de mercado desactualizados.
- No debe interpretarse la salida como probabilidad; es una regresión continua.
- Aunque la licencia es MIT, la licencia del dataset de origen (CC BY 4.0 según la documentación del grupo) debe respetarse en cualquier redistribución.
- El modelo no ha sido validado externamente ni sometido a pruebas de robustez más allá del conjunto de test documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/day4-group3-ai_methods_MumbaiRentals
- Modelo publicado (referencia de la model card): https://huggingface.co/iaac-maai/2627-t1-aim1-g03-mumbai-rent-mlp
- Repositorio del proyecto: https://github.com/iaac-maai/2627-t1-aim1-g03-neural-networks
- Dataset de origen: https://www.kaggle.com/datasets/harshalhonde/property-rental-listings-dataset
