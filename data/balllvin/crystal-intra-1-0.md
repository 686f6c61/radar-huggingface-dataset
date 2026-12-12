# balllvin/crystal-intra-1.0

## Resumen

Crystal Intra 1.0 es un modelo de previsión de series temporales financieras desarrollado por el usuario balllvin, publicado en Hugging Face el 12 de diciembre de 2026. Se presenta como un ensemble derivado del modelo base mistralai/Timestral-5M, con 8.945.104 parámetros totales, y está diseñado para pronosticar retornos logarítmicos acumulados y volatilidad realizada en barras de cinco minutos hasta un horizonte de una hora, sobre acciones y ETF del mercado estadounidense en sesión regular.

El modelo combina el historial de precio y volumen de un instrumento con barras sincronizadas de SPY (opcionalmente) para generar una distribución predictiva, expresada como mediana y cuantiles (banda central del 80% y del 90%). La innovación de la versión 1.0 respecto a la beta incluye entradas de shock de mercado simultáneo, volumen relativo y hora del día, además de una función de pérdida que pondera más los horizontes cercanos y un conjunto de calibración separado para la forma de las colas.

Es relevante ahora porque se publica como *research release* explícitamente limitado a investigación: el propio autor indica que la regla de entrada larga perdió una media de 51,05 puntos básicos por operación en 410 entradas simuladas tras costes asumidos, y que las llamadas direccionales de trading están deshabilitadas. La licencia es mistral-modified-mit, derivada del modelo base de Mistral AI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble sobre base mistralai/Timestral-5M; arquitectura exacta del ensemble no disponible |
| Parámetros totales | 8.945.104 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre ventanas de barras de 5 minutos; horizonte de 12 pasos = 1 hora) |
| Tipos de cuantización | INT8 (runners Perf y Vol 1.0); cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible (modelo numérico de series temporales, sin interfaz de lenguaje) |
| Licencia | mistral-modified-mit (license_name: mistral-modified-mit) |
| Formato de pesos | safetensors, ONNX (librería onnxruntime) |

## Arquitectura y entrenamiento

El modelo se construye sobre mistralai/Timestral-5M, un modelo base de Mistral AI orientado a series temporales, y se distribuye como un ensemble con runners ONNX (incluidos runners INT8 para Perf y Vol 1.0). La salida es una distribución cuantílica: 21 cuantiles y 12 horizontes de cinco minutos, con la pérdida definida como el doble de la *pinball loss* media en log-basis points. La volatilidad realizada se estima a partir de los segundos momentos de los retornos individuales de cinco minutos.

El entrenamiento incorpora, respecto a la beta, entradas de shock de mercado en el mismo instante, volumen relativo y hora del día. La función objetivo pondera más los horizontes cercanos y se usa un conjunto de calibración separado para determinar la forma de las colas. La evaluación se realizó sobre 160.072 ventanas en 114 fechas de trading (del 1 de julio al 11 de diciembre de 2026), más una réplica adicional de 38.694 ventanas en 16 símbolos ausentes de ambos conjuntos de ajuste fino. Los comparadores incluyen un modelo empírico, LightGBM con 47 características contextuales y los runners Perf/Vol 1.0. No se detalla la composición exacta del dataset de entrenamiento ni el número de tokens o barras usadas.

## Capacidades

- Previsión de retornos logarítmicos acumulados en pasos de cinco minutos hasta una hora para acciones y ETF estadounidenses en sesión regular.
- Estimación de volatilidad realizada a partir de los segundos momentos de los retornos de cinco minutos.
- Salida distribucional calibrada: mediana, banda central del 80% y cobertura del 90%.
- Entrada opcional de barras sincronizadas de SPY como contexto de mercado.
- Procesamiento de barras de cinco minutos con precio y volumen.
- Entradas de shock de mercado simultáneo, volumen relativo y hora del día (nuevas en 1.0).
- Soporte de ejecución en ONNX Runtime, con variantes INT8 para Perf y Vol.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo numérico de forecasting, no un modelo de lenguaje conversacional.
- Llamadas direccionales de trading deshabilitadas por diseño en esta versión.

## Casos de uso

- Investigación cuantitativa de microestructura: usar la distribución cuantílica de retornos a cinco minutos para estudiar la dinámica intrahoraria de un instrumento y comparar con modelos empíricos o LightGBM.
- Evaluación de riesgo intraday: emplear la estimación de volatilidad realizada por ventanas de cinco minutos para dimensionar exposiciones o calibrar stops en simulaciones históricas.
- Backtesting de estrategias de ejecución: integrar las previsiones de retorno y volatilidad en simuladores de ejecución para estimar el coste de impacto y la incertidumbre a una hora vista.
- Benchmarking de modelos de series temporales: usar los comparadores publicados (empírico, LightGBM, Perf/Vol 1.0) como línea base reproducible sobre las mismas fechas y ventanas.
- Análisis de calibración de colas: aprovechar el conjunto de calibración separado y las métricas de error de cuantiles para estudiar la forma de las colas en retornos de alta frecuencia.
- Réplica interactiva offline: abrir el replay Crystal.html en un navegador para inspeccionar forecast y resultado barra a barra sobre cuatro modelos, cinco ETF y cuatro horas de previsión, sin conexión.
- Docencia e investigación académica: ilustrar forecasting distribucional con cobertura del 90% y métricas de calibración sobre datos históricos reales.

## Benchmarks y rendimiento

Resultados de la réplica sobre 38.694 ventanas en 16 símbolos adicionales (beta frente a 1.0):

