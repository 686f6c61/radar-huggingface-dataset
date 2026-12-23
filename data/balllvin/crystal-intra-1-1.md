# balllvin/crystal-intra-1.1

## Resumen

Crystal Intra 1.1 es un modelo de forecasting de series temporales financieras intradía desarrollado por el usuario balllvin, construido sobre el modelo base mistralai/Timestral-5M y distribuido en formato ONNX (onnxruntime) y safetensors. Su propósito es predecir, tras cada barra de cinco minutos completada, la distribución de retorno de la próxima hora, el retorno acumulado del día, el cierre proyectado y estimaciones de volatilidad realizada en cada horizonte (5, 15, 30 y 60 minutos, y hasta el cierre). Se entrenó sobre 277 instrumentos financieros (8,75 millones de anclas), frente a los 101 instrumentos de la versión 1.0, lo que supone una ampliación de 2,74 veces.

La relevancia de esta versión radica en las correcciones de calibración: la cobertura del intervalo del 90 % en la apertura de 5 minutos pasa del 84,3 % al 90,4 % en el panel ciego de 24 instrumentos, y el sesgo negativo de deriva en el horizonte de cierre se reduce de -1,15 pb a 0,000 pb. El modelo tiene 9.010.096 parámetros y ocupa 0,1 GB en el repositorio. Es una release de investigación: las señales de trading permanecen desactivadas (signal="abstain") y no se declaran beneficios en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base mistralai/Timestral-5M, orientado a series temporales) |
| Parametros totales | 9.010.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base aparece como quantized en los tags del Hub) |
| Idiomas soportados | No disponible (tarea de forecasting numérico, no de texto) |
| Licencia | mistral-modified-mit (etiquetada como "other" en el Hub) |
| Formato de pesos | ONNX (onnxruntime) y safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que deriva de mistralai/Timestral-5M, un modelo base de 5 millones de parámetros orientado a series temporales, y de que el conjunto final tiene 9.010.096 parámetros. El entrenamiento se realizó sobre 277 instrumentos (2,74 veces los 101 de la versión 1.0), con 8,75 millones de anclas. Entre las innovaciones técnicas documentadas destacan: sustitución de OneCycleLR (que en 1.0 se detenía en el paso 500 antes del pico) por decaimiento coseno completo con EMA de 0,998 y una ratio de learning rate readout/encoder de 10x (corrigiendo la ratio de 257x que invertía u_net < 0 en 12 de 13 horizontes en 1.0); validación cruzada de 5 folds bloqueada por fecha con árboles LightGBM; y calibración empírico-bayesiana ex-ante de tod_scale (5x13, segura para medias jornadas con rem ≤ 12) y vol_scale (2x13), ajustada estrictamente sobre el conjunto de calibración.

El modelo produce 77 previsiones en una sesión completa de trading, con calibración por hora del día y por régimen de volatilidad. Los paneles históricos (blind, fresh, test) son byte-idénticos a los de crystal-intra-1.0, y los intervalos de confianza se calculan con bootstrap circular de bloques de 5 días con 3.000 muestras (seed=73).

## Capacidades

- Forecasting de retorno a múltiples horizontes: 5, 15, 30 y 60 minutos, y hasta el cierre de sesión.
- Estimación de volatilidad realizada en cada horizonte.
- Intervalos de predicción calibrados (cobertura del 90 % por bucket horario y régimen de volatilidad).
- Actualización tras cada barra de cinco minutos completada a lo largo de la sesión.
- Calibración ex-ante por hora del día (tod_scale) y por volatilidad (vol_scale).
- Evaluación de riesgo con AUC de 0,8869 a 0,9644 según panel.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo numérico de series temporales.
- Señales de trading desactivadas por diseño (signal="abstain").

## Casos de uso

