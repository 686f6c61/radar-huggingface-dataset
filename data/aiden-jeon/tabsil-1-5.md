# aiden-jeon/tabsil-1-5

## Resumen

TabSil 1.5 es un modelo fundacional para datos tabulares desarrollado por Aiden-Jeon. Se trata de un modelo de aprendizaje en contexto (in-context learning) que, dados unos datos de entrenamiento en forma de tabla, predice las filas de test en un único forward pass sin necesidad de pasos de gradiente sobre los datos del usuario. Un mismo conjunto de pesos sirve tanto para clasificación como para regresión tabular, lo que lo convierte en una alternativa práctica a los pipelines clásicos de AutoML en escenarios donde se requiere predicción rápida sobre tablas nuevas.

El modelo combina diseños publicados de TabPFN-3.5, Kumo-Tabular y TabICLv2 (sin reutilizar sus pesos) en una arquitectura denominada `column_row_transformer`, con 221.548.733 parámetros. La inferencia se realiza mediante un ensemble de 8 miembros con transformaciones numéricas y categóricas específicas, y con soporte para tablas de hasta 160 clases, 1.000.000 de filas de entrenamiento y 6.000 características en los límites evaluados.

La relevancia actual de TabSil 1.5 radica en que amplía el entrenamiento respecto a versiones anteriores (500k pasos en la etapa 1 y 40k en la etapa 2, frente a 250k y 10k de v1.2), manteniendo la misma arquitectura e inferencia. Está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | column_row_transformer (etapas de columna/fila + etapa in-context) |
| Parametros totales | 221.548.733 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.000.000 de filas de entrenamiento y 6.000 características; entrenamiento cubrió hasta 10.240 filas y 100 características |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

TabSil 1.5 emplea una arquitectura en tres bloques. El codificador de celdas (inspirado en TabPFN-3.5) normaliza cada característica sobre las filas de entrenamiento, añade un indicador de valores ausentes y agrupa 3 características por token, incorporando características de Fourier aprendidas y rangos ECDF por columna, con anchura 256. A continuación, las etapas de columna y fila (inspiradas en Kumo-Tabular) intercalan 6 pares de bloques: un bloque de columna con 256 puntos inductivos que resume las filas de entrenamiento y un bloque de fila con 4 tokens CLS por fila y 4 cabezas cada uno; las 4 salidas CLS se unen en un vector de fila de 1.024 dimensiones. Finalmente, la etapa in-context (inspirada en TabPFN-3.5) consta de 24 capas con 16 cabezas y anchura 1.024, donde las filas de entrenamiento se atienden entre sí y las filas de test solo atienden a las de entrenamiento.

El entrenamiento sigue el currículo de TabICLv2 en dos etapas: la etapa 1 sobre tablas cortas y la etapa 2 sobre tablas largas, partiendo de los pesos de la etapa 1 con un optimizador nuevo. Ambas etapas usan lotes de 256 tablas, una tarea por paso (alternando tareas), optimizador Muon con momento 0.9 y decaimiento de peso desacoplado de 0.01, calentamiento del 1% seguido de decaimiento coseno, recorte de gradiente de 10, autocast en bf16 con matmuls TF32 y `torch.compile`. Los datos de entrenamiento son exclusivamente tablas sintéticas generadas a partir del prior SCM de grafos de TabICLv2, ampliadas con dos grupos de transformaciones de tabla adaptadas del prior de Kumo-Tabular. La temperatura de atención se implementa con RMSNorm q/k sin ganancia multiplicada por un log-scale aprendido, usando `gated_logscale` en la etapa de fila con puerta de consulta según QASSMax de TabICLv2.

## Capacidades

- Clasificación tabular con hasta 160 clases mediante un decodificador de recuperación multi-clase.
- Regresión tabular mediante predicción de 999 cuantiles entrenados con pérdida pinball, convertidos en una distribución sobre 5.000 buckets.
- Aprendizaje en contexto: predicción en un único forward pass sin pasos de gradiente sobre los datos del usuario.
- Manejo de valores ausentes mediante indicadores de celda.
- Transformaciones numéricas automáticas por miembro del ensemble: valores originales, Yeo-Johnson, escalado robusto (mediana y rango intercuartílico) y rank-Gauss.
- Codificación automática de variables categóricas: one-hot para hasta 20 categorías y columna adicional de log(1 + recuento) para categorías más frecuentes.
- Soporte de tablas anchas: reparto balanceado de columnas entre miembros cuando hay más de 768 columnas.
- Soporte de tablas grandes: subconjuntos de filas por miembro para tablas de más de 50.000 filas (regresión) o 200.000 (clasificación).
- Ensemble de 8 miembros con mezcla de transformaciones y temperatura de softmax de 1.0 en clasificación.

