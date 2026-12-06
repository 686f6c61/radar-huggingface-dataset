# iaac-maai/day4-group3-mumbai-rent-mlp

## Resumen

El modelo `iaac-maai/day4-group3-mumbai-rent-mlp` es un perceptrón multicapa (MLP) desarrollado por el grupo 03 del programa MaAI 2026-2027 del IAAC (Institute for Advanced Architecture of Catalonia), en el marco de la asignatura AI Methods I. Resuelve un problema de regresión tabular muy acotado: estimar el alquiler mensual anunciado en Mumbai (India) a partir de ocho características de la vivienda, como superficie, número de habitaciones, baños, balcones, mobiliario, orientación, ubicación y tipo de propiedad.

Se trata de una red neuronal pequeña, de 3.649 parámetros entrenables, con arquitectura 23 → 64 → 32 → 1, activaciones ReLU y sin dropout en la configuración final. No parte de ningún modelo preentrenado: se entrena desde cero sobre 18.846 filas del subconjunto de Mumbai del dataset público de Harshal Honde, con el objetivo declarado de comparar su rendimiento frente al Random Forest del grupo en la asignatura previa.

Su relevancia es fundamentalmente didáctica y de investigación aplicada al mercado de la vivienda. No es un modelo de propósito general ni un LLM: es un regresor tabular de nicho, validado únicamente para escenarios preliminares de presupuesto de alquiler en Mumbai, y sus autores advierten explícitamente que no está validado para valoraciones actuales, otras ciudades ni decisiones sobre personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa): 23 → 64 → 32 → 1, activación ReLU, dropout 0 |
| Parametros totales | 3.649 (todos entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible; pesos en punto flotante PyTorch, sin versiones GGUF ni cuantizadas publicadas |
| Idiomas soportados | No aplica (entrada tabular); documentación en inglés |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch), más `scaler.joblib` (pipeline de preprocesado) y `config.json` |

## Arquitectura y entrenamiento

La arquitectura es un MLP de tres capas densas con 23 entradas, dos capas ocultas de 64 y 32 neuronas respectivamente, y una salida escalar. La capa de entrada pasa de 22 a 23 dimensiones al reajustar el modelo final sobre todas las filas de entrenamiento, lo que introduce una categoría adicional en el codificado one-hot. La salida se multiplica por 100.000 y se recorta a cero (clip at zero), de modo que el modelo predice el alquiler en INR/mes.

El entrenamiento usa el optimizador Adam con tasa de aprendizaje 0,001, lotes de 256 y pérdida MSE sobre el alquiler dividido entre 100.000. Se compararon dos configuraciones de dropout (0 y 0,2) con el resto de hiperparámetros fijos, con parada temprana tras 25 épocas sin mejora en MAE de validación y un máximo de 250 épocas. La validación seleccionó dropout 0 y la época 28; posteriormente se entrenó una red nueva sobre todas las filas de entrenamiento externo durante exactamente 28 épocas. El conjunto de test (3.770 filas) se reservó exclusivamente para la evaluación final y no participó en la selección de pesos. Todo el preprocesado (imputación por mediana o moda, estandarización y one-hot encoding) se ajustó únicamente sobre filas de entrenamiento y se empaquetó en `scaler.joblib`. El entrenamiento se ejecutó en CPU con dos hilos de PyTorch.

## Capacidades

