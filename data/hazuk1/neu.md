# Hazuk1/Neu

## Resumen

Neu (variante de regresión tabular) es un modelo de aprendizaje en contexto para regresión tabular desarrollado por Chi-SquareLab y publicado por el usuario Hazuk1 en Hugging Face. Estima la media condicional y cuantiles arbitrarios de un objetivo numérico a partir de una tabla de filas etiquetadas, sin reentrenar los pesos: la llamada a `fit` construye el contexto de etiquetas y el modelo predice por atención sobre esas filas.

El modelo tiene 4,40 millones de parámetros, se entrenó durante 500.000 pasos y emplea un transformer con bloques compartidos en bucle (looped transformer) de tres bloques que se recorren hasta ocho veces, con un mecanismo propio denominado EvokeAttention que recombina representaciones intermedias entre pasadas. Es relevante porque propone una alternativa ligera (17,71 MB de pesos) a los ensembles de gradient boosting para regresión tabular, con estimación de intervalos de predicción mediante cuantiles y soporte de valores faltantes en las características.

La ficha cubre la variante de regresión; el mismo autor publica una variante de clasificación (Neu-Classification) con el mismo enfoque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer) con 3 bloques compartidos y EvokeAttention |
| Parametros totales | 4,40 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; el contexto de entrenamiento se limita a 200.000 filas por miembro del ensemble en la evaluacion |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `state_dict` en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo tabular, sin entrada de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch `state_dict` (`.pt`), 17,71 MB |

## Arquitectura y entrenamiento

Neu codifica la tabla una sola vez y, en cada pasada por los mismos tres bloques Transformer, las filas de consulta atienden a las filas etiquetadas. Entre pasadas, EvokeAttention combina la representación inicial de cada fila con seis salidas de las capas de atención y feed-forward. La pasada final genera 999 cuantiles, de 0,001 a 0,999 en pasos de 0,001; `predict` aproxima la media condicional promediando esos 999 cuantiles y `predict_quantiles` devuelve una columna por probabilidad solicitada en las unidades originales del objetivo.

El entrenamiento se realizó durante 500.000 pasos con 4,40 M de parámetros. La inferencia admite dos modos: `thinking="instant"` (una pasada por los bloques compartidos) y `thinking="max"` (ocho pasadas, valor por defecto), además de un ensemble de vistas de la tabla controlado por `n_estimators` (valor por defecto 8, 1 en el ejemplo de inicio rápido). No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens ni el uso de RLHF o DPO.

## Capacidades

- Regresión tabular: estimación de la media condicional de un objetivo numérico.
- Regresión cuantílica: devuelve cuantiles arbitrarios entre 0,001 y 0,999, lo que permite construir intervalos de predicción (por ejemplo, un intervalo nominal del 80 % con los percentiles 10 y 90).
- Aprendizaje en contexto: `fit` prepara las filas etiquetadas sin modificar los pesos preentrenados; no hay ajuste de parámetros por dataset.
- Manejo de valores faltantes en las características de entrada.
- Soporte de columnas categóricas mediante códigos enteros, declaradas explícitamente con `categorical_features`.
- Entrada en NumPy o pandas DataFrame, con una columna objetivo por fila etiquetada y objetivos numéricos finitos.
- Ejecución en CPU o CUDA (`device="auto"` selecciona CUDA si está disponible).
- No dispone de generación de texto, tool calling, capacidades multimodales ni soporte multilingüe, al no ser un modelo de lenguaje.

## Casos de uso

- Estimación de plazos de entrega: a partir de un histórico de envíos con características como región, transportista y peso, el modelo estima la mediana del tiempo de tránsito y el percentil 90 para planificar ventanas de entrega; los cuantiles permiten dar al cliente un intervalo con nivel de confianza explícito.
- Predicción de demanda con incertidumbre: `predict_quantiles` sobre series agregadas con variables exógenas devuelve escenarios de percentiles 10, 50 y 90 para planificación de inventario, sin reentrenar el modelo.
- Valoración de activos o inmuebles: con tablas de transacciones previas (superficie, ubicación codificada, antigüedad) el modelo produce una estimación central y un rango de precios; los valores faltantes en características secundarias no bloquean la predicción.
- Modelado de riesgo y siniestralidad en seguros: estimación de la media condicional de coste por póliza y percentiles altos (por ejemplo, 0,95 y 0,99) para provisiones, gracias a la regresión cuantílica directa.
- Evaluación rápida de datasets tabulares en investigación: al ser un modelo de 4,40 M de parámetros que no requiere ajuste de pesos, sirve como línea base reproducible en experimentos de aprendizaje en contexto tabular y para comparar con gradient boosting.
- Predicción de rendimiento en procesos industriales: con lecturas de sensores tabuladas por lote, el modelo estima el rendimiento medio y el percentil 10 (peor caso) para control de calidad, ejecutándose en CPU.
- Sistemas de puntuación de bajo coste en producción: los pesos ocupan 17,71 MB y el modelo corre en CPU, lo que permite desplegarlo en contenedores pequeños o entornos sin GPU para puntuaciones por lotes.

## Benchmarks y rendimiento

Los rankings publicados por el autor son estimaciones no oficiales de solo regresión, con métrica RMSE, datasets ponderados por igual y una puntuación de referencia de 1000 (XGBoost en BeyondArena, RandomForest en TabArena). La evaluación usó 8 miembros de ensemble, 8 pasadas y semilla 0, manteniendo todas las filas de test y limitando el contexto de entrenamiento a 200.000 filas por miembro (límite que afectó a nueve splits de BeyondArena). El pipeline de benchmark empleó un preprocesado y un ensamblado distintos de los estimadores nativos de Neu.

