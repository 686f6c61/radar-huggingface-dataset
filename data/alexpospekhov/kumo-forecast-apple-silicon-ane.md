# alexpospekhov/Kumo-Forecast-Apple-Silicon-ANE

## Resumen

Kumo-Forecast-Apple-Silicon-ANE es una conversion nativa para Apple Core AI del modelo nvidia/Kumo-Forecast v1.2.0, un predictor de series temporales multivariantes de 313,38 millones de parametros con backbone T5 de 24 capas y atencion cruzada entre canales consciente de valores ausentes (missingness-aware). Lo publica alexpospekhov como paquete compilado listo para ejecutarse en Apple Silicon, con variantes para Neural Engine (ANE), GPU Metal en FP16/FP32 y GPU con cuantizacion LUT8.

El modelo resuelve el problema del pronostico zero-shot de series temporales multivariantes con huecos en los datos, un escenario habitual en telemetria de sensores, meteorologia o finanzas. La relevancia de esta conversion es que permite inferencia 100 % en dispositivo (on-device) sin GPU dedicada ni nube: alcanza 44 pronosticos por segundo usando solo el Neural Engine con 0 % de uso de GPU, o 84 pronosticos por segundo en la GPU Metal de un M3 Max, con latencias medianas de 11,86 a 22,73 ms para una entrada de contexto 1x7x96 y un horizonte de pronostico 1x7x24.

