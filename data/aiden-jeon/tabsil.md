# aiden-jeon/tabsil

## Resumen

TabSil es un modelo fundacional para datos tabulares desarrollado por aiden-jeon. A diferencia de los modelos de lenguaje, su entrada es una tabla de entrenamiento y una tabla de test, y produce predicciones para las filas de test en un único forward pass mediante aprendizaje en contexto, sin realizar pasos de gradiente sobre los datos del usuario. Un mismo conjunto de pesos sirve tanto para clasificación como para regresión, lo que lo convierte en una herramienta atractiva para pipelines de machine learning tabular donde el reentrenamiento por tarea resulta costoso.

El modelo emplea una arquitectura híbrida denominada `column_row_transformer`, que combina un codificador de celdas inspirado en TabPFN-3.5, etapas de atención por columnas y filas adaptadas de Kumo-Tabular, y una etapa final de atención en contexto de 24 capas. Cuenta con 221.553.734 parámetros totales y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia actual de TabSil radica en que se entrena exclusivamente con tablas sintéticas generadas a partir de un prior de modelos causales estructurales (SCM) y transformaciones tabulares, lo que evita depender de datos reales durante el entrenamiento y permite generalizar a dominios muy diversos. La versión v1.2 de los pesos, publicada en `main`, incorpora mejoras en el currículo de entrenamiento respecto a las versiones v1 y v1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | column_row_transformer (codificador de celdas + etapas columna/fila + etapa en contexto) |
| Parametros totales | 221.553.734 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.000.000 filas de entrenamiento y 6.000 características en evaluación; entrenamiento hasta 10.240 filas y 100 características |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

TabSil se estructura en tres bloques. El codificador de celdas normaliza cada característica z-score sobre las filas de entrenamiento, añade un indicador de valor faltante y agrupa tres características por token; incorpora características de Fourier aprendidas y rangos ECDF dentro de columna, con anchura 256. Las etapas de columna y fila consisten en 6 pares intercalados: un bloque de columna con 256 puntos inductivos que resume las filas de entrenamiento y un bloque de fila con 4 tokens CLS por fila y 4 cabezas de atención; las 4 salidas CLS se unen en un vector de fila de 1.024 dimensiones. La etapa en contexto consta de 24 capas, 16 cabezas y anchura 1.024, donde las filas de entrenamiento se atienden entre sí y las filas de test solo atienden a las de entrenamiento. La temperatura de atención usa RMSNorm q/k sin ganancia multiplicada por un log-scale aprendido, con una puerta de consulta que sigue QASSMax de TabICLv2, y sin soft-cap de logits.

El entrenamiento sigue el currículo de TabICLv2 en dos etapas: la etapa 1 sobre tablas cortas y la etapa 2 sobre tablas largas, partiendo de los pesos de la etapa 1 con un optimizador nuevo. Ambas usan lotes de 256 tablas, una tarea por paso, optimizador Muon (momento 0.9, weight decay desacoplado 0.01, paso Newton-Schulz repartido entre GPUs), calentamiento del 1% seguido de decaimiento coseno, recorte de gradiente 10, autocast bf16 con matmuls TF32 y `torch.compile`. Las tablas tienen como máximo 100 características y la mitad de las de clasificación son binarias. La etapa 1 emplea 250.000 pasos con el prior `graph_scm` de TabICLv2 y un pico de learning rate de 8e-4; la información disponible no detalla el número de pasos ni el pico de la etapa 2. La versión v1.2 alarga la etapa 1, introduce un prior de etapa 2 con columnas categóricas de alta cardinalidad y valores faltantes dependientes del valor, y elimina la etapa 3.

## Capacidades