| Benchmark | Datasets | Splits oficiales | Posicion | Elo |
|---|---:|---:|---:|---:|
| BeyondArena core2k | 44 | 554 | 13 / 50 | 1274,7 |
| TabArena v0.1 | 13 | 222 | 19 / 112 | 1930,6 |

No se han publicado resultados de benchmarks individuales (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible, ya que estas métricas no aplican a un modelo de regresión tabular.

## Requisitos de hardware

- VRAM estimada: no disponible; con 4,40 M de parámetros en precisión de entrenamiento, los pesos ocupan 17,71 MB, por lo que el uso de memoria es mínimo y probablemente dominado por las activaciones de la tabla de contexto.
- GPU recomendadas: no disponible; el autor verificó la ejecución en CPU con Python 3.12 y el código selecciona CUDA automáticamente cuando está disponible.
- Compatibilidad con GPU de consumo: cabe con holgura en cualquier GPU de consumo o integrada; el ejemplo publicado se ejecutó en CPU.
- Opciones de despliegue: el checkpoint es un `state_dict` de PyTorch y requiere clonar la implementación del repositorio GitHub en el commit `c9d409710d36eb718f89907c83410a9de496f413`, con dependencias `torch>=2.5`, `numpy`, `pandas`, `scikit-learn>=1.6` y `huggingface_hub`. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponible. La model card indica que el ejemplo de inicio rápido, con 256 filas de entrenamiento y 4 filas de consulta en CPU, produjo para la última fila una media de 13,72, una mediana de 13,78 y un intervalo predictivo del 80 % de [12,14; 15,21], pero sin tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neu (regresion) | 4,40 M | 200.000 filas por miembro en la evaluacion | Transformer en bucle con aprendizaje en contexto y regresion cuantilica | BSD-3-Clause | Hugging Face y GitHub |
| XGBoost (referencia BeyondArena, Elo 1000) | no aplica (arboles) | no aplica | Gradient boosting entrenado por dataset | Apache-2.0 (dato no presente en la informacion de la ficha) | no disponible en la informacion |
| RandomForest (referencia TabArena, Elo 1000) | no aplica (arboles) | no aplica | Ensemble de arboles entrenado por dataset | no disponible en la informacion | no disponible en la informacion |

No se dispone de otros modelos tabulares de aprendizaje en contexto comparables en la informacion proporcionada. Las cifras Elo de Neu (1274,7 y 1930,6) solo son comparables dentro de cada leaderboard y frente a la referencia de 1000 indicada.

## Limitaciones y advertencias

- Los rankings publicados son estimaciones no oficiales, generadas reproduciendo en una instantánea congelada del leaderboard de TabArena las puntuaciones Elo enteras publicadas y calculando después Elo por benchmark; las puntuaciones de BeyondArena y TabArena no son comparables entre sí.
- El preprocesado y el ensamblado usados en el benchmark difieren de los estimadores nativos de Neu, por lo que los resultados de producción pueden no coincidir con los de la tabla.
- El límite de contexto de entrenamiento de 200.000 filas por miembro afectó a nueve splits de BeyondArena; tablas muy grandes pueden requerir submuestreo o ensembles con vistas parciales.
- `predict` aproxima la media condicional promediando 999 cuantiles, no mediante una cabeza de media dedicada; la precisión depende de la resolución de la rejilla de cuantiles.
- Los objetivos deben ser numéricos finitos y las columnas categóricas deben codificarse como enteros y declararse explícitamente; las columnas deben mantener el mismo orden entre `fit` y la predicción.
- No se han publicado análisis de sesgos ni de robustez frente a distribuciones fuera de dominio en la model-card.
- El modelo es de regresión y clasificación tabular, no de lenguaje: no admite instrucciones en texto, herramientas ni capacidades conversacionales.
- La licencia BSD-3-Clause permite uso comercial con atribución y sin respaldo del autor, pero el borrador de la model-card no incluye avisos específicos sobre datos de entrenamiento ni sobre la procedencia del conjunto de entrenamiento, que no se detalla.
- La verificación de integridad del checkpoint se basa en un hash SHA-256 publicado en la model-card; conviene comprobarlo antes de su uso en producción.
- El modelo se publicó en diciembre de 2026 y tiene 0 descargas en el momento de la consulta, por lo que no hay validación externa de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hazuk1/Neu
- Variante de clasificacion: https://huggingface.co/Hazuk1/Neu-Classification
- Pesos de regresion: https://huggingface.co/Hazuk1/Neu-Regression/resolve/main/neu-regression-preview.pt
- Repositorio de codigo: https://github.com/MiyagiHazuki/Neu
- Informe tecnico (PDF): https://huggingface.co/Hazuk1/Neu-Regression/resolve/main/report/Neu-Technical-Report.pdf
- Codigo de EvokeAttention: https://github.com/MiyagiHazuki/Neu/blob/ba2d89292aaaf10df032684737110ab996a532a6/src/model/attention.py#L259
- Instantanea del leaderboard de TabArena usada en la evaluacion: https://huggingface.co/spaces/TabArena/leaderboard/tree/7b402dbd9e32a23e3f1cf463e7aef5a350469bf1
- Web de Chi-SquareLab: https://chi-squarelab.github.io/
