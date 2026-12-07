# hajirazin/learnfinance-models-patchtst-india

## Resumen

LearnFinance PatchTST Model es un modelo de series temporales basado en la arquitectura PatchTST (Patch Time Series Transformer), desarrollado por el usuario hajirazin bajo el paraguas del proyecto LearnFinance. Su propósito es concreto y acotado: predecir el retorno semanal (un periodo de cinco sesiones bursátiles) de un universo de 203 acciones del mercado indio. El modelo se entrenó sobre una ventana temporal que abarca desde el 1 de enero de 2016 hasta el 27 de noviembre de 2026, e incorpora seis canales de entrada que combinan indicadores de momento, volatilidad, volumen relativo y precios.

Se trata de un modelo de nicho, orientado a la investigación cuantitativa y a la experimentación con arquitecturas transformer aplicadas a finanzas, más que a un uso generalista. El repositorio es extremadamente ligero (0.0 GB reportados) y acumula 61 descargas, lo que sugiere un artefacto de pesos compacto o una publicación en fase temprana. La versión documentada es v2026-11-27-36cad4ef1730.

La relevancia del modelo reside en su enfoque: aplicar PatchTST, una arquitectura diseñada originalmente para forecasting de series temporales largas, a la predicción de retornos financieros con un horizonte semanal. No obstante, la información pública es limitada: no se declaran licencia, idiomas ni pipeline, y el rendimiento medido (RMSE semanal de 5,15 puntos porcentuales) apenas mejora la línea base, lo que conviene tener en cuenta antes de cualquier evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PatchTST (Patch Time Series Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0.0 GB; probablemente artefactos propietarios del pipeline brain_api) |

## Arquitectura y entrenamiento

PatchTST es una arquitectura transformer que divide una serie temporal en parches (patches) y los procesa como tokens, lo que reduce la longitud efectiva de la secuencia y permite capturar dependencias de largo alcance con menor coste computacional que un transformer sobre puntos individuales. En este caso, el modelo recibe seis canales por símbolo: momentum_20d, momentum_12_1, volatility_20d, relative_volume_20d, close y volume. La salida es un único valor: el retorno esperado en las próximas cinco sesiones bursátiles.

El entrenamiento cubre 203 acciones con datos desde 2016-01-01 hasta 2026-11-27. La model card reporta una pérdida de entrenamiento de 0,003216 y una pérdida de validación de 0,002658, frente a una línea base de 0,002661. El mejor epoch fue el 2 y el entrenamiento se detuvo en el epoch 17, lo que indica una convergencia muy temprana y un posible sobreajuste a partir de ahí. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de regularización, RLHF o ajuste fino adicional.

## Capacidades

- Predicción de retorno semanal (cinco sesiones) para 203 acciones del mercado indio.
- Procesamiento de series temporales multivariante con seis canales de entrada por símbolo.
- Forecasting de horizonte corto orientado a señales cuantitativas de trading.
- Integración con el ecosistema brain_api mediante clases de almacenamiento específicas (PatchTSTHalalNewHuggingFaceModelStorage y PatchTSTHalalNewModelStorage).
- No soporta generación de texto, razonamiento, código, visión, audio, tool calling ni capacidades multilingües: es un modelo puramente numérico de regresión sobre series temporales.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Investigación cuantitativa: servir como componente de un pipeline de generación de señales de retorno a cinco días para acciones indias, evaluando su capacidad predictiva frente a factores clásicos.
- Backtesting de estrategias long-short: usar las predicciones semanales como ranking de activos para construir carteras de mercado neutral y medir el Sharpe ajustado por costes.
- Filtro de selección de activos: descartar o priorizar acciones según el retorno esperado antes de aplicar otras reglas de entrada, reduciendo el universo operativo.
- Comparación de arquitecturas: emplear el modelo como baseline PatchTST frente a alternativas como LSTM, TCN o modelos lineales en estudios de ablación sobre datos financieros.
- Señal auxiliar en sistemas de gestión de riesgo: combinar la predicción de retorno con la volatilidad realizada para dimensionar posiciones o ajustar stops.
- Docencia y experimentación: ilustrar cómo se aplica un transformer a datos tabulares de series temporales con una API de carga sencilla y un conjunto de métricas reproducible.
- Integración en el ecosistema LearnFinance: alimentar módulos de análisis o dashboards que consuman los artefactos descargados vía brain_api.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Train loss | 0,003216 |
| Validation loss | 0,002658 |
| Baseline loss | 0,002661 |
| RMSE retorno semanal (puntos porcentuales) | 5,1555 |
| Mejor epoch | 2 |
| Epoch de parada | 17 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de regresión sobre series temporales y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0.0 GB) sugiere un modelo muy pequeño que probablemente quepa en cualquier GPU consumer, pero no hay datos confirmados.
- GPU recomendadas: no disponible; por la naturaleza del modelo (PatchTST sobre 203 símbolos y seis canales) es probable que una GPU consumer de gama media sea suficiente, aunque no se especifica.
- ¿Cabe en GPU consumer? Probablemente sí, pero no confirmado.
- Opciones de despliegue: la model card solo documenta el uso mediante la librería brain_api (clases de almacenamiento propias). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (PatchTST aplicado a retornos financieros del mercado indio) con parámetros, contexto, rendimiento y licencia documentados.

## Limitaciones y advertencias

- Rendimiento muy ajustado: la pérdida de validación (0,002658) apenas mejora la línea base (0,002661), lo que sugiere una capacidad predictiva marginal y un riesgo alto de que la señal no sea económicamente explotable tras costes de transacción.
- Sobreajuste probable: el mejor epoch es el 2 y el entrenamiento se detuvo en el 17, indicando convergencia temprana y posible degradación posterior.
- RMSE semanal de 5,15 puntos porcentuales: un error elevado en relación con la magnitud típica de los retornos semanales, lo que limita su uso como señal única.
- Sesgos conocidos: no documentados; al entrenarse sobre 203 acciones indias, el modelo puede estar sesgado hacia las características específicas de ese universo y periodo.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones espurias fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: no aplica idioma; la ventana temporal de entrada no se especifica, lo que impide saber cuántos pasos históricos requiere.
- Restricciones de licencia: la licencia no está declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveat para producción: la ausencia de pipeline, formato de pesos y documentación de despliegue limita su integración fuera del ecosistema brain_api; no se recomienda su uso en producción sin una validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hajirazin/learnfinance-models-patchtst-india
- Repositorio del autor: no disponible
- Paper de PatchTST: no disponible en la información proporcionada
- Blog o demo: no disponible
