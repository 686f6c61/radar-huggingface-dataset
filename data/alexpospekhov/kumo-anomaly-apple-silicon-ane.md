# alexpospekhov/Kumo-Anomaly-Apple-Silicon-ANE

## Resumen

Kumo-Anomaly-Apple-Silicon-ANE es una conversion nativa para Apple Core AI de nvidia/Kumo-Anomaly, un modelo de difusion para deteccion de anomalias en series temporales multivariantes desarrollado originalmente por NVIDIA Research. El modelo original tiene 2,44 millones de parametros y opera sobre ventanas de forma 1x40x100 (1 canal, 40 pasos temporales, 100 variables). Esta version, publicada por alexpospekhov, ejecuta el modelo al 100 % en el Apple Neural Engine (ANE) de 16 nucleos, sin uso de GPU.

La relevancia de esta conversion radica en que demuestra la viabilidad de ejecutar modelos de difusion para deteccion de anomalias completamente en el ANE de Apple Silicon, con un rendimiento medido de 50,13 ms por paso de denoiser en un M3 Max, lo que supone 2,26 veces mas rapido que la GPU de 40 nucleos del mismo chip en FP16. El modelo se distribuye como paquetes compilados `.h15c.aimodelc` verificables con SHA256, pensados para inferencia en dispositivo (on-device) en macOS 27.3 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para series temporales (diff_TSDiffuser, segun la model card) |
| Parametros totales | 2,44 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana fija de 1x40x100 (40 pasos temporales, 100 variables); series mas largas requieren ventaneo en el host |
| Tipos de cuantizacion | FP16 (ANE y GPU) y FP32 (GPU); no se documentan cuantizaciones de menor precision |
| Idiomas soportados | Ingles (segun metadatos); la tarea es numerica, no linguistica |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes compilados Core AI `.h15c.aimodelc` (ANE FP16, GPU FP16, GPU FP32) con SHA256SUMS |
| Libreria | coreai |
| Modelo base | nvidia/Kumo-Anomaly (relacion: quantized) |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Tamano de variantes | ANE FP16: 6,02 MB; GPU FP16: 4,83 MB; GPU FP32: 9,44 MB |

## Arquitectura y entrenamiento

El modelo es un difusor de series temporales (`diff_TSDiffuser`) de 2,44 M de parametros que procesa ventanas de forma 1x40x100. La inferencia se realiza mediante denoising iterativo con el solver DPM-Solver++ (192 pasos secuenciales en la prueba documentada). La conversion a Core AI introduce tres cambios tecnicos respecto al modelo original: pre-recoleccion en el host de los embeddings flotantes de paso de difusion y de estrategia de enmascarado para eliminar operaciones de lookup de enteros dentro del grafo ANE (que causaban el error de carga `AIModelError 1`); preservacion del orden exacto de activaciones colocando ReLU despues de `norm_after_proj1`, lo que reproduce PyTorch con 115,19 dB de SNR (MAE de 1,60e-6) en el bundle FP32 de GPU; y compilacion ahead-of-time con `coreai-build 3610.5.4` para los objetivos ANE FP16, GPU FP16 y GPU FP32.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens o si se emplearon tecnicas de RLHF o DPO. La model card indica que los pesos originales y el modelo base son de NVIDIA Corporation, bajo licencia Apache 2.0.

## Capacidades

- Deteccion de anomalias en series temporales multivariantes mediante difusion (zero-shot, segun la model card).
- Procesamiento de ventanas de 1x40x100 (40 pasos temporales, 100 variables).
- Ejecucion 100 % en Apple Neural Engine de 16 nucleos con 0 % de uso de GPU.
- Inferencia en dispositivo (on-device) en Apple Silicon (M3 Max, identificador `h15c`).
- Validada sobre telemetria real de la boya NOAA Buoy 42036 (7 canales) durante el huracan Milton.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Monitorizacion de telemetria oceanografica y meteorologica: el modelo se ha validado sobre 7 canales de la boya NOAA Buoy 42036 durante el huracan Milton, detectando el minimo de presion (998,8 hPa) con un pico de score de 0,8105 el 2024-10-09 a las 22:00 UTC. Es adecuado por su ejecucion en dispositivo y su ventana de 40 pasos x 100 variables.
- Deteccion de anomalias en sensores industriales (IoT): con ventanas de 100 variables y 40 pasos, puede desplegarse en un Mac o dispositivo Apple Silicon para monitorizar lineas de produccion sin enviar datos a la nube.
- Monitorizacion de infraestructura en el borde: al ejecutarse en el ANE con 6,02 MB de peso y 64 KB de IOAccelerator, cabe en dispositivos con memoria unificada limitada y permite inferencia local continua.
- Analisis de redes electricas o sistemas SCADA: la forma 1x40x100 se adapta a series multivariantes de hasta 100 sensores con 40 puntos de historia por ventana.
- Investigacion en deteccion de anomalias con difusion: el modelo sirve como referencia reproducible (coseno 0,999999 y SNR de 56,21 dB frente a PyTorch FP32 en la serie continua) para comparar metodos de difusion en series temporales.
- Prototipado de pipelines on-device en macOS: los paquetes `.aimodelc` con SHA256SUMS permiten integrar la inferencia en aplicaciones Core AI con verificacion de integridad.