- Regresión tabular: estima el alquiler mensual anunciado en INR a partir de ocho variables de entrada (superficie, BHK, baños, balcones, mobiliario, orientación, ubicación y tipo de propiedad).
- Manejo de datos incompletos: el pipeline integrado imputa valores ausentes por mediana (variables numéricas) o moda (categóricas) antes de la inferencia.
- Codificación automática de variables categóricas: one-hot encoding para mobiliario, orientación, ubicación y tipo de propiedad, con orden de columnas fijado en `config.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües, de visión ni de audio.
- No dispone de modo thinking ni de decodificación especulativa.

## Casos de uso

- Comparación metodológica MLP frente a Random Forest: el modelo sirve como referencia reproducible para evaluar si una red neuronal aporta ventaja sobre un bosque aleatorio en un mismo problema de regresión tabular con datos de vivienda; sus autores concluyen que la diferencia (36 INR/mes de MAE) no es significativa.
- Docencia y formación en IA aplicada: útil como ejemplo completo de pipeline de regresión con PyTorch, incluyendo preprocesado con scikit-learn, selección de hiperparámetros por validación y evaluación ciega en test.
- Exploración preliminar de presupuestos de alquiler: un investigador de vivienda puede introducir las características de una propiedad de Mumbai y obtener una estimación orientativa para comparar escenarios, siempre con la advertencia de que no es una tasación validada.
- Análisis de sensibilidad de variables: al ser una red pequeña y determinista, permite estudiar cómo varía la estimación al modificar superficie, número de habitaciones o mobiliario en descripciones sintéticas de propiedades.
- Reproducción de experimentos académicos: el repositorio incluye la revisión fijada (`1b628c61c956fdd97543c1f21e258d023a041109`), el hash SHA-256 del snapshot de datos y los informes de evaluación, lo que facilita replicar el estudio.
- Detección de anomalías en anuncios: los mayores errores del modelo (por ejemplo, un piso de 655 ft² anunciado a 2.500.000 INR/mes) señalan combinaciones de superficie y precio que merecen verificación en la fuente original.
- Integración en cuadernos de análisis urbano: puede incorporarse como componente de un pipeline de pandas para enriquecer datasets de vivienda con estimaciones de alquiler y detectar desviaciones respecto a la mediana del mercado.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el MLP con una línea base de mediana y con el Random Forest del grupo sobre el mismo conjunto de test (3.770 filas):

| Modelo | MAE (INR/mes) | RMSE (INR/mes) | R² |
|---|---:|---:|---:|
| Línea base de mediana | 67.123,75 | 140.522,95 | -0,0955 |
| Random Forest (día 2) | 38.044,93 | 82.899,45 | 0,6187 |
| MLP (día 4) | 38.008,45 | 82.594,83 | 0,6215 |

Ambos modelos aprendidos superan claramente a la línea base de mediana. La diferencia entre MLP y Random Forest es de aproximadamente 36 INR/mes en MAE y de 0,003 en R², lo que los autores califican explícitamente como un resultado similar y no como evidencia de una ventaja práctica del MLP.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 3.649 parámetros y el repositorio ocupa 0,0 GB.
- GPU recomendadas: ninguna en particular; el entrenamiento y la inferencia se ejecutaron en CPU con dos hilos de PyTorch.
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada; no requiere aceleración por hardware.
- Opciones de despliegue: PyTorch nativo con `model.pt` y `scaler.joblib`; no hay versiones para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no se publican cifras concretas; los tiempos medidos se registran en `../reports/evaluation.json` del repositorio, pero no se detallan en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MAE (INR/mes) | R² | Licencia |
|---|---|---:|---:|---:|---|
| MLP Mumbai Rent (este modelo) | 3.649 | No aplica | 38.008,45 | 0,6215 | MIT |
| Random Forest del grupo (día 2) | No disponible | No aplica | 38.044,93 | 0,6187 | No disponible |
| Línea base de mediana | 0 | No aplica | 67.123,75 | -0,0955 | No aplica |

No se dispone de información sobre otros modelos comparables de regresión de alquiler en Mumbai en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos históricos de anuncios de alquiler de Mumbai; no está validado para otras ciudades ni para valoraciones actuales del mercado.
- No debe usarse para decisiones de elegibilidad de vivienda, concesión de préstamos ni decisiones sobre personas, según indican sus propios autores.
- Sesgo geográfico y temporal: la ubicación es una constante (Mumbai) y el dataset procede de una fuente única de Kaggle, lo que limita la generalización.
- Riesgo de estimaciones erróneas en los extremos: los alquileres muy altos tienden a subestimarse y las propiedades inusualmente grandes a sobreestimarse; el mayor error documentado es de un piso de 655 ft² anunciado a 2.500.000 INR/mes, estimado en unos 21.867 INR/mes.
- La consistencia de unidades de la superficie (ft²) no está verificada en la fuente original.
- El modelo no es un LLM: no genera texto, no conversa y no soporta instrucciones en lenguaje natural; su única salida es un valor numérico de alquiler.
- La licencia MIT permite uso comercial, pero la falta de validación fuera del ámbito académico desaconseja su uso en producción sin una reevaluación con datos actuales.
- El pipeline de preprocesado (`scaler.joblib`) es obligatorio: usar el modelo sin él produciría predicciones incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/day4-group3-mumbai-rent-mlp
- Modelo publicado (referencia de la model card): https://huggingface.co/iaac-maai/2627-t1-aim1-g03-mumbai-rent-mlp
- Repositorio del proyecto: https://github.com/iaac-maai/2627-t1-aim1-g03-neural-networks
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/harshalhonde/property-rental-listings-dataset
