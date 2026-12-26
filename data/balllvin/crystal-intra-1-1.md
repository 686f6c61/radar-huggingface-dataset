# balllvin/crystal-intra-1.1

## Resumen

Crystal Intra 1.1 es un modelo de series temporales financieras desarrollado por el usuario balllvin, orientado a la predicción intradía de acciones. Actualiza el rango de retorno, la estimación de volatilidad y el cierre proyectado de un valor tras cada barra de cinco minutos completada (hasta 77 actualizaciones por jornada bursátil estadounidense). Se presenta como una actualización de Crystal Intra 1.0, con mejoras en cobertura de intervalos y reducción del sesgo hacia el cierre.

El modelo se construye sobre `mistralai/Timestral-5M` (una base de tipo transformer temporal, cuantizada) y se distribuye en formato ONNX con 254 características de entrada, junto con 11 árboles LightGBM para el módulo de riesgo. Los metadatos del Hub indican 9.010.096 parámetros de pesos completos y un tamaño de repositorio de 0,1 GB, lo que lo hace ejecutable en CPU mediante `onnxruntime`.

Su relevancia radica en que apunta a un caso de uso muy concreto y operativo (forecasting intradía de alta frecuencia con cobertura de intervalos calibrada por hora del día y régimen de volatilidad), lo que lo diferencia de modelos de lenguaje generalistas y lo acerca a modelos de producción para mesas de trading cuantitativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer temporal sobre base `mistralai/Timestral-5M`, con cabezas de predicción y módulo de riesgo basado en 11 árboles LightGBM |
| Parametros totales | 9.010.096 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible. Acepta hasta 19 días completos anteriores de historial, `previous` (día previo) y barras parciales del día actual (hasta 78 barras de 5 minutos) |
| Tipos de cuantizacion | ONNX cuantizado (modelo de 36,5 MB en el repositorio; base indicada como `mistralai/Timestral-5M` cuantizada) |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no procesa texto natural) |
| Licencia | `mistral-modified-mit` (licencia declarada como `other` con nombre `mistral-modified-mit`) |
| Formato de pesos | ONNX (inferencia con `onnxruntime`), safetensors referenciados en tags y 11 árboles LightGBM |

## Arquitectura y entrenamiento

La arquitectura combina una red de tipo transformer temporal derivada de `mistralai/Timestral-5M` (cuyos pesos figuran como cuantizados en las etiquetas del Hub) con un pipeline de inferencia en ONNX de 254 características. La salida no es un único valor, sino un paquete estructurado: retorno proyectado del día, intervalos de retorno por horizonte, estimación de volatilidad, rango esperado y una señal de acción (`abstain` cuando las llamadas de trading están desactivadas). El módulo de riesgo se implementa con 11 árboles LightGBM, lo que aporta una puntuación de riesgo separada (Risk AUC en los benchmarks).

El entrenamiento de la versión 1.1 se realizó sobre 277 acciones estadounidenses, con 8,75 millones de actualizaciones, completando el ciclo de decaimiento coseno en las dos semillas. Frente a 1.0 (101 acciones, parada temprana en una semilla), se añadieron escalados de anchura de intervalo en función de la hora del día y del régimen de volatilidad, calibrados con datos separados de mayo a junio de 2026. Esto permitió llevar la cobertura del intervalo del 90 % en apertura del 84,3 % de 1.0 al 90,4 % de 1.1, y reducir el sesgo de cierre heredado (-1,15 pb en 1.0) hasta 0,000 pb. No se menciona RLHF ni DPO: es un modelo supervisado de predicción numérica.

## Capacidades

- Predicción de retorno intradía con múltiples horizontes (5m, 15m, 30m, 60m y cierre), actualizada tras cada barra de 5 minutos completada.
- Estimación de volatilidad y de rango de retorno esperado con intervalos calibrados al 90 % de cobertura.
- Proyección del retorno de cierre del día y del retorno acumulado del día.
- Señalización de riesgo mediante módulo LightGBM con métrica Risk AUC reportada.
- Salida con señal de abstención (`signal="abstain"`) para desactivar llamadas de trading.
- Inferencia en CPU con `onnxruntime`, sin requerimiento de GPU.
- Soporte de contexto histórico de hasta 19 días completos anteriores, más el día previo y barras parciales del día actual.
- No implementa generación de texto, visión, audio ni tool calling: es un modelo numérico puro de forecasting.

## Casos de uso

