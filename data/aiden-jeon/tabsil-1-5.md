# aiden-jeon/tabsil-1-5

## Resumen

TabSil 1.5 es un modelo fundacional para datos tabulares desarrollado por Aiden-Jeon (repositorio `aiden-jeon/tabsil-1-5`). Resuelve un problema clásico del aprendizaje automático supervisado: entrenar un modelo para cada tabla nueva. TabSil emplea aprendizaje en contexto (in-context learning): se le pasa la tabla de entrenamiento y predice las filas de test en un único forward pass, sin pasos de gradiente sobre los datos del usuario. Un mismo conjunto de pesos sirve tanto para clasificación como para regresión.

La arquitectura, denominada `column_row_transformer`, combina tres etapas: un codificador de celdas inspirado en TabPFN-3.5, etapas de columna y fila basadas en Kumo-Tabular (con 256 puntos inductores y 4 tokens CLS por fila), y una etapa final de atención en contexto de 24 capas y anchura 1.024. El modelo tiene 221.553.734 parámetros y se entrenó exclusivamente con tablas sintéticas generadas a partir del prior `graph_scm` de TabICLv2, extendido con transformaciones de tabla de Kumo-Tabular.

Es relevante porque se posiciona como una alternativa abierta (licencia Apache 2.0) a los modelos fundacionales tabulares propietarios, con soporte para hasta 160 clases, 1.000.000 de filas de entrenamiento y 6.000 características en inferencia, y con un pipeline de inferencia documentado (ensemble de 8 miembros, transformaciones numéricas y codificación categórica) que se distribuye en `config.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | column_row_transformer (codificador de celdas + etapas de columna/fila + etapa en contexto) |
| Parametros totales | 221.553.734 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 1.000.000 de filas de entrenamiento y 6.000 características en inferencia (límites evaluados); entrenamiento cubrió hasta 10.240 filas y 100 características |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres bloques. El codificador de celdas (estilo TabPFN-3.5) normaliza z-score cada característica sobre las filas de entrenamiento, añade un indicador de valores ausentes, agrupa 3 características por token y suma características de Fourier aprendidas y rangos ECDF dentro de columna; su anchura es 256. Las etapas de columna y fila (estilo Kumo-Tabular) constan de 6 pares intercalados: un bloque de columna con 256 puntos inductores que resumen las filas de entrenamiento y un bloque de fila con 4 tokens CLS por fila y 4 cabezas de atención; las 4 salidas CLS se concatenan en un vector de fila de anchura 1.024. La etapa en contexto (estilo TabPFN-3.5) tiene 24 capas, 16 cabezas y anchura 1.024: las filas de entrenamiento se atienden entre sí y las filas de test solo atienden a las de entrenamiento. La temperatura de atención usa RMSNorm sin ganancia en q/k multiplicada por un log-scale aprendido (con compuerta en la etapa de fila siguiendo QASSMax de TabICLv2), sin soft-cap de logits.

Las salidas son específicas por tarea: clasificación mediante un decodificador de recuperación many-class y regresión mediante 999 cuantiles entrenados con pérdida pinball, convertidos en una distribución sobre 5.000 buckets. Los codificadores de objetivo y un MLP previo a la cabeza son por tarea; el resto de pesos es compartido. El entrenamiento sigue el currículo de TabICLv2 en dos etapas sobre tablas sintéticas del prior `graph_scm` (etapa 1) y `graph_scm_hicard_missing` (etapa 2), con lotes de 256 tablas, optimizador Muon (momentum 0.9, weight decay desacoplado 0.01), warmup del 1 % y decaimiento coseno, autocast bf16 con matmuls TF32 y `torch.compile`. La etapa 1 consta de 500.000 pasos (dos schedules de 250.000) con 1.024 filas y entre el 30 % y el 90 % de filas de entrenamiento; la etapa 2 consta de 40.000 pasos con entre 400 y 10.240 filas (log-uniforme). El cómputo declarado es de 1.593 + 1.192 horas-H100 para la etapa 1 y 1.071 horas-H100 para la etapa 2.

## Capacidades

- Clasificación tabular con hasta 160 clases, incluyendo problemas binarios y multiclase.
- Regresión tabular con salida distribucional (999 cuantiles, 5.000 buckets).
- Aprendizaje en contexto sin ajuste fino: un único forward pass sobre la tabla de entrenamiento y otro sobre la de test.
- Manejo de valores ausentes mediante indicadores y normalización por columna.
- Manejo de variables categóricas de alta cardinalidad (one-hot hasta 20 categorías; columna de log-conteo para categorías más frecuentes).
- Manejo de tablas anchas (más de 768 columnas) mediante reparto equilibrado de columnas entre miembros del ensemble.
- Ensemble de inferencia de 8 miembros con barajado de características y clases, columna identificadora de fila y cuatro transformaciones numéricas (valores originales, Yeo-Johnson, robust scaling, rank-Gauss).
- Independencia entre filas de test: la predicción de una fila de test no depende de las demás filas de test.
- No dispone de tool calling, capacidades de agente, visión, audio ni generación de texto: es un modelo exclusivamente tabular.

## Casos de uso

- Predicción de riesgo crediticio: se pasa al modelo la tabla histórica de solicitudes con su etiqueta de impago y la tabla de nuevas solicitudes; el modelo devuelve la probabilidad de impago en un único forward pass, aprovechando el soporte de hasta 1.000.000 de filas de entrenamiento y valores ausentes.
- Scoring de churn en SaaS: con un histórico de clientes y su estado de baja, se puntúan cohortes nuevas sin reentrenar; la salida distribucional de regresión permite estimar también el tiempo hasta la baja mediante cuantiles.
- Detección de fraude transaccional: clasificación binaria sobre tablas con muchas características (hasta 6.000) y categorías de alta cardinalidad (comercio, país, dispositivo), usando el reparto de columnas del ensemble para tablas anchas.
- Predicción de demanda y precios: regresión sobre series agregadas por producto y periodo, usando los cuantiles para construir intervalos de predicción y el ensemble para estabilizar la varianza.
- Triaje clínico sobre datos tabulares: clasificación multiclase de pacientes a partir de analíticas y variables demográficas, con manejo nativo de valores ausentes frecuentes en registros médicos.
- Selección de candidatos en RR. HH.: clasificación de probabilidad de contratación o de permanencia a partir de tablas de expedientes, sin necesidad de entrenar un modelo específico por proceso.
- Benchmarking interno de pipelines de ML: uso como baseline fundacional tabular para comparar contra modelos entrenados por tarea, aprovechando que `fit` ejecuta las filas de entrenamiento una sola vez y `predict` solo las de test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe límites de evaluación (160 clases, 1.000.000 de filas, 6.000 características) y detalles de entrenamiento, pero no incluye tablas de métricas (AUC, accuracy, RMSE) frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 221,5 millones de parámetros, los pesos en bf16 ocupan aproximadamente 0,44 GB, a los que hay que sumar activaciones y el estado del ensemble de 8 miembros.
- GPU recomendadas: el entrenamiento usó H100 (32 GPU en la etapa 1 y 32 en la etapa 2). Para inferencia no se especifican modelos concretos.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo; el tamaño de pesos es reducido, pero el consumo de memoria de las etapas de atención sobre tablas largas no está documentado.
- Opciones de despliegue: la librería `tabsil` (versión 0.1.1 o posterior) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput: no disponibles. La model card indica que `fit` recorre las filas de entrenamiento una vez y conserva lo que leen las filas de test, de modo que `predict` solo procesa las filas de test.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (filas / caracteristicas) | Licencia | Disponibilidad |
|---|---|---|---|---|
| TabSil 1.5 | 221.553.734 | 1.000.000 filas / 6.000 características (evaluado); entrenado hasta 10.240 filas / 100 características | Apache 2.0 | Hugging Face (`aiden-jeon/tabsil-1-5`) |
| TabPFN-3.5 | no disponible | 1.000.000 filas / 6.000 características (referencia citada por el autor) | no disponible | no disponible |
| Kumo-Tabular | no disponible | no disponible | no disponible | no disponible |
| TabICLv2 | no disponible | no disponible | no disponible | no disponible |

Los tres modelos comparables se citan en la model card como fuentes de diseño (codificador de celdas, etapas de columna/fila, currículo y prior), pero no se aportan sus parámetros, licencias ni métricas, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse solo con tablas sintéticas del prior `graph_scm`, el comportamiento sobre distribuciones reales fuera del prior puede degradarse.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el modelo puede producir predicciones sobreconfiadas en tablas con distribuciones alejadas de las sintéticas de entrenamiento.
- Límite de entrenamiento: aunque la inferencia se evalúa hasta 10.240 filas y 100 características (y se declaran límites de 1.000.000 de filas y 6.000 características), el entrenamiento solo cubrió hasta 10.240 filas y 100 características; el rendimiento más allá de ese régimen no está garantizado.
- Idiomas: no aplica; el modelo no procesa texto.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Producción: el modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado en diciembre de 2026; no hay evidencia de validación externa ni de uso en producción.
- Dependencia de la librería `tabsil` 0.1.1 o posterior y de la configuración de inferencia incluida en `config.json`; cambios en esa configuración alteran los resultados.
- El ensemble de 8 miembros multiplica el coste de inferencia respecto a un único forward pass.

## Enlaces

- Hugging Face: https://huggingface.co/aiden-jeon/tabsil-1-5
- Repositorio de código: https://github.com/Aiden-Jeon/tabsil
- Pesos anteriores (v1 y v1.2): https://huggingface.co/aiden-jeon/tabsil
- Paper del currículo TabICLv2: https://arxiv.org/abs/2602.11139
- Paper adicional citado en los tags: https://arxiv.org/abs/2609.17895
