# iaac-maai/2627-t1-aim1-g06-seattle-building-energy-mlp

## Resumen

El modelo `iaac-maai/2627-t1-aim1-g06-seattle-building-energy-mlp` es un perceptron multicapa (MLP) de muy pequeno tamano desarrollado por el equipo formado por Chloe Hraibeh, Jeff El Khoury y Luca Obejdeanu en el marco del curso AI Methods I del master IAAC MaAI (curso 2026/27). Su proposito es estimar la intensidad energetica anual por metro cuadrado (site EUI, en kWh/m2 al ano) de edificios grandes de Seattle a partir de once variables descriptivas disponibles en una fase temprana de estudio de viabilidad: uso principal, tipologia, barrio, ano de construccion, numero de plantas, superficie bruta, cuota de aparcamiento y coordenadas geograficas.

Arquitectonicamente es una red neuronal fully connected de tres capas (50 -> 64 -> 64 -> 1) con activaciones ReLU, entrenada desde cero con PyTorch sobre 2.054 edificios del informe de benchmarking energetico de Seattle de 2016. Con solo 7.489 parametros, el modelo es deliberadamente didactico: su objetivo es comparar el rendimiento de una red neuronal frente a un random forest (modelo del dia 2 del mismo curso) sobre el mismo conjunto de test de 643 edificios.

