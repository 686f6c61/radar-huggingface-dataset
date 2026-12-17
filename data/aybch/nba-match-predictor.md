# aybch/nba-match-predictor

## Resumen

`aybch/nba-match-predictor` es un paquete de pesos de clasificación probabilística tabular, desarrollado por Ayoub Bouchachia, que estima la probabilidad de victoria del equipo local en partidos de la NBA y permite simular series de playoffs al mejor de siete con formato 2-2-1-1-1 mediante Monte Carlo. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un pipeline de `scikit-learn` (`StandardScaler` + `LogisticRegression`) calibrado en probabilidad, acompañado de un booster XGBoost nativo en JSON y de un fichero de estados Elo dinámicos para las 30 franquicias.

El modelo se entrenó con 1.718 partidos completados entre el 21 de octubre de 2025 y el 16 de diciembre de 2026, cubriendo la temporada regular 2025-26, el Play-In, los playoffs de 2026 y el inicio de la temporada regular 2026-27. La selección de arquitectura se hizo minimizando el log-loss en una validación temporal de 4 pliegues con `TimeSeriesSplit`, lo que evita fuga de información al calcular todas las características estrictamente antes del salto inicial.

Su relevancia práctica radica en que ofrece una línea base reproducible y ligera (el repositorio ocupa 0,0 GB) para analítica deportiva, con calibración explícita de probabilidades, features documentadas y artefactos portables sin dependencia de pickle para la variante XGBoost.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline tabular de clasificación binaria: `StandardScaler` + `LogisticRegression` (modelo seleccionado); alternativas entrenadas: `RandomForest`, `XGBoost`, `GradientBoosting` |
| Parametros totales | no disponible (modelo tabular; no se declara recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de vector fijo de 12 características pre-partido) |
| Tipos de cuantizacion | no aplica (no hay pesos en coma flotante de red neuronal; artefactos `joblib` y JSON) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `joblib` (`nba_predictor_pipeline.joblib`), JSON nativo de XGBoost (`xgboost_model.json`), JSON de estados de equipo (`team_states.json`) y JSON de métricas (`metrics.json`) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador tabular binario sobre 12 características pre-partido: diferencia de Elo, Elo local, Elo visitante, tasa de victorias en los últimos 5 partidos de ambos equipos, diferencia de tasas, diferencial de puntos medio en los últimos 5 partidos de ambos equipos, brecha de diferencial y días de descanso de ambos equipos (con tope en 7) más su diferencia. El sistema Elo emplea `K = 24.0`, una ventaja de pista local de `+65.0` puntos Elo, escalado logarítmico del margen de victoria y un arrastre del 75 % hacia `1500.0` en parones de verano superiores a 90 días.

El entrenamiento se realizó sobre 1.718 partidos completados de la NBA. La selección del modelo final se hizo por log-loss mínimo en validación temporal de 4 pliegues con `TimeSeriesSplit`, comparando cuatro arquitecturas candidatas. El modelo elegido fue la regresión logística calibrada (mejor log-loss, 0,6299), por delante de bosque aleatorio (0,6306), XGBoost (0,6372) y gradient boosting (0,6459). Se incluye además un booster XGBoost serializado en JSON nativo, sin pickle, entrenado sobre las mismas 12 características.

## Capacidades

- Predicción de probabilidad de victoria del equipo local en partidos individuales de la NBA, con salida calibrada en probabilidad.
- Simulación de series de playoffs al mejor de siete con formato 2-2-1-1-1 mediante Monte Carlo.
- Cobertura de las 30 franquicias de la NBA mediante el fichero `team_states.json`, que almacena Elo, tasa de victorias en los últimos 5 partidos, diferencial de puntos en los últimos 5 partidos y récord acumulado.
- Integración como skill de agente de IA para Claude Code, Cursor, Codex CLI y MCP a través de Agensi.io.
- Inferencia en dos variantes: pipeline `scikit-learn` vía `joblib` y booster XGBoost portátil sin pickle.
- No soporta generación de texto, visión, audio, tool calling genérico ni razonamiento multi-paso fuera del flujo de simulación de series.

## Casos de uso

- Analítica de apuestas y mercados deportivos: el modelo devuelve una probabilidad calibrada de victoria local que puede compararse con las cuotas implícitas del mercado para detectar desviaciones; la calibración se validó con Brier score de 0,2183 y log-loss de 0,6299.
- Simulación de series de playoffs: con el formato 2-2-1-1-1 y las probabilidades por partido, se ejecutan simulaciones Monte Carlo para estimar la probabilidad de que cada franquicia avance de ronda.
- Paneles de previsualización de partidos: integración en una web o bot que, dados dos equipos y sus días de descanso, calcula la probabilidad de victoria local y visitante en tiempo real a partir de `team_states.json`.
- Investigación en analítica deportiva: línea base reproducible para comparar modelos de Elo, regresión logística y gradient boosting bajo una misma validación temporal con `TimeSeriesSplit`.
- Agentes de IA para consultas deportivas: el paquete se publica como skill para Claude Code, Cursor, Codex CLI y MCP, de modo que un agente puede responder preguntas sobre probabilidades de partidos y series.
- Backtesting de estrategias: al estar entrenado cronológicamente y sin fuga de datos, permite evaluar estrategias de predicción sobre temporadas pasadas con particiones temporales.
- Educación y demostración de calibración de probabilidades: ejemplo compacto de selección de modelo por log-loss y de ingeniería de características con Elo y descanso.

