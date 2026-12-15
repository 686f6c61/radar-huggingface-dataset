# balllvin/crystal-intra-beta

## Resumen

Crystal Intra Beta es un modelo de series temporales orientado a la previsión intradía de retornos y volatilidad realizada en activos cotizados en EE. UU. (acciones y ETF), desarrollado por el usuario balllvin. Se construye sobre el modelo base mistralai/Timestral-5M y se distribuye en formato ONNX para su ejecución con onnxruntime, con un total de 8.945.104 parámetros y un tamaño de repositorio de 0,1 GB.

El modelo genera previsiones distribucionales (cuantiles) del retorno logarítmico acumulado en pasos de cinco minutos hasta una hora, usando únicamente barras completas de precio y volumen, con la opción de incorporar barras sincronizadas del ETF SPY. La volatilidad se deriva de los segundos momentos de los retornos individuales predichos. La versión Beta añade shocks de mercado simultáneos, volumen relativo y variables de hora del día respecto a la versión alpha, y ajusta la forma de las colas con un conjunto de calibración separado.

Se trata de una publicación de investigación (12 de diciembre de 2026) con descargas muy limitadas (44) y sin likes. La propia model card advierte de que la regla de entrada larga perdió una media de 51,05 puntos básicos por operación en 410 entradas simuladas tras costes asumidos, por lo que las señales direccionales de trading están desactivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de series temporales derivado de mistralai/Timestral-5M; detalles internos no especificados) |
| Parametros totales | 8.945.104 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (ventana de previsión de 12 horizontes de 5 minutos = 1 hora; contexto de entrada no especificado) |
| Tipos de cuantizacion | No disponible (se mencionan runners INT8 de modelos comparables Perf y Vol 1.0, no de este modelo) |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | mistral-modified-mit (etiquetada como "other" en el Hub) |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el modelo deriva de mistralai/Timestral-5M y se ejecuta mediante onnxruntime. El pipeline declarado es time-series-forecasting. El modelo produce previsiones de 21 cuantiles en 12 horizontes de cinco minutos (hasta una hora), lo que sugiere una cabeza de predicción distribucional sobre una representación de series temporales.

En cuanto al entrenamiento, la model card indica que el objetivo de entrenamiento pondera más los horizontes cercanos y que un conjunto de calibración separado determina la forma de las colas. La versión Beta añade como entradas shocks de mercado simultáneos, volumen relativo y hora del día. Se mencionan dos conjuntos de fine-tuning: uno original de 65 símbolos y otro con 16 símbolos adicionales ausentes de ambos conjuntos de fine-tuning, sobre los que se reprodujeron 38.694 ventanas. No se especifican el número total de tokens, la composición del dataset ni si hubo RLHF o DPO (no aplicable a un modelo numérico de este tipo).

## Capacidades

- Previsión distribucional de retornos logarítmicos acumulados en pasos de cinco minutos hasta una hora para acciones y ETF de sesión regular en EE. UU.
- Estimación de volatilidad realizada a partir de los segundos momentos de los retornos individuales predichos.
- Producción de 21 cuantiles por horizonte (intervalo central del 80 % y del 90 % documentados).
- Entrada opcional de barras sincronizadas de SPY como contexto de mercado.
- Uso de variables de volumen relativo, shocks de mercado simultáneos y hora del día.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo numérico de series temporales).
- Las señales direccionales de trading están desactivadas en esta versión.

## Casos de uso

- Investigación cuantitativa de microestructura: usar los cuantiles predichos para estudiar la distribución condicional de retornos intradía y calibrar modelos de riesgo a una hora vista, aprovechando que el modelo cubre 12 horizontes de cinco minutos.
- Evaluación de modelos de volatilidad: comparar la MAE de volatilidad realizada frente a referencias empíricas o LightGBM, dado que la model card reporta MAE de 9,144 bp frente a 10,093 bp del comparador empírico en 160.072 ventanas.
- Generación de intervalos de confianza para sistemas de gestión de riesgo: el intervalo central del 90 % cubrió el 90,65 % de los resultados en el conjunto de held-out (160.072 ventanas, 114 fechas de trading), lo que permite construir bandas de alerta.
- Análisis de sectores mediante ETF: la model card muestra previsiones a las 10:00 para ETF de energía, financieros, tecnología y salud, útil para comparar regímenes de volatilidad entre sectores.
- Backtesting de estrategias sin ejecución real: la reproducción interactiva offline (Crystal.html) permite recorrer barra a barra las previsiones y sus resultados, adecuada para validar pipelines de evaluación antes de producción.
- Monitorización de desviaciones de régimen: detectar cuándo el retorno observado cae fuera del intervalo central del 80 % (como ocurrió el 11 de diciembre de 2026 a las 10:00 con +79,4 bp frente a un límite superior de +72,5 bp) como señal de cambio de régimen.
- Docencia y divulgación sobre predicción probabilística: el modelo y su replay interactivo sirven para ilustrar calibración de cuantiles y cobertura de intervalos.

## Benchmarks y rendimiento

Resultados held-out reportados en la model card (160.072 ventanas, 114 fechas de trading del 1 de julio al 11 de diciembre de 2026):