- Clasificación tabular con hasta 160 clases mediante un decodificador de recuperación multi-clase.
- Regresión tabular mediante predicción de 999 cuantiles entrenados con pérdida pinball, convertidos en una distribución sobre 5.000 buckets.
- Aprendizaje en contexto: predicción en un solo forward pass sin ajuste de gradientes sobre los datos del usuario.
- Manejo de valores faltantes mediante indicadores explícitos en el codificador de celdas.
- Soporte de columnas numéricas y categóricas, con codificación one-hot para categorías de cardinalidad baja y columnas de recuento logarítmico para cardinalidad alta.
- Robustez ante tablas anchas: reparto equilibrado de columnas entre los miembros del ensemble cuando hay más de 768 columnas.
- Ensemble de inferencia de 8 miembros con barajado de características y clases, columna identificadora de fila y cuatro transformaciones numéricas (identidad, Yeo-Johnson, escalado robusto y rank-Gauss).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Predicción de abandono de clientes (churn): se proporciona una tabla histórica con características demográficas y de uso y el modelo clasifica las filas nuevas en una sola pasada, sin reentrenar por cada campaña.
- Scoring de riesgo crediticio: con hasta 160 clases y un millón de filas de entrenamiento, TabSil puede clasificar solicitudes en categorías de riesgo o predecir la probabilidad de impago mediante regresión cuantílica.
- Detección de fraude en transacciones: el modelo maneja columnas categóricas de alta cardinalidad (por ejemplo, identificadores de comercio) y valores faltantes, adecuado para datos transaccionales heterogéneos.
- Predicción de precios o demanda: la regresión con 999 cuantiles permite obtener intervalos de predicción calibrados, útil en planificación de inventario o tarificación dinámica.
- Diagnóstico asistido sobre datos clínicos tabulares: clasificación de registros de pacientes con valores faltantes frecuentes, aprovechando el indicador de celda ausente y el escalado robusto.
- Clasificación de imágenes o señales previamente vectorizadas: cualquier pipeline que convierta la entrada en una tabla de características numéricas puede beneficiarse del aprendizaje en contexto sin ajuste fino.
- Evaluación rápida de prototipos en ciencia de datos: al no requerir entrenamiento, permite comparar hipótesis sobre conjuntos de datos pequeños o medianos en cuestión de segundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que TabSil se evalúa con los mismos límites que TabPFN-3.5 (160 clases, 1.000.000 de filas de entrenamiento y 6.000 características), pero no incluye tablas de métricas comparativas en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 221,5 millones de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,9 GB, y en bf16 alrededor de 0,45 GB, a lo que se suma la memoria de activaciones, que crece con el número de filas y características de la tabla.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de modelo, una GPU consumer moderna (RTX 3090, RTX 4090) debería ser suficiente para tablas de tamaño moderado, mientras que tablas cercanas a los límites de evaluación (un millón de filas, 6.000 características) requerirían GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: probablemente sí para tablas pequeñas y medianas, aunque el dato no está confirmado en la documentación disponible.
- Opciones de despliegue: la librería `tabsil` (versión 0.2.2 o posterior descarga automáticamente los pesos de TabSil 1.5; la 0.2.3 incorpora `TabSilForecaster`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Latencia y throughput: no disponibles. La model card indica que `fit` ejecuta las filas de entrenamiento una sola vez y conserva lo que leen las filas de test, de modo que `predict` solo procesa las filas de test, lo que reduce el coste de inferencia repetida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (filas / características) | Licencia | Disponibilidad |
|---|---|---|---|---|
| TabSil (v1.2) | 221.553.734 | 1.000.000 filas / 6.000 características en evaluación | apache-2.0 | Hugging Face (aiden-jeon/tabsil) |
| TabPFN-3.5 | no disponible | 1.000.000 filas / 6.000 características (límites de evaluación compartidos) | no disponible | no disponible |
| Kumo-Tabular | no disponible | no disponible | no disponible | no disponible |
| TabICLv2 | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye el número de parámetros, la licencia ni los resultados de rendimiento de TabPFN-3.5, Kumo-Tabular o TabICLv2, por lo que la comparación cuantitativa no es posible. TabSil declara combinar diseños publicados de los tres sin ser un checkpoint de ninguno ni incluir sus pesos.

## Limitaciones y advertencias

- El entrenamiento cubrió hasta 10.240 filas y 100 características, aunque la evaluación se realiza con límites mucho mayores (1.000.000 de filas y 6.000 características); el rendimiento fuera del régimen de entrenamiento puede degradarse.
- La versión v1 se entrenó con hasta 60.000 filas, según la nota de limitaciones de la model card.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí de predicciones mal calibradas en tablas cuya distribución se aleje del prior sintético de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo con datos sintéticos, puede heredar sesgos del prior SCM y de las transformaciones tabulares empleadas.
- Limitaciones de idioma: no aplica, al no procesar texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los componentes de los que deriva el diseño (TabPFN-3.5, Kumo-Tabular, TabICLv2) si se redistribuye.
- En producción conviene fijar la versión de pesos (v1.2 frente a 1.5) y las opciones de inferencia de `config.json`, ya que los resultados cambian entre versiones.
- El ensemble de 8 miembros multiplica el coste computacional de la inferencia respecto a un único pase.

## Enlaces

- Hugging Face: https://huggingface.co/aiden-jeon/tabsil
- Repositorio de código: https://github.com/Aiden-Jeon/tabsil
- Pesos TabSil 1.5: https://huggingface.co/aiden-jeon/tabsil-1-5
- Paper TabICLv2: https://arxiv.org/abs/2602.11139
- Paper referenciado: https://arxiv.org/abs/2611.23001
- Paper referenciado: https://arxiv.org/abs/2609.17895
