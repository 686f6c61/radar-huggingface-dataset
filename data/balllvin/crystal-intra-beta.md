# balllvin/crystal-intra-beta

## Resumen

Crystal Intra Beta es un modelo de series temporales orientado a la previsión intradía de retornos y volatilidad realizada de acciones y ETF estadounidenses durante la sesión regular. Lo desarrolla el usuario balllvin y se publica como release de investigación (12 de diciembre de 2026) bajo el identificador `balllvin/crystal-intra-beta`. Deriva del modelo base `mistralai/Timestral-5M`, un transformer de series temporales de 5 millones de parámetros, y se distribuye en ONNX Runtime y safetensors con 8.945.104 parámetros totales y un repositorio de 0,1 GB.

El modelo produce previsiones distribucionales de retorno logarítmico acumulado en pasos de cinco minutos hasta una hora, además de una estimación de volatilidad realizada derivada de los segundos momentos de los retornos individuales. La versión Beta añade como entradas shocks de mercado simultáneos, volumen relativo y hora del día, y ajusta la función de pérdida para dar más peso a los horizontes cercanos, con un conjunto de calibración separado para las colas de la distribución.

Su relevancia es metodológica más que operativa: el autor declara explícitamente que la regla de entrada larga perdió una media de 51,05 puntos básicos por operación en 410 entradas simuladas tras costes asumidos, y que las señales direccionales están deshabilitadas. Se trata, por tanto, de un artefacto para evaluar calibración distribucional y modelado de volatilidad, no de una herramienta de trading.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de series temporales (derivado de mistralai/Timestral-5M) |
| Parametros totales | 8.945.104 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada por barras de cinco minutos; ventana máxima no especificada) |
| Tipos de cuantizacion | no disponible (existen runners INT8 para los modelos comparadores Perf y Vol 1.0, no confirmado para Intra) |
| Idiomas soportados | no aplica (modelo numérico de series temporales); no disponible |
| Licencia | mistral-modified-mit (etiquetada como `other`) |
| Formato de pesos | ONNX Runtime (`onnx`), `safetensors` |

## Arquitectura y entrenamiento

Crystal Intra Beta es un ensemble que hereda la arquitectura del modelo base `mistralai/Timestral-5M` y la adapta a previsión financiera intradía. La entrada combina el historial de precio y volumen de un instrumento con barras opcionales sincronizadas de SPY, y en la versión Beta se amplía con shocks de mercado simultáneos, volumen relativo e indicadores de hora del día. La salida es una distribución de retornos logarítmicos acumulados en doce horizontes de cinco minutos hasta una hora, más una estimación de volatilidad realizada calculada a partir de los segundos momentos de los retornos individuales previstos.

El entrenamiento emplea una función de pérdida de pinball evaluada sobre 21 cuantiles y 12 horizontes, con mayor peso en los horizontes cercanos, y un conjunto de calibración independiente que determina la forma de las colas. El autor advierte que el benchmark original de 65 símbolos ya se examinó durante el desarrollo de la versión alpha, lo que introduce riesgo de sobreajuste en esa partición. Para mitigarlo se publica una réplica sobre 38.694 ventanas de 16 símbolos adicionales ausentes de ambos conjuntos de ajuste, con fechas históricas solapadas. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, algo esperable en un modelo numérico de este tipo.

## Capacidades

- Previsión distribucional de retornos logarítmicos acumulados en pasos de cinco minutos hasta un horizonte de una hora para acciones y ETF de la sesión regular estadounidense.
- Estimación de volatilidad realizada a partir de los segundos momentos de los retornos individuales previstos.
- Salida por cuantiles (21 cuantiles por horizonte), lo que permite construir intervalos de confianza como la banda central del 80 % (percentiles 10 a 90).
- Incorporación de información de mercado cruzada mediante barras sincronizadas de SPY y shocks de mercado simultáneos.
- Uso de volumen relativo e indicadores de hora del día como características de entrada.
- Capacidad de ejecución offline mediante un replay interactivo en HTML que permite alternar entre cinco modelos, cinco ETF y cuatro horarios de previsión.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- Las señales direccionales de trading están deshabilitadas en esta release.

## Casos de uso

