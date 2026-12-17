# 36Dunes/nhl-win-probability

## Resumen

NHL win probability (logit-v1) es un modelo de clasificación tabular desarrollado por 36Dunes que estima la probabilidad de que el equipo local gane un partido de la NHL, incluyendo prórroga y tanda de penaltis. Se trata de una regresión logística regularizada implementada con scikit-learn, reentrenada a diario y ajustada sobre 17.596 partidos hasta el 14 de diciembre de 2026.

El modelo consume 18 características prepartido que combinan diferencial de Elo, descanso, partidos consecutivos (back-to-back), indicador de playoff, progreso de temporada y métricas avanzadas de rendimiento en ventanas de 10 y 40 partidos (diferencial de goles, goles esperados, cuota de xG, cuota de high-danger y GSAx). Su relevancia radica en que ofrece una línea base interpretable y reproducible para predicción deportiva, con validación walk-forward pública y comparación directa frente a las cuotas del mercado.

No es un modelo de lenguaje ni una red neuronal profunda: es un clasificador tabular ligero, de licencia MIT, distribuido como pipeline serializado en joblib.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica regularizada (pipeline de scikit-learn) |
| Parametros totales | No disponible (coeficientes de regresion logistica; numero exacto no publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 18 caracteristicas) |
| Tipos de cuantizacion | No aplica (serializacion joblib/pickle) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | joblib (`model.joblib`, diccionario con `model`, `features`, `version`, `trained_through`, `n_train`) |

## Arquitectura y entrenamiento

El modelo es una regresión logística regularizada encapsulada en un pipeline de scikit-learn. La salida es una probabilidad calibrada de victoria del equipo local, incluyendo prórroga y shootout. Las 18 características de entrada son: `elo_diff`, `rest_diff`, `home_b2b`, `away_b2b`, `playoff`, `season_progress`, `gd_10_diff`, `xgd_10_diff`, `xg_share_10_diff`, `hd_share_10_diff`, `gsax_10_diff`, `win_10_diff`, `gd_40_diff`, `xgd_40_diff`, `xg_share_40_diff`, `hd_share_40_diff`, `gsax_40_diff` y `win_40_diff`.

El entrenamiento se realiza con datos del dataset `jjerlee/nhl-analytics` y el modelo se reentrena cada mañana; la versión publicada está ajustada sobre 17.596 partidos hasta el 2026-12-14. El backtest walk-forward desde la temporada 2017-18 cubre 12.244 partidos. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de calibración adicionales más allá de la propia regresión logística.

## Capacidades

- Clasificación binaria tabular: devuelve la probabilidad de victoria del equipo local en un partido de la NHL.
- Predicción prepartido a partir de 18 variables numéricas y binarias.
- Incluye prórroga y tanda de penaltis en la definición del resultado.
- Reentrenamiento diario con datos actualizados.
- Interpretabilidad alta por tratarse de una regresión logística con coeficientes inspeccionables.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Predicción de resultados en directo o prepartido: el modelo devuelve una probabilidad calibrada de victoria local que puede servirse mediante una API y compararse con las cuotas del mercado.
- Análisis de valor esperado en apuestas deportivas: al confrontar la probabilidad del modelo (por ejemplo, 0,6736 de log loss frente a 0,6691 del mercado en partidos con moneyline) se pueden detectar desalineaciones puntuales.
- Paneles analíticos de rendimiento: integrar las probabilidades en dashboards junto a métricas Elo y xG para seguir la evolución de los equipos a lo largo de la temporada.
- Simulación de escenarios de playoff: usar el indicador `playoff` y `season_progress` para estimar probabilidades condicionadas al contexto de eliminatorias.
- Investigación y docencia en modelado deportivo: como línea base reproducible y ligera para comparar con modelos más complejos (gradient boosting, redes neuronales).
- Backtesting y validación de estrategias: el enfoque walk-forward documentado permite replicar la evaluación sobre 12.244 partidos y auditar el rendimiento del modelo frente al mercado.
- Sistemas de alertas y seguimiento: reentrenamiento diario para monitorizar cambios de probabilidad en partidos próximos.

## Benchmarks y rendimiento

| Metrica | Modelo | Mercado (moneyline prepartido) | Ambito |
|---|---|---|---|
| Log loss | 0,6658 | 0,6691 | Walk-forward 2017-18 en adelante (12.244 partidos) |
| Accuracy | 58,9 % | No disponible | Walk-forward 2017-18 en adelante (12.244 partidos) |
| Log loss (subconjunto con moneyline) | 0,6736 | 0,6691 | Partidos con cuota prepartido |

No se han publicado resultados adicionales de benchmarks (por ejemplo, Brier score o calibración por tramos) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es una regresión logística con 18 características; el coste computacional es despreciable y cabe en cualquier máquina, incluida una Raspberry Pi.
- VRAM estimada: 0 GB (no requiere GPU).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: sí, aunque no es necesario; puede ejecutarse íntegramente en CPU.
- Opciones de despliegue: carga directa con `joblib.load` en Python, servicio HTTP con FastAPI o Flask, integración en pipelines de scikit-learn y contenedores Docker.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza del modelo, la latencia por petición es del orden de microsegundos a milisegundos en CPU y el throughput es muy alto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NHL win probability (logit-v1) | Regresion logistica tabular | No disponible | No aplica (18 features) | MIT | Hugging Face (joblib) |
| Modelos de gradient boosting para deportes (p. ej. XGBoost/LightGBM) | Arboles tabulares | No disponible | No aplica | Variable | Bibliotecas abiertas |
| Mercado de apuestas (moneyline) | Referencia de mercado | No aplica | No aplica | No aplica | Datos comerciales |

La información disponible no incluye comparativas publicadas frente a modelos concretos de terceros; la única referencia cuantitativa es el mercado de apuestas, con log loss 0,6691 frente al 0,6736 del modelo en partidos con moneyline prepartido.

## Limitaciones y advertencias

- El archivo `model.joblib` es un pickle: solo debe cargarse si se confía en el repositorio de origen, por riesgo de ejecución de código arbitrario.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento.
- El rendimiento depende de la calidad y disponibilidad de las 18 características de entrada; valores ausentes o mal calculados degradan la predicción.
- Sesgos potenciales asociados a los datos históricos de la NHL (cambios de formato, expansión de equipos, variaciones en el calendario) no están documentados.
- No se han publicado métricas de calibración por subgrupos (equipos, temporadas, playoff frente a temporada regular).
- La licencia MIT permite uso comercial, pero no se ofrece garantía alguna sobre la idoneidad del modelo para decisiones económicas.
- El modelo se reentrena a diario; versiones distintas pueden producir probabilidades ligeramente diferentes para el mismo partido.

## Enlaces

- Hugging Face: https://huggingface.co/36Dunes/nhl-win-probability
- Predicciones en vivo y track record: https://nhl.36dunes.com
- Código: https://github.com/seacoastcreates/nhl-predictor
- Dataset: `jjerlee/nhl-analytics` (referenciado en la model card)
