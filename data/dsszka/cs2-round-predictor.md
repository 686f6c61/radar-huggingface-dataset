# dsszka/cs2-round-predictor

## Resumen

`dsszka/cs2-round-predictor` es un modelo tabular de clasificación binaria basado en XGBoost que estima la probabilidad de que el bando CT (Counter-Terrorist) gane una ronda en partidas profesionales de Counter-Strike 2. El autor, identificado en Hugging Face como `dsszka`, lo plantea como una herramienta para cuantificar el peso real de la economía (valor de equipamiento y dinero restante tras la fase de compra) en el resultado de una ronda.

El modelo no es un LLM ni una red neuronal profunda: se trata de un gradient boosting sobre features tabulares derivadas de la economía de ambos equipos en el instante de congelación (*freeze end*), es decir, cuando las compras ya han terminado pero aún no ha habido daño ni bajas. El entrenamiento usa 41.752 rondas procedentes de 1.977 mapas profesionales de 860 series y 70 eventos disputados entre marzo y abril de 2026 sobre un mismo parche.

Su relevancia es acotada pero clara dentro del análisis de esports: sirve como referencia reproducible y bien documentada metodológicamente (separación por `match_id`, control de fuga de datos, calibración, baselines explícitos) para estudiar la relación entre economía y probabilidad de victoria, y como componente de herramientas de análisis o predicción en directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosted decision trees), profundidad máxima 3 |
| Parametros totales | no disponible (árboles de decisión; no se reporta número de árboles ni de nodos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, una fila por ronda) |
| Tipos de cuantizacion | no disponible (no aplica a modelos de árboles) |
| Idiomas soportados | no disponible (no procesa texto libre; features numéricas) |
| Licencia | no disponible en la model card (los datasets de origen son CC BY 4.0) |
| Formato de pesos | no disponible en la información proporcionada (no se especifica si se publican pesos, JSON o pickle) |

## Arquitectura y entrenamiento

El modelo final es un XGBoost con parada temprana (*early stopping*), profundidad seleccionada sobre el conjunto de validación y sin necesidad de usar todas las features disponibles: la profundidad óptima encontrada es 3. El problema se formula con una fila por ronda y la columna `ct_won` como objetivo binario, evitando la duplicación especular que supondría representar cada ronda con dos filas.

Las features se restringen estrictamente a información conocida en el momento de congelación: número de ronda, valor de equipamiento de CT y T al inicio de la ronda y tras la compra, balance monetario restante de cada equipo, diferencia de equipamiento (`equip_diff`), marcador del mapa sin incluir la ronda actual y ganador de la ronda anterior. Se excluyen explícitamente identidades de equipo y roster (para evitar memorizar qué equipo suele ganar con solo un mes de datos) y todas las columnas posteriores al freeze end (`rounds_played`, `map_winner`, `bomb_plant`, `end_reason`, `round_length`), que constituirían fuga de datos.

El particionado es 70/15/15 por `match_id`, con comprobaciones de integridad y fuga. Los datos provienen del dataset `sneakyzero/cs2-pro-round-economy` (revisión `75c4642627cbb92453ed0736a0a9b6564809e8e8`), construido a su vez sobre `blanchon/opencs2_dataset_demo` (revisión `912a363098feec3f220e41d68634d2f71676c28b`), ambos bajo licencia CC BY 4.0. Se usan los subconjuntos `team_round_economy`, `player_round_economy`, `rounds`, `maps` y `map_qc`. El pipeline incluye un notebook de EDA (`01_eda.ipynb`) que genera la tabla procesada `rounds_model` en formato Parquet.

## Capacidades

- Predicción de probabilidad de victoria del bando CT en una ronda a partir únicamente de features económicas conocidas en el freeze end.
- Clasificación binaria calibrada: el autor reporta curvas de calibración sobre validación y métrica Brier en test.
- Evaluación reproducible con baselines explícitos (constante igual a la tasa de victoria CT en train, 51,5 %, y regla heurística "gana el equipo con más equipamiento").
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: no procesa texto.
- No dispone de modo de razonamiento (*thinking*), visión, audio ni generación de texto.
- Entrada estrictamente tabular: requiere un vector de features numéricas por ronda.

## Casos de uso

