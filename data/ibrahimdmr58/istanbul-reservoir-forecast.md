# ibrahimdmr58/istanbul-reservoir-forecast

## Resumen

Istanbul reservoir forecast es un conjunto de modelos de series temporales basados en gradient boosting (LightGBM) que predicen el nivel de ocupación de los diez embalses de abastecimiento de agua de Estambul. Lo desarrolla el autor independiente ibrahimdmr58 y se publica en Hugging Face bajo licencia MIT, con el código y la model card completa alojados en GitHub.

El paquete cubre tres horizontes temporales: cambio del total al día siguiente con intervalo del 80 %, cambio de cada embalse al día siguiente y predicción del total a 30, 60 y 90 días mediante un modelo de escenarios. Se entrena con 25 años de datos abiertos de ocupación y meteorología procedentes del portal de datos abiertos del IBB (ISKI), dolulukorani.com y Open-Meteo, con series que llegan hasta el 19 de febrero de 2024 en los modelos de referencia y actualizaciones mensuales automáticas en los ficheros `_live`.

Es relevante como ejemplo de modelo tabular ligero (no es una red neuronal ni un LLM) aplicado a un problema hídrico real, con métricas publicadas frente a la línea base trivial de "nivel sin cambios" y con una advertencia explícita de que no sirve para decisiones operativas de suministro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosted trees (LightGBM) sobre características de series temporales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de series temporales; ventana de entrada definida por las features) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr (documentación; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (scikit-learn / LightGBM serializado) |

## Arquitectura y entrenamiento

El modelo es un conjunto de gradient boosted trees implementado con LightGBM y serializado con joblib dentro de paquetes de scikit-learn. No es un transformer ni un modelo de lenguaje: consume tablas de características construidas a partir del historial de ocupación de los embalses y de variables meteorológicas (obtenidas de Open-Meteo) y devuelve predicciones numéricas de nivel de ocupación en puntos porcentuales, con intervalos de predicción.

El entrenamiento utiliza 25 años de datos abiertos: ocupación de los embalses desde el portal de datos abiertos del IBB (ISKI) y dolulukorani.com (CC BY 4.0), junto con meteorología de Open-Meteo (CC BY 4.0). Hay versiones de referencia entrenadas hasta el 19 de febrero de 2024 (`daily.joblib`, `dams.joblib`, `long_range.joblib`) y versiones "live" (`daily_live.joblib`, `dams_live.joblib`) que se reentrenan mensualmente de forma automática. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de ajuste fino; tampoco se detalla la ingeniería de características, los hiperparámetros ni el esquema de validación temporal, más allá del periodo de test indicado en la tabla de resultados.

## Capacidades

- Predicción del cambio del nivel total de ocupación al día siguiente, con intervalo del 80 %.
- Predicción del cambio al día siguiente para cada uno de los diez embalses por separado.
- Predicción del nivel total a 30, 60 y 90 días.
- Modelo de escenarios para el horizonte largo.
- Entrada basada en tablas de características (historial de mediciones y meteorología), no en texto.
- Reentrenamiento mensual automatizado de los ficheros `_live`.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni modo de pensamiento: no aplica a este tipo de modelo.

## Casos de uso

- Seguimiento diario de la ocupación de los embalses de Estambul: el paquete `daily_live.joblib` devuelve el cambio esperado del total para el día siguiente con un intervalo del 80 %, apto para paneles informativos y boletines divulgativos.
- Análisis por embalse: con `dams_live.joblib` se obtiene la predicción individual de cada uno de los diez embalses, útil para detectar cuencas con evolución atípica frente a la media del sistema.
- Planificación estacional orientativa: `long_range.joblib` proyecta el total a 30, 60 y 90 días, adecuado para estudios de tendencia y comparación de escenarios, no para decisiones operativas.
- Docencia e investigación en series temporales: sirve como caso reproducible de gradient boosting aplicado a hidrología con datos abiertos y comparación explícita contra una línea base naive.
- Evaluación de modelos de forecasting: las métricas publicadas frente a "sin cambios" permiten usar el paquete como referencia para comparar otros enfoques (ARIMA, LSTM, Prophet) sobre el mismo conjunto de datos.
- Integración en cuadros de mando de datos abiertos: el ejemplo de uso con `huggingface_hub` y `joblib` permite incorporar las predicciones a un pipeline Python 3.12+ con descarga directa de los artefactos desde el Hub.
- Monitorización de calidad del pronóstico: la página en vivo ajusta la anchura del intervalo según los errores de los últimos 60 días medidos, lo que puede replicarse para detectar degradación del modelo tras periodos meteorológicos anómalos.

## Benchmarks y rendimiento

Error absoluto medio en puntos porcentuales, según la model card (actualizado a 28 de diciembre de 2026). La línea base "Unchanged" asume que el nivel permanece igual.

| Periodo de test | Método | 1 día | 30 días | 60 días | 90 días |
|---|---|---|---|---|---|
| 2019 - feb 2024 | Modelo | 0,10 | 3,7 | 6,1 | 9,3 |
| 2019 - feb 2024 | Unchanged | 0,28 | 7,4 | 13,8 | 19,0 |
| abr - dic 2026 | Modelo | 0,22 | 6,8 | 17,1 | 25,9 |
| abr - dic 2026 | Unchanged | 0,43 | 11,1 | 20,5 | 21,5 |

El propio autor advierte de que los pronósticos a 60 y 90 días fallaron en el otoño especialmente húmedo de 2026 y que, a 90 días, fueron peores que la línea base "sin cambios" en ese periodo. No se publican otros benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: son modelos de árboles con LightGBM y joblib, no requieren GPU.
- VRAM estimada: no aplica; el consumo es de memoria RAM, no disponible en la información proporcionada (el tamaño del repositorio figura como 0,0 GB).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: sí, al ser un modelo tabular ligero; el autor no publica requisitos mínimos de RAM ni de CPU.
- Opciones de despliegue: carga directa con `joblib.load` y `huggingface_hub.hf_hub_download`, dentro de un entorno Python 3.12 o superior con el paquete `reservoir_forecast` instalado desde GitHub. No se documenta servidor de inferencia (vLLM, llama.cpp, Ollama, TGI) porque no aplica a este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de predicción de ocupación de embalses de Estambul ni alternativas tabulares equivalentes con métricas publicadas. La única referencia de comparación disponible es la línea base "Unchanged" incluida en los propios resultados del modelo.

| Modelo | Tipo | Licencia | Métricas publicadas |
|---|---|---|---|
| ibrahimdmr58/istanbul-reservoir-forecast | Gradient boosting (LightGBM) | MIT | MAE a 1, 30, 60 y 90 días en dos periodos |
| Línea base "Unchanged" | Persistencia | no aplica | MAE a 1, 30, 60 y 90 días en los mismos periodos |
| Otras alternativas | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El error es aproximadamente tres veces mayor en días de lluvia.
- Los horizontes de 60 y 90 días se degradaron en el otoño húmedo de 2026 y llegaron a ser peores que la línea base "sin cambios".
- El modelo es adecuado para información, aprendizaje y comparación, pero no para decisiones sobre el suministro de agua.
- No es un servicio oficial de ISKI, la autoridad del agua de Estambul.
- Los ficheros joblib pueden ejecutar código al cargarse: deben cargarse solo desde fuentes de confianza.
- El intervalo de predicción impreso por el modelo no incorpora el ajuste por errores recientes que sí aplica la página en vivo.
- Requiere Python 3.12 o superior.
- Los modelos de referencia están entrenados con datos hasta el 19 de febrero de 2024; las versiones `_live` dependen de un reentrenamiento mensual automatizado cuyo funcionamiento no se detalla.
- El idioma de la documentación es inglés y turco; el modelo no procesa texto ni tiene capacidades multilingües en sentido estricto.
- No se documentan sesgos, composición del dataset ni metodología de validación, por lo que la reproducibilidad queda limitada a lo publicado en el repositorio de GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahimdmr58/istanbul-reservoir-forecast
- Dataset: https://huggingface.co/datasets/ibrahimdmr58/istanbul-reservoir-forecast
- Demo en vivo (Space): https://huggingface.co/spaces/ibrahimdmr58/istanbul-reservoir-forecast
- Código en GitHub: https://github.com/ibrahimdmr58/istanbul-reservoir-forecast
- Model card completa: https://github.com/ibrahimdmr58/istanbul-reservoir-forecast/blob/main/MODEL_CARD.md
- Fuente meteorológica: https://open-meteo.com/
- Fuente de datos de ocupación: https://dolulukorani.com/
