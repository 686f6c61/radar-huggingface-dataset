# alexpospekhov/Kumo-Forecast-Apple-Silicon-ANE

## Resumen

Kumo-Forecast-Apple-Silicon-ANE es una conversión nativa para Apple Core AI del modelo nvidia/Kumo-Forecast v1.2.0, un predictor de series temporales multivariantes de 313,38 millones de parámetros con backbone T5 de 24 capas y atención cruzada entre canales tolerante a valores ausentes (missingness-aware). Lo publica el desarrollador independiente alexpospekhov y su objetivo es ejecutar el modelo original de NVIDIA íntegramente en hardware Apple, sin depender de PyTorch ni de CUDA.

La relevancia de esta conversión es práctica: permite inferencia on-device en el Neural Engine (ANE) de los chips Apple Silicon a 44 predicciones por segundo con 0 % de uso de GPU, o 84 predicciones por segundo en la GPU Metal de un M3 Max. El paquete incluye cuatro variantes compiladas ahead-of-time (ANE FP16, GPU FP16, GPU FP32 y GPU LUT8) generadas con coreai-build 3610.5.4, con verificación numérica frente a un oráculo FP64 independiente.

El modelo hereda la licencia Apache 2.0 del modelo base de NVIDIA y se distribuye únicamente como paquetes compilados `.h15c.aimodelc`, sin ficheros pickle. Está orientado a forecasting de series temporales multivariantes con canales incompletos, no a generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo T5 (24 capas) con atencion cruzada entre canales (BackboneLFPlusCRS) |
| Parametros totales | 313,38 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrada 1x7x96 (7 canales, 96 pasos); horizonte de salida 1x7x24 |
| Tipos de cuantizacion | FP16 (ANE y GPU), FP32 (GPU), LUT8 (GPU, paletizacion de 8 bits) |
| Idiomas soportados | en (la model card solo declara ingles; el modelo opera sobre datos numericos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes compilados Core AI `.h15c.aimodelc` (sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un T5 de 24 capas adaptado a series temporales multivariantes, con un mecanismo de atención cruzada entre canales que incorpora una formulación enmascarada para tolerar segmentos ausentes en las observaciones. La conversión mantiene esa arquitectura y sustituye las ramas dependientes de datos dentro de `cross_channel_attn` por una formulación enmascarada sin ramas, de modo que `torch.export` puede trazar el grafo sin errores `GuardOnDataDependentSymNode`. También reemplaza el troceado de parches basado en `aten.unfold` por un reshape estático exacto y traslada al host la precomputación de `obs_attn_bias`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden al modelo original de NVIDIA y no se detallan en la información proporcionada. La innovación destacable de esta ficha es el proceso de portado: cuatro variantes compiladas ahead-of-time con coreai-build 3610.5.4, verificación frente a un oráculo IEEE-754 de doble precisión y una coincidencia de 118,97 dB SNR (3,21e-7 MAE) entre el bundle FP32 exportado y el PyTorch original. La normalización RevIN y el sesgo de atención de observaciones permanecen como preprocesado ligero en el host, fuera del grafo estático.

## Capacidades

- Predicción de series temporales multivariantes: genera horizontes de 24 pasos a partir de ventanas de entrada de 96 pasos y 7 canales.
- Tolerancia a valores ausentes: la atención cruzada enmascarada permite pronosticar con segmentos incompletos en las observaciones de entrada.
- Forecasting zero-shot sobre telemetría real, validado con datos de la boya NOAA 42036 durante el huracán Milton.
- Ejecución on-device en Apple Neural Engine (variante FP16) y en GPU Metal (FP16, FP32 y LUT8).
- Inferencia asíncrona mediante la API `coreai.runtime` con `AIModel.load` y `load_function("main")`.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un modelo puramente numérico de series temporales.

## Casos de uso

- Monitorización meteorológica y oceanográfica: el modelo pronostica presión barométrica y otras variables de boyas con un MAE de 1,74 hPa en el ciclo diurno y 3,08 hPa en la aproximación de un huracán, ejecutándose en el propio dispositivo de campo.
- Predicción de demanda energética: con ventanas de 96 pasos y 7 canales se pueden modelar consumo, temperatura y otras covariables para planificar carga horaria en instalaciones con hardware Apple.
- Mantenimiento predictivo industrial: la tolerancia a valores ausentes permite alimentar el modelo con lecturas intermitentes de sensores sin imputación previa.
- Analítica financiera on-device: forecasting de series multivariantes de precios y volúmenes en estaciones de trabajo Mac sin enviar datos a la nube, gracias a los 44 forecasts/s en ANE.
- Aplicaciones móviles y de escritorio para macOS: integración en apps nativas mediante Core AI con latencias de 11,5 a 22,7 ms por predicción, aptas para actualizaciones en tiempo real.
- Investigación en series temporales: banco de pruebas para comparar precisión FP16/FP32/LUT8 frente a un oráculo FP64 en hardware Apple, con SNR medido entre 40,25 y 118,97 dB.
- Prototipado de sistemas de alerta temprana: la variante GPU FP16 a 84 forecasts/s permite reevaluar ventanas deslizantes con frecuencia superior a la de adquisición de sensores.

## Benchmarks y rendimiento

Resultados medidos en un Apple M3 Max (48 GB de memoria unificada, macOS 27.3 RC) para entrada 1x7x96 y horizonte 1x7x24, verificados contra un oráculo FP64:

| Variante | Tamano (MB) | Mediana (ms) | Coseno FP64 | SNR (dB) |
|---|---:|---:|---:|---:|
| Core AI ANE FP16 | 627,5 | 22,73 | 0,999995 | 49,97 |
| Core AI GPU FP16 | 626,5 | 11,86 | 0,999999 | 57,65 |
| Core AI GPU FP32 | 1.252,7 | 12,21 | 1,000000 | 118,97 |
| Core AI GPU LUT8 | 317,8 | 54,78 | 0,999954 | 40,25 |

Latencias p10 en el mejor caso: 21,28 ms en ANE con 0 B de swap, 11,51 ms en GPU FP16 con 6,2 MB de IOAccelerator y 11,57 ms en GPU FP32 con 9,4 MB. Sobre telemetría real de la boya NOAA 42036, la variante ANE FP16 completa en 18,5 a 20,8 ms con coseno 1,000000 y MAE normalizado de 0,0014 a 0,0017 (SNR físico de 103,4 a 105,7 dB). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- Hardware objetivo: chips Apple Silicon con Neural Engine; los paquetes `.h15c` requieren M3 Max (identificador h15c) y macOS 27.3 o superior.
- Memoria: el modelo base ocupa 2,8 GB en el repositorio; las variantes compiladas pesan entre 317,8 MB (LUT8) y 1.252,7 MB (FP32). Con 48 GB de memoria unificada en M3 Max no se observa swap.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; esta conversión es exclusiva de Apple Core AI.
- Cabe en hardware consumer Apple Silicon; no se especifican otros chips compatibles más allá de M3 Max.
- Despliegue: runtime `coreai.runtime` 1.0.0 con `USE_OS_COREAI=1`; los runners y scripts están en el repositorio kumo-apple-silicon. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 44 forecasts/s en ANE al 100 %, 84 forecasts/s en GPU Metal; latencias p50 de 11,86 a 54,78 ms según variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kumo-Forecast-Apple-Silicon-ANE | 313,38 M | 1x7x96 entrada / 1x7x24 salida | Apache 2.0 | Core AI, solo Apple Silicon |
| nvidia/Kumo-Forecast (base) | 313,38 M | no disponible en la informacion | Apache 2.0 | PyTorch, multiplataforma |
| Alternativas de forecasting de series temporales | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el modelo base de NVIDIA: misma arquitectura y pesos, pero este port añade ejecución nativa en ANE/GPU Apple con verificación FP64 y elimina la dependencia de PyTorch. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se distribuyen paquetes compilados `.h15c.aimodelc`; no hay pesos en safetensors ni GGUF, lo que impide reutilizar el modelo fuera de Core AI.
- La compilación ANE de la paletización de 8 bits falla (`aneCompileStatus=1`) con coreai-build 3610.5.4; la variante LUT8 solo funciona en GPU y es 4,6 veces más lenta que GPU FP16 por la descompalización software.
- La conversión a Core ML 9 falla por un nodo alias FX no soportado.
- RevIN y `obs_attn_bias` quedan fuera del grafo estático como preprocesado en el host, lo que añade pasos manuales al pipeline.
- Requiere M3 Max (h15c) y macOS 27.3 o superior; no se garantiza compatibilidad con otros chips Apple Silicon.
- El modelo solo declara inglés y opera sobre datos numéricos; no es un modelo de lenguaje y no admite prompts en lenguaje natural.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de deriva en predicciones fuera de la distribución de entrenamiento; no se documentan sesgos específicos.
- Licencia Apache 2.0 permite uso comercial, pero los créditos de los pesos originales corresponden a NVIDIA Corporation.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexpospekhov/Kumo-Forecast-Apple-Silicon-ANE
- Modelo base: https://huggingface.co/nvidia/Kumo-Forecast
- Repositorio de código y scripts: https://github.com/alexpospekhov/kumo-apple-silicon
- Colección en Hugging Face: https://huggingface.co/collections/alexpospekhov/nvidia-kumo-on-apple-neural-engine-6b1e41427e2c851c14d978ee
- Paper: https://huggingface.co/papers/2402.03885
