# 36Dunes/nhl-win-probability

## Resumen
`36Dunes/nhl-win-probability` es un modelo tabular de clasificacion binaria de scikit-learn que estima la probabilidad de que el equipo local gane un partido de la NHL, incluyendo prorroga y penaltis. Lo desarrolla el usuario 36Dunes (organizacion 36Dunes) y se distribuye como un pipeline serializado en `model.joblib` dentro de un repositorio de Hugging Face.

No es un modelo de lenguaje ni una red neuronal profunda: es una regresion logistica regularizada entrenada sobre 19 variables derivadas de estadisticas de equipo y de alineacion esperada (`elo_diff`, `xgd_10_diff`, `gsax_40_diff`, `roster_diff`, entre otras). El modelo se reentrena cada manana; la version publicada corresponde a un ajuste sobre 17.650 partidos hasta el 21 de diciembre de 2026.

Su relevancia es practica: ofrece una linea base interpretable y ligera para modelar resultados de la NHL, con un backtest walk-forward documentado (log loss 0,6644 y precision del 59,2 % sobre unos 12.200 partidos desde la temporada 2017-18). Es una referencia util para comparar frente a modelos de mercado o aproximaciones de aprendizaje profundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica regularizada (pipeline de scikit-learn) |
| Parametros totales | no disponible (coeficientes por variable; el numero exacto no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 19 caracteristicas por partido) |
| Tipos de cuantizacion | no disponible (serializacion joblib/pickle, sin cuantizacion) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (pickle de joblib con diccionario: `model`, `features`, `version`, `trained_through`, `n_train`) |

## Arquitectura y entrenamiento
El modelo es una regresion logistica con regularizacion implementada como pipeline de scikit-learn. La salida es una probabilidad de victoria del equipo local en un partido de la NHL, contabilizando prorroga y tanda de penaltis como resultado final del partido. Las 19 caracteristicas de entrada son: `elo_diff`, `rest_diff`, `home_b2b`, `away_b2b`, `playoff`, `season_progress`, `gd_10_diff`, `xgd_10_diff`, `xg_share_10_diff`, `hd_share_10_diff`, `gsax_10_diff`, `win_10_diff`, `gd_40_diff`, `xgd_40_diff`, `xg_share_40_diff`, `hd_share_40_diff`, `gsax_40_diff`, `win_40_diff` y `roster_diff`.

El entrenamiento se realiza con 17.650 partidos hasta el 21 de diciembre de 2026 y el proceso se ejecuta cada manana para actualizar el ajuste. El dataset de referencia declarado es `jjerlee/nhl-analytics`. No se documenta uso de validacion cruzada, calibracion adicional, RLHF ni tecnicas de aprendizaje profundo. La caracteristica `roster_diff` exige conocer la alineacion esperada de cada equipo, por lo que el modelo no puede inferirse solo con estadisticas agregadas de equipo.

## Capacidades
- Clasificacion binaria tabular: probabilidad de victoria del equipo local en un partido de la NHL.
- Manejo explicito de contexto de calendario: diferencia de descanso (`rest_diff`), partidos en dias consecutivos (`home_b2b`, `away_b2b`), condicion de playoff y progreso de temporada.
- Incorporacion de metricas avanzadas: diferencial de goles, goles esperados (xGD), cuota de xG, cuota de ocasiones de alta peligrosidad (HD share), goles salvados por encima de la expectativa (GSAx) y rachas de victorias en ventanas de 10 y 40 partidos.
- Integracion de alineacion esperada mediante `roster_diff`.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision, audio, tool calling ni capacidades de agente.
- No tiene soporte multilingue ni procesamiento de lenguaje natural.

