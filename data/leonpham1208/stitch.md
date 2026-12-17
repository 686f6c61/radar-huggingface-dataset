# leonpham1208/stitch

## Resumen

STITCH (Shortest-path Transplantation of Interchangeable Time-series blocks with Calibrated Hedging) es un sistema de forecasting de series temporales modular desarrollado por leonpham1208. Su propuesta no es un unico modelo, sino un pool congelado de 435 modelos de prediccion cuyos bloques residuales comparten una interfaz comun, de modo que cualquier bloque puede trasplantarse a cualquier otro modelo de la misma forma. En tiempo de ejecucion, STITCH compone un predictor a partir de segmentos contiguos de bloques donantes mediante una busqueda exacta del k-camino mas corto, recalibra solo cuando una cola virtual con presupuesto detecta un aumento de la perdida y alterna (hedging) entre una red adaptada y una red de reserva.

El pool contiene tres arquitecturas (MLP de 2,1 M de parametros, LSTM de 2,5 M y Attention de 2,5 M), con 6 bloques residuales por modelo sobre un flujo compartido de 512 pasos, contextos de 64 a 2048 y horizontes de 96 a 720. STITCH usa el cuerpo LSTM. El repositorio ocupa 4,6 GB y se distribuye bajo licencia MIT.

Es relevante porque aborda dos problemas practicos del forecasting en produccion: la adaptacion continua ante deriva de distribucion sin reentrenar el modelo completo, y la reutilizacion de modelos preentrenados sobre dominios distintos (energia, transporte, clima, economia) mediante composicion de bloques en lugar de fine-tuning global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no; bloques residuales con cuerpo LSTM de dos capas (dropout 0,1) y cabeza lineal. Pool con arquitecturas MLP (2,1 M), LSTM (2,5 M) y Attention (2,5 M) |
| Parametros totales | 2,1 M (MLP), 2,5 M (LSTM), 2,5 M (Attention). STITCH usa el cuerpo LSTM de 2,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64, 128, 256, 512, 1024 y 2048 pasos (Time-MMD: 36 y 96; time-mmd-fm: 36 y 96) |
| Tipos de cuantizacion | No disponible (pesos en `model.pt`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | No disponible (modelo numerico de series temporales; la variante time-mmd-fm incorpora MiniLM para texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`model.pt`) acompanado de `record.json` con metadatos y perdida de validacion |

## Arquitectura y entrenamiento

Cada modelo del pool tiene 6 bloques residuales sobre un flujo compartido de 512 pasos. El bloque l muestrea el flujo con stride 2^(6-l), lo trocea en parches de longitud 16, los embebe a anchura 64, pasa el resultado por una LSTM de dos capas con dropout 0,1 y escribe la salida de forma residual. La cabeza es lineal y el tratamiento de canales es channel-independent: una variada por pasada forward. Los horizontes cubiertos son 96, 192, 336 y 720 en ETT y Weather, y 6 a 48 en Time-MMD.

El entrenamiento tiene dos fases. En la fase de preentrenamiento se entrenan modelos de bloques y se anaden al pool congelado. En la fase online, la red servida predice cada periodo, la perdida y las ventanas etiquetadas entran en un reservoir, y el disparador de deriva se activa cuando el incremento de perdida supera el umbral de la cola. Entonces una calibracion ajusta los bloques, el block stitching devuelve la red sobre el camino mas corto del grafo de segmentos y el hedge sirve la pista con menor perdida suavizada. La variante time-mmd-fm usa Timestral-5M + MiniLM con calibracion por ancla.

El pool se organiza en tres carpetas: `ett-weather/` (ETTh1, ETTh2, ETTm1, ETTm2 y Weather; 360 modelos), `time-mmd/` (Economy, Energy, Security, SocialGood y Traffic; 75 modelos) y `time-mmd-fm/` (24 modelos). Cada carpeta de modelo se nombra `forecasting-<dataset>-<architecture>-c<context>-h<horizon>-p6`. El repositorio menciona tambien SMD, MSL, SMAP y SWaT para deteccion de outliers, y una lista amplia de datasets considerados (Electricity, KDD Cup 2018, M4, Solar, Taxi, London Smart Meters, Alibaba Cluster Trace, entre otros). No se indica el numero de tokens ni el volumen exacto de datos de entrenamiento.

## Capacidades

- Prediccion de series temporales univariadas y multivariadas con tratamiento channel-independent (una variada por pasada).
- Multiples horizontes de prediccion: 96, 192, 336 y 720 pasos en ETT y Weather; 6, 12, 18 en dominios mensuales de Time-MMD; 12, 24 y 48 en Energy.
- Multiples longitudes de contexto: de 64 a 2048 pasos.
- Imputacion de valores faltantes en ETT y Weather.
- Deteccion de outliers en SMD, MSL, SMAP y SWaT (segun los datasets listados en la model card).
- Aprendizaje continuo online: actualizacion mientras el test llega como flujo de 100 periodos (20 en Time-MMD, 40 en Energy), con etiquetas disponibles H pasos despues de cada ventana.
- Composicion modular de modelos mediante busqueda exacta del k-camino mas corto en un grafo de segmentos.
- Hedging entre red adaptada y red de reserva segun la perdida suavizada.
- Capacidades de texto limitadas a la variante time-mmd-fm (MiniLM), orientadas a series con informacion textual asociada.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de vision o audio.

## Casos de uso

- Prediccion de carga electrica en redes de distribucion: los modelos `ett-weather/` cubren contextos de hasta 2048 pasos y horizontes de 720, adecuados para planificacion horaria y diaria de demanda con datos de 15 minutos o 1 hora.
- Mantenimiento predictivo de flotas de servidores y clusters: los modelos entrenados sobre Azure VM Traces, Borg Cluster Data y Alibaba Cluster Trace permiten anticipar picos de uso de recursos con actualizacion continua ante cambios de carga.
- Gestion de trafico y movilidad urbana: los modelos de Time-MMD (dominio Traffic) y de los datasets de Taxi, Uber TLC y Q-Traffic sirven para predecir volumen de viajes con horizontes cortos (6 a 48 pasos) y recalibracion online.
- Monitorizacion de infraestructura critica con deteccion de anomalias: los datos SMD, MSL, SMAP y SWaT habilitan deteccion de outliers en telemetria industrial y de servidores combinada con el forecasting.
- Prevision de variables meteorologicas: los modelos de Weather (10 minutos, 21 variables) permiten predicciones a corto y medio plazo con contextos largos.
- Analisis economico y de indicadores sociales: la carpeta `time-mmd/` incluye dominios Economy, Security y SocialGood con frecuencia mensual, util para informes y planificacion a medio plazo.
- Adaptacion a deriva de distribucion en produccion: el mecanismo de cola virtual con presupuesto dispara recalibracion solo cuando la perdida sube, evitando reentrenamientos innecesarios en pipelines de forecasting continuo.
- Investigacion en composicion modular de modelos: el pool de 435 modelos con interfaz comun permite experimentar con trasplante de bloques y busqueda de caminos sin entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el setup de evaluacion (horizontes y tamanos de flujo de test para el modo continuo) y menciona que los resultados se promedian sobre horizontes, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni de metricas de forecasting como MSE o MAE. Tampoco hay comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 2,1 a 2,5 M de parametros por modelo, la huella en memoria de pesos es de aproximadamente 10 MB en fp32 y 5 MB en fp16, muy por debajo de cualquier GPU consumer; el coste dominante es el tamano del pool completo (4,6 GB en disco) si se carga entero.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente para un modelo individual. No se especifican GPU objetivo en la documentacion.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual (RTX 3060, RTX 4090, etc.), dado el tamano de los modelos individuales.
- Opciones de despliegue: PyTorch (libreria declarada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STITCH (este) | 2,1-2,5 M por modelo; pool de 435 modelos | 64-2048 pasos | Forecasting modular con composicion de bloques y aprendizaje continuo | MIT | Hugging Face + GitHub |
| Modelos de la familia ETT/Weather convencionales (p. ej. baselines tipo PatchTST, DLinear) | No disponible en la informacion | No disponible | Forecasting supervisado estatico | Variable | Publica |
| Time-MMD baselines | No disponible en la informacion | No disponible | Forecasting multimodal con texto | Variable | Publica |
| Timestral-5M + MiniLM (usado en time-mmd-fm) | No disponible | 36 y 96 | Forecasting con texto | No disponible | Referenciado en la model card |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados, por lo que no es posible verificar el rendimiento frente a alternativas.
- El modelo es channel-independent: procesa una variada por pasada, lo que puede limitar la captura de dependencias cruzadas entre variables.
- El repositorio ocupa 4,6 GB y contiene 435 modelos; cargar el pool completo en memoria puede ser costoso en entornos con recursos limitados.
- La documentacion no detalla el volumen ni la composicion exacta de los datos de entrenamiento, lo que dificulta evaluar sesgos y cobertura.
- La variante time-mmd-fm depende de MiniLM para texto; el soporte multilingue de esa parte no esta documentado.
- El aprendizaje continuo requiere etiquetas con retardo H pasos, lo que introduce latencia en la adaptacion.
- Aunque la licencia MIT permite uso comercial, no se documentan garantias ni condiciones adicionales sobre los datasets de origen (algunos, como ciertos traces de clusters, pueden tener sus propias restricciones de uso).
- El modelo no tiene capacidades de generacion de texto, codigo, vision ni agentes; su ambito es exclusivamente el forecasting numerico de series temporales.
- No se documentan tecnicas de cuantizacion ni formatos alternativos a PyTorch, lo que limita el despliegue en entornos no PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/leonpham1208/stitch
- Repositorio GitHub: https://github.com/LeonStandford/STITCH
- Carpeta ett-weather: https://huggingface.co/leonpham1208/stitch/tree/main/ett-weather
- Carpeta time-mmd: https://huggingface.co/leonpham1208/stitch/tree/main/time-mmd
- Carpeta time-mmd-fm: https://huggingface.co/leonpham1208/stitch/tree/main/time-mmd-fm