- Monitorización intradía de carteras: el modelo actualiza el rango de retorno y la volatilidad cada 5 minutos a lo largo de las 77 barras de una jornada bursátil estadounidense, permitiendo reajustar límites de riesgo por valor en tiempo real.
- Gestión de riesgo y dimensionamiento de posición: la salida de volatilidad por horizonte y el Risk AUC permiten escalar el tamaño de posición de forma dinámica cuando el modelo detecta régimen de alta volatilidad.
- Alertas de ruptura de rango: el intervalo proyectado al 90 % por horizonte puede usarse para disparar alertas cuando el precio observado rompe el rango esperado, con cobertura de apertura del 90,4 % reportada.
- Análisis de flujo de órdenes para mesas de trading: la proyección de cierre y el retorno acumulado del día sirven de referencia para decisiones de rebalanceo cerca del cierre, sin sesgo de cierre (0,000 pb en 1.1).
- Backtesting y generación de features en pipelines cuantitativos: al ser un modelo ONNX de 36,5 MB con inferencia en CPU, puede integrarse en procesos batch sobre 114 días de datos y cientos de símbolos (los benchmarks incluyen paneles de 560.797 actualizaciones).
- Prototipado en equipamiento modesto: al ejecutarse en CPU con `requirements-cpu.txt` y `predict_cpu.py`, un analista puede desplegar el pipeline completo en una estación de trabajo sin GPU.
- Clasificación de régimen de volatilidad: el módulo de 11 árboles LightGBM puede usarse de forma independiente para separar sesiones tranquilas de sesiones de alta volátilidad mediante el Risk AUC reportado (0,8869-0,9644 según panel).

## Benchmarks y rendimiento

Datos tomados de la model card. Todos los paneles usan intervalos de confianza del 95 % mediante bootstrap de bloques de 5 días con 3.000 muestras (`seed=73`). En las columnas de delta, un valor negativo indica menor error que la versión 1.0.

| Panel (actualizaciones, símbolos, fechas) | 1h Return Loss | Delta vs 1.0 (CI95) | 1h Vol MAE | Delta vs 1.0 (CI95) | 5m Dir (nz) | Close MAE - flat | Risk AUC |
|---|---:|---|---:|---|---:|---:|---:|
| `blind` (207.663, 24 no vistos, 114d) | 19,3396 | -0,0113 [-0,0230, +0,0010] | 9,9851 | -0,0700 [-0,1023, -0,0359] | 51,10 % | -0,0000 | 0,8869 |
| `fresh` (135.525, 16 no vistos, 114d) | 18,5393 | -0,0010 [-0,0115, +0,0102] | 9,7551 | +0,0073 [-0,0232, +0,0387] | 51,34 % | -0,0000 | 0,8877 |
| `test_all` (560.797, 65 mixtos, 114d) | 17,7515 | -0,0096 [-0,0239, +0,0059] | 9,0755 | -0,0473 [-0,0700, -0,0214] | 51,15 % | -0,0000 | 0,9433 |
| `test_seen53` (53 vistos, 114d) | 18,0040 | -0,0103 | 9,1996 | -0,0478 | 51,18 % | +0,0000 | 0,9454 |
| `test_unseen12` (12 no vistos, 114d) | 16,6433 | -0,0068 | 8,5310 | -0,0448 | 51,04 % | -0,0000 | 0,9321 |
| `unseen_v1_1` (208.053, 24 nuevos, 114d) | 17,6895 | -0,0511 [-0,0767, -0,0255] | 9,2399 | -0,3817 [-0,4468, -0,3150] | 53,30 % | -0,0000 | 0,9644 |
| `forward_oos_all` (189.728, 352, 14-22 dic) | 16,5013 | -0,0300 [-0,0644, +0,0044] | 8,1259 | -0,1753 [-0,2606, -0,0900] | 52,31 % | +0,0000 | 0,9494 |
| `forward_oos_unseen` (40.425, 75 no vistos, 14-22 dic) | 17,1108 | -0,0109 [-0,0364, +0,0146] | 8,3677 | -0,0328 [-0,0921, +0,0264] | 51,53 % | -0,0000 | 0,9325 |

Comparación con versiones anteriores en subconjuntos emparejados con el `benchmark.json` de 1.0:

| Panel (filas) | Modelo | 1h return loss | 1h vol MAE |
|---|---|---:|---:|
| `blind` (172.448) | Crystal Intra 1.1 | 18,5675 | 9,5887 |
| `blind` (172.448) | Crystal Intra 1.0 | 18,5743 | 9,6134 |
| `blind` (172.448) | Beta | 18,5973 | 9,8154 |
| `blind` (172.448) | Alpha | 18,6148 | 9,7821 |
| `blind` (172.448) | Flat | 26,9914 | no disponible |
| `fresh` (38.694) | Crystal Intra 1.1 | 18,2332 | 9,5798 |
| `fresh` (38.694) | Crystal Intra 1.0 | 18,2353 | 9,5625 |
| `test` (160.072) | Crystal Intra 1.1 | 17,4654 | 8,9264 |
| `test` (160.072) | Crystal Intra 1.0 | 17,4737 | 8,9619 |

