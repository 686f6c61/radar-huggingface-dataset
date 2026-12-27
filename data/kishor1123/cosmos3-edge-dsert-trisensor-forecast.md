# kishor1123/Cosmos3-Edge-DSERT-TriSensor-Forecast

## Resumen

Cosmos3-Edge-DSERT-TriSensor-Forecast es un modelo de mundo (world model) especializado en predicción de vídeo multi-sensor para conducción autónoma, desarrollado por el usuario kishor1123 como un ajuste fino completo (fine-tune) del modelo base nvidia/Cosmos3-Edge. A partir de 0,5 segundos de conducción real (5 fotogramas) a 10 fps, el modelo pronostica los 2 segundos siguientes (20 fotogramas) de forma simultánea para tres sensores: cámara RGB frontal, cámara térmica y profundidad LiDAR.

La entrada se organiza como un vídeo único en rejilla 2×2 de 1280×704 píxeles (RGB arriba a la izquierda, térmica arriba a la derecha, profundidad LiDAR abajo a la izquierda y un cuadrante negro abajo a la derecha), con un prompt de texto fijo que incluye condiciones meteorológicas e iluminación. El modelo cuenta con aproximadamente 3.773 millones de parámetros (3,77 B) en formato safetensors y un repositorio de 15,3 GB.

Su relevancia radica en que aborda una tarea poco común: la predicción conjunta y coherente de tres modalidades sensoriales bajo condiciones meteorológicas adversas (niebla, lluvia, nieve), un escenario crítico para la validación de sistemas de percepción en vehículos autónomos. Está liberado bajo licencia CC BY-NC 4.0, exclusivamente para investigación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cosmos3_omni (world model de vídeo de NVIDIA Cosmos3, con código personalizado `custom_code`) |
| Parametros totales | 3.773.848.496 (≈3,77 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada de 5 fotogramas reales; salida de 93 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt usa frases fijas en inglés) |
| Licencia | cc-by-nc-4.0 (solo investigación no comercial) |
| Formato de pesos | safetensors |
| Libreria | cosmos (NVIDIA cosmos-framework, probado en el commit b52271d) |
| Pipeline | video-to-video |
| Modelo base | nvidia/Cosmos3-Edge (fine-tune completo) |
| Dataset de entrenamiento | jeongyh98/DSERT-RoLL (103 drives) |
| Resolucion de entrada | 1280×704, 10 fps, 5 fotogramas reales |
| Tamano del repositorio | 15,3 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del world model nvidia/Cosmos3-Edge, perteneciente a la familia Cosmos3 de NVIDIA y etiquetado con el tipo de arquitectura `cosmos3_omni`. Se trata de un modelo de generación de vídeo condicionado por prompt de texto que opera sobre una rejilla multi-sensor 2×2, siguiendo el formato de la tarea establecido por TriCosmos-2.5-predict. La decodificación utiliza el VAE de Wan2.2, que no se incluye en el repositorio y que el framework cosmos-framework descarga automáticamente.

El entrenamiento se realizó sobre el dataset DSERT-RoLL, que comprende 103 drives de conducción con tres sensores sincronizados. Los datos de LiDAR emplean el barrido actual y los dos anteriores, con cierre de pequeños huecos entre líneas de escaneo. El prompt de texto sigue una estructura fija de descripción de diseño seguida de condiciones meteorológicas (`clear weather`, `fog`, `light rain`, `heavy rain`, `light snow`, `heavy snow`) e iluminación (`low light`, `overexposed`, `high dynamic range` o ninguna). No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La selección del checkpoint se realizó comparando los pasos 1.500, 2.000 y 2.500, además de una ejecución separada de 1.000 pasos, sobre 40 ventanas de validación adicionales.

## Capacidades