El resultado principal es que la red practicamente empata con el random forest (R2 de 0,382 frente a 0,387 en escala log10) y ambos superan ampliamente la linea base de la media. La relevancia actual es limitada fuera del ambito academico: no es un modelo de lenguaje ni un sistema generativo, sino un regresor tabular de juguete cuyo interes reside en la metodologia y en la comparacion de enfoques sobre un dataset publico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP: Linear 50 -> 64, ReLU, Linear 64 -> 64, ReLU, Linear 64 -> 1 (con capas Dropout(0.0) conservadas por compatibilidad de indices de pesos) |
| Parametros totales | 7.489, todos entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, entrada fija de 50 dimensiones tras preprocesado) |
| Tipos de cuantizacion | no disponible (no se documentan; el modelo se distribuye en precision original) |
| Idiomas soportados | no aplica (modelo tabular, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (state_dict de PyTorch) y `scaler.joblib` (ColumnTransformer de scikit-learn con imputadores, escalador y one-hot encoder) |

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa convencional de tres capas lineales con activaciones ReLU y sin normalizacion por lotes ni conexiones residuales. La entrada de 50 dimensiones se obtiene a partir de 11 columnas originales: 8 variables numericas escaladas (ano de construccion, numero de plantas, numero de edificios, superficie bruta en m2, superficie por planta en m2, cuota de aparcamiento, latitud y longitud) y 42 columnas one-hot derivadas de tres variables categoricas (uso principal, tipologia de edificio y barrio). La salida es el log10 del site EUI, de modo que `10 ** output` devuelve kWh/m2 al ano. Las capas Dropout(0.0) se mantienen en el grafo para que la numeracion de capas coincida con los pesos guardados.

El entrenamiento se realizo desde cero con PyTorch sobre 2.054 edificios (de un total de 3.211, con splits de 514 de validacion y 643 de test, usando `test_size=0.2` y `random_state=42`), con perdida MSE sobre el log10 del site EUI, optimizador Adam con learning rate 0,001, lotes de 32, maximo de 300 epocas y semilla 42. La regularizacion empleada fue early stopping: se detiene cuando la perdida de validacion no mejora en 30 epocas y se restauran los mejores pesos. Los autores probaron alternativas (dropout 0,3 con weight decay 0,001, que dio R2 de 0,387 en validacion; y una red mas pequena de 16 neuronas por capa, con 0,385), siendo el early stopping solo la mejor opcion (0,396 en validacion). El entrenamiento se ejecuto en CPU de portatil.

## Capacidades

- Regresion tabular: estima el site EUI anual (kWh/m2) de edificios grandes de Seattle a partir de 11 variables de entrada.
- Manejo de valores ausentes: los NaN se imputan con la mediana tal como se hizo en entrenamiento.
- Tolerancia a categorias desconocidas: las categorias no vistas durante el entrenamiento se ignoran en el one-hot encoding.
- Salida en escala logaritmica: devuelve log10 del EUI, convertible a kWh/m2 mediante `10 ** output`.
- Integracion con pipelines de scikit-learn: el `ColumnTransformer` serializado en `scaler.joblib` reproduce exactamente el preprocesado.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades agenticas ni soporte multilingue.

## Casos de uso

- Estimacion preliminar en estudios de viabilidad: un arquitecto introduce uso, superficie, plantas, ano y ubicacion de un edificio proyectado en Seattle y obtiene un orden de magnitud del consumo energetico antes de encargar una simulacion energetica completa.
- Filtrado temprano de alternativas de diseno: comparar rapidamente varias combinaciones de tipologia y superficie para descartar opciones con consumo previsible elevado antes de invertir en modelado detallado.
- Docencia y comparacion de algoritmos: servir como referencia de red neuronal pequena frente a random forest sobre un dataset publico, util en cursos de machine learning aplicado a la edificacion.
- Prototipado de herramientas internas: integrar el modelo como endpoint de regresion en una aplicacion web de estimacion energetica gracias a su reducido tamano (pesos de pocos kilobytes) y su licencia MIT.
- Analisis exploratorio de politicas urbanas: generar estimaciones agregadas por barrio o tipologia para visualizar patrones de intensidad energetica, siempre como aproximacion y no como dato certificable.
- Benchmark de pipelines tabulares: usar el par `model.pt` + `scaler.joblib` como caso de prueba reproducible para validar infraestructura de despliegue de modelos de regresion con scikit-learn y PyTorch.

## Benchmarks y rendimiento

| Modelo | R2 sobre log10 (test) | MAE (kWh/m2 al ano) | Error tipico |
|---|---|---|---|
| Linea base: siempre la media | 0,00 | 89 | 66% |
| Random forest (dia 2) | 0,387 | 68 | 45% |
| Este modelo (MLP) | 0,382 | 69 | 46% |

Los resultados se obtuvieron sobre los mismos 643 edificios de test. La red practicamente empata con el random forest y ambos superan con claridad la linea base. Los autores senalan que ambas predicciones se contraen hacia el centro de la distribucion: los edificios de muy bajo consumo se sobreestiman y los pocos que superan los 1.000 kWh/m2 se subestiman fuertemente en ambos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Una RTX 4090, A100 o H100 estarian enormemente sobredimensionadas para este modelo.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, etc.) y en Raspberry Pi.
- Opciones de despliegue: PyTorch nativo (cargando `model.pt` con `torch.load`), exportacion a TorchScript u ONNX, o envoltorio con scikit-learn para el preprocesado. No aplica vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no documentados; por el tamano del modelo se espera una latencia inferior al milisegundo por muestra en CPU y throughput de decenas de miles de predicciones por segundo en un solo nucleo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R2 (test, log10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este MLP | 7.489 | no aplica | 0,382 | MIT | Hugging Face |
| Random forest dia 2 (`iaac-maai/day2-team6-energy-use`) | no aplica (arboles) | no aplica | 0,387 | no disponible en la informacion | Hugging Face |
| Linea base de la media | 0 | no aplica | 0,00 | no aplica | no aplica |

No se dispone de informacion sobre otros modelos comparables de estimacion energetica de edificios en la documentacion proporcionada.

## Limitaciones y advertencias

- El error tipico ronda el 45%, por lo que las predicciones no son aptas para decisiones de diseno ni para certificados energeticos.
- No debe usarse para juzgar o clasificar edificios existentes ni a sus propietarios.
- No aplica a centros de datos, laboratorios ni edificios de uso muy mixto.
- Entrenado exclusivamente con datos de Seattle de 2016 y edificios de mas de 20.000 pies cuadrados (unos 1.860 m2); no generaliza a otras ciudades, edificios pequenos u otros anos sin reentrenamiento.
- Las predicciones se contraen hacia la media: sobreestima consumos bajos y subestima fuertemente los superiores a 1.000 kWh/m2.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si existe riesgo de extrapolacion incorrecta ante entradas fuera de la distribucion de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo se distribuye sin garantias y como material docente.
- Dependencias de versiones concretas (Python 3.12, torch 2.14.1, scikit-learn 1.9.1, pandas 3.0.6, numpy 2.5.3, joblib 1.6.0) que conviene respetar para reproducir el preprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g06-seattle-building-energy-mlp
- Repositorio GitHub del pipeline completo: https://github.com/iaac-maai/6-day4-assignment
- Modelo random forest del dia 2: https://huggingface.co/iaac-maai/day2-team6-energy-use
- Repositorio del dia 1 (limpieza de datos): https://github.com/iaac-maai/6-day1-assignment
- Dataset original en Kaggle: https://www.kaggle.com/datasets/city-of-seattle/sea-building-energy-benchmarking
- Imagen comparativa de test: https://huggingface.co/iaac-maai/day4-team6-energy-use-mlp/resolve/main/test_comparison.png
- Imagen predicho vs real: https://huggingface.co/iaac-maai/day4-team6-energy-use-mlp/resolve/main/predicted_vs_actual.png
