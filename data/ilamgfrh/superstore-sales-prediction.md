# ilamgfrh/superstore-sales-prediction

## Resumen

Superstore Sales Prediction es un modelo de regresión tabular desarrollado por Siti Lailatul Maghfiroh (usuario de Hugging Face `ilamgfrh`) como proyecto académico de la asignatura Business Data Science (MN1135) del Programa de Estudios de Management. El modelo estima el valor de venta (`Sales`, en dólares estadounidenses) de una transacción minorista individual a partir de las características de dicha transacción: fechas de pedido y envío, modo de envío, segmento de cliente, estado y código postal, región, categoría y subcategoría de producto.

Técnicamente no es un modelo de lenguaje ni una red neuronal: se trata de un `GradientBoostingRegressor` de scikit-learn con hiperparámetros ajustados mediante búsqueda aleatoria de 5 pliegues, entrenado sobre el objetivo transformado `log1p(Sales)` y serializado con joblib. El repositorio ocupa 0.0 GB y contiene los artefactos `model_saya.joblib`, `scaler.joblib`, `feature_names.joblib` y `metadata.joblib`.

Su relevancia es limitada y de ámbito estrictamente académico y demostrativo: el propio autor reporta un R² de 0.0856 en el conjunto de prueba, lo que indica que las 16 características de entrada explican una fracción muy pequeña de la varianza del importe de venta. Resulta útil como ejemplo reproducible de pipeline de regresión tabular con ingeniería de características (target encoding, one-hot encoding, estandarización), no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GradientBoostingRegressor (scikit-learn), conjunto de árboles de decisión potenciados por gradiente |
| Parametros totales | no disponible (el autor no publica el número de árboles efectivos ni el recuento de nodos; los hiperparámetros indican 200 estimadores con profundidad máxima 3) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular; entrada de 16 columnas de features) |
| Tipos de cuantizacion | no aplica (pesos serializados en joblib; no se distribuyen versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (modelo tabular sin procesamiento de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | joblib (artefactos `model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es un `GradientBoostingRegressor` de scikit-learn 1.6.1, es decir, un ensamblado aditivo de árboles de regresión entrenados secuencialmente para corregir los residuos del conjunto anterior. Los hiperparámetros óptimos hallados por Randomized Search con validación cruzada de 5 pliegues son `subsample=0.7`, `n_estimators=200`, `min_samples_leaf=1`, `max_depth=3` y `learning_rate=0.03`. El objetivo se transforma con `log1p(Sales)` durante el entrenamiento y las predicciones se devuelven en dólares.

El conjunto de datos es el Superstore Sales Dataset de Kaggle (9.800 filas, 18 columnas brutas, periodo 2015-2018), del que se derivan 16 features de entrada. El preprocesamiento incluye derivación de `Order_Month`, `Order_Year` y `Ship_Duration` a partir de las fechas, one-hot encoding para `Ship Mode`, `Segment`, `Region` y `Category`, target encoding para `State` y `Sub-Category` (media de `Sales` por categoría calculada en la fase de entrenamiento) y estandarización de las 16 columnas con un `StandardScaler` persistido. La partición es 80/20 (7.840 filas de entrenamiento, 1.960 de prueba) con `random_state=42`. No se emplean técnicas de RLHF, DPO ni ajuste por preferencias, por tratarse de un modelo supervisado clásico.

## Capacidades

- Predicción de regresión escalar: estima el importe de venta en dólares de una transacción minorista a partir de nueve campos de entrada.
- Ingeniería de características integrada: la función `siapkan_baris` valida valores categóricos, deriva features temporales y aplica target encoding y one-hot encoding de forma consistente con el entrenamiento.
- Validación de entradas: lanza `ValueError` ante categorías desconocidas o fechas de envío anteriores a las de pedido.
- Serialización portable: los cuatro artefactos joblib permiten cargar el pipeline completo con `huggingface_hub` y `joblib`.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni generación de texto.
- No dispone de capacidades multilingües ni de procesamiento de lenguaje natural de ningún tipo.
- No incorpora modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Planificación de ventas a nivel de transacción: un analista de retail puede introducir las características de un pedido hipotético y obtener una estimación del importe esperado para presupuestar campañas o cuotas por región y categoría, aceptando el margen de error de aproximadamente 208,68 dólares de MAE.
- Priorización de inventario por subcategoría: dado que el modelo incorpora target encoding de `Sub-Category` y `State`, permite comparar el ticket medio esperado entre subcategorías y estados para orientar decisiones de reposición, siempre como señal complementaria y no como pronóstico definitivo.
- Docencia y demostración de pipelines de scikit-learn: el repositorio sirve como ejemplo completo y reproducible de un flujo de regresión tabular con target encoding, one-hot encoding, escalado y ajuste de hiperparámetros, útil en cursos de ciencia de datos.
- Pruebas de integración de modelos joblib en Hugging Face Hub: el código de carga con `hf_hub_download` y la gestión de metadatos en `metadata.joblib` ejemplifican cómo versionar artefactos de scikit-learn en el Hub.
- Análisis exploratorio de sensibilidad: modificando una sola variable de entrada (por ejemplo, `Ship Mode` o `Region`) manteniendo el resto constante, se puede observar la variación marginal en la predicción, lo que ayuda a entender qué features pesan más en el modelo.
- Filtro preliminar en sistemas de scoring: en un prototipo interno, el modelo podría descartar transacciones con importe esperado muy bajo antes de pasarlas a un sistema más costoso, aunque su bajo R² limita seriamente esta aplicación en producción.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.960 filas de prueba no vistas durante el entrenamiento ni el ajuste, en escala de dólares:

| Modelo | MAE ($) | MSE | RMSE ($) | R² |
|---|---|---|---|---|
| Modelo final (con tuning) | 208,68 | 611.213,62 | 781,80 | 0,0856 |
| Modelo antes del tuning | 208,88 | 606.967,85 | 779,08 | 0,0919 |
| Baseline (mediana) | 248,25 | 714.830,03 | 845,48 | -0,0695 |

El ajuste de hiperparámetros mejora el MAE frente al baseline en aproximadamente 39,57 dólares, pero empeora ligeramente el R² respecto al modelo sin tuning, lo que sugiere que la búsqueda optimizó una métrica distinta o que la varianza entre configuraciones es alta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo tabular.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU con un consumo de memoria del orden de megabytes, dado el tamaño del repositorio (0.0 GB) y la naturaleza de los artefactos joblib.
- GPU recomendadas: ninguna; el modelo no se beneficia de aceleración por GPU en su forma actual.
- GPU de consumo: irrelevante; funciona en cualquier CPU moderna, incluidas las de portátiles de gama baja.
- Opciones de despliegue: carga directa con `joblib.load` en Python 3.x con scikit-learn 1.6.1, pandas, numpy y huggingface_hub; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no publicados; por la naturaleza del modelo (200 árboles de profundidad 3), se espera una latencia de milisegundos por predicción en CPU, aunque el autor no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Superstore Sales Prediction (este) | GradientBoostingRegressor tabular | no disponible | no aplica | MAE 208,68 $, R² 0,0856 | MIT | Hugging Face |
| Alternativas de regresión tabular (RandomForest, XGBoost, LightGBM) | Ensamblados de árboles | no disponible | no aplica | no disponible en la información proporcionada | según implementación | Bibliotecas estándar |
| Baseline de mediana | Estadístico simple | no aplica | no aplica | MAE 248,25 $, R² -0,0695 | no aplica | Incluido en la model card |

No se dispone de comparaciones publicadas con otros modelos de la misma tarea en la información proporcionada; las alternativas citadas son genéricas y no se han evaluado sobre este mismo conjunto de datos.

## Limitaciones y advertencias

- Rendimiento predictivo bajo: un R² de 0,0856 indica que las features disponibles explican menos del 9 % de la varianza del importe de venta; el modelo no debe usarse como pronóstico fiable en producción.
- El MAE de 208,68 dólares sobre un ticket medio de retail implica un error relativo elevado para transacciones de importe pequeño.
- Dependencia estricta de la versión de scikit-learn (1.6.1): cargar los artefactos con otra versión puede producir incompatibilidades o predicciones inconsistentes.
- El target encoding de `State` y `Sub-Category` se calcula sobre el conjunto de entrenamiento y se aplica en inferencia mediante mapas fijos; si aparecen categorías no vistas, la función de preparación lanza un error en lugar de generalizar.
- Riesgo de fuga de información en el target encoding si no se aplicó validación cruzada interna; el autor no detalla este punto en la model card.
- El modelo fue entrenado con datos de EE. UU. (2015-2018) y no es extrapolable a otras geografías, monedas o periodos sin reentrenamiento.
- Sesgos potenciales derivados de la distribución del dataset original de Kaggle, no documentados por el autor.
- Licencia MIT permite uso comercial, pero el bajo rendimiento y la falta de validación externa desaconsejan su uso en entornos productivos sin un reentrenamiento y una evaluación adicionales.
- No se han publicado análisis de robustez, intervalos de confianza ni calibración de las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilamgfrh/superstore-sales-prediction
- Dataset original en Kaggle: https://www.kaggle.com/datasets/rohitsahoo/sales-forecasting
- Documentación de scikit-learn sobre GradientBoostingRegressor: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.GradientBoostingRegressor.html
- Documentación de huggingface_hub para descarga de artefactos: https://huggingface.co/docs/huggingface_hub
- Documentación de joblib: https://joblib.readthedocs.io
