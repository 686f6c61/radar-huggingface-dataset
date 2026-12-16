# leonpham1208/stitch-blockbase

## Resumen

STITCH (Shortest-path Transplantation of Interchangeable Time-series blocks with Calibrated Hedging) es un sistema de forecasting de series temporales de caracter modular desarrollado por el autor leonpham1208. En lugar de entrenar un unico modelo monolitico, STITCH compone un predictor a partir de segmentos contiguos de bloques residuales preentrenados (los llamados "donor blocks") mediante una busqueda exacta del camino mas corto de orden k sobre un grafo de segmentos.

Este repositorio aloja el pool de bloques preentrenados: 435 modelos de forecasting cuyos bloques residuales comparten una interfaz comun, de modo que cualquier bloque puede trasplantarse a cualquier otro modelo de la misma forma. El pool cubre arquitecturas MLP (2,1 M de parametros), LSTM (2,5 M) y Attention (2,5 M), con contextos de 64 a 2048 pasos y horizontes de prediccion de 96 a 720.

Su relevancia actual reside en el enfoque de aprendizaje continuo: STITCH recalibra solo cuando una cola virtual presupuestada detecta un aumento de la perdida (drift trigger) y alterna entre una red adaptada y una red de reserva mediante hedging calibrado. Esto lo hace adecuado para escenarios donde la distribucion de la serie cambia con el tiempo y no es viable reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque residual con dos capas LSTM (cuerpo LSTM de STITCH); el pool incluye tambien MLP y Attention |
| Parametros totales | 2,5 M (LSTM, cuerpo usado por STITCH); 2,1 M (MLP); 2,5 M (Attention) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64, 128, 256, 512, 1024 y 2048 pasos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numerico de series temporales); no disponible como dato de idioma |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, state dict) acompanado de `record.json` |

## Arquitectura y entrenamiento

Cada modelo del pool tiene 6 bloques residuales que operan sobre un flujo compartido de 512 pasos. El bloque l muestrea el flujo con stride 2^(6-l), lo trocea en parches de longitud 16, los embebe a anchura 64, aplica una LSTM de dos capas con dropout 0,1 y escribe el resultado de forma residual. La cabeza de prediccion es lineal. El tratamiento de canales es independiente por variate: un variate por pasada forward.

El proceso de entrenamiento tiene dos fases. En la fase de preentrenamiento se entrenan modelos de bloques y se anaden al pool congelado. En linea, la red servida predice cada periodo, la perdida y las ventanas etiquetadas entran en un reservoir, y el disparador de drift se activa cuando el incremento de perdida supera el umbral de la cola. Una calibracion ajusta los bloques, el block stitching devuelve la red sobre el camino mas corto del grafo de segmentos y el hedge sirve la trayectoria con menor perdida suavizada. El pool contiene 360 modelos del grupo ett-weather (ETTh1, ETTh2, ETTm1, ETTm2, Weather), 75 del grupo time-mmd (Economy, Energy, Security, SocialGood, Traffic) y 24 del grupo time-mmd-fm (Timestral-5M + MiniLM, STITCH FM con calibracion por ancla).

## Capacidades

- Forecasting de series temporales univariantes y multivariantes con tratamiento channel-independent.
- Horizontes de prediccion de 96, 192, 336 y 720 pasos en ETT y Weather; horizontes de 6 a 48 en Time-MMD.
- Contextos de entrada de 64 a 2048 pasos segun la configuracion del modelo.
- Aprendizaje continuo en linea con deteccion de drift mediante cola virtual presupuestada.
- Recalibracion selectiva de bloques y hedging entre red adaptada y red de reserva.
- Transplantabilidad de bloques entre modelos de la misma forma (interfaz comun de bloques residuales).
- Tareas de imputacion y deteccion de outliers en los datasets SMD, MSL, SMAP y SWaT.
- Soporte de dominios multiples: energia, transporte, naturaleza, cloud ops, finanzas, web y social good.

## Casos de uso

