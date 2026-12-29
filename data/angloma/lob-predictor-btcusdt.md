# Angloma/lob-predictor-btcusdt

## Resumen

El modelo `Angloma/lob-predictor-btcusdt` es un clasificador tabular basado en LightGBM (Gradient Boosting Decision Tree) publicado por el autor Angloma en Hugging Face. Su objetivo es predecir la dirección futura del precio del par BTCUSDT en un horizonte de 50 snapshots (aproximadamente 5 segundos a una frecuencia de captura de 100 ms) a partir de 26 características de microestructura extraídas del libro de órdenes (order book) de Binance Spot con 20 niveles bid/ask. La salida es una clasificación multiclase con tres etiquetas: `0 = DOWN`, `1 = NEUTRAL`, `2 = UP`.

El modelo no es una red neuronal ni un transformer: es un árbol de decisión potenciado por gradiente pensado para datos tabulares, con un pipeline MLOps completo demostrado en el repositorio GitHub del autor (`BTC-ANALYSIS-IA`). Su relevancia actual es académica y metodológica: sirve para estudiar el poder predictivo de la microestructura del libro de órdenes y para ilustrar un pipeline de ingeniería de características, etiquetado adaptativo, normalización z-score deslizante y evaluación temporal.

El propio autor advierte de forma explícita en la model card que se trata de un modelo académico y que no es explotable para trading: sus métricas de log-loss (1,226) y Brier (0,730) son peores que las de una referencia uniforme (1,099 y 0,667), lo que indica que las probabilidades están mal calibradas aunque el accuracy (0,414) supere ligeramente al azar (0,333).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGBM (GBDT), clasificación multiclase |
| Parametros totales | no disponible (modelo de árboles, no se reporta recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 26 características; ventana de normalización z-score de 5000 con mínimo 500 observaciones) |
| Tipos de cuantizacion | no disponible (modelo de árboles en texto/JSON, no se aplica cuantización de pesos) |
| Idiomas soportados | francés (metadata del repo); el modelo no procesa texto, es tabular |
| Licencia | MIT |
| Formato de pesos | `lgbm_model.txt` (modelo) y `lgbm_model.json` (metadatos) |

## Arquitectura y entrenamiento

El modelo es un LightGBM de clasificación multiclase con tres clases (`DOWN`, `NEUTRAL`, `UP`) y un horizonte de predicción de 50 snapshots (en torno a 5 segundos a 100 ms por snapshot). La entrada consiste en 26 características de microestructura normalizadas mediante z-score deslizante (ventana de 5000, mínimo 500 observaciones): 3 de precio (spread, spread relativo, desviación del microprice), 6 de desequilibrio del libro (OBI en niveles 1, 3, 5, 10, 20 y OBI ponderado), 6 de flujo (OFI en niveles 1 a 5 y OFI total), 4 de profundidad (bid, ask, total y presión del libro), 2 de VWAP (bid y ask), 4 de rendimientos logarítmicos (a 1, 5, 10 y 50 snapshots) y 1 de volatilidad deslizante del spread.

Los datos provienen del libro de órdenes de BTCUSDT Spot en Binance, capturado por flujo WebSocket a 100 ms con 20 niveles bid/ask. El conjunto de evaluación consta de 75.404 filas de entrenamiento y 18.851 filas de test. El etiquetado emplea un umbral adaptativo con objetivo de aproximadamente un 40 % de clase `NEUTRAL`, y la normalización se aplica con z-score deslizante. No se documenta la fecha de recogida de los datos ni el número de tokens o muestras equivalentes. Las características de mayor ganancia son `return_50` (10,1 %), `spread` (9,4 %), `vwap_bid` (8,8 %), `relative_spread` (8,4 %) y `spread_volatility` (7,7 %).

## Capacidades

- Clasificación tabular multiclase de la dirección futura del precio de BTCUSDT en tres clases: `DOWN`, `NEUTRAL` y `UP`.
- Predicción a horizonte de 50 snapshots (aproximadamente 5 segundos a 100 ms).
- Extracción de características de microestructura del libro de órdenes: spread, OBI, OFI, profundidad, VWAP, rendimientos logarítmicos y volatilidad del spread.
- Normalización z-score deslizante integrada en el pipeline de preprocesado.
- Modelo distribuido en dos archivos (`lgbm_model.txt` y `lgbm_model.json`) con código de inferencia en el repositorio GitHub del autor.
- No soporta tool calling, ni function calling, ni razonamiento multi-paso, ni capacidades de visión, audio o agentes.
- No es un modelo de lenguaje: no mantiene conversaciones ni procesa texto libre; su idioma en metadata es francés pero la tarea es puramente numérica.

## Casos de uso

