# dronefreak/sfnet-rain13k

## Resumen

SFNet (Selective Frequency Network) es una red convolucional para la restauracion de imagenes, en concreto para la eliminacion de lluvia (single image deraining). El checkpoint aqui publicado es un espejo no oficial de los pesos originales del autor Yuning Cui, entrenados sobre el conjunto sintetico Rain13K (13.712 pares lluvia/limpio). El modelo fue presentado en el paper "Selective Frequency Network for Image Restoration" (ICLR 2023) y el codigo oficial esta disponible en el repositorio c-yn/SFNet.

La arquitectura es una U-Net convolucional a tres escalas construida sobre MIMO-UNet, que devuelve salidas a 1/4, 1/2 y resolucion completa (siendo esta ultima el resultado final). Su modulo de frecuencia selectiva dinamica multiproposta separa las caracteristicas en componentes de baja y alta frecuencia mediante filtros paso bajo aprendidos y dependientes de la entrada, y repondera las partes con atencion de canal. El modelo tiene 13,27 millones de parametros y un tamano de repositorio de 0,2 GB.

Este espejo anade un fichero `model.safetensors` con solo los pesos (bit-exactos respecto al original), un `config.json` con metadatos de procedencia y resultados, y una evaluacion independiente sobre los cinco conjuntos de test estandar de Rain13K. La relevancia actual es limitada: se trata de un modelo de investigacion de 2023 para una tarea muy especifica, no de un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SFNet: U-Net convolucional a tres escalas basada en MIMO-UNet con modulo de frecuencia selectiva dinamica multiproposta |
| Parametros totales | 13.274.473 (13,27 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint PyTorch original (`deraining.pkl`) |

## Arquitectura y entrenamiento

SFNet es una red convolucional pura (sin atencion transformer) de tipo U-Net a tres escalas. Su componente diferencial es el modulo de frecuencia selectiva dinamica multiproposta: divide las caracteristicas en partes de baja y alta frecuencia mediante filtros paso bajo aprendidos (kernels de 3x3 y 5x5) cuya respuesta depende de la entrada, y repondera ambas partes con atencion de canal. Ademas, un modulo de desacoplamiento y modulacion amplia el campo receptivo mediante average pooling global y basado en ventanas. La red produce tres salidas a resoluciones 1/4, 1/2 y completa; la de resolucion completa es el resultado final.

El entrenamiento se realizo sobre Rain13K, un conjunto de 13.712 pares sinteticos de imagen con lluvia e imagen limpia. No se documenta en la informacion disponible el numero exacto de iteraciones, la composicion detallada del dataset ni si se emplearon tecnicas de refinamiento posteriores (RLHF/DPO no aplican a este tipo de modelo). El checkpoint original incluye el estado del optimizador en la epoca 270, dato que sugiere la duracion del entrenamiento. La evaluacion del espejo emplea el codigo oficial con padding reflectivo a multiplos de 8 y calculo de PSNR/SSIM sobre el canal Y segun `rgb2ycbcr` de MATLAB.

## Capacidades

- Eliminacion de lluvia en imagenes individuales (single image deraining): entrada RGB con lluvia, salida RGB limpia.
- Restauracion de imagenes a resolucion completa con salidas intermedias a 1/4 y 1/2 de resolucion.
- Procesamiento de imagenes de cualquier tamano (con padding reflectivo a multiplos de 8 en los lados).
- Inferencia determinista y ligera (13,27 M de parametros), apta para ejecucion en CPU o GPU de gama baja.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla de la restauracion de imagen para la que fue entrenado.

## Casos de uso

- Limpieza de imagenes de vigilancia: aplicar el modelo a fotogramas capturados por camaras de trafico o seguridad en condiciones de lluvia para mejorar la visibilidad antes de un pipeline de deteccion de objetos o reconocimiento de matricula.
- Preprocesado en sistemas de vision para vehiculos autonomos: eliminar el ruido de lluvia de las imagenes de camaras antes de alimentar modulos de segmentacion o deteccion, aprovechando su bajo coste computacional (13,27 M de parametros) para inferencia en tiempo casi real.
- Restauracion de fotografias: mejorar imagenes tomadas bajo lluvia en fotografia de paisaje o documental, con la salvedad de que el modelo esta entrenado con lluvia sintetica y puede no transferir bien a fotografias reales.
- Mejora de datasets de entrenamiento: generar versiones limpias de imagenes con lluvia sintetica para aumentar la calidad de datasets usados en el entrenamiento de otros modelos de vision.
- Investigacion en restauracion de imagen: servir como linea base reproducible para comparar nuevos metodos de deraining, gracias a la evaluacion independiente y a los pesos bit-exactos publicados en este espejo.
- Despliegue en dispositivos con recursos limitados: al tener solo 13,27 M de parametros y pesos de 0,2 GB, puede ejecutarse en GPUs de consumo o incluso en CPU para procesamiento por lotes de imagenes.

## Benchmarks y rendimiento

Resultados medidos por el espejo sobre los cinco conjuntos de test estandar de Rain13K (PSNR/SSIM en canal Y, salidas en PNG sin perdida salvo donde se indica):

| Conjunto de test | Imagenes | PSNR (dB) / SSIM medido | Reportado en README oficial |
|---|---|---|---|
| Rain100L | 100 | 38,20 / 0,974 | no disponible |
| Rain100H | 100 | 31,86 / 0,908 | no disponible |
| Test100 | 98 | 31,47 / 0,919 | no disponible |
| Test1200 | 1200 | 32,55 / 0,911 | no disponible |
| Test2800 | 2800 | 34,13 / 0,944 | no disponible |
| Test2800 (salida JPEG, como `test.py`) | 2800 | 33,67 / 0,936 | no disponible |
| Media de los cinco (Test2800 en JPEG) | 4298 | 33,55 / 0,929 | 33,56 / 0,929 |

La diferencia de aproximadamente 0,45 dB en Test2800 se debe a que el script oficial guarda las salidas como JPEG (calidad 75 por defecto de Pillow) porque las entradas son `.jpg`; con ese mismo paso el espejo reproduce las cifras publicadas con un margen de 0,01 dB. No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB para una imagen de tamano moderado; los pesos ocupan aproximadamente 0,05 GB en fp32 (13,27 M de parametros x 4 bytes).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GPU integrada pueden ejecutar el modelo.
- Cabe en cualquier GPU de consumo e incluso en CPU para procesamiento por lotes.
- Opciones de despliegue: PyTorch nativo (el codigo oficial en `SFNet/Image_deraining`), con soporte de `safetensors` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia de milisegundos por imagen en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Conjunto de test | PSNR / SSIM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SFNet (este checkpoint) | 13,27 M | Deraining | Rain100H | 31,86 / 0,908 | MIT | Hugging Face (espejo) |
| ConvIR-S (RESIDE-ITS) | 5,53 M | Dehazing | SOTS indoor | 41,53 / 0,996 | no disponible | Hugging Face (espejo) |
| ConvIR-S (CSD) | 5,53 M | Desnowing | CSD test | 38,43 / 0,988 | no disponible | Hugging Face (espejo) |

Los modelos ConvIR-S pertenecen al mismo autor (Yuning Cui) y a la misma familia de espejos, pero estan entrenados para tareas distintas (dehazing y desnowing), por lo que la comparacion directa de PSNR entre tareas no es valida. No se dispone en la informacion proporcionada de otros modelos de deraining comparables con datos verificables.

## Limitaciones y advertencias

- Entrenado exclusivamente con lluvia sintetica (Rain13K); los propios autores advierten que los modelos entrenados con datos sinteticos pueden no transferir bien a fotografias reales.
- Riesgo de artefactos o suavizado excesivo en imagenes con lluvia real, movimiento o condiciones no representadas en el dataset de entrenamiento.
- No es un modelo generativo ni de proposito general: no genera texto, no razona y no soporta agentes ni tool calling.
- El script oficial de evaluacion guarda salidas como JPEG (calidad 75) cuando la entrada es `.jpg`, lo que degrada la calidad unos 0,45 dB en Test2800; para uso en produccion conviene guardar en PNG u otro formato sin perdida.
- Requiere padding reflectivo a multiplos de 8 en los lados; sin ese paso la inferencia puede fallar o dar resultados incorrectos.
- Licencia MIT, permisiva para uso comercial, pero se trata de un espejo no oficial: la procedencia y el mantenimiento dependen del autor del espejo (dronefreak), no del autor original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/sfnet-rain13k
- Dataset Rain13K (espejo): https://huggingface.co/datasets/dronefreak/Rain13K
- Codigo oficial: https://github.com/c-yn/SFNet
- Paper (ICLR 2023): https://openreview.net/forum?id=tyZ1ChGZIKO
- Espejo ConvIR-S (RESIDE-ITS): https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S (CSD): https://huggingface.co/dronefreak/convir-s-csd