## Casos de uso

- Predicción rápida sobre tablas nuevas en producción: el modelo permite obtener predicciones en un único forward pass sin reentrenar, lo que encaja en pipelines donde llegan tablas nuevas con frecuencia y no se puede esperar a un ciclo completo de entrenamiento.
- Clasificación de riesgo en entornos financieros: con soporte para hasta 160 clases y 1.000.000 de filas de entrenamiento, se puede usar para segmentar clientes o evaluar riesgo crediticio a partir de tablas históricas.
- Regresión con incertidumbre: la predicción de 999 cuantiles permite obtener intervalos de predicción además del valor puntual, útil en previsión de demanda o estimación de precios.
- AutoML ligero y prototipado: sustituye pipelines de selección de modelo y ajuste de hiperparámetros en fases exploratorias, ya que un mismo conjunto de pesos resuelve clasificación y regresión sin ajuste.
- Análisis de datos clínicos o científicos: el manejo nativo de valores ausentes y de variables categóricas de alta cardinalidad facilita su aplicación sobre tablas con datos incompletos.
- Evaluación comparativa de modelos tabulares: al ser un modelo fundacional con límites de evaluación publicados (160 clases, 1.000.000 de filas, 6.000 características), sirve como referencia en benchmarks internos frente a modelos entrenados específicamente.
- Integración en entornos con tablas anchas: el reparto balanceado de columnas entre miembros permite procesar tablas de más de 768 columnas sin descartar información.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 1,8 GB, lo que da una referencia del espacio en disco de los pesos en safetensors.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la librería asociada es `tabsil` (paquete Python), con código en el repositorio de GitHub del autor.
- Latencia y throughput: no disponible. La model card indica que `fit` ejecuta las filas de entrenamiento una vez y conserva lo que leen las filas de test, de modo que `predict` solo procesa las filas de test.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabSil 1.5 | 221.548.733 | hasta 1.000.000 filas y 6.000 caracteristicas (evaluado); entrenado hasta 10.240 filas y 100 caracteristicas | Clasificacion y regresion tabular | apache-2.0 | Hugging Face |
| TabPFN-3.5 | no disponible | no disponible | Clasificacion y regresion tabular | no disponible | referenciado como diseño base |
| Kumo-Tabular | no disponible | no disponible | Clasificacion y regresion tabular | no disponible | referenciado como diseño base |
| TabICLv2 | no disponible | no disponible | Clasificacion y regresion tabular | no disponible | referenciado como currículo de entrenamiento |

Los datos de los modelos comparables no están disponibles en la información proporcionada; solo se citan como diseños de referencia en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero al ser un modelo predictivo puede producir predicciones erróneas o sobreconfiadas en tablas fuera de la distribución de entrenamiento.
- Limitación de contexto: el entrenamiento cubrió hasta 10.240 filas y 100 características, aunque la evaluación se realizó con límites mayores (1.000.000 de filas y 6.000 características); el rendimiento fuera del rango de entrenamiento puede degradarse.
- Limitación de idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los diseños de referencia citados (TabPFN-3.5, Kumo-Tabular, TabICLv2) si se redistribuyen derivados.
- Caveat de producción: los números de la model card se midieron con tabsil 0.2.2, antes del cambio de tamaño por defecto para tablas grandes; los resultados de TabArena no cambian, pero los de BeyondArena sí, y el resto de benchmarks no se volvieron a ejecutar.
- Dependencia de la librería `tabsil`: la configuración de inferencia (número de miembros, tipos, límite de columnas, recuentos de categorías y temperatura) se distribuye en `config.json`, y los tamaños para tablas grandes están en el paquete, no en el archivo de configuración.

## Enlaces

- Hugging Face: https://huggingface.co/aiden-jeon/tabsil-1-5
- Repositorio de código: https://github.com/Aiden-Jeon/tabsil
- Pesos anteriores (v1 y v1.2): https://huggingface.co/aiden-jeon/tabsil
- Paper TabICLv2: https://arxiv.org/abs/2602.11139
- Paper referenciado: https://arxiv.org/abs/2611.23001
- Paper referenciado: https://arxiv.org/abs/2609.17895