- Predicción de vídeo multi-sensor: genera 2 segundos futuros (20 fotogramas evaluados) de forma simultánea para cámara RGB, cámara térmica y profundidad LiDAR a partir de 5 fotogramas reales.
- Coherencia temporal y entre modalidades: los tres sensores comparten un único vídeo en rejilla 2×2, lo que impone consistencia espacial y temporal entre RGB, térmica y LiDAR.
- Condicionamiento por meteorología e iluminación: acepta prompts de texto con condiciones como niebla, lluvia ligera o intensa, nieve ligera o intensa, y luz baja, sobreexposición o alto rango dinámico.
- Codificación de profundidad LiDAR: usa la fórmula `round(1 + 254 × (1 − metros / 80))`, donde los valores cercanos son brillantes y 0 indica ausencia de retorno.
- Generación de 93 fotogramas de salida, de los cuales los fotogramas 0–4 repiten la entrada y los fotogramas 5–24 constituyen el pronóstico evaluado.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Validación de percepción en conducción autónoma: el modelo permite generar futuros plausibles de RGB, térmica y LiDAR para comprobar si un sistema de detección mantiene el rendimiento en los 2 segundos siguientes, especialmente en niebla, lluvia y nieve, donde los datos reales son escasos.
- Aumento de datos para entrenamiento de detectores: a partir de 5 fotogramas reales se pueden sintetizar secuencias coherentes de tres modalidades, útiles para ampliar datasets de percepción con condiciones meteorológicas poco frecuentes.
- Evaluación de robustez meteorológica: con prompts como `fog` o `heavy rain`, el modelo permite estudiar cómo degrada la predicción de cada sensor y comparar el impacto en RGB frente a térmica o LiDAR.
- Investigación en world models multi-sensor: sirve como referencia para estudiar la coherencia entre modalidades en un único vídeo 2×2 y para comparar estrategias de fine-tune completo frente a LoRA (como TriCosmos).
- Simulación de escenarios para planificación: los pronósticos de profundidad LiDAR a 2 segundos pueden alimentar módulos de planificación de trayectoria en entornos simulados, siempre que no se usen como verdad de referencia en sistemas críticos.
- Análisis de condiciones de baja visibilidad: la combinación de cámara térmica y LiDAR en el mismo vídeo permite estudiar la complementariedad de sensores en niebla y nieve, donde la cámara RGB pierde información.
- Benchmarking de modelos de predicción de vídeo: las métricas PSNR, LPIPS y error LiDAR publicadas en la model card permiten reproducir la evaluación sobre 300 ventanas de 58 drives de validación.

## Benchmarks y rendimiento

Evaluación sobre 300 ventanas de 58 drives de validación en seis condiciones meteorológicas, con horizonte de 2 segundos a 640×352 por sensor. Ninguno de esos drives se usó en entrenamiento.

| Metrica | Repetir ultimo fotograma | TriCosmos, LoRA tri-sensor | LoRAs single-sensor de TriCosmos | Este modelo |
|---|---|---|---|---|
| RGB PSNR (dB) ↑ | 19,26 | 21,71 | 21,79 | 21,93 |
| RGB LPIPS ↓ | 0,351 | 0,304 | 0,284 | 0,282 |
| Thermal PSNR (dB) ↑ | 22,90 | 24,61 | 24,86 | 25,39 |
| Thermal LPIPS ↓ | 0,258 | 0,270 | 0,243 | 0,229 |
| LiDAR error medio (m) ↓ | 5,71 | 4,68 | 6,81 | 4,26 |
| LiDAR δ1 ↑ | 0,777 | 0,794 | 0,752 | 0,823 |

Resultados en los 31 drives que no participaron en la selección del checkpoint:

| 31 drives no usados para elegir | Repetir ultimo fotograma | Este modelo |
|---|---|---|
| RGB PSNR ↑ / LPIPS ↓ | 18,17 / 0,368 | 21,00 / 0,293 |
| Thermal PSNR ↑ / LPIPS ↓ | 20,94 / 0,297 | 23,74 / 0,256 |
| LiDAR error medio (m) ↓ / δ1 ↑ | 4,78 / 0,782 | 3,45 / 0,839 |

Resultados por meteorología (este modelo, con repetir el último fotograma entre paréntesis):

| Condicion | Drives | RGB PSNR ↑ | Thermal PSNR ↑ | LiDAR error medio (m) ↓ |
|---|---|---|---|---|
| Clear | 30 | 20,6 (17,9) | 22,3 (19,1) | 3,1 (4,2) |
| Fog | 9 | 26,5 (23,6) | 33,1 (32,4) | 5,4 (6,9) |
| Light rain | 5 | 23,0 (20,4) | 27,7 (25,8) | 4,8 (6,9) |
| Heavy rain | 6 | 25,1 (23,2) | 29,8 (28,7) | 5,5 (7,4) |
| Light snow | 6 | 20,7 (18,0) | 31,1 (29,5) | 4,0 (5,9) |
| Heavy snow | 2 | no puntuado | no puntuado | 13,5 (16,3) |