| Metrica | Valor |
|---|---|
| Cobertura del intervalo central 90 % | 90,65 % |
| Acierto de direccion mediana (retornos no nulos) | 50,40 % |
| Perdida Intra (pinball x2, log bp) | 17,4924 |
| MAE de volatilidad mediana (bp) | 9,144 |

Comparativa frente a referencias (misma ventana de 160.072 ventanas salvo Perf/Vol 1.0 con 2.046):

| Comparador | Ventanas | Perdida Intra | Perdida par | Diferencia, IC 95 % | MAE vol Intra | MAE vol par | Diferencia vol, IC 95 % |
|---|---:|---:|---:|---:|---:|---:|---:|
| Intra alpha | 160.072 | 17,4924 | 17,4978 | [-0,021, +0,008] | 9,144 | 9,083 | [+0,036, +0,086] |
| Empirico | 160.072 | 17,4924 | 17,6456 | [-0,191, -0,122] | 9,144 | 10,093 | [-1,037, -0,871] |
| LightGBM | 160.072 | 17,4924 | 17,4688 | [-0,006, +0,054] | 9,144 | 9,082 | [+0,031, +0,095] |
| Perf / Vol 1.0 | 2.046 | 17,7873 | 18,5819 | [-1,007, -0,589] | 9,205 | 10,762 | [-1,944, -1,222] |

Replay sobre 38.694 ventanas de 16 símbolos adicionales (Alpha frente a Beta):

| Metrica | Alpha | Beta |
|---|---:|---:|
| Perdida de retorno (bp) | 18,2608 | 18,2461 |
| MAE de volatilidad mediana (bp) | 9,699 | 9,711 |
| Error medio absoluto de calibracion de cuantiles | 1,128 % | 0,678 % |
| Cobertura 90 % | 89,87 % | 90,00 % |
| Direccion, resultados no nulos | 49,90 % | 50,55 % |
| AUC de riesgo intra-simbolo | 0,829 | 0,831 |

Nota: la diferencia de perdida frente a LightGBM no es concluyente (el intervalo incluye el cero) y la MAE de volatilidad es ligeramente peor que la de alpha y LightGBM. Todas las cifras son simulaciones históricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 8,9 millones de parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con soporte ONNX Runtime sería suficiente, pero no se especifica.
- Cabe en GPU consumer: previsiblemente sí por el tamaño de pesos (0,1 GB de repositorio), aunque no se confirma en la documentación.
- Opciones de despliegue: onnxruntime (librería declarada); el replay interactivo Crystal.html se ejecuta offline en navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Intra Beta | 8.945.104 | 12 horizontes de 5 min (1 hora) | Perdida 17,4924; vol MAE 9,144 | mistral-modified-mit | Hugging Face (44 descargas) |
| Crystal Intra Alpha | No disponible | Igual (1 hora) | Perdida 17,4978; vol MAE 9,083 | No disponible | Hugging Face |
| LightGBM (comparador) | No disponible | Igual (1 hora) | Perdida 17,4688; vol MAE 9,082 | No disponible | Referencia interna del benchmark |
| Perf / Vol 1.0 | No disponible | Igual (1 hora) | Perdida 18,5819; vol MAE 10,762 (2.046 ventanas) | No disponible | Hugging Face (runners INT8) |

No se dispone de comparación con modelos de terceros de la misma categoría fuera de los comparadores internos de la model card.

## Limitaciones y advertencias

- La model card declara explícitamente "Research use only" y que la regla de entrada larga perdió una media de 51,05 puntos básicos por operación en 410 entradas simuladas tras costes asumidos; las señales direccionales están desactivadas.
- El pronóstico distribucional no superó la puerta de publicación ("release gate"), según la propia documentación.
- El acierto direccional es prácticamente aleatorio (50,40 % en held-out, 50,55 % en el replay de símbolos adicionales).
- La pérdida frente a LightGBM no muestra mejora estadísticamente significativa (IC 95 % [-0,006, +0,054]) y la MAE de volatilidad es ligeramente superior a la de alpha y LightGBM.
- Todas las métricas son simulaciones históricas; no hay validación en vivo.
- El modelo solo cubre acciones y ETF de sesión regular en EE. UU.; no se documentan otros mercados ni otros idiomas (es un modelo numérico).
- La licencia mistral-modified-mit se etiqueta como "other" en el Hub; deben revisarse las restricciones del archivo LICENSE antes de cualquier uso comercial.
- El conjunto de 65 símbolos original ya se examinó durante el desarrollo de alpha, lo que puede introducir sesgo de selección en las métricas.
- El modelo base es mistralai/Timestral-5M, cuyas características completas no se detallan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-intra-beta
- Dataset de benchmarks: https://huggingface.co/datasets/balllvin/crystal-intra-benchmarks
- Versión Rolling Intra 1.0: https://huggingface.co/balllvin/crystal-intra-1.0
- Versión Alpha: https://huggingface.co/balllvin/crystal-intra-alpha
- Replay interactivo (HTML offline): https://huggingface.co/balllvin/crystal-intra-beta/resolve/main/assets/Crystal.html?download=true
- Vídeo de sesión (19 s): https://huggingface.co/balllvin/crystal-intra-beta/resolve/main/assets/session.mp4
- Informe completo del replay: fresh_report.json (referenciado en la model card)
- Modelo base: mistralai/Timestral-5M