## Benchmarks y rendimiento

Resultados medidos en Apple M3 Max (48 GB de memoria unificada, macOS 27.3 RC) sobre 4.000 elementos de salida, verificados frente a un oraculo IEEE-754 FP64:

| Variante | Tamano (MB) | Mediana por paso (ms) | Coseno frente a FP64 | SNR (dB) |
|---|---:|---:|---:|---:|
| Core AI ANE FP16 | 6,02 | 50,13 | 0,999906 | 37,16 |
| Core AI GPU FP16 | 4,83 | 113,27 | 0,999992 | 48,03 |
| Core AI GPU FP32 | 9,44 | 103,98 | 1,000000 | 115,19 |

Datos adicionales de la model card: la variante ANE se compila en 1 region ANE fusionada con latencia p10 de 49,86 ms por paso de denoiser (mediana 50,13 ms), 64 KB de IOAccelerator y 16 KB de swap grafico. Sobre 192 pasos secuenciales de DPM-Solver++ en la serie continua de la boya NOAA Buoy 42036, la variante ANE iguala a PyTorch FP32 con coseno 0,999999 y SNR de 56,21 dB, con score que pasa de una linea base de 0,42 a un pico de 0,8105 y vuelve a 0,38.

## Requisitos de hardware

- Ejecucion principal en Apple Neural Engine de 16 nucleos (M3 Max, `h15c`, macOS 27.3 o superior).
- Tamano de pesos: 6,02 MB (ANE FP16), 4,83 MB (GPU FP16) y 9,44 MB (GPU FP32), por lo que cabe holgadamente en cualquier Apple Silicon moderno.
- Uso de GPU: 0 % en la variante ANE; las variantes GPU requieren Metal.
- No se documentan requisitos para GPU NVIDIA ni para consumer GPU de otras plataformas.
- Despliegue mediante la libreria `coreai` (coreai-core 1.0.0) con la variable de entorno `USE_OS_COREAI=1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 50,13 ms de mediana por paso de denoiser en ANE (49,86 ms p10); 113,27 ms en GPU FP16 y 103,98 ms en GPU FP32.
- Rendimiento relativo: 2,26 veces mas rapido que la GPU de 40 nucleos del M3 Max en FP16 y 2,07 veces mas rapido que GPU FP32.

## Comparativa con modelos similares

La informacion proporcionada solo permite comparar las tres variantes de esta misma conversion:

| Variante | Precision | Tamano (MB) | Mediana/paso (ms) | Coseno FP64 | SNR (dB) |
|---|---|---:|---:|---:|---:|
| Core AI ANE FP16 | FP16 | 6,02 | 50,13 | 0,999906 | 37,16 |
| Core AI GPU FP16 | FP16 | 4,83 | 113,27 | 0,999992 | 48,03 |
| Core AI GPU FP32 | FP32 | 9,44 | 103,98 | 1,000000 | 115,19 |

Frente a otros modelos de deteccion de anomalias en series temporales (por ejemplo, el modelo base nvidia/Kumo-Anomaly en PyTorch): el modelo base no dispone de datos de rendimiento en la informacion proporcionada, salvo la comparacion indirecta de que la variante ANE iguala a PyTorch FP32 con coseno 0,999999 y SNR de 56,21 dB en la serie continua. No se dispone de datos de modelos comparables de terceros.

## Limitaciones y advertencias

- Forma de entrada estatica 1x40x100: las series mas largas deben ventanearse en el host.
- Las operaciones de lookup de enteros (`nn.Embedding`) dentro del grafo ANE provocan el error de carga `AIModelError 1`; la conversion resuelve esto pre-recolectando embeddings en el host, pero limita la flexibilidad del grafo.
- La variante ANE FP16 tiene menor fidelidad numerica que FP32 (SNR de 37,16 dB frente a 115,19 dB en la prueba sintetica de un paso), aunque en la serie continua alcanza 56,21 dB.
- Requiere macOS 27.3 o superior, `coreai-core 1.0.0` y la variable `USE_OS_COREAI=1`; no es portable a otras plataformas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base nvidia/Kumo-Anomaly.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones en idiomas distintos del ingles; el modelo es numerico y no genera texto.
- El repositorio tiene 28 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexpospekhov/Kumo-Anomaly-Apple-Silicon-ANE
- Modelo base: https://huggingface.co/nvidia/Kumo-Anomaly
- Repositorio GitHub: https://github.com/alexpospekhov/kumo-apple-silicon
- Coleccion: https://huggingface.co/collections/alexpospekhov/nvidia-kumo-on-apple-neural-engine-6b1e41427e2c851c14d978ee
- Paper: https://huggingface.co/papers/2610.12754
- DOI: 10.57967/hf/12400
