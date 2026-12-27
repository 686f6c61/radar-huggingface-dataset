# 36Dunes/nhl-win-probability

## Resumen
`36Dunes/nhl-win-probability` (logit-v2) es un modelo de clasificación tabular publicado por el autor 36Dunes que estima la probabilidad de que el equipo local gane un partido de la NHL, incluyendo prórroga y tanda de penaltis. No es una red neuronal ni un modelo de lenguaje: se trata de una regresión logística regularizada implementada como pipeline de scikit-learn y serializada en un fichero `joblib`. Se reentrena cada mañana; la versión publicada está ajustada con 17.661 partidos hasta el 22 de diciembre de 2026.

Su relevancia radica en ser un artefacto reproducible y transparente de analítica deportiva, con un backtest walk-forward documentado desde la temporada 2017-18 sobre unos 12.200 partidos (log loss 0.6644 y exactitud del 59,2%). Incorpora 19 características, entre ellas diferencias de Elo, descanso, back-to-back, indicadores de xG, goles y victorias en ventanas de 10 y 40 partidos, y una diferencia de alineación esperada (`roster_diff`). El repositorio no incluye pesos de red, ni tokenizador, ni ventana de contexto: es un estimador tabular de probabilidad binaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística regularizada (pipeline de scikit-learn, clasificación tabular binaria) |
| Parametros totales | No disponible (el número de coeficientes es igual al de características tras preprocesado en el pipeline; el autor no reporta la cifra) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica: modelo tabular, recibe una fila de 19 características) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Fichero `model.joblib` (pickle con un diccionario que contiene `model`, `features`, `version`, `trained_through` y `n_train`); biblioteca scikit-learn |
| Fecha de ajuste | Hasta 2026-12-22 (17.661 partidos) |
| Pipeline HF | tabular-classification |
| Dataset de entrenamiento | jjerlee/nhl-analytics |
| Tamaño del repositorio | 0.0 GB (indicado en Hugging Face) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
El modelo es una regresión logística regularizada encapsulada en un pipeline de scikit-learn, orientada a predecir la probabilidad de victoria del equipo local en un partido de la NHL. La salida es una probabilidad en el intervalo [0, 1] sobre la variable binaria "gana el local", considerando también los resultados de prórroga y tanda de penaltis. El proceso de reentrenamiento es incremental y programado: el autor indica que el fichero se reajusta cada mañana, y la versión publicada se entrenó con 17.661 partidos hasta el 22 de diciembre de 2026.

Las 19 características de entrada son `elo_diff`, `rest_diff`, `home_b2b`, `away_b2b`, `playoff`, `season_progress`, `gd_10_diff`, `xgd_10_diff`, `xg_share_10_diff`, `hd_share_10_diff`, `gsax_10_diff`, `win_10_diff`, `gd_40_diff`, `xgd_40_diff`, `xg_share_40_diff`, `hd_share_40_diff`, `gsax_40_diff`, `win_40_diff` y `roster_diff`. La especificación completa de su cálculo está en `nhlpred/features.py` del repositorio de código. El autor advierte de que `roster_diff` requiere la alineación esperada de cada equipo, por lo que el modelo no puede usarse únicamente con estadísticas agregadas de equipo. No se documenta el uso de refuerzo con feedback humano, DPO ni técnicas de RL; tampoco se detalla el esquema de regularización, los hiperparámetros concretos ni la composición exacta del conjunto de entrenamiento más allá del número total de partidos.

## Capacidades
- Clasificación tabular binaria: devuelve la probabilidad de victoria del equipo local a partir de 19 variables numéricas y binarias.
- Cálculo de un diferencial de Elo entre local y visitante y su incorporación directa al modelo.
- Modelado del efecto del descanso y de partidos en días consecutivos (back-to-back) por ambos equipos.
- Indicador de partido de playoff y de progreso de la temporada (`season_progress`).
- Uso de métricas avanzadas de rendimiento en ventanas de 10 y 40 partidos: diferencia de goles, xG, cuota de xG, cuota de tiros de alta peligrosidad, GSAx y victorias.
- Uso de una diferencia de alineación esperada (`roster_diff`), que exige disponer de las alineaciones probables.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, visión ni audio.
- No tiene capacidades multilingües declaradas, al no ser un modelo de lenguaje.