- Prediccion de demanda energetica en redes electricas: el modelo puede operar con contextos de hasta 2048 pasos sobre datos de 15 minutos a 1 hora (ETT, Electricity, Solar, London Smart Meters) y adaptarse cuando cambia el regimen estacional mediante el disparador de drift.
- Monitorizacion de infraestructura cloud: con los modelos entrenados sobre Azure VM Traces, Borg Cluster Data y Alibaba Cluster Trace se pueden predecir metricas de carga y detectar anomalias en series de 5 minutos y 1 hora.
- Prediccion de trafico y movilidad: los modelos de Time-MMD (dominio Traffic) y los datasets de transporte (Taxi, Uber TLC, Q-Traffic, Mexico City Bikes) permiten forecasting a horizontes cortos con lookback de 36 o 96 pasos.
- Deteccion de anomalias en sistemas industriales: los modelos del pool cubren SMD, MSL, SMAP y SWaT para tareas de outlier detection, utiles en mantenimiento predictivo y seguridad de plantas.
- Forecasting financiero con datos de alta frecuencia: MTBench Finance (2993 series a 5 minutos y 1 hora) y Time-MMD Economy permiten construir predictores por variate sin compartir parametros entre canales.
- Aprendizaje continuo en produccion: el mecanismo de reservoir, cola virtual y hedging esta disenado para servir un modelo fijo en test y actualizarlo con flujos de 100 periodos (20 en Time-MMD, 40 en Energy) donde las etiquetas llegan H pasos despues.
- Investigacion en modular deep learning: el pool de 435 modelos con interfaz comun sirve como banco de pruebas para experimentos de composicion de bloques, busqueda de caminos y estrategias de recalibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el setup de evaluacion (horizontes H en {96, 192, 336, 720} para ETT/Weather; lookback 36 con H en {6, 12, 18} para dominios mensuales de Time-MMD y lookback 96 con H en {12, 24, 48} para Energy; inferencia con modelo compuesto una vez y fijo en test; modelo continuo actualizado con flujos de 100 periodos, 20 en Time-MMD y 40 en Energy) pero no incluye cifras de MASE, MSE, MAE ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de modelos de 2,1 a 2,5 M de parametros, la huella en precision completa es de aproximadamente 10 MB por modelo; el repositorio completo ocupa 4,6 GB por alojar los 435 modelos.
- GPU recomendadas: cualquier GPU consumer es suficiente para un modelo individual; para servir el pool completo o ejecutar la busqueda de caminos sobre muchos modelos conviene una GPU con al menos 16 GB (RTX 4090, A100, H100) o incluso CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia de un unico modelo.
- Opciones de despliegue: PyTorch nativo (los pesos son `model.pt` en state dict); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Horizontes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STITCH (este repo) | 2,1-2,5 M por modelo, pool de 435 | 64-2048 | 96-720 (ETT/Weather), 6-48 (Time-MMD) | MIT | Hugging Face + GitHub |
| Timestral-5M + MiniLM (incluido en time-mmd-fm) | No disponible | 36, 96 | 6-48 | No disponible | Dentro del mismo repo |
| TimeBlocks (referencia para deteccion de outliers) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar STITCH con alternativas externas de la misma categoria (por ejemplo, modelos fundacionales de series temporales como TimesFM, Chronos o Moirai); no se han incluido cifras de rendimiento ni especificaciones de esos modelos en la model card.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a alternativas no puede verificarse con datos.
- El modelo es channel-independent: procesa un variate por pasada forward, lo que puede limitar la captura de dependencias cruzadas entre canales.
- Los horizontes y contextos estan fijados por configuracion; usar un horizonte distinto a los entrenados (96, 192, 336, 720 o 6-48) requiere reentrenamiento o recalibracion.
- El mecanismo de aprendizaje continuo asume que las etiquetas llegan H pasos despues de cada ventana; en escenarios con retraso de etiquetado mayor el disparador de drift puede no funcionar como se espera.
- El pool esta orientado a los datasets incluidos (ETT, Weather, Time-MMD y los de deteccion de outliers); el rendimiento en dominios no representados no esta documentado.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es un proyecto reciente y poco validado por la comunidad.
- No se especifican tecnicas de cuantizacion ni formatos alternativos a PyTorch, lo que limita el despliegue en entornos que no usen PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/leonpham1208/stitch-blockbase
- Repositorio GitHub: https://github.com/LeonStandford/STITCH
- Carpeta ett-weather: https://huggingface.co/leonpham1208/stitch/tree/main/ett-weather
- Carpeta time-mmd: https://huggingface.co/leonpham1208/stitch/tree/main/time-mmd
- Carpeta time-mmd-fm: https://huggingface.co/leonpham1208/stitch/tree/main/time-mmd-fm
