# morawski/pse-tsf-chronos-3

## Resumen

pse-tsf-chronos-3 es un modelo de series temporales especializado en el sistema eléctrico polaco, desarrollado por el usuario morawski. Consiste en dos checkpoints independientes de Chronos-3 (base `amazon/chronos-3-small`) afinados sobre datos públicos de la API de PSE (operador del sistema eléctrico de Polonia): uno para la carga nacional de 15 minutos en MW y otro para el precio del mercado diario en PLN/MWh.

El modelo resuelve el problema de previsión a corto plazo (horizonte de 24 horas, 96 pasos a resolución nativa de 15 minutos) en un contexto de 672 pasos (7 días). La relevancia radica en que supera a la previsión oficial de PSE y a los métodos naive estacionales en el backtest publicado, con una licencia Apache 2.0 permisiva y un tamaño de repositorio de 1,2 GB que lo hace desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chronos-3 (transformer para series temporales, encoder congelado y capas de embedding afinadas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 672 pasos (7 días a resolución de 15 minutos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `amazon/chronos-3-small` de la familia Chronos-3, orientada a previsión de series temporales mediante arquitecturas transformer. En este ajuste fino se congela el encoder y se entrenan únicamente las capas de embedding, con un modelo independiente por serie (carga y precio).

El entrenamiento se realizó durante 500 pasos con tasa de aprendizaje 3e-05 sobre 3.208 ventanas, con contexto de 672 pasos y horizonte de 96 pasos a resolución nativa de 15 minutos. Se desactivaron el upsampling de contexto y el promediado simétrico. Los datos provienen de la API pública de PSE: carga nacional (2024-06-13 a 2026-12-14) y precio del mercado diario (2024-06-13 a 2026-12-15).

## Capacidades

- Previsión probabilística de series temporales con niveles de cuantil configurables (por ejemplo, 0.1, 0.5, 0.9).
- Previsión de carga eléctrica nacional a 15 minutos con horizonte de 24 horas.
- Previsión de precio del mercado diario de electricidad a 15 minutos con horizonte de 24 horas.
- Generación de intervalos de predicción (cobertura del 80 % reportada en el backtest).
- Inferencia por lotes sobre múltiples series mediante `predict_df` con columnas `item_id`, `timestamp` y `target`.
- Soporte de ejecución en CPU (`device_map="cpu"` en el ejemplo de uso).
- No dispone de capacidades de texto, visión, tool calling ni agentes; es un modelo puramente numérico.

## Casos de uso

- Previsión de carga para operadores y agregadores eléctricos: el checkpoint `load/` genera previsiones a 24 horas con MAE de 339,8 MW, inferior a la previsión oficial de PSE (522,6 MW) en el backtest, lo que permite planificar despacho y reservas.
- Trading y gestión de riesgo en el mercado diario: el checkpoint `price/` produce previsiones de precio con intervalos de cuantil (pinball de 132,139) para apoyar decisiones de oferta y cobertura.
- Planificación de generación renovable: al disponer de previsiones de carga y precio coordinadas a 15 minutos, se pueden alinear programas de producción solar y eólica con la demanda esperada.
- Gestión de baterías y almacenamiento: las previsiones probabilísticas con cobertura del 80 % permiten dimensionar ciclos de carga y descarga en función de la volatilidad esperada del precio.
- Sistemas de alerta temprana de picos de demanda: el horizonte de 24 horas y la resolución de 15 minutos facilitan la detección de picos en horas punta para activar medidas de respuesta a la demanda.
- Investigación y benchmarking de modelos de series temporales: el repositorio incluye gráficas de backtest y skill, útil como referencia reproducible para comparar métodos de previsión en datos reales de un operador europeo.
- Integración en pipelines de datos con pandas: la API `Chronos3Pipeline.predict_df` acepta DataFrames con formato estándar, lo que simplifica su incorporación a flujos existentes de analítica energética.

## Benchmarks y rendimiento

Backtest de origen rodante, una previsión de 24 horas por día durante 14 días, evaluado contra datos reales de PSE. MASE escalado por el error naive estacional en muestra; "vs naive" es el MAE relativo (menor es mejor).

| Serie | Modelo | MAE | RMSE | MASE | Pinball | Cobertura 80 % | vs naive |
|---|---|---|---|---|---|---|---|
| load | fine-tuned | 339,8 | 441,0 | 0,252 | 113,279 | 82 % | 0,28× |
| load | zero-shot | 350,4 | 467,7 | 0,259 | 127,745 | 91 % | 0,29× |
| load | PSE forecast | 522,6 | 684,8 | 0,387 | 522,551 | – | 0,43× |
| load | seasonal naive | 1.215,4 | 1.817,4 | 0,900 | 437,916 | 85 % | 1,00× |
| price | fine-tuned | 396,0 | 578,8 | 2,888 | 132,139 | 75 % | 0,73× |
| price | zero-shot | 387,1 | 577,3 | 2,824 | 129,172 | 78 % | 0,72× |
| price | seasonal naive | 539,1 | 826,1 | 3,932 | 226,894 | 40 % | 1,00× |

## Requisitos de hardware

- Tamaño del repositorio: 1,2 GB, lo que sugiere que la inferencia en CPU es viable para una o pocas series.
- El ejemplo oficial de uso emplea `device_map="cpu"`, por lo que no se requiere GPU.
- VRAM estimada para inferencia: no disponible; al tratarse de un modelo de tamaño pequeño (base `chronos-3-small`) y ejecutable en CPU, cabría en cualquier GPU consumer (RTX 3060, RTX 4090) con holgura.
- Opciones de despliegue: librería `chronos-forecasting` con `Chronos3Pipeline`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de series temporales).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en carga (MAE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pse-tsf-chronos-3 (load) | Chronos-3 afinado | 672 pasos (15 min) | 339,8 MW | Apache 2.0 | Hugging Face |
| pse-tsf-chronos-3 (price) | Chronos-3 afinado | 672 pasos (15 min) | 396,0 PLN/MWh | Apache 2.0 | Hugging Face |
| Chronos-3-small zero-shot | Chronos-3 base | 672 pasos (15 min) | 350,4 MW (load) / 387,1 (price) | Apache 2.0 | Hugging Face (amazon/chronos-3-small) |
| Previsión oficial PSE | Modelo propietario del operador | no disponible | 522,6 MW | no disponible | Servicio público |
| Seasonal naive | Método estadístico | no aplica | 1.215,4 MW | no aplica | Implementación propia |

En carga, el ajuste fino mejora al zero-shot en MAE (339,8 frente a 350,4) y al pinball (113,279 frente a 127,745). En precio, el zero-shot obtiene un MAE ligeramente mejor (387,1 frente a 396,0), aunque el ajuste fino mejora el MASE (2,888 frente a 2,824 en contra) y la cobertura del 80 % es menor (75 % frente a 78 %).

## Limitaciones y advertencias

- El ajuste fino en precio no supera al zero-shot en MAE ni en MASE; conviene validar ambos checkpoints antes de usarlos en producción.
- El backtest cubre solo 14 días de previsiones diarias, una muestra corta que puede no reflejar regímenes extremos (picos de precio, episodios de demanda anómala).
- Los modelos están entrenados específicamente con datos del sistema eléctrico polaco (PSE); su transferencia a otros mercados o países no está documentada.
- La cobertura del intervalo del 80 % en precio es del 75 %, por debajo del nivel nominal, lo que implica una calibración imperfecta de la incertidumbre.
- No se documentan sesgos ni evaluaciones fuera de la ventana temporal indicada.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo depende de datos de PSE cuya reutilización puede estar sujeta a los términos de la API original.
- No hay información sobre cuantización, latencia ni rendimiento en GPU; las estimaciones de despliegue deben validarse empíricamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/morawski/pse-tsf-chronos-3
- API de datos de PSE: https://api.raporty.pse.pl/api
- Checkpoint base: https://huggingface.co/amazon/chronos-3-small
- Librería chronos-forecasting: no disponible (referenciada en la model card sin URL)