Datos adicionales: en LiDAR a menos de 10 m, el error medio es de 2,47 m frente a 2,99 m al repetir el último fotograma. Las puntuaciones de cámara excluyen ventanas con casi ningún contenido visible (285 ventanas para RGB y 280 para térmica). La comparación con TriCosmos no es homogénea: este modelo es un fine-tune completo de un modelo base distinto entrenado con 103 drives, mientras que TriCosmos es un LoRA entrenado con 35 secuencias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 3,77 B de parámetros en safetensors (15,3 GB de repositorio), el peso en precisión completa ronda los 7,5 GB, pero no se especifica el requisito real de VRAM ni el consumo del VAE de Wan2.2.
- GPU recomendadas: no disponible. No se indican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no disponible. La model card indica explícitamente que el modelo es demasiado grande para ejecutarse en un navegador y remite a una versión pequeña separada (TriSmall, 28 millones de parámetros) para demos locales.
- Opciones de despliegue: NVIDIA cosmos-framework (probado en el commit `b52271d`), que descarga automáticamente el VAE de Wan2.2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Descarga: `hf download kishor1123/Cosmos3-Edge-DSERT-TriSensor-Forecast --local-dir ./edge-tri`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (RGB PSNR / LiDAR error) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Cosmos3-Edge-DSERT-TriSensor-Forecast) | 3,77 B | 5 fotogramas reales → 20 evaluados | 21,93 dB / 4,26 m | CC BY-NC 4.0 | Hugging Face, 45 descargas |
| TriCosmos-2.5-predict (SORALab) | no disponible (LoRA) | tri-sensor, misma tarea | 21,71 dB / 4,68 m | no disponible | Hugging Face |
| TriSmall-RGB-Thermal-LiDAR-Forecast (kishor1123) | 28 M | misma tarea, versión reducida | no disponible | no disponible | Hugging Face, con demo en navegador |
| Repetir ultimo fotograma (baseline) | 0 | 5 fotogramas | 19,26 dB / 5,71 m | no aplica | no aplica |

La comparación con TriCosmos no es equivalente: este modelo es un fine-tune completo sobre nvidia/Cosmos3-Edge con 103 drives, mientras que TriCosmos es un LoRA entrenado con 35 secuencias.

## Limitaciones y advertencias

- Nieve intensa: el rendimiento es débil. El error LiDAR es de 13,5 m, solo hay dos drives puntuados y sus imágenes de cámara están demasiado vacías para evaluarse. En las pocas ventanas de nieve intensa usadas para elegir el checkpoint, la térmica fue peor que repetir el último fotograma (38,4 frente a 41,3 dB).
- Térmica en niebla y lluvia intensa: la ganancia es pequeña. En niebla, el LPIPS térmico es ligeramente peor que repetir el último fotograma (0,113 frente a 0,106).
- Entrenamiento: la pérdida de validación fue mínima en el paso 900 y subió después, aunque las puntuaciones de pronóstico siguieron mejorando ligeramente, por lo que entrenar más tiempo con los mismos clips probablemente no ayude.
- Pronóstico único: las salidas representan un futuro plausible, no una predicción sobre la que actuar. Usuarios de la vía pequeños o que aparecen de repente pueden faltar en el pronóstico.
- Generalización: entrenado con una única configuración de sensores. Otros vehículos, cámaras, LiDARs y regiones no han sido probados.
- Seguridad: no validado para uso crítico de seguridad ni como verdad de referencia para percepción.
- Licencia: CC BY-NC 4.0, uso exclusivamente no comercial. Restringe el despliegue en productos o servicios comerciales.
- Idiomas: no se dispone de información sobre capacidades multilingües; los prompts de entrenamiento están en inglés con vocabulario fijo.
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kishor1123/Cosmos3-Edge-DSERT-TriSensor-Forecast
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Dataset DSERT-RoLL: https://huggingface.co/datasets/jeongyh98/DSERT-RoLL
- Tarea de referencia TriCosmos-2.5-predict: https://huggingface.co/SORALab/TriCosmos-2.5-predict
- Demo TriSmall en navegador: https://huggingface.co/spaces/kishor1123/TriSmall-Forecast-Demo
- Modelo TriSmall: https://huggingface.co/kishor1123/TriSmall-RGB-Thermal-LiDAR-Forecast
- Framework NVIDIA cosmos-framework: https://github.com/NVIDIA/cosmos-framework
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Paper referenciado (arxiv:2611.22669): https://arxiv.org/abs/2611.22669
