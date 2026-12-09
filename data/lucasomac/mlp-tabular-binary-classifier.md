# lucasomac/mlp-tabular-binary-classifier

## Resumen

`mlp-tabular-binary-classifier` es un modelo de clasificación binaria sobre datos tabulares ruidosos, desarrollado por lucasomac en el marco de un curso de Inteligencia Artificial en la UDESC (Brasil). Se trata de un perceptrón multicapa (MLP) de tres capas densas con arquitectura 16-8-1, implementado en Keras sobre TensorFlow y empaquetado junto a un preprocesador de scikit-learn ajustado con un pipeline que evita fugas de datos (leakage-safe).

El modelo resuelve un problema concreto: clasificar registros de sensores tabulares con valores ausentes (entre el 4 % y el 15 % por columna) y valores atípicos, empleando imputación por columna (media, mediana, KNN con k=5 o moda) seguida de estandarización. La salida es una probabilidad de la clase positiva con umbral de decisión en 0,5. El conjunto de datos contiene 10 000 muestras con 10 variables numéricas y 1 categórica (`environment`).

Es relevante como ejemplo didáctico y de portafolio de buenas prácticas en machine learning tabular: separación estricta entre entrenamiento y test, validación con early stopping, análisis de intervalos de confianza Wilson y comparación de variantes de preprocesado y capacidad. No está pensado para decisiones reales en producción. La licencia es MIT y el repositorio ocupa 0,0 GB (solo pesos y preprocesador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP denso: Dense(16, ReLU, L2 0.001) → Dense(8, ReLU, L2 0.001) → Dense(1, sigmoid) |
| Parametros totales | no disponible (red pequeña de 3 capas, del orden de centenares de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | no disponible (pesos Keras en precisión de entrenamiento) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `model.keras` (Keras v3) + `preprocessor.joblib` (scikit-learn) |

## Arquitectura y entrenamiento

La red es un perceptrón multicapa totalmente conectado con dos capas ocultas de 16 y 8 neuronas con activación ReLU y regularización L2 de 0,001, y una capa de salida de una neurona con activación sigmoide. La pérdida es entropía cruzada binaria y el optimizador Adam, con tamaño de lote 64 y hasta 100 épocas. Se aplica early stopping sobre `val_loss` con paciencia 15 y restauración de los mejores pesos, reservando un 20 % del conjunto de entrenamiento para validación.

El preprocesado se implementa con un `ColumnTransformer` de scikit-learn ajustado únicamente sobre el split de entrenamiento: imputación por columna (media, mediana, KNN con k=5 o moda según la columna) seguida de `StandardScaler`. La columna categórica `environment` se codifica de forma ordinal (cold=0, mild=1, hot=2) en la versión publicada (1.2), aunque la model card indica que la versión 1.2 usa one-hot encoding; esta discrepancia entre la tabla de descripción y la tabla de evaluación conviene tenerla en cuenta. El conjunto tiene 10 000 muestras, 10 variables numéricas y 1 categórica, con correlaciones lineales débiles entre características y objetivo (0,2–0,3 en valor absoluto). No se documenta entrenamiento con RLHF ni DPO, al no ser un modelo generativo.

## Capacidades

- Clasificación binaria de registros tabulares con valores ausentes y atípicos.
- Manejo nativo de datos faltantes mediante imputación por columna integrada en el pipeline.
- Codificación de una variable categórica (`environment`) y escalado de variables numéricas.
- Salida de probabilidad calibrada de forma implícita (sigmoide) con umbral configurable en 0,5.
- Evaluación con métricas de sensibilidad, especificidad, F1 y accuracy sobre un split de test reservado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Docencia y demostración de pipelines leakage-safe: el par `model.keras` + `preprocessor.joblib` sirve como ejemplo reproducible de cómo ajustar imputación y escalado solo sobre entrenamiento, evitando fugas de información en un curso de ML.
- Prototipado rápido de clasificadores tabulares: para un conjunto de datos con estructura similar (numéricas + una categórica + valores ausentes), el pipeline sirve como línea base antes de probar gradient boosting.
- Clasificación de lecturas de sensores con ruido en entornos controlados: el modelo está entrenado sobre datos de sensores con un 4–15 % de valores ausentes por columna, por lo que puede emplearse como referencia en experimentos de laboratorio con condiciones de adquisición parecidas.
- Evaluación comparativa de técnicas de preprocesado: las cuatro variantes documentadas (ordinal vs one-hot, StandardScaler vs RobustScaler, capacidad 16-8-1 vs 64-32-16 con BatchNorm y Dropout) permiten reproducir un estudio de ablación sobre el impacto del preprocesado.
- Generación de material de portafolio técnico: el repositorio incluye cuadernos, código y un informe en formato SBC en portugués, útil como plantilla de documentación de un proyecto de clasificación.
- Análisis de límites de información en características: el modelo sirve para ilustrar la hipótesis de que un techo de accuracy del ~81 % puede deberse a la baja correlación entre características y objetivo, aunque el autor lo presenta explícitamente como hipótesis y no como prueba.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test reservado (2 000 muestras: 991 de clase 0 y 1 009 de clase 1, split estratificado usado una sola vez). Intervalos de confianza Wilson al 95 %.

| Version | Cambio | Accuracy (IC 95 %) | Sensibilidad | Especificidad | F1 |
|---|---|---|---|---|---|
| 1.1 | 16-8-1, L2, StandardScaler, codificación ordinal | 81,60 % (79,8–83,2) | 81,67 % | 81,53 % | 81,75 % |
| 1.2 (publicada) | one-hot encoding de `environment` | 81,00 % (79,2–82,7) | 82,56 % | 79,41 % | 81,43 % |
| 1.3 | RobustScaler | 80,55 % (78,8–82,2) | 81,17 % | 79,92 % | 80,81 % |
| 1.4 | 64-32-16, BatchNorm, Dropout 0.2, swish (sin L2) | 81,30 % (79,5–82,9) | 80,77 % | 81,84 % | 81,34 % |

El model-index declara accuracy 0,81 sobre `base_classificacao_binaria (held-out test split)`, sin verificación independiente (`verified: false`). El propio autor advierte que cada variante se entrenó una vez y se evaluó sobre un único split, por lo que diferencias de ~1 punto porcentual están dentro del ruido de muestreo.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable (red de tres capas densas con decenas de parámetros); cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; funciona en CPU, GPU integrada, RTX 4090, A100 o H100 sin diferencias prácticas de rendimiento.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, etc.) y en entornos sin GPU.
- Opciones de despliegue: Keras/TensorFlow nativo, exportación a TensorFlow Lite o ONNX para servir el grafo, y scikit-learn para el preprocesador (`joblib`). No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño de la red, la latencia esperable es de microsegundos a milisegundos por lote en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Accuracy (mismo dataset) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mlp-tabular-binary-classifier (este) | MLP 16-8-1 | no disponible (red pequeña) | no aplica | 81,00 % (test propio) | MIT | Hugging Face + GitHub |
| Variante 1.4 del mismo autor | MLP 64-32-16 con BatchNorm y Dropout | no disponible | no aplica | 81,30 % (test propio) | MIT | GitHub |
| Gradient boosting (XGBoost / LightGBM) | Árboles potenciados | no disponible | no aplica | no disponible en la información | según librería | Librerías estándar |
| Regresión logística con el mismo pipeline | Modelo lineal | no disponible | no aplica | no disponible en la información | según librería | scikit-learn |

No se dispone de comparaciones con otros modelos sobre el mismo conjunto de datos en la información proporcionada; los modelos de la tabla distintos de este no han sido evaluados por el autor en este benchmark.

## Limitaciones y advertencias

- Modelo educativo y de portafolio: el autor declara explícitamente que no está destinado a decisiones reales.
- Techo de rendimiento aparente en ~81 % de accuracy; el autor lo atribuye a un límite de información en las características, pero lo presenta como hipótesis, no como prueba.
- Diferencias de ~1 punto porcentual entre variantes están dentro del ruido de muestreo (una sola ejecución por variante y un único split de test).
- El conjunto de datos tiene 10 000 muestras y correlaciones débiles (0,2–0,3) entre características y objetivo; la generalización a otros dominios no está validada.
- Discrepancia documental: la descripción del pipeline indica codificación ordinal de `environment`, mientras que la tabla de evaluación asigna one-hot a la versión 1.2 (la publicada); conviene verificar el preprocesador real antes de reutilizarlo.
- Los datos nuevos deben tener exactamente las mismas columnas que los de entrenamiento, con `environment` ya codificado; no hay validación automática del esquema.
- Sin información sobre sesgos demográficos o de otro tipo; al tratarse de datos de sensores, el riesgo de sesgo depende del proceso de recogida original, no documentado.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de sobreajuste y de calibración deficiente de las probabilidades fuera de la distribución de entrenamiento.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; al ser un modelo educativo, el uso comercial no está respaldado por validación alguna.

## Enlaces

- Hugging Face: https://huggingface.co/lucasomac/mlp-tabular-binary-classifier
- Repositorio GitHub (código, cuadernos y memoria): https://github.com/lucasomac0/ann-classification-machine-learning
- Informe en formato SBC (portugués): `docs/relatorio.pdf` dentro del repositorio de GitHub