- Evaluación de calibración distribucional: el modelo sirve para medir la cobertura empírica de intervalos de confianza en retornos intradía; en la partición de validación, el intervalo central del 90 % cubrió el 90,65 % de 160.072 ventanas, lo que lo hace adecuado como referencia metodológica en investigación cuantitativa.
- Modelado de riesgo intradía: la estimación de volatilidad realizada derivada de los segundos momentos puede integrarse en cálculos de VaR o en ajustes de tamaño de posición, con un MAE de volatilidad mediana de 9,144 puntos básicos en la validación.
- Comparación de modelos de series temporales: el autor publica comparadores empíricos y LightGBM con las mismas fechas de calibración, lo que permite usar Intra como línea base en experimentos de previsión financiera.
- Investigación académica sobre transformers aplicados a datos financieros: al derivar de un modelo de 5 millones de parámetros y distribuirse en ONNX, es un caso de estudio reproducible de adaptación de arquitecturas de series temporales a dominios de alta frecuencia.
- Análisis de sectores mediante ETF: la model card muestra previsiones a las 10:00 para ETF de energía, financieros, tecnología y salud, lo que permite estudiar la respuesta diferenciada de sectores a shocks comunes.
- Replay y docencia: el replay HTML offline con cinco modelos, cinco ETF y cuatro horarios facilita demostraciones de cómo evoluciona una previsión barra a barra y por qué el borde de la banda no es un techo de precio.
- Auditoría de pipelines de previsión: la publicación de predicciones y puntuaciones por previsión en un dataset aparte permite reproducir métricas de pérdida pinball y cobertura sin reentrenar.

## Benchmarks y rendimiento

Resultados en la partición de validación: 160.072 ventanas en 114 fechas de trading del 1 de julio al 11 de diciembre de 2026. La pérdida es dos veces la pérdida pinball media sobre 21 cuantiles y 12 horizontes, en puntos básicos logarítmicos; el MAE de volatilidad mide el error absoluto de la volatilidad realizada mediana en las mismas unidades. Menor es mejor y las diferencias negativas favorecen a Intra.

| Comparador | Ventanas | Pérdida Intra | Pérdida par | Diferencia, IC 95 % | MAE vol Intra | MAE vol par | Diferencia vol, IC 95 % |
|---|---:|---:|---:|---:|---:|---:|---:|
| Intra alpha | 160.072 | 17,4924 | 17,4978 | [-0,021, +0,008] | 9,144 | 9,083 | [+0,036, +0,086] |
| Empírico | 160.072 | 17,4924 | 17,6456 | [-0,191, -0,122] | 9,144 | 10,093 | [-1,037, -0,871] |
| LightGBM | 160.072 | 17,4924 | 17,4688 | [-0,006, +0,054] | 9,144 | 9,082 | [+0,031, +0,095] |
| Perf / Vol 1.0 | 2.046 | 17,7873 | 18,5819 | [-1,007, -0,589] | 9,205 | 10,762 | [-1,944, -1,222] |

Métricas globales de validación: cobertura del intervalo central del 90 % de 90,65 %; dirección mediana correcta en el 50,40 % de los retornos no nulos. Los intervalos de confianza usan 3.000 muestras de bootstrap circular de cinco fechas de trading consecutivas, sin ajuste por comparaciones múltiples.

Réplica sobre 16 símbolos adicionales (38.694 ventanas, ausentes de ambos conjuntos de ajuste):

| Métrica | Alpha | Beta |
|---|---:|---:|
| Pérdida de retorno, pb | 18,2608 | 18,2461 |
| MAE de volatilidad mediana, pb | 9,699 | 9,711 |
| Error medio absoluto de calibración de cuantiles | 1,128 % | 0,678 % |
| Cobertura del 90 % | 89,87 % | 90,00 % |
| Dirección, resultados no nulos | 49,90 % | 50,55 % |
| AUC de riesgo intra-símbolo | 0,829 | 0,831 |