- Investigación cuantitativa de señales intradía: el modelo genera distribuciones de retorno a 5, 15, 30 y 60 minutos tras cada barra de cinco minutos, lo que permite estudiar la predictibilidad de retornos a corto plazo con intervalos calibrados (cobertura del 90 % verificada en el panel ciego).
- Gestión de riesgo intradía: las estimaciones de volatilidad realizada por horizonte (MAE mediana de 7,484 pb a 5 minutos y 11,292 pb a 60 minutos en el panel ciego) sirven para dimensionar posiciones y ajustar límites de pérdida.
- Calibración de modelos de ejecución: la predicción del cierre proyectado y del retorno acumulado del día permite evaluar estrategias de ejecución frente a una referencia flat (el modelo iguala a flat en MAE a 15, 30, 60 minutos y cierre en el panel ciego).
- Detección de regímenes de volatilidad: el AUC de riesgo de 0,8869 en blind y 0,9644 en unseen_v1_1 permite clasificar actualizaciones por nivel de riesgo y filtrar operaciones en entornos de alta volatilidad.
- Backtesting y validación fuera de muestra: los paneles forward_oos (189.728 actualizaciones, 352 instrumentos, 14-22 de diciembre) y unseen_v1_1 (208.053 actualizaciones, 24 instrumentos nuevos) permiten validar la estabilidad del modelo antes de cualquier uso en producción.
- Monitorización de deriva en producción: el sesgo medio por horizonte (0,000 pb a 15, 30, 60 minutos y cierre en blind) sirve como métrica de vigilancia para detectar degradación del modelo en datos nuevos.
- Selección de features para modelos propietarios: las salidas calibradas por hora del día y volatilidad pueden alimentarse como features en pipelines de modelos de riesgo o de asignación de capital.

## Benchmarks y rendimiento

Paneles de evaluación de Crystal Intra 1.1 (intervalos de confianza al 95 % con bootstrap circular de bloques de 5 días, 3.000 muestras, seed=73):

| Panel (actualizaciones, símbolos, fechas) | 1h Return Loss (1.1) | Δ vs 1.0 (CI95) | 1h Vol MAE (1.1) | Δ vs 1.0 (CI95) | 5m Dir (nz) | Close MAE - flat | Risk AUC |
|---|---:|---|---:|---|---:|---:|---:|
| blind (207.663, 24 no vistos, 114d) | 19,3396 | -0,0113 [-0,0230, +0,0010] | 9,9851 | -0,0700 [-0,1023, -0,0359] | 51,10 % | -0,0000 | 0,8869 |
| fresh (135.525, 16 no vistos, 114d) | 18,5393 | -0,0010 [-0,0115, +0,0102] | 9,7551 | +0,0073 [-0,0232, +0,0387] | 51,34 % | -0,0000 | 0,8877 |
| test_all (560.797, 65 mixtos, 114d) | 17,7515 | -0,0096 [-0,0239, +0,0059] | 9,0755 | -0,0473 [-0,0700, -0,0214] | 51,15 % | -0,0000 | 0,9433 |
| test_seen53 (53 vistos, 114d) | 18,0040 | -0,0103 | 9,1996 | -0,0478 | 51,18 % | +0,0000 | 0,9454 |
| test_unseen12 (12 no vistos, 114d) | 16,6433 | -0,0068 | 8,5310 | -0,0448 | 51,04 % | -0,0000 | 0,9321 |
| unseen_v1_1 (208.053, 24 nuevos, 114d) | 17,6895 | -0,0511 [-0,0767, -0,0255] | 9,2399 | -0,3817 [-0,4468, -0,3150] | 53,30 % | -0,0000 | 0,9644 |
| forward_oos_all (189.728, 352, 14-22 dic) | 16,5013 | -0,0300 [-0,0644, +0,0044] | 8,1259 | -0,1753 [-0,2606, -0,0900] | 52,31 % | +0,0000 | 0,9494 |
| forward_oos_unseen (40.425, 75 no vistos, 14-22 dic) | 17,1108 | -0,0109 [-0,0364, +0,0146] | 8,3677 | -0,0328 [-0,0921, +0,0264] | 51,53 % | -0,0000 | 0,9325 |

Precisión a corto plazo en el panel ciego de 24 instrumentos:

| Horizonte | Actualizaciones | MAE mediana | MAE flat | 1h/H Loss | Vol MAE | Dirección (nz) | Cobertura 90 % | Sesgo medio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 min | 207.663 | 12,188 | 12,188 | 8,380 | 7,484 | 51,10 % | 90,96 % | -0,001 |
| 15 min | 202.245 | 20,503 | 20,503 | 14,086 | 9,028 | 50,43 % | 91,04 % | +0,000 |
| 30 min | 194.118 | 28,254 | 28,254 | 19,433 | 9,962 | 50,21 % | 90,79 % | +0,000 |
| 60 min | 177.864 | 38,544 | 38,544 | 26,536 | 11,292 | 50,29 % | 91,27 % | +0,000 |
| Hasta cierre | 207.652 | 63,142 | 63,142 | 43,336 | 14,815 | 50,72 % | 90,38 % | -0,000 |

