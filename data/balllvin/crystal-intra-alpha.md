# balllvin/crystal-intra-alpha

## Resumen

Crystal Intra Alpha es un modelo de prediccion de series temporales financieras desarrollado por el usuario balllvin, especializado en prevision intraday de rentabilidades acumuladas en pasos de cinco minutos hasta un horizonte de una hora para acciones y ETF del mercado estadounidense en sesion regular. Se presenta como el primer especialista intraday de la familia Crystal y deriva del modelo base mistralai/Timestral-5M, un transformer de serie temporal de Mistral AI, sobre el que se ha realizado un ajuste fino especifico para el dominio bursatil.

El modelo genera 12 distribuciones de rentabilidad (cuantiles en 12 horizontes) y una prevision de riesgo a una hora, estimando la volatilidad realizada a partir de los segundos momentos de las rentabilidades individuales de cinco minutos. Su salida no es una prediccion puntual de precio sino una distribucion condicional con intervalos, lo que lo hace util para evaluacion de riesgo y no para senales direccionales de trading, que el propio autor ha deshabilitado.

Se trata de una version de investigacion publicada el 12 de diciembre de 2026 que no supero la puerta de validacion para prevision distribucional, con pesos sin cambios respecto a la version anterior denominada Crystal Intra Beta. Es relevante por su enfoque en calibracion de intervalos y evaluacion estadistica rigurosa con bootstrapping circular, aunque su naturaleza experimental y su limitada documentacion sobre datos de entrenamiento exigen cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de serie temporal (derivado de mistralai/Timestral-5M) |
| Parametros totales | 8.929.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de 5 minutos hasta 1 hora, 12 horizontes) |
| Tipos de cuantizacion | INT8 (runners Perf y Vol 1.0 citados); no se detallan mas formatos |
| Idiomas soportados | no disponible |
| Licencia | mistral-modified-mit |
| Formato de pesos | safetensors, ONNX (libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo se construye sobre mistralai/Timestral-5M, un transformer de prevision de series temporales de Mistral AI con 8,93 millones de parametros. Sobre esta base se ha realizado un ajuste fino orientado a producir 12 distribuciones cuantilicas de rentabilidad logaritmica acumulada en pasos de cinco minutos hasta una hora, ademas de una estimacion de volatilidad realizada derivada de los segundos momentos de las rentabilidades individuales. La salida se evalua mediante pinball loss en 21 cuantiles y 12 horizontes.

El entrenamiento utiliza 47 caracteristicas contextuales segun se describe en la comparacion con LightGBM, que aprende escala y deriva sobre el mismo conjunto de caracteristicas. El autor indica que los datos de preentrenamiento podrian solaparse con los de evaluacion, aunque afirma que todas las fechas de test quedaron fuera del ajuste fino de Intra. No se especifica el numero de tokens ni la composicion exacta del dataset de ajuste. La validacion se realizo sobre 160.072 ventanas en 114 fechas de trading entre el 1 de julio y el 11 de diciembre de 2026, con 12 simbolos excluidos de todo el proceso de ajuste y seleccion (29.711 ventanas). La innovacion principal es el enfoque en calibracion distribucional con intervalos de confianza bootstrap y una puerta de validacion que exige cota superior de la diferencia de perdida por debajo de cero frente a cada comparador.

## Capacidades

- Prevision de rentabilidad logaritmica acumulada en 12 horizontes de cinco minutos hasta una hora para acciones y ETF estadounidenses en sesion regular.
- Generacion de distribuciones cuantilicas (mediana e intervalos del 10 al 90 por ciento) en lugar de predicciones puntuales.
- Estimacion de volatilidad realizada a una hora a partir de los segundos momentos de las rentabilidades de cinco minutos.
- Clasificacion de regimen de riesgo: con un umbral ilustrativo de 50 puntos basicos de volatilidad realizada a una hora, el modelo marco el 26,9 por ciento de las ventanas, con tasas de incumplimiento observadas del 81,5 por ciento cuando marco y del 9,9 por ciento cuando no (ROC AUC de 0,940 global y 0,930 en simbolos excluidos).
- Capacidad de ranking relativo de horas dentro de un mismo simbolo (AUC medio de 0,856 frente a la mediana realizada de test del propio simbolo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de regresion de series temporales, no un LLM generativo.
- Capacidades multilingues no aplicables.
- Llamadas direccionales de trading deshabilitadas por el autor.

## Casos de uso

- Gestion de riesgo intraday en mesas de trading: el modelo proporciona intervalos del 10 al 90 por ciento de rentabilidad acumulada a una hora, utiles para dimensionar stops y limites de exposicion sin depender de una senal direccional.
- Filtrado de regimen de volatilidad: con el umbral de 50 pb, el modelo identifica ventanas de alta volatilidad con una tasa de acierto del 81,5 por ciento, lo que permite activar protocolos de reduccion de tamano de posicion.
- Evaluacion de estrategias de ejecucion: al predecir la distribucion de rentabilidad a 5, 15, 30 y 60 minutos, permite estimar el coste de oportunidad de distintos horizontes de ejecucion de ordenes.
- Investigacion cuantitativa y backtesting: sirve como componente de un pipeline de simulacion historica para comparar estrategias de cobertura o de market making condicionadas a la volatilidad prevista.
- Monitorizacion de carteras de ETF sectoriales: el modelo se aplico a ETF de energia, financieros, tecnologia y salud, permitiendo previsiones por sector a las 10:00 ET con observacion a las 11:00.
- Benchmarking de modelos de prevision: el autor publica predicciones y puntuaciones por prevision en un dataset de benchmarks, lo que permite reproducir comparaciones frente a metodos empiricos y LightGBM.
- Analisis de riesgo de cola: los cuantiles extremos (percentiles 10 y 90) permiten estimar la probabilidad de movimientos fuera de rango, como el observado el 11 de diciembre de 2026 a las 10:00 ET (+79,4 pb frente a un limite superior de +64,4 pb).

## Benchmarks y rendimiento

Resultados en held-out sobre 160.072 ventanas y 114 fechas de trading (1 de julio a 11 de diciembre de 2026). La perdida es dos veces la pinball loss media en 21 cuantiles y 12 horizontes, en puntos basicos logaritmicos. La MAE de volatilidad mide el error absoluto de la mediana de volatilidad realizada. Menor es mejor; las diferencias negativas favorecen a Intra.

| Comparador | Ventanas | Perdida Intra | Perdida par | Diferencia, IC 95% | MAE vol Intra | MAE vol par | Diferencia vol, IC 95% |
|---|---:|---:|---:|---|---:|---:|---|
| Empirico | 160.072 | 17,4978 | 17,6456 | [-0,183, -0,117] | 9,083 | 10,093 | [-1,097, -0,929] |
| LightGBM | 160.072 | 17,4978 | 17,4688 | [-0,006, +0,067] | 9,083 | 9,082 | [-0,030, +0,035] |
| Perf / Vol 1.0 | 2.046 | 17,8093 | 18,5819 | [-0,972, -0,580] | 9,080 | 10,762 | [-2,068, -1,357] |

Cobertura del intervalo central del 90 por ciento: 90,61 por ciento global. Direccion mediana correcta en el 49,90 por ciento de rentabilidades no nulas.

| Horizonte | Perdida de rentabilidad | Cobertura 90% | Direccion excluyendo empates | MAE vol RMS |
|---|---:|---:|---:|---:|
| 5 min | 7,851 | 90,30% | 51,52% | 8,349 |
| 15 min | 12,875 | 90,99% | 50,48% | 9,223 |
| 30 min | 17,664 | 90,66% | 49,85% | 10,135 |
| 60 min | 23,980 | 90,90% | 49,57% | 11,967 |

En los 12 simbolos excluidos de todo el ajuste y seleccion (29.711 ventanas) la cobertura fue del 91,01 por ciento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamano de 8,93 millones de parametros; en INT8 aproximadamente 9 MB de pesos mas overhead de runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090 o incluso CPU. Para despliegue de baja latencia en produccion se puede usar T4 o L4.
- Cabe en GPU consumer y en CPU sin problema.
- Opciones de despliegue: ONNX Runtime (libreria declarada), safetensors con frameworks compatibles; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano, se espera latencia de milisegundos por ventana en GPU y de decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Intra Alpha | 8,93 M | 12 horizontes de 5 min hasta 1 h | Prevision distribucional intraday | mistral-modified-mit | Hugging Face (0 descargas) |
| LightGBM (comparador del autor) | no disponible | mismas 47 caracteristicas | Regresion por gradiente boosting | no disponible | Comparador interno |
| Perf / Vol 1.0 (Crystal) | no disponible | ventanas de 5 min | Runners INT8 de rentabilidad y volatilidad | mistral-modified-mit | Hugging Face (balllvin/crystal-intra-1.0) |
| Empirico (comparador del autor) | no aplica | cuantiles historicos escalados | Estadistica descriptiva | no aplica | Comparador interno |

No se dispone de comparacion con otros modelos publicos de prevision de series temporales financieras en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no supero la puerta de validacion para prevision distribucional segun el propio autor; es una version de investigacion, no un producto listo para produccion.
- Las llamadas direccionales de trading estan deshabilitadas: la direccion mediana solo fue correcta en el 49,90 por ciento de los casos, practicamente aleatoria.
- El intervalo del 90 por ciento puede romperse: el 11 de diciembre de 2026 a las 10:00 ET la rentabilidad observada (+79,4 pb) quedo fuera del limite superior (+64,4 pb), lo que recuerda que el borde de la banda no es un techo de precio.
- Posible solapamiento entre datos de preentrenamiento y evaluacion, segun admite el autor; la comparacion con Perf y Vol 1.0 puede incluir fechas posteriores a su ajuste original (julio a octubre).
- Las diferencias frente a LightGBM no son concluyentes: el intervalo de confianza de la diferencia de perdida cruza cero ([-0,006, +0,067]).
- Las diferencias de volatilidad tipica entre simbolos pueden inflar el ROC AUC global (0,940); el AUC intra-simbolo es inferior (0,856).
- Todas las cifras son simulaciones historicas, no resultados en vivo.
- Restricciones de licencia: mistral-modified-mit, con nombre "other"; conviene revisar el archivo LICENSE antes de uso comercial.
- Ambito limitado a acciones y ETF estadounidenses en sesion regular; no cubre otros mercados ni horarios extendidos.
- Sin documentacion sobre sesgos, composicion del dataset de ajuste ni numero de tokens de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-intra-alpha
- Dataset de benchmarks: https://huggingface.co/datasets/balllvin/crystal-intra-benchmarks
- Modelo Rolling Intra 1.0: https://huggingface.co/balllvin/crystal-intra-1.0
- Video de sesion (19 segundos): https://huggingface.co/balllvin/crystal-intra-alpha/resolve/main/assets/session.mp4
- Replay interactivo offline: https://huggingface.co/balllvin/crystal-intra-alpha/resolve/main/assets/Crystal.html?download=true
- Modelo base: https://huggingface.co/mistralai/Timestral-5M