## Casos de uso
- Analisis previo al partido en un panel web: consultar la probabilidad de victoria local para cada enfrentamiento del dia, alimentando un cuadro de mando similar al publicado en `nhl.36dunes.com`.
- Comparacion frente a cuotas de mercado: dado que la model card reporta log loss del modelo (0,6722) frente al mercado (0,6687) en partidos con moneyline pre-partido, el modelo sirve para detectar discrepancias y estudiar eficiencia de mercados.
- Backtesting de estrategias de apuestas o de trading deportivo: la salida probabilistica calibrada permite simular rendimiento con series historicas de cuotas.
- Sistemas de alertas y notificaciones: generar avisos cuando la probabilidad supera un umbral configurable (por ejemplo, equipos locales con mas del 60 % de probabilidad).
- Analisis de factores: al ser un modelo lineal con coeficientes interpretables, permite cuantificar el peso de variables como el Elo, el descanso o el GSAx en la probabilidad final.
- Investigacion academica o didactica sobre modelos tabulares para deportes: sirve como linea base reproducible para comparar con GBDT, redes neuronales o modelos de series temporales.
- Integracion en pipelines internos de analitica deportiva: el formato joblib y la licencia MIT facilitan su inclusion en servicios Python de baja latencia.
- Evaluacion de efectos de la alineacion: el uso de `roster_diff` permite estudiar como las bajas o rotaciones afectan a la probabilidad de victoria, siempre que se disponga de alineaciones esperadas.

## Benchmarks y rendimiento
Datos reportados en la model card del autor, procedentes de un backtest walk-forward desde la temporada 2017-18 (aproximadamente 12.200 partidos):

| Metrica | Modelo | Mercado (en partidos con moneyline pre-partido) |
|---|---|---|
| Log loss | 0,6644 | 0,6687 |
| Precision (accuracy) | 59,2 % | no disponible |
| Log loss en partidos con moneyline | 0,6722 | 0,6687 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: practicamente nula; el modelo es un pipeline de scikit-learn con 19 caracteristicas y puede ejecutarse en CPU.
- GPU recomendadas: ninguna necesaria. Cualquier CPU moderna es suficiente para inferencia en lotes grandes.
- Cabe en hardware consumer: si, en cualquier portatil o incluso en un entorno sin GPU.
- Opciones de despliegue: carga directa con `joblib.load` en Python, servido mediante FastAPI o Flask, o integracion en pipelines de scikit-learn. No se soporta vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la model card; por la naturaleza del modelo, se espera un coste de inferencia del orden de microsegundos por muestra en CPU.

## Comparativa con modelos similares
No se dispone de informacion publica en la model card sobre modelos comparables especificos para probabilidad de victoria en la NHL. Como referencias genericas de la misma categoria (clasificacion tabular deportiva), podrian considerarse modelos GBDT como XGBoost o LightGBM y el propio mercado de apuestas como baseline, pero no se han encontrado datos numericos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 36Dunes/nhl-win-probability | no disponible (regresion logistica) | no aplica (tabular) | log loss 0,6644 / accuracy 59,2 % en backtest | MIT | Hugging Face, joblib |
| Mercado (moneyline pre-partido) | no aplica | no aplica | log loss 0,6687 (referencia) | no aplica | Cuotas publicas |
| Otros modelos NHL | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Riesgo de seguridad en la carga: `model.joblib` es un pickle de joblib; debe cargarse unicamente si se confia en el repositorio de origen, tal como advierte el propio autor.
- Dependencia de la alineacion esperada: la caracteristica `roster_diff` requiere conocer la alineacion prevista de cada equipo. Sin esa informacion, el modelo no puede aplicarse a partir de estadisticas de equipo.
- Rendimiento inferior al mercado: en los partidos con moneyline pre-partido, el log loss del modelo (0,6722) es ligeramente peor que el del mercado (0,6687). No debe interpretarse como una fuente de ventaja sistematica.
- Sin capacidades de lenguaje: no procesa texto, informes de lesionados ni noticias; toda la informacion debe llegar ya estructurada en las 19 caracteristicas.
- Entrenamiento limitado a la NHL masculina y a la ventana documentada (hasta 2026-12-21); el rendimiento fuera de esa liga o en contextos no representados no esta validado.
- Sin datos publicados sobre sesgos, calibracion por segmentos (por ejemplo, equipos concretos o fases de temporada) ni comportamiento en partidos con alineaciones incompletas.
- Licencia MIT: permite uso comercial y modificaciones, pero no incluye garantias ni datos de entrenamiento adicionales mas alla de la referencia al dataset `jjerlee/nhl-analytics`.

## Enlaces
- Hugging Face: https://huggingface.co/36Dunes/nhl-win-probability
- Predicciones en vivo y registro de rendimiento: https://nhl.36dunes.com
- Codigo fuente: https://github.com/seacoastcreates/nhl-predictor
- Dataset de referencia: https://huggingface.co/datasets/jjerlee/nhl-analytics
- Paper: no disponible
- Blog o demo adicional: no disponible