- Investigación académica sobre microestructura de mercados: el modelo permite medir cuantitativamente el poder predictivo del libro de órdenes de BTCUSDT a corto plazo mediante métricas de clasificación (log-loss, Brier, F1 macro) sobre validación temporal.
- Diseño de pipelines MLOps educativos: sirve como ejemplo completo de captura por WebSocket, ingeniería de características, etiquetado adaptativo, normalización y entrenamiento con LightGBM, útil para formar a desarrolladores en despliegues tabulares.
- Estudio de calibración probabilística: la discrepancia entre accuracy (0,414) y probabilidades mal calibradas (log-loss 1,226 frente a 1,099 de referencia uniforme) lo convierte en un caso didáctico para técnicas de calibración (Platt scaling, isotonic regression).
- Análisis de importancia de características: los valores de ganancia reportados (`return_50`, `spread`, `vwap_bid`, `relative_spread`, `spread_volatility`) permiten estudiar qué señales de microestructura aportan más información en un horizonte de 5 segundos.
- Referencia base (baseline) para modelos más complejos: puede usarse como punto de partida para comparar transformadores o modelos recurrentes aplicados a series de libros de órdenes.
- Experimentación con evaluación temporal sin mezcla: el esquema de fold único con validación temporal documentado sirve como plantilla para experimentos de predicción financiera evitando fugas de información.

## Benchmarks y rendimiento

Evaluación sobre validación temporal sin mezcla, en un único fold. Datos tomados de la model card:

| Metrica | Modelo | Referencia uniforme (1/3) | Lectura |
|---|---:|---:|---|
| Log-loss (menor es mejor) | 1,226 | 1,099 | peor |
| Brier (menor es mejor) | 0,730 | 0,667 | peor |
| Accuracy | 0,414 | 0,333 | mejor |
| F1 macro | 0,410 | ~0,333 | mejor |

F1 por clase: `DOWN` 0,456, `NEUTRAL` 0,310, `UP` 0,463. El modelo clasifica ligeramente mejor que el azar, pero sus probabilidades están mal calibradas; la "confianza" mostrada no debe interpretarse como probabilidad de éxito.

## Requisitos de hardware

- Inferencia en CPU: al ser un modelo LightGBM con archivos `lgbm_model.txt` y `lgbm_model.json`, no requiere GPU; funciona en CPU con memoria mínima (el tamaño de los archivos no se reporta).
- VRAM estimada: no aplica (modelo de árboles sin pesos tensoriales).
- GPU recomendadas: no aplica; cualquier CPU es suficiente para la inferencia.
- Cabe en GPU consumer: sí, aunque no es necesario usar GPU.
- Opciones de despliegue: la librería `lightgbm` nativa y el código de inferencia del repositorio GitHub del autor (`src.models.inference.load_model` y `predict`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no son aplicables a modelos GBDT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han documentado en la información disponible modelos comparables de la misma categoría (clasificadores tabulares de microestructura de libros de órdenes de BTCUSDT con LightGBM). Como referencia genérica, cualquier clasificador tabular de GBDT (LightGBM, XGBoost, CatBoost) sobre las mismas características sería la alternativa natural, pero no se dispone de datos de rendimiento de terceros en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Angloma/lob-predictor-btcusdt | no disponible (GBDT) | no aplica (tabular) | log-loss 1,226; accuracy 0,414 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es académico y no explotable para trading; sus probabilidades son menos fiables que probabilidades uniformes (log-loss 1,226 frente a 1,099 de referencia).
- Un solo fold de validación temporal: la estabilidad de los resultados a lo largo del tiempo no está medida.
- El early stopping utiliza el fold de test: las métricas son probablemente optimistas.
- El umbral de etiquetado se calibró sobre todo el conjunto de datos: existe una fuga de información ligera.
- El modelo guardado fue reentrenado sobre todos los datos sin early stopping: no es idéntico al modelo evaluado.
- No se modelan comisiones, latencia ni slippage.
- Sensible a cambios de régimen de mercado (drift).
- No documentado: período de recogida de los datos.
- El idioma de la metadata es francés, pero el modelo no procesa texto; la limitación de idioma no aplica en la práctica.
- La licencia MIT permite uso comercial, pero las advertencias del autor sobre la fiabilidad desaconsejan cualquier uso en producción financiera.
- Riesgo de alucinación: no aplica en sentido estricto por ser un modelo tabular, pero sí existe riesgo de sobreconfianza en las probabilidades mal calibradas.

## Enlaces

- Hugging Face: https://huggingface.co/Angloma/lob-predictor-btcusdt
- Repositorio GitHub del proyecto: https://github.com/mihaelnas/BTC-ANALYSIS-IA
