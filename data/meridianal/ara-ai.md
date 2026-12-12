# meridianal/ARA.AI

## Resumen

Ara.AI v8 es un modelo de ranking bursátil cross-seccional desarrollado por meridianal (MeridianAlgo), publicado en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: es un conjunto de tres `HistGradientBoostingRegressor` de scikit-learn, promediados, que predicen el retorno del día siguiente de cada acción **relativo a la media del universo** ese mismo día, no el retorno absoluto. La salida es una puntuación de ranking pensada para construir carteras dollar-neutral long/short (largos en las mejores puntuaciones, cortos en las peores).

El modelo opera sobre un universo de 99 símbolos de gran capitalización, con una mediana de 70 nombres negociables por día, y utiliza aproximadamente 40 características diarias invariantes de escala por par (símbolo, fecha): retornos multi-horizonte, volatilidad realizada, shocks normalizados por volatilidad, distancias a medias móviles, estructura intradía, ATR, RSI de Wilder, z-scores de volumen, distancias a máximos de 52 semanas y variables de calendario. Ocho de ellas se incluyen además como percentiles cross-seccionales dentro del día.

La relevancia actual del modelo es metodológica: el autor documenta de forma explícita y poco habitual las métricas de validación walk-forward, reconoce que la ventaja medida es pequeña (IC de rango medio +0,0208, Sharpe long/short pre-coste de +1,24) y advierte que no sobreviviría a los costes de transacción en una cartera de cinco nombres por lado. La versión v7, basada en transformers y congelada, se conserva solo por reproducibilidad y el propio autor confirma que no tenía ventaja predictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles (`HistGradientBoostingRegressor` × 3 semillas, promediadas); 400 iteraciones, 15 hojas, lr 0,03, L2 1,0, `max_features` 0,7, sin early stopping |
| Parametros totales | No disponible (modelo de árboles; no aplica recuento de parámetros en el sentido de redes neuronales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; entrada fija de ~40 características diarias por símbolo y fecha) |
| Tipos de cuantizacion | No disponible; el ONNX se ejecuta en fp16 sobre NPU Hexagon |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `joblib` (pickle de sklearn) y `onnx` (grafo de tensores densos para NPU/ONNX Runtime); los checkpoints v7 son `.pt` (PyTorch) |

## Arquitectura y entrenamiento

El modelo v8 es un ensemble de tres regresores de gradient boosting sobre árboles histogramados, entrenados con semillas distintas y promediados en inferencia. Cada árbol tiene 15 nodos hoja, 400 iteraciones, tasa de aprendizaje 0,03, regularización L2 de 1,0 y `max_features` de 0,7, sin parada temprana. La entrada son ~40 características diarias invariantes de escala por (símbolo, fecha) —retornos multi-horizonte, volatilidad realizada, shocks normalizados por volatilidad, distancias a SMA, rango intradía y estructura de gaps, ATR, RSI de Wilder, z-scores de volumen, distancias a 52 semanas y calendario—, de las cuales 8 se añaden como percentiles cross-seccionales dentro del día. El autor elimina deliberadamente cualquier nivel de precio o volumen porque codifican la identidad del símbolo en lugar de señal.

El objetivo de entrenamiento es el retorno futuro cross-seccionalmente demeaneado (restada la media del universo del día) y winsorizado a 4 desviaciones típicas diarias. La validación es walk-forward con ventana expansiva, 4 pliegues entre el 2 de junio de 2025 y el 2 de diciembre de 2026, reentrenando desde cero antes de cada pliegue con un embargo de 1 día entre entrenamiento y test, sobre 98 símbolos, mediana de 70 nombres por día y 379 días de test. El ONNX exporta los mismos árboles como cinco operaciones tensoriales densas (Gather, Less, MatMul, Equal, MatMul) sobre índices de bins, con tamaño de lote fijo de 512 filas y metadatos autocontenidos (orden de características, bordes de bins y escala de salida).

## Capacidades

- Predicción de ranking cross-seccional de retornos a un día para acciones, relativa a la media del universo.
- Generación de puntuaciones para construir carteras dollar-neutral long/short.
- Inferencia en CPU vía sklearn/joblib y en NPU Snapdragon vía ONNX Runtime (Hexagon, fp16).
- Exportación ONNX autocontenida con metadatos de características y bins.
- Ejecución en lote fijo de 512 filas en la ruta ONNX (requiere padding de entradas menores).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No procesa texto, visión ni audio.

## Casos de uso

- Investigación cuantitativa de señales: usar el modelo como referencia reproducible de un ranking cross-seccional con validación walk-forward documentada, útil para comparar nuevas señales contra una línea base honesta.
- Prototipado de carteras long/short: puntuar la última sesión y seleccionar los 5 mejores y 5 peores nombres para simular un libro dollar-neutral antes de añadir costes.
- Despliegue en hardware de bajo consumo: ejecutar el ONNX en una NPU Snapdragon X Elite (unos 8 ms por llamada) para generar rankings diarios en un portátil ARM64 sin GPU.
- Monitorización de CI de modelos financieros: el repositorio re-mide el IC en cada ejecución diaria y no publica resultados cuando el IC es negativo, lo que sirve como ejemplo de gating de calidad en pipelines.
- Evaluación de infraestructura de inferencia: comparar la ruta joblib (CPU) con la ruta ONNX (NPU) verificando equivalencia (error máximo 5e-9 en CI, 7e-6 en fp16) para validar exportaciones.
- Docencia y auditoría de metodología: estudiar el diseño de features invariantes de escala, el demeaneado cross-seccional y el embargo de 1 día como caso práctico de construcción de señales sin fuga de información.
- No es adecuado para trading automatizado en producción con capital real sin modelar costes, slippage, préstamo de acciones y capacidad.

