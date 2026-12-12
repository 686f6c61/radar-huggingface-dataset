# balllvin/crystal-intra-beta

## Resumen

Crystal Intra Beta es un modelo de previsión de series temporales financieras publicado por el autor independiente balllvin el 12 de diciembre de 2026 como parte de la familia Crystal. Se presenta como el primer especialista intradiario de la familia: transforma barras completadas de cinco minutos en 12 distribuciones de retorno (horizontes de 5 a 60 minutos) y una previsión de riesgo a una hora. El modelo se construye sobre mistralai/Timestral-5M, un modelo base de 5 millones de parámetros, y se distribuye en formato ONNX y safetensors con 8,9 millones de parámetros totales.

El modelo resuelve un problema concreto: estimar la distribución del retorno logarítmico acumulado en pasos de cinco minutos hasta una hora para acciones y ETF del mercado estadounidense en sesión regular, junto con una estimación de volatilidad realizada derivada de los segundos momentos de los retornos individuales. Es relevante porque combina un backbone tipo transformer con una cabeza de cuantiles probabilística y publica una evaluación fuera de muestra con intervalos de confianza bootstrap, algo poco habitual en modelos financieros de este tamaño.

Se trata de una versión beta de investigación: según la propia model card, la previsión distribucional no superó la puerta de publicación y las llamadas direccionales de trading están deshabilitadas. El modelo no genera texto ni código; su única salida es numérica y orientada a forecasting financiero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de mistralai/Timestral-5M) con cabeza de cuantiles para series temporales |
| Parametros totales | 8.929.552 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre ventanas de barras de 5 minutos con 47 caracteristicas contextuales) |
| Tipos de cuantizacion | INT8 (runners Perf y Vol 1.0); no se detallan mas variantes |
| Idiomas soportados | No disponible (modelo numerico, sin capacidades linguisticas) |
| Licencia | mistral-modified-mit (licencia personalizada, etiquetada como "other") |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte del checkpoint mistralai/Timestral-5M y lo adapta a previsión de series temporales financieras. La salida es una distribución de cuantiles (21 cuantiles según la metrica de pinball loss) sobre 12 horizontes de retorno, más una estimación de volatilidad realizada calculada a partir de los segundos momentos de los retornos individuales de cinco minutos. El pipeline declarado es time-series-forecasting y la librería de inferencia es onnxruntime, lo que indica que el despliegue previsto es vía ONNX.

El ajuste fino se realizó sobre datos de julio a diciembre de 2026, con 160.072 ventanas en 114 fechas de trading para la evaluación held-out, y 12 símbolos completamente excluidos del ajuste y la selección (29.711 ventanas). No se especifica el número de tokens ni la composición completa del dataset de entrenamiento, y la model card advierte que el solapamiento con los datos de preentrenamiento del modelo base es desconocido. Se mencionan 47 características contextuales compartidas con los comparadores (empirical y LightGBM). No se documenta uso de RLHF ni DPO.

## Capacidades

- Previsión distribucional de retornos logarítmicos acumulados en 12 horizontes de cinco minutos hasta una hora.
- Estimación de volatilidad realizada a una hora a partir de los segundos momentos de retornos individuales.
- Detección de régimen de riesgo: con un umbral ilustrativo de 50 pb de volatilidad realizada a una hora, el modelo marcó el 26,9% de ventanas con una tasa de incumplimiento observada del 81,5% (frente al 9,9% en las no marcadas).
- Cobertura calibrada: el intervalo central del 90% cubrió el 90,61% de los resultados en la evaluación held-out.
- Operación sobre acciones y ETF del mercado estadounidense en sesión regular.
- Capacidad de ranking relativo de volatilidad dentro de cada símbolo (AUC medio de 0,856 frente a su mediana realizada de test).
- No soporta tool calling, agentes, generación de texto, visión ni audio.
- Llamadas direccionales de trading deshabilitadas por decisión del autor.

## Casos de uso

- Gestión de riesgo intradiario: el modelo estima la volatilidad realizada a una hora y permite marcar ventanas de riesgo elevado; con el umbral de 50 pb la tasa de incumplimiento observada fue del 81,5% en ventanas marcadas, lo que lo hace útil como filtro de exposición.
- Dimensionamiento de bandas de confianza: los intervalos del 10% al 90% permiten construir bandas de retorno esperado para una hora y calibrar stops o límites de pérdida con cobertura empírica del 90,61%.
- Investigación cuantitativa: sirve como generador de distribuciones predictivas para backtesting de estrategias que consuman cuantiles en lugar de una única predicción puntual.
- Comparación de modelos de forecasting: al publicar comparadores emparejados (empirical, LightGBM, Perf/Vol 1.0) con intervalos bootstrap, es útil como baseline reproducible para nuevos modelos intradiarios.
- Análisis sectorial: la model card muestra previsiones a las 10:00 para ETF sectoriales de energía, financieros, tecnología y salud, lo que permite comparar perfiles de riesgo entre sectores en la misma ventana temporal.
- Monitorización de régimen de mercado: la combinación de mediana y volatilidad estimada permite detectar horas con dispersión anómala respecto al propio historial del símbolo (AUC relativa de 0,856).
- Filtro previo a ejecución: aunque las llamadas direccionales están deshabilitadas, la señal de riesgo puede alimentar sistemas de ejecución que ajusten tamaño de posición según la volatilidad prevista.