## Benchmarks y rendimiento

Resultados declarados por el autor en validación temporal de 4 pliegues con `TimeSeriesSplit` (no verificados):

| Modelo | Accuracy | Log-Loss | Brier Score | ROC-AUC |
|---|---|---|---|---|
| `logistic_regression` (seleccionado) | 0,6603 | 0,6299 | 0,2183 | 0,7097 |
| `random_forest` | 0,6465 | 0,6306 | 0,2201 | 0,6973 |
| `xgboost` | 0,6436 | 0,6372 | 0,2226 | 0,6961 |
| `gradient_boosting` | 0,6312 | 0,6459 | 0,2265 | 0,6804 |

Conjunto de evaluación: NBA Official Completed Games (temporadas 2025-26 y 2026-27, 30 franquicias), tipo `custom-nba-schedule`. Tarea: `tabular-classification` (predicción de probabilidad de victoria en partidos NBA).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es tabular y se ejecuta en CPU. El repositorio ocupa 0,0 GB.
- GPU recomendadas: no aplica; no requiere GPU. Cualquier CPU moderna es suficiente para inferencia en milisegundos.
- Cabe en GPU consumer: sí, aunque no es necesario; puede ejecutarse íntegramente en CPU.
- Opciones de despliegue: Python con `scikit-learn` y `joblib` para el pipeline calibrado; `xgboost` para el booster JSON; integración como skill de agente vía Agensi.io (Claude Code, Cursor, Codex CLI, MCP). No se documentan servidores de inferencia como vLLM, TGI, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible en la información proporcionada; por la naturaleza del modelo (regresión logística sobre 12 características) se espera latencia de microsegundos a milisegundos por petición en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados en la información proporcionada. Como referencia interna, el propio autor compara cuatro arquitecturas candidatas sobre el mismo conjunto y la misma validación temporal (ver sección de benchmarks): regresión logística calibrada, bosque aleatorio, XGBoost y gradient boosting.

| Criterio | `logistic_regression` (seleccionado) | `random_forest` | `xgboost` | `gradient_boosting` |
|---|---|---|---|---|
| Accuracy | 0,6603 | 0,6465 | 0,6436 | 0,6312 |
| Log-Loss | 0,6299 | 0,6306 | 0,6372 | 0,6459 |
| Brier Score | 0,2183 | 0,2201 | 0,2226 | 0,2265 |
| ROC-AUC | 0,7097 | 0,6973 | 0,6961 | 0,6804 |
| Licencia | MIT | MIT | MIT | MIT |
| Disponibilidad | Incluido en el repo | No incluido como artefacto | Incluido como JSON nativo | No incluido como artefacto |

## Limitaciones y advertencias

- Opera sobre resultados de equipo, márgenes de puntos, ratings Elo y días de descanso; no ingiere informes de lesiones en tiempo real ni anuncios de quintetos titulares.
- El autor indica que el modelo está destinado a analítica deportiva; no se documentan garantías de rendimiento fuera de ese ámbito.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero las probabilidades son estimaciones estadísticas y pueden desviarse en partidos atípicos (lesiones, descansos de estrellas, back-to-backs no capturados).
- Limitación de idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantía; conviene revisar los términos de los datos de la NBA subyacentes si se redistribuyen.
- Caveat para producción: los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index; deben tratarse como cifras declaradas por el autor.
- El estado de los equipos en `team_states.json` corresponde al último corte de datos (16 de diciembre de 2026); para predicciones futuras es necesario actualizar Elo, tasas recientes y diferenciales.
- El modelo no modeliza explícitamente la incertidumbre de lesiones ni cambios de plantilla; su uso en apuestas conlleva riesgo financiero y no constituye asesoramiento.

## Enlaces

- Hugging Face: https://huggingface.co/aybch/nba-match-predictor
- Skill de agente (Agensi.io): https://www.agensi.io/skills/nba-match-playoff-series-predictor
- Repositorio de artefactos: `nba_predictor_pipeline.joblib`, `xgboost_model.json`, `team_states.json`, `metrics.json` (disponibles en la página de Hugging Face del modelo)
- Paper, blog o demo adicionales: no disponible en la información proporcionada