## Benchmarks y rendimiento

Validación walk-forward con ventana expansiva, 4 pliegues (2025-06-02 a 2026-12-02), 98 símbolos, mediana de 70 nombres por día, 379 días de test, reentrenamiento desde cero por pliegue con embargo de 1 día.

| Metrica | Valor | Referencia |
|---|---|---|
| IC de rango medio diario | +0,0208 | 0,0 = sin habilidad |
| t-estadístico del IC | +2,51 | > 2 es el umbral de significación |
| Tasa de acierto del IC | 57,0% de los días | 50% = sin habilidad |
| Spread long/short top-5 vs bottom-5 | +16,3 bp/día | — |
| Sharpe long/short anualizado, pre-coste | +1,24 | — |
| Línea base de reversión a 1 día | IC +0,0087, −1,8 bp/día | v8 la supera |
| Precisión direccional sobre residual | 50,98% | 50% = sin habilidad |

El IC es positivo en los cuatro pliegues (+0,016 a +0,033), pero ningún pliegue es significativo por sí solo (t de 0,98 a 1,83); el t agrupado es el que supera el umbral. El spread long/short oscila entre −3 y +30 bp/día entre pliegues y es pre-coste.

Comparación con v7 (entrenado con datos anteriores a 2025-06-01 y evaluado en el año siguiente):

| Modelo v7 | Precision direccional | Baseline siempre-arriba | MAE de retorno | MAE de predicción cero |
|---|---|---|---|---|
| Acciones | 50,23% | 51,44% | 0,0127 | 0,0127 |
| Forex (embargo 1 día) | 48,68% | 52,02% | 0,0031 | 0,0030 |

v7 no tenía ventaja y su magnitud de predicción quedaba exactamente en el suelo de predicción cero. Cualquier cifra superior en documentación antigua procedía de un checkpoint de CI que había entrenado a través de su propia ventana de evaluación.

## Requisitos de hardware

- VRAM: no aplica; el modelo es de árboles y no requiere GPU para inferencia estándar.
- CPU: suficiente para la ruta joblib/sklearn; el repositorio de 49 GB incluye datos y checkpoints, pero el modelo en sí es ligero.
- NPU: Snapdragon X Elite con Hexagon, en fp16, con unos 8 ms por llamada y ranking idéntico a sklearn (Spearman 1,0000000, error máximo 7e-6).
- GPU: no necesaria; no hay ruta CUDA documentada.
- Cabe en cualquier portátil consumer; la única dependencia de hardware específica es la NPU para la ruta ONNX acelerada.
- Despliegue: scikit-learn + joblib en CPU, ONNX Runtime en CPU o NPU; requiere Python nativo ARM64 para la ruta NPU (`requirements-npu.txt`).
- Lote ONNX fijo de 512 filas; hay que rellenar (padding) entradas menores.
- Throughput y latencia: ~8 ms por llamada en NPU Hexagon; latencia en CPU no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ara.AI v8 | Gradient boosting cross-seccional | No aplica | No aplica | IC +0,0208, Sharpe pre-coste +1,24 | MIT | Hugging Face + GitHub |
| Ara.AI v7 (congelado) | Transformer | No disponible | No disponible | Sin ventaja (50,23% direccional vs 51,44% baseline) | MIT | Hugging Face |
| Alternativas de ranking financiero open source | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo acciones: 22 pares de divisas son una sección transversal demasiado fina para rankear, y las barras diarias de FX filtran información del día siguiente a través del high/low del día t.
- Universo de 99 nombres: mediana de 70 nombres negociables al día y 5 por lado implican pocas apuestas independientes, por lo que el P&L long/short es mucho más ruidoso que el IC de rango.
- Solo cierre a cierre diario: sin intradía ni horizontes multi-día.
- Pre-coste: no modela costes de transacción, slippage, coste de préstamo ni capacidad; el propio autor indica que no sobreviviría a la rotación diaria en una cartera de cinco nombres por lado con comisiones minoristas.
- Supervivencia: la lista de símbolos son los grandes valores actuales; los nombres retirados de cotización están ausentes del histórico.
- Ningún pliegue individual es estadísticamente significativo; solo el t agrupado supera el umbral.
- El modelo no predice la dirección del mercado y no debe compararse con un baseline siempre-arriba.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de sobreajuste y de interpretar erróneamente la escala de las puntuaciones (un score de +0,004 significa "batir la media del universo unos 40 bp mañana", no "subir un 0,4%").
- Licencia MIT permite uso comercial, pero el autor desaconseja explícitamente tratar el modelo como un sistema de trading.
- La ruta ONNX exige lote fijo de 512 filas y padding; la ruta NPU requiere Python nativo ARM64.
- El repositorio pesa 49 GB, lo que puede complicar su descarga y almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/meridianal/ARA.AI
- Repositorio GitHub: https://github.com/MeridianAlgo/AraAI
- Notas de diseño v8: https://github.com/MeridianAlgo/AraAI/blob/main/docs/ARA_V8.md
- Documentación NPU: https://github.com/MeridianAlgo/AraAI/blob/main/docs/NPU.md