## Benchmarks y rendimiento

Resultados held-out sobre 160.072 ventanas en 114 fechas de trading (1 de julio a 11 de diciembre de 2026).

| Comparador | Ventanas | Perdida Intra | Perdida par | Diferencia, IC 95% | MAE vol Intra | MAE vol par | Diferencia vol, IC 95% |
|---|---:|---:|---:|---:|---:|---:|---:|
| Empirical | 160.072 | 17,4978 | 17,6456 | [-0,183, -0,117] | 9,083 | 10,093 | [-1,097, -0,929] |
| LightGBM | 160.072 | 17,4978 | 17,4688 | [-0,006, +0,067] | 9,083 | 9,082 | [-0,030, +0,035] |
| Perf / Vol 1.0 | 2.046 | 17,8093 | 18,5819 | [-0,972, -0,580] | 9,080 | 10,762 | [-2,068, -1,357] |

La pérdida es dos veces la pinball loss media sobre 21 cuantiles y 12 horizontes, en puntos básicos logarítmicos. Los intervalos emparejados usan 3.000 muestras bootstrap circulares de cinco fechas consecutivas.

| Horizonte | Perdida de retorno | Cobertura 90% | Direccion sin empates | MAE vol RMS |
|---|---:|---:|---:|---:|
| 5 min | 7,851 | 90,30% | 51,52% | 8,349 |
| 15 min | 12,875 | 90,99% | 50,48% | 9,223 |
| 30 min | 17,664 | 90,66% | 49,85% | 10,135 |
| 60 min | 23,980 | 90,90% | 49,57% | 11,967 |

En los 12 símbolos excluidos del ajuste, la cobertura fue del 91,01% sobre 29.711 ventanas. La precisión direccional global fue del 49,90% en retornos no nulos, es decir, prácticamente aleatoria, motivo por el que las llamadas direccionales están deshabilitadas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (8,9 millones de parámetros); en INT8 el peso ronda los 9 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con soporte ONNX Runtime es suficiente (RTX 3060, RTX 4090, A100, H100). El cuello de botella no es el modelo sino el pipeline de datos.
- Cabe en GPU consumer y en CPU: el repo ocupa 0,1 GB y la inferencia declarada es onnxruntime, lo que permite ejecución en CPU.
- Opciones de despliegue: ONNX Runtime (librería declarada), safetensors para carga en frameworks compatibles. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Intra Beta | 8,9 M | No disponible | Transformer con cabeza de cuantiles | mistral-modified-mit | Hugging Face |
| LightGBM (comparador del autor) | No disponible | No aplica | Gradient boosting sobre 47 features | No disponible | Baseline interno |
| Empirical (comparador del autor) | No aplica | No aplica | Cuantiles historicos escalados | No aplica | Baseline interno |
| Perf / Vol 1.0 (familia Crystal) | No disponible | No disponible | Runners INT8 de la familia | No disponible | Familia Crystal |

Frente a LightGBM, la diferencia de pérdida no es concluyente (IC [-0,006, +0,067]) y la de volatilidad es prácticamente nula (IC [-0,030, +0,035]). Frente al comparador empírico y a Perf/Vol 1.0, las diferencias favorecen a Intra con intervalos que excluyen el cero. No se dispone de comparación con otros modelos públicos de forecasting intradiario en la información proporcionada.

## Limitaciones y advertencias

- La previsión distribucional no superó la puerta de publicación según la propia model card; es una versión beta de investigación.
- Las llamadas direccionales de trading están deshabilitadas: la precisión direccional es del 49,90%, indistinguible del azar.
- El solapamiento entre los datos de preentrenamiento del modelo base y los datos de evaluación es desconocido.
- Los resultados son simulaciones históricas, no rendimiento en producción.
- Los intervalos bootstrap no incluyen ajuste por comparaciones múltiples.
- El comparador Perf/Vol 1.0 tiene un holdout original de julio a octubre; las fechas posteriores pueden solaparse con sus datos de ajuste.
- La licencia mistral-modified-mit es personalizada y está etiquetada como "other": es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- El modelo solo cubre acciones y ETF estadounidenses en sesión regular; no se documentan otros mercados ni idiomas.
- El umbral relativo de volatilidad dentro de cada símbolo es solo para evaluación retrospectiva.
- No hay información sobre sesgos, alucinación (no aplica a generación de texto) ni latencia en producción.
- Riesgo de sobreajuste a las 114 fechas de evaluación y al periodo julio-diciembre de 2026.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/balllvin/crystal-intra-beta)
- [Vídeo de sesión (19 segundos)](https://huggingface.co/balllvin/crystal-intra-beta/resolve/main/assets/session.mp4)
- [Primera previsión (imagen)](https://huggingface.co/balllvin/crystal-intra-beta/resolve/main/assets/session.png)
- [Replay interactivo offline](https://huggingface.co/balllvin/crystal-intra-beta/resolve/main/assets/Crystal.html?download=true)
- [Modelo base mistralai/Timestral-5M](https://huggingface.co/mistralai/Timestral-5M)