El error de calibración cayó un 39,9 % respecto a alpha, con un intervalo pareado del 95 % para el cambio en pérdida de retorno de [-0,0263, -0,0044] pb. Ejemplo cualitativo del 11 de diciembre de 2026 sobre SPY: a las 10:00 la mediana fue +3,5 pb con banda central del 80 % de -64,9 a +72,5 pb y resultado observado de +79,4 pb (fuera de la banda); a las 11:30, +1,6 pb (-39,9 a +43,3) frente a -18,0 observado; a las 13:00, +0,7 pb (-32,2 a +33,8) frente a -5,0; a las 14:45, -0,1 pb (-28,5 a +28,3) frente a -12,1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 8,945 millones de parámetros en precisión completa (FP32) el peso ronda los 36 MB, y en FP16 unos 18 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se especifican modelos concretos en la documentación. Por tamaño, una RTX 3060 o superior es más que suficiente, e incluso CPU es viable.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del repositorio (0,1 GB) y el número de parámetros.
- Opciones de despliegue: ONNX Runtime (librería declarada), con pesos también en safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de series temporales de este tipo. El replay HTML funciona offline en navegador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Intra Beta | 8.945.104 | Barras de 5 min, horizonte de 1 h | Pérdida 17,4924 pb; cobertura 90 % de 90,65 % | mistral-modified-mit | Hugging Face, ONNX y safetensors |
| Crystal Intra Alpha | no disponible | Igual que Beta | Pérdida 17,4978 pb; error de calibración 1,128 % en símbolos nuevos | mistral-modified-mit | Hugging Face |
| Crystal Intra 1.0 (Rolling) | no disponible | Igual que Beta | Pesos idénticos a Beta según el autor | mistral-modified-mit | Hugging Face |
| Perf / Vol 1.0 (INT8) | no disponible | Prefijos de precio, 6 ventanas por fecha y banda horaria | Pérdida 18,5819 pb; MAE vol 10,762 pb | no disponible | Runners INT8 publicados |
| LightGBM (comparador del autor) | no disponible | 47 características contextuales originales | Pérdida 17,4688 pb; MAE vol 9,082 pb | no disponible | Referencia interna del benchmark |

Frente a LightGBM, Intra Beta no mejora la pérdida de retorno ni el MAE de volatilidad de forma estadísticamente significativa (los intervalos incluyen el cero), pero sí supera claramente al comparador empírico y a Perf / Vol 1.0. Frente a su versión alpha, la mejora se concentra en la calibración de cuantiles, no en la precisión puntual.

## Limitaciones y advertencias

- Release de investigación: el autor indica que la previsión distribucional no pasó la puerta de release y que el timing direccional está deshabilitado.
- Rentabilidad negativa documentada: la regla de entrada larga perdió una media de 51,05 puntos básicos por operación en 410 entradas simuladas tras costes asumidos.
- Riesgo de sobreajuste: el benchmark original de 65 símbolos ya se examinó durante el desarrollo de alpha, por lo que las métricas sobre esa partición no son completamente fuera de muestra.
- Capacidad direccional prácticamente nula: la dirección mediana acierta el 50,40 % de los retornos no nulos en validación y el 50,55 % en los símbolos nuevos, valores compatibles con azar.
- Los resultados son simulaciones históricas y no constituyen asesoramiento financiero ni garantía de comportamiento futuro.
- Cobertura imperfecta: en el ejemplo del 11 de diciembre de 2026, el movimiento de SPY de +79,4 pb quedó fuera de la banda del 80 %; el borde de la banda no es un techo de precio.
- Ámbito restringido: solo acciones y ETF estadounidenses en sesión regular, con barras de cinco minutos; no se documenta soporte para otros mercados, cripto ni datos de alta frecuencia.
- Licencia `mistral-modified-mit` con implicaciones no detalladas en la información disponible; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, tool calling ni multilingües, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- No se documentan sesgos, límites de contexto numérico ni número de tokens de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-intra-beta
- Dataset de benchmarks: https://huggingface.co/datasets/balllvin/crystal-intra-benchmarks
- Versión Rolling Intra 1.0: https://huggingface.co/balllvin/crystal-intra-1.0
- Versión Alpha: https://huggingface.co/balllvin/crystal-intra-alpha
- Modelo base: https://huggingface.co/mistralai/Timestral-5M
- Replay interactivo offline: https://huggingface.co/balllvin/crystal-intra-beta/resolve/main/assets/Crystal.html?download=true
- Vídeo de sesión (19 s): https://huggingface.co/balllvin/crystal-intra-beta/resolve/main/assets/session.mp4
- Primera previsión (imagen): https://huggingface.co/balllvin/crystal-intra-beta/resolve/main/assets/session.png
- Resultados completos de la réplica: https://huggingface.co/balllvin/crystal-intra-beta/blob/main/fresh_report.json