Referencia histórica de Alpha y Beta sobre subconjuntos emparejados de 1.0: en blind (172.448 filas), Alpha obtiene 1h rl = 18,6148, 1h vae = 9,7821, 5m dir = 51,29 %; Beta 18,5973, 9,8154 y 51,33 %; 1.0 18,5743, 9,6134 y 51,49 %. En fresh (38.694 filas): Alpha 18,2608, 9,6991, 51,36 %; Beta 18,2461, 9,7110, 51,90 %; 1.0 18,2353, 9,5625, 52,04 %. En test (160.072 filas): Alpha 17,4978, 9,0830, 51,52 %; Beta 17,4924, 9,1441, 51,58 %; 1.0 17,4737, 8,9619, 51,59 %. En blind (207.663 filas), 1.1 supera a No-Change Flat en MAE a 5 minutos (12,1877 frente a 12,1879) e iguala a flat (-0,0000 pb) a 15, 30, 60 minutos y cierre, frente al error de +0,125 pb en cierre de 1.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 9.010.096 parámetros (aproximadamente 36 MB en FP32 y 18 MB en FP16), el modelo es muy pequeño y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican. Por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU sería suficiente; no hay datos de latencia ni throughput publicados.
- Cabe en GPU consumer: sí, por tamaño de parámetros (9 millones), aunque no se aportan mediciones de rendimiento.
- Opciones de despliegue: onnxruntime (librería declarada en el Hub) y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Intra 1.1 | 9.010.096 | No disponible | blind: 1h RL 19,3396, 5m dir 51,10 %, Risk AUC 0,8869 | mistral-modified-mit | Hugging Face (balllvin/crystal-intra-1.1) |
| Crystal Intra 1.0 | No disponible | No disponible | blind: 1h RL 18,5743 (subconjunto emparejado), 5m dir 51,29 % | mistral-modified-mit | Hugging Face (balllvin/crystal-intra-1.0) |
| Crystal Intra Alpha | No disponible | No disponible | blind: 1h RL 18,6148, 5m dir 51,29 % | no disponible | Hugging Face (balllvin/crystal-intra-alpha) |
| Crystal Intra Beta | No disponible | No disponible | blind: 1h RL 18,5973, 5m dir 51,33 % | no disponible | Hugging Face (balllvin/crystal-intra-beta) |

No se dispone de comparativas frente a modelos de forecasting de series temporales ajenos a esta familia.

## Limitaciones y advertencias

- Release de investigación: las señales de trading están desactivadas (signal="abstain") y no se declaran beneficios en vivo.
- Los deltas de 1h return loss en blind (-0,0113), fresh (-0,0010) y test_all (-0,0096) tienen intervalos de confianza al 95 % que cruzan cero; en fresh, el delta de vol MAE (+0,0073) también cruza cero.
- La precisión direccional a 5 minutos es marginal: 51,10 % en blind (frente a 51,29 % de 1.0, con CI95 [-0,40, +0,04] pp), y en horizontes de 15, 30 y 60 minutos la dirección no supera el 50,43 %.
- En el panel ciego, el MAE a 15, 30 y 60 minutos y cierre iguala al de la referencia flat, sin mejora en error absoluto de retorno.
- El sesgo negativo de deriva en el cierre se reduce a 0,000 pb, pero la cobertura del 90 % en la hora de cierre es del 86,5 % y en el cuarto de alta volatilidad del 87,8 %, por debajo del 90 % nominal.
- No hay información sobre sesgos, idiomas ni riesgos de alucinación: es un modelo numérico, no generativo de texto.
- Licencia mistral-modified-mit: es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones exactas de uso comercial, ya que el Hub la etiqueta como "other".
- El modelo no ha sido validado en instrumentos fuera de los paneles descritos; la generalización a otros mercados o activos no está demostrada.
- Sin datos de latencia ni throughput, no se puede garantizar su viabilidad en despliegues de baja latencia sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/crystal-intra-1.1
- Crystal Intra 1.0: https://huggingface.co/balllvin/crystal-intra-1.0
- Crystal Intra Alpha: https://huggingface.co/balllvin/crystal-intra-alpha
- Crystal Intra Beta: https://huggingface.co/balllvin/crystal-intra-beta
- Dataset de benchmarks 1.0: https://huggingface.co/datasets/balllvin/crystal-intra-benchmarks
- Modelo base: mistralai/Timestral-5M (referenciado en los metadatos del Hub; no se proporciona URL directa en la información disponible)