| Métrica | Beta | 1.0 |
|---|---:|---:|
| Pérdida de retorno, bp | 18,2608 | 18,2461 |
| MAE mediana de volatilidad, bp | 9,699 | 9,711 |
| Error absoluto medio de calibración de cuantiles | 1,128% | 0,678% |
| Cobertura del 90% | 89,87% | 90,00% |
| Dirección, resultados no nulos | 49,90% | 50,55% |
| AUC de riesgo intra-símbolo | 0,829 | 0,831 |

El intervalo de confianza del 95% pareado para el cambio en pérdida de retorno es [-0,0263, -0,0044] bp (negativo favorece a 1.0).

Resultados en held-out sobre 160.072 ventanas en 114 fechas de trading (1 de julio a 11 de diciembre de 2026): cobertura del intervalo central del 90% en el 90,65% de los casos y dirección mediana correcta en el 50,40% de los retornos no nulos.

| Comparador | Ventanas | Pérdida Intra | Pérdida par | Diferencia, IC 95% | MAE vol Intra | MAE vol par | Diferencia vol, IC 95% |
|---|---:|---:|---:|---|---:|---:|---|
| Intra beta | 160.072 | 17,4924 | 17,4978 | [-0,021, +0,008] | 9,144 | 9,083 | [+0,036, +0,086] |
| Empírico | 160.072 | 17,4924 | 17,6456 | [-0,191, -0,122] | 9,144 | 10,093 | [-1,037, -0,871] |
| LightGBM | 160.072 | 17,4924 | 17,4688 | [-0,006, +0,054] | 9,144 | 9,082 | [+0,031, +0,095] |
| Perf / Vol 1.0 | 2.046 | 17,7873 | 18,5819 | [-1,007, -0,589] | 9,205 | 10,762 | [-1,944, -1,222] |

La pérdida es el doble de la *pinball loss* media en 21 cuantiles y 12 horizontes, en log-basis points. Los intervalos pareados usan 3.000 muestras de bootstrap circular de cinco fechas de trading consecutivas. Son intervalos individuales sin ajuste por comparaciones múltiples.

Resultados por horizonte (parcial, el dato de cobertura a 5 minutos aparece truncado en la información disponible):

| Horizonte | Pérdida de retorno | Cobertura 90% | Dirección sin empates | MAE vol RMS |
|---|---:|---:|---:|---:|
| 5 min | 7,839 | 90 (truncado) | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 8,9 millones de parámetros y pesos en safetensors/ONNX, el modelo es muy ligero (repo de 0,1 GB), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, por tamaño (8,9 M de parámetros); no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (librería declarada); variantes INT8 para los runners Perf y Vol 1.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Intra 1.0 | 8.945.104 | No disponible (horizonte 1 h en pasos de 5 min) | Pérdida 17,4924; cobertura 90,65%; dirección 50,40% | mistral-modified-mit | Hugging Face, ONNX + safetensors |
| Crystal Intra beta | No disponible | No disponible | Pérdida 17,4978; cobertura 89,87%; dirección 49,90% | No disponible | Hugging Face (versión previa) |
| LightGBM (comparador) | No disponible | No disponible | Pérdida 17,4688; MAE vol 9,082 | No disponible | Comparador interno del estudio |
| Modelo empírico (comparador) | No disponible | No disponible | Pérdida 17,6456; MAE vol 10,093 | No disponible | Comparador interno del estudio |
| Perf / Vol 1.0 (runners INT8) | No disponible | No disponible | Pérdida 17,7873; MAE vol 9,205 | No disponible | Runners INT8 del mismo autor |

## Limitaciones y advertencias

- Modelo explícitamente marcado como *research use only*; no apto para producción ni para decisiones de inversión.
- La regla de entrada larga perdió una media de 51,05 puntos básicos por operación en 410 entradas simuladas tras costes asumidos.
- Las llamadas direccionales de trading están deshabilitadas por diseño.
- El gate de release de la distribución no se superó; el autor lo indica en la model card.
- La dirección mediana acierta solo el 50,40% de los retornos no nulos, prácticamente una moneda al aire.
- La cobertura del 90% en held-out es del 90,65%, ligeramente por encima de lo nominal, lo que puede indicar bandas algo conservadoras.
- El MAE de volatilidad empeoró ligeramente en 1.0 respecto a beta (9,711 frente a 9,699 bp).
- Los resultados son simulaciones históricas; no hay garantía de comportamiento futuro.
- El modelo opera solo sobre acciones y ETF estadounidenses en sesión regular; no cubre otros mercados ni horarios.
- No soporta idiomas, tool calling ni agentes; es un modelo numérico de forecasting.
- Licencia mistral-modified-mit: revisar los términos exactos del archivo LICENSE antes de cualquier uso, incluido el comercial.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí de sobreconfianza en las colas: el propio autor advierte que el borde de la banda no es un techo de precio.
- Fechas de trading del holdout (julio-diciembre de 2026) pueden solaparse con datos de ajuste de los comparadores Perf/Vol 1.0; el autor lo señala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-intra-1.0
- Versión beta: https://huggingface.co/balllvin/crystal-intra-beta
- Vídeo de sesión (19 s): https://huggingface.co/balllvin/crystal-intra-1.0/resolve/main/assets/session.mp4
- Replay interactivo offline: https://huggingface.co/balllvin/crystal-intra-1.0/resolve/main/assets/Crystal.html?download=true
- Resultados completos de la réplica: fresh_report.json (en el repositorio del modelo)
- Modelo base: https://huggingface.co/mistralai/Timestral-5M
- Licencia: LICENSE (en el repositorio del modelo)