Otros datos reportados: en `blind` (207.663 filas), 1.1 supera al pronóstico plano en MAE a 5m (12,1877 frente a 12,1879) y empata con el plano (-0,0000 pb) a 15m, 30m, 60m y cierre (1.0 era +0,125 pb peor que el plano en el cierre). La cobertura del intervalo del 90 % en apertura pasa del 84,3 % (1.0) al 90,4 % (1.1), y la cobertura en cierre de alta volatilidad pasa del 85,9 % al 87,8 %. No se reportan benchmarks de MMLU, HumanEval ni GSM8K porque el modelo no es de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU. El modelo ONNX ocupa 36,5 MB y el repositorio completo 0,1 GB.
- GPU recomendadas: no se especifica ninguna; el modelo está diseñado para ejecutarse en CPU con `onnxruntime`. No hay requisito de GPU.
- Cabida en GPU de consumo: irrelevante, al no requerir GPU. Cualquier equipo con CPU moderna puede ejecutarlo.
- Opciones de despliegue: `onnxruntime` en CPU (script `predict_cpu.py` y `requirements-cpu.txt` incluidos en el repositorio). No se menciona soporte para vLLM, llama.cpp, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El benchmark reporta volumen de actualizaciones (hasta 560.797 en un panel de 114 días y 65 símbolos), lo que indica que el pipeline está pensado para procesar muchas barras por jornada, pero no se publican cifras de latencia por llamada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Intra 1.1 | 9.010.096 | Hasta 19 días de historial, día previo y barras parciales del día actual | 1h Return Loss 19,3396 en `blind`; vol MAE 9,9851; 5m Dir 51,10 % | `mistral-modified-mit` | Hugging Face (balllvin/crystal-intra-1.1) |
| Crystal Intra 1.0 | No disponible | Igual que 1.1 | 1h Return Loss 18,5743 en subconjunto emparejado; cobertura apertura 84,3 % | No disponible | Hugging Face (balllvin/crystal-intra-1.0) |
| Crystal Intra Beta | No disponible | No disponible | 1h Return Loss 18,5973 en subconjunto emparejado | No disponible | Hugging Face (balllvin/crystal-intra-beta) |
| Crystal Intra Alpha | No disponible | No disponible | 1h Return Loss 18,6148 en subconjunto emparejado | No disponible | Hugging Face (balllvin/crystal-intra-alpha) |

No se dispone de comparativas con modelos de forecasting financiero de terceros en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en acciones estadounidenses (277 en entrenamiento) y en barras de cinco minutos; no se ha validado sobre otros mercados, otros activos ni otras frecuencias.
- Los márgenes de mejora sobre 1.0 en algunos paneles son muy pequeños y los intervalos de confianza del 95 % cruzan cero en varios casos (`blind`, `fresh`, `forward_oos_unseen`), por lo que la superioridad no es concluyente en todos los conjuntos.
- La cobertura del intervalo del 90 % se calibró con datos de mayo a junio de 2026; cambios de régimen de mercado posteriores pueden desviar la calibración.
- La señal de dirección a 5 minutos se sitúa en torno al 51-53 %, apenas por encima del azar, por lo que no debe usarse como estrategia de trading autónoma.
- No se detalla la composición del dataset de entrenamiento ni si hubo datos de las mismas fechas que los paneles de test; existe riesgo de fuga de información no verificable externamente.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí riesgo de sobreajuste en la proyección de cierre y de volatilidad; la versión 1.0 ya presentaba un sesgo de -1,15 pb hacia el cierre.
- La licencia `mistral-modified-mit` impone condiciones heredadas de Mistral; es necesario revisar el archivo `LICENSE` antes de uso comercial.
- El modelo base `mistralai/Timestral-5M` está cuantizado y el repositorio solo incluye ONNX; no hay pesos en safetensors para reentrenamiento directo, lo que dificulta el fine-tuning.
- La madurez del modelo es muy temprana: 48 descargas, 0 likes y fecha de publicación de 23 de diciembre de 2026.
- No se han publicado cifras de latencia ni throughput en CPU, lo que impide garantizar uso en producción de baja latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-intra-1.1
- Versión anterior Crystal Intra 1.0: https://huggingface.co/balllvin/crystal-intra-1.0
- Variante Alpha: https://huggingface.co/balllvin/crystal-intra-alpha
- Variante Beta: https://huggingface.co/balllvin/crystal-intra-beta
- Dataset de benchmarks: https://huggingface.co/datasets/balllvin/crystal-intra-benchmarks
- Modelo base: https://huggingface.co/mistralai/Timestral-5M