- Análisis táctico de economía en esports: estimar, para una ronda concreta tras la compra, qué probabilidad de victoria tiene el bando CT y compararla con la decisión real del equipo (por ejemplo, forzar un *eco* o un *force buy*), gracias a que el modelo solo usa información disponible en el freeze end.
- Herramienta de análisis post-partida: procesar los subconjuntos `team_round_economy` y `rounds` de un mapa para generar curvas de probabilidad por ronda y detectar rondas donde el resultado superó o quedó por debajo de lo esperado por economía.
- Segmentación de rondas por contexto económico: agrupar rondas de *pistol*, *eco*, *force buy* y *full buy* y comparar la probabilidad predicha frente a la tasa empírica, usando el modelo como referencia cuantitativa.
- Integración en pipelines de analítica de datos: al ser un modelo tabular XGBoost con features numéricas, se puede servir con baja latencia dentro de un flujo batch o una API ligera para calcular probabilidades sobre tablas Parquet de rondas.
- Investigación metodológica sobre fuga de datos: el repositorio documenta con detalle la separación de columnas "at/before" y "after" el freeze end, por lo que sirve como ejemplo reproducible de diseño de features sin fuga en predicción deportiva.
- Educación y divulgación sobre CS2: cuantificar el impacto de la diferencia de equipamiento (`equip_diff`) en la probabilidad de victoria, con la advertencia de que los *full buys* CT cuestan unos 3.000 dólares más que los de T, lo que sesga la regla ingenua hacia CT.
- Comparación de modelos de clasificación tabular: el autor reporta regresión logística frente a XGBoost con las mismas features, lo que permite usar el caso como benchmark didáctico de mejora marginal (log loss 0,601 frente a 0,593 en test).

## Benchmarks y rendimiento

Resultados reportados por el autor. Las decisiones de modelado se tomaron sobre validación y el conjunto de test se evaluó una sola vez.

| Modelo | Log loss (val) | Log loss (test) | Accuracy (test) | ROC AUC (test) | Brier (test) |
|---|---|---|---|---|---|
| Constante (tasa CT en train, 51,5 %) | 0,693 | 0,692 | 0,521 | 0,500 | 0,250 |
| Regresión logística (equipamiento CT + T) | 0,607 | 0,601 | 0,640 | 0,722 | 0,208 |
| XGBoost (equipamiento CT + T, profundidad 3) | 0,598 | 0,593 | 0,637 | no disponible en el extracto | no disponible en el extracto |

El baseline heurístico "gana el equipo con más equipamiento" se evalúa con accuracy y ROC AUC usando `equip_diff` como score, pero los valores concretos no aparecen en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se publican pesos ni tamaño del artefacto. Un XGBoost de profundidad 3 sobre un puñado de features numéricas ocupa típicamente desde unos pocos kilobytes hasta unos pocos megabytes, pero es una estimación general y no un dato del autor.
- GPU recomendadas: no aplica; la inferencia de un modelo de árboles de este tamaño se ejecuta en CPU.
- Cabe en cualquier GPU de consumo y también en CPU sin GPU dedicada, siempre que el artefacto se publique en un formato cargable (no confirmado en la información disponible).
- Opciones de despliegue: no se documentan en la model card. Al ser XGBoost, las vías habituales serían la librería `xgboost` en Python, `treelite` o exportación a ONNX, pero ninguna está confirmada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos públicos comparables de predicción de rondas de CS2 basados en economía. La comparación más cercana disponible es interna al propio proyecto:

| Modelo | Features | Log loss (test) | Accuracy (test) | ROC AUC (test) | Licencia |
|---|---|---|---|---|---|
| Constante (51,5 %) | ninguna | 0,692 | 0,521 | 0,500 | no aplica |
| Regresión logística | equipamiento CT + T | 0,601 | 0,640 | 0,722 | no disponible |
| XGBoost profundidad 3 | equipamiento CT + T | 0,593 | 0,637 | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura temporal muy estrecha: los datos abarcan solo marzo y abril de 2026 sobre un único parche, por lo que la generalización a otros parches, temporadas o niveles de juego no está validada.
- El autor descarta explícitamente identidades de equipo y roster para evitar memorización; esto limita la capacidad del modelo para capturar diferencias de calidad entre equipos, que en CS2 son un factor predictivo relevante.
- Sesgo estructural hacia CT: los *full buys* del bando CT cuestan aproximadamente 3.000 dólares más que los de T, de modo que `equip_diff` no es neutral y la regla ingenua de comparación de equipamiento queda sesgada hacia CT.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de sobreconfianza: las probabilidades deben interpretarse a la luz de las curvas de calibración reportadas en validación, no como certezas.
- El modelo no incorpora información táctica (posición, utilidad, historial de jugadores, mapas concretos), por lo que su techo predictivo está acotado por la economía.
- Licencia del modelo no indicada en la model card: antes de cualquier uso comercial es necesario consultar al autor. Los datasets de origen sí son CC BY 4.0 y exigen atribución a `sneakyzero/cs2-pro-round-economy` y `blanchon/opencs2_dataset_demo`.
- No se documenta el formato de publicación de pesos ni el código de inferencia, lo que dificulta la reproducción directa sin reconstruir el pipeline desde los notebooks del repositorio.
- El extracto de la model card está truncado en la tabla de resultados (falta el valor de ROC AUC y Brier para XGBoost), por lo que la comparación final con la regresión logística no está completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsszka/cs2-round-predictor
- Dataset de origen: https://huggingface.co/datasets/sneakyzero/cs2-pro-round-economy
- Dataset upstream: https://huggingface.co/datasets/blanchon/opencs2_dataset_demo
- Diccionario de datos citado en la model card: `docs/data_dictionary.md` (ruta relativa dentro del repositorio del modelo)