## Casos de uso
- Evaluación de apuestas o mercados de predicción: el modelo produce una probabilidad implícita que puede compararse con la cuota del mercado; el autor reporta que, en partidos con línea de apuestas prepartido, el mercado obtiene 0.6687 de log loss frente a 0.6722 del modelo, lo que permite detectar discrepancias antes de decidir.
- Analítica interna de un equipo o medio deportivo: estimar la probabilidad de victoria local partido a partido a partir de datos de xG, descanso y Elo para alimentar paneles o informes previos.
- Backtesting de estrategias de trading deportivo: el repositorio documenta un backtest walk-forward desde 2017-18 con unos 12.200 partidos, útil como referencia reproducible para validar reglas de apuesta.
- Sistemas de seguimiento en directo prepartido: al reentrenarse cada mañana, el modelo puede regenerar predicciones diarias para la cartelera del día con un coste computacional muy bajo.
- Investigación académica sobre eficiencia de mercados deportivos: la calibración reportada (log loss 0.6644, exactitud 59,2%) permite contrastar hipótesis sobre la incorporación de información en las cuotas.
- Integración en pipelines de datos deportivos: al ser un `joblib` de scikit-learn, se puede cargar en Python y exponer como servicio HTTP para alimentar aplicaciones de aficionados o medios.
- Docencia sobre modelos de clasificación tabular y validación temporal: es un ejemplo compacto de pipeline de scikit-learn con backtest walk-forward y 19 variables explicativas.

## Benchmarks y rendimiento
El autor solo publica métricas del backtest walk-forward desde la temporada 2017-18 (unos 12.200 partidos):

| Metrica | Modelo (logit-v2) | Mercado (partidos con línea prepartido) |
|---|---|---|
| Log loss | 0,6644 | 0,6687 |
| Log loss en partidos con línea | 0,6722 | 0,6687 |
| Exactitud | 59,2 % | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), al no tratarse de un modelo de lenguaje.

## Requisitos de hardware
- VRAM: no requiere GPU; el modelo es un pipeline de regresión logística sobre 19 características y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU sirve para inferencia en lote o en tiempo real.
- ¿Cabe en GPU de consumo? No aplica: no necesita GPU.
- Opciones de despliegue: carga directa con `joblib.load` desde scikit-learn en Python; exposición mediante FastAPI o Flask; integración en pipelines de datos; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que son entornos para modelos de lenguaje.
- Latencia y throughput: no publicados por el autor; por la naturaleza del modelo (pipeline lineal sobre 19 variables), la inferencia por fila es del orden de microsegundos a milisegundos en CPU.
- Almacenamiento: el repositorio ocupa 0.0 GB según Hugging Face, lo que refleja el reducido tamaño del `joblib`.

## Comparativa con modelos similares

| Modelo | Tipo | Caracteristicas de entrada | Backtest publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 36Dunes/nhl-win-probability (logit-v2) | Regresión logística (scikit-learn) | 19 variables (Elo, descanso, xG, alineación) | Log loss 0,6644 y exactitud 59,2 % en unos 12.200 partidos | MIT | Hugging Face y GitHub |
| Modelo de mercado (moneyline implícita) | Precio de mercado | No aplica | Log loss 0,6687 en partidos con línea | No aplica | Cuotas públicas de casas de apuestas |
| Otros modelos de probabilidad NHL | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado otros modelos públicos comparables en la información proporcionada; la única referencia de comparación es la línea de apuestas prepartido empleada por el propio autor.

## Limitaciones y advertencias
- `roster_diff` depende de la alineación esperada de cada equipo; el modelo no puede aplicarse solo con estadísticas agregadas, lo que limita su reutilización fuera de un pipeline que obtenga alineaciones probables.
- El fichero `model.joblib` es un pickle: solo debe cargarse si se confía en el repositorio, por el riesgo de ejecución de código arbitrario al deserializarlo.
- La exactitud reportada (59,2 %) y el log loss (0,6644) indican una capacidad predictiva modesta; el modelo no supera al mercado en los partidos con línea prepartido (0,6722 frente a 0,6687).
- El backtest es walk-forward desde 2017-18, pero no se documentan intervalos de confianza ni análisis de calibración por segmentos (por ejemplo, playoffs o back-to-backs), lo que limita la evaluación del riesgo.
- El autor no publica sesgos conocidos ni análisis de deriva; el reentrenamiento diario ayuda a mitigar la deriva, pero no hay información sobre monitorización.
- Licencia MIT: permite uso comercial y modificación con atribución y sin garantía; no hay restricciones adicionales declaradas.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural. Cualquier caso de uso debe plantearse como clasificación tabular.
- Los idiomas soportados figuran como no disponibles, coherentemente con la ausencia de capacidades lingüísticas.

## Enlaces
- Hugging Face: https://huggingface.co/36Dunes/nhl-win-probability
- Predicciones en vivo y registro de resultados: https://nhl.36dunes.com
- Código fuente: https://github.com/seacoastcreates/nhl-predictor
- Dataset de entrenamiento: https://huggingface.co/datasets/jjerlee/nhl-analytics