La ficha cubre la variante convertida para Apple; los datos de arquitectura y entrenamiento del modelo original no se detallan en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 BackboneLFPlusCRS de 24 capas, con atencion cruzada entre canales consciente de valores ausentes (missingness-aware cross-channel attention) |
| Parametros totales | 313,38 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrada de contexto 1x7x96 (7 canales x 96 pasos) y horizonte de pronostico 1x7x24; no se especifica una ventana mayor |
| Tipos de cuantizacion | FP16 (ANE y GPU), FP32 (GPU) y LUT8 (GPU, 8 bits por paleta); palettization 8-bit per_tensor y per_grouped_channel (group size 32) falla en compilacion ANE |
| Idiomas soportados | en (el modelo es de series temporales; el campo de idioma es el declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes compilados Core AI `.h15c.aimodelc` (con SHA256SUMS); el modelo base esta en nvidia/Kumo-Forecast |

## Arquitectura y entrenamiento

La arquitectura es un backbone T5 de 24 capas adaptado a pronostico de series temporales multivariantes, con 313,38 millones de parametros y un modulo de atencion cruzada entre canales que trata explicitamente la ausencia de datos. La entrada se organiza como tensor 1x7x96 (7 canales, 96 pasos temporales) y la salida como 1x7x24 (7 canales, 24 pasos de horizonte). La normalizacion RevIN y el sesgo de atencion de observaciones (obs_attn_bias) se mantienen como preprocesado ligero en el host, fuera del grafo estatico.

Durante la conversion a Core AI se introdujeron tres cambios tecnicos: se sustituyo el ramificado dependiente de datos dentro de cross_channel_attn por una formulacion enmascarada sin ramas para que `torch.export` trace sin errores GuardOnDataDependentSymNode; se reemplazo el recorte de parches con aten.unfold por un reshape estatico exacto y se movio el calculo previo de obs_attn_bias al host, logrando que el bundle FP32 de GPU iguale al PyTorch original con 118,97 dB de SNR (3,21e-7 de MAE); y se compilaron cuatro variantes ahead-of-time con coreai-build 3610.5.4 (ANE FP16 en una region ANE fusionada, GPU FP16, GPU FP32 y GPU LUT8). No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Pronostico zero-shot de series temporales multivariantes con horizonte de 24 pasos a partir de 96 pasos de contexto en 7 canales.
- Manejo explicito de valores ausentes mediante atencion cruzada entre canales consciente de missingness (missingness-aware).
- Inferencia on-device en Apple Silicon: ejecucion en Neural Engine (ANE) o en GPU Metal segun la variante.
- Preprocesado ligero en host para normalizacion RevIN y sesgo de atencion de observaciones.
- Verificacion de integridad de los paquetes compilados mediante SHA256SUMS.
- No dispone de generacion de texto, codigo ni matematicas, ni de tool calling, agentes o capacidades multimodales: es un modelo especializado de forecasting.

## Casos de uso

- Telemetria meteorologica y oceanica en dispositivo: el modelo pronostica variables como presion barometrica o viento a partir de estaciones o boyas con huecos de datos; en la model card se reporta un MAE de 1,74 hPa diurno y 3,08 hPa en aproximacion de huracan frente a la verdad de la boya NOAA 42036 durante el huracan Milton.
- Monitorizacion industrial y de sensores IoT: con 96 pasos de contexto y 7 canales, se puede predecir la evolucion de magnitudes de planta (temperatura, presion, caudal) y detectar desviaciones antes de que ocurran, ejecutando el modelo en el propio portatil o estacion Apple sin nube.
- Pronostico financiero o de demanda con series incompletas: la atencion consciente de missingness permite alimentar series con valores faltantes sin imputacion previa, util para demanda horaria o indicadores economicos con 7 variables correlacionadas.
- Aplicaciones de escritorio o moviles con requisitos de privacidad: al ejecutarse 100 % en ANE con 0 % de GPU, los datos de sensores no salen del dispositivo, lo que encaja en entornos sanitarios, energeticos o industriales con restricciones de confidencialidad.
- Procesamiento por lotes de alta frecuencia en Mac: con 44 pronosticos por segundo en ANE y 84 por segundo en GPU Metal de un M3 Max, es viable recalcular pronosticos cada pocos segundos para cientos de series en un portatil.
- Prototipado e investigacion en Apple Silicon: los runners independientes y benchmarks del repositorio kumo-apple-silicon permiten comparar variantes FP16, FP32 y LUT8 frente a un oraculo FP64 para validar pipelines de forecasting antes de desplegar en produccion.

## Benchmarks y rendimiento

Resultados medidos en Apple M3 Max (48 GB de memoria unificada, macOS 27.3 RC) para entrada 1x7x96 y horizonte 1x7x24 con segmentos ausentes reales, verificados contra un oraculo IEEE-754 FP64 independiente:

| Variante | Tamano (MB) | Mediana (ms) | Coseno FP64 | SNR (dB) |
|---|---:|---:|---:|---:|
| Core AI ANE FP16 | 627,5 | 22,73 | 0,999995 | 49,97 |
| Core AI GPU FP16 | 626,5 | 11,86 | 0,999999 | 57,65 |
| Core AI GPU FP32 | 1.252,7 | 12,21 | 1,000000 | 118,97 |
| Core AI GPU LUT8 | 317,8 | 54,78 | 0,999954 | 40,25 |

Latencia p10 en el mejor caso: 21,28 ms en ANE al 100 % con 0 B de swap, 11,51 ms en GPU FP16 con 6,2 MB de IOAccelerator y 11,57 ms en GPU FP32 con 9,4 MB de IOAccelerator. En telemetria real de la boya NOAA 42036 durante el huracan Milton, ANE FP16 termina en 18,5 a 20,8 ms con coseno 1,000000 y MAE normalizado de 0,0014 a 0,0017 (SNR fisica sin centrar de 103,4 a 105,7 dB; SNR sintetica de media cero de 49,97 dB). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo de series temporales.

## Requisitos de hardware

- VRAM/memoria: al ser Apple Silicon con memoria unificada, el consumo depende de la variante: 317,8 MB en LUT8, unos 626-627 MB en FP16 y 1.252,7 MB en FP32, mas el overhead del runtime Core AI.
- GPU recomendadas: Apple M3 Max (48 GB) es la plataforma donde se midieron los benchmarks; el modelo esta pensado para Apple Silicon con Neural Engine (h15c, macOS 27.3 o superior).
- Cabe en hardware de consumo: si, en equipos Apple Silicon compatibles con Core AI; no hay datos de ejecucion en GPU NVIDIA o AMD.
- Opciones de despliegue: runtime Core AI (`coreai.runtime`, con `USE_OS_COREAI=1` y coreai-core 1.0.0), paquetes `.h15c.aimodelc` para ANE o GPU Metal; el modelo base nvidia/Kumo-Forecast se puede usar en PyTorch. Core ML 9 falla en la conversion por un nodo alias FX no soportado.
- Latencia y throughput: 44 pronosticos/s en ANE (0 % GPU) y 84 pronosticos/s en GPU Metal de M3 Max; medianas de 11,86-22,73 ms segun variante.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base nvidia/Kumo-Forecast (mismo backbone T5 de 313,38 M de parametros, licencia Apache 2.0), del que esta conversion es una version cuantizada y compilada para Apple Silicon.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alexpospekhov/Kumo-Forecast-Apple-Silicon-ANE | 313,38 M | 1x7x96 -> 1x7x24 | Apache 2.0 | Hugging Face (Core AI, Apple Silicon) |
| nvidia/Kumo-Forecast | 313,38 M | 1x7x96 -> 1x7x24 | Apache 2.0 | Hugging Face (modelo base) |
| Otros modelos de forecasting | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es exclusivo de pronostico de series temporales: no genera texto, codigo ni mantiene conversaciones, por lo que no debe evaluarse con benchmarks de lenguaje.
- Requiere Apple Silicon con Core AI y macOS 27.3 o superior (h15c); no hay soporte documentado para otras plataformas.
- La palettization 8-bit en ANE falla en compilacion (`aneCompileStatus=1`) con coreai-build 3610.5.4, y la variante GPU LUT8 es 4,6 veces mas lenta que GPU FP16 por la dequantizacion en software.
- Core ML 9 no es una via de conversion valida (falla por un nodo alias FX no soportado).
- RevIN y obs_attn_bias quedan fuera del grafo estatico como preprocesado en host, lo que exige replicar ese pipeline en la aplicacion cliente.
- La model card solo declara ingles como idioma; no hay informacion sobre sesgos, riesgo de alucinacion en el sentido de forecasting (extrapolacion fuera de distribucion) ni sobre el dataset de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar la atribucion a NVIDIA Corporation y el aviso de licencia.
- El repositorio tiene 61 descargas y 0 likes en el momento de la consulta: es una conversion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alexpospekhov/Kumo-Forecast-Apple-Silicon-ANE
- Modelo base: https://huggingface.co/nvidia/Kumo-Forecast
- Repositorio GitHub: https://github.com/alexpospekhov/kumo-apple-silicon
- Coleccion en Hugging Face: https://huggingface.co/collections/alexpospekhov/nvidia-kumo-on-apple-neural-engine-6b1e41427e2c851c14d978ee
- DOI: 10.57967/hf/12399
