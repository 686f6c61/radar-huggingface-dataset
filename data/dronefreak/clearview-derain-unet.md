# dronefreak/clearview-derain-unet

## Resumen
ClearView-UNet es un modelo de restauracion de imagenes especializado en la eliminacion de lluvia (single-image deraining), desarrollado por el usuario dronefreak y publicado bajo licencia Apache 2.0. Se trata de una UNet clasica de tipo encoder-decoder, con 21,49 millones de parametros, entrenada sobre una mezcla de datos sinteticos y reales para que el modelo generalice entre dominios en lugar de sobreajustarse a un unico benchmark. El objetivo es recuperar la imagen limpia a partir de una captura con lluvia, un problema relevante en conduccion autonoma, videovigilancia y fotografia aerea.

A diferencia de muchos checkpoints de deraining que se optimizan contra un solo conjunto de test, este modelo selecciona sus pesos contra una metrica de validacion mixta que combina datos reales (SPA-Data, RealRain-1k) con un ancla sintetica (Rain100L). El resultado es un modelo ligero (repo de 0,5 GB) que obtiene PSNR de 30,96 dB en Rain100L, 35,98 dB en RealRain-1k-H y 39,01 dB en SPA-Data, con SSIM de 0,932, 0,971 y 0,980 respectivamente.

Su relevancia practica radica en el tamano reducido y la licencia permisiva, que permiten desplegarlo en pipelines de vision por computador sin grandes requisitos de infraestructura. No es un modelo de lenguaje ni un transformer generativo: es una red convolucional de imagen a imagen, por lo que sus capacidades se limitan estrictamente a la restauracion visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet encoder-decoder convolucional (imagen a imagen) |
| Parametros totales | 21.486.211 (21,49 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precision original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica; la model card declara `en` pero la tarea es visual, independiente del idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch); el repo incluye tambien safetensors segun los tags |

## Arquitectura y entrenamiento
La arquitectura es una UNet vanilla con estructura encoder-decoder y conexiones skip, segun la referencia clasica de Ronneberger et al. (arXiv:1505.04597). El modelo opera como una red de traduccion imagen-a-imagen: recibe una imagen con lluvia y produce la version restaurada, sin componentes de atencion ni mecanismos generativos. Con 21,49 M de parametros, esta en la gama baja de coste computacional para tareas de restauracion.

El entrenamiento combina cinco fuentes mediante la receta `rain_mixed_synthetic_real.yaml` de la libreria ClearView: Rain13K (13.711 pares sinteticos), DDN-Data/Rain1400 (12.600 sinteticos), SPA-Data (6.385 reales), RealRain-1k-H (784 reales) y RealRain-1k-L (784 reales), con sobremuestreo 2x de las fuentes reales. La mezcla efectiva queda en torno al 62 % sintetico y 38 % real. La seleccion de checkpoint se realiza sobre un conjunto de validacion mixto (SPA-Data val limitado a 150 pares, RealRain-1k-H/L con 112 cada uno y Rain100L con 100 como ancla sintetica), lo que evita que un unico dataset domine el criterio de seleccion. No se documenta uso de RLHF ni DPO, algo esperable en un modelo de vision supervisado.

## Capacidades
- Eliminacion de lluvia en imagenes individuales (single-image deraining) en dominios sintetico y real.
- Restauracion de detalle y color tras la eliminacion de artefactos de lluvia, medida con PSNR, SSIM, MAE, MSE, Rain Removal Rate y NIQE.
- Generalizacion entre dominios: entrenado con mezcla sintetico-real, mantiene rendimiento en SPA-Data, RealRain-1k-H y RealRain-1k-L.
- Procesamiento de imagen a imagen mediante la API `DerainingModel` de la libreria ClearView.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente visual.
- No tiene capacidades multilingues, de texto, audio ni vision general; solo restauracion de lluvia.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso
- Conduccion autonoma: preprocesar fotogramas de camaras de vehiculo para eliminar la lluvia antes de pasarlos a modulos de deteccion de peatones, carriles o senales; el modelo es lo bastante ligero (21,49 M de parametros) para ejecutarse en tiempo casi real sobre GPU de gama media.
- Videovigilancia urbana: limpiar imagenes de camaras exteriores en condiciones de lluvia para mejorar la legibilidad de matriculas o rostros en analisis forense posterior.
- Fotografia aerea con drones: restaurar capturas tomadas bajo lluvia ligera o moderada antes de tareas de fotogrametria o mapeo, aprovechando el buen rendimiento en dominios reales (PSNR 35,98-39,01 dB).
- Preprocesado en pipelines de vision por computador: insertar el modelo como etapa previa a clasificadores o detectores que degradan su precision con lluvia, sin reentrenar el modelo aguas abajo.
- Monitorizacion de infraestructuras: limpiar imagenes de camaras fijas en carreteras, presas o tendidos electricos para inspeccion visual automatizada en dias de lluvia.
- Restauracion de archivo y postproduccion: recuperar imagenes historicas o material grabado con lluvia para documentales o analisis, dado que la licencia Apache 2.0 permite uso comercial.
- Prototipado e investigacion: servir de baseline reproducible para comparar tecnicas de deraining, gracias a la receta de mezcla publicada y a las metricas por dataset documentadas.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el split de test propio de cada dataset:

| Test set | Dominio | PSNR (dB) | SSIM | MAE | MSE | Rain Removal Rate | NIQE |
|---|---|---|---|---|---|---|---|
| Rain100L | Sintetico | 30,96 | 0,932 | 0,0180 | 0,00103 | 0,299 | 9,78 |
| Rain100H | Sintetico | 26,41 | 0,823 | 0,0353 | 0,00300 | 0,718 | 12,51 |
| Test100 | Sintetico | 24,91 | 0,836 | 0,0560 | 0,00596 | 0,463 | 9,11 |
| Test1200 | Sintetico | 29,08 | 0,868 | 0,0306 | 0,00209 | 0,439 | 7,00 |
| Test2800 | Sintetico | 30,61 | 0,909 | 0,0222 | 0,00096 | 0,416 | 789,48 |
| DDN-Data | Sintetico | 30,67 | 0,912 | 0,0221 | 0,00096 | 0,404 | 994,14 |
| SPA-Data | Real | 39,01 | 0,980 | 0,0077 | 0,00030 | 0,206 | 6,21 |
| RealRain-1k-H | Real | 35,98 | 0,971 | 0,0126 | 0,00060 | 0,758 | 4,37 |
| RealRain-1k-L | Real | 38,04 | 0,980 | 0,0096 | 0,00035 | 0,700 | 4,35 |
| AllWeather (lluvia+niebla) | Cross-domain (estres) | 13,66 | 0,570 | 0,1867 | 0,05457 | 0,122 | 212,52 |

El model-index oficial solo declara formalmente Rain100L (PSNR 30,96 / SSIM 0,932), SPA-Data (39,01 / 0,980) y RealRain-1k-H (35,98 / 0,971). El resto de filas proviene de la tabla detallada de la model card. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; con 21,49 M de parametros en FP32 el modelo ocupa en torno a 86 MB, mas el pico de activaciones segun resolucion de imagen. Cabe holgadamente en cualquier GPU con 2-4 GB.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100, L4 o RTX 4090; para despliegue en borde, RTX 3060, Jetson Orin o incluso CPU.
- Cabe en GPU de consumo: si, en practicamente todas las tarjetas actuales, incluidas GTX 1650 o inferiores con suficiente memoria para la resolucion de entrada.
- Opciones de despliegue: PyTorch nativo a traves de la libreria ClearView (`DerainingModel`); exportacion a ONNX o TensorRT no esta documentada pero es viable por la arquitectura estandar. vLLM, llama.cpp, Ollama y TGI no aplican (son para LLM).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos por imagen en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares
No se dispone de datos comparativos directos en la informacion proporcionada. Como referencia cualitativa de la categoria de deraining:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ClearView-UNet | 21,49 M | no aplica | Apache 2.0 | Hugging Face |
| Alternativas tipo Restormer, MPRNet o NAFNet | no disponible | no aplica | habitualmente no comercial o mixta | repos y papers |
| Modelos especificos de deraining (p. ej. variantes de DDN, SPA) | no disponible | no aplica | variable | repos de investigacion |

No se han publicado en la informacion disponible cifras de PSNR/SSIM de estos modelos comparables sobre los mismos test sets, por lo que no es posible una comparacion numerica rigurosa.

## Limitaciones y advertencias
- Rendimiento muy degradado en escenarios fuera de dominio: en AllWeather (lluvia+niebla) el PSNR cae a 13,66 dB y el SSIM a 0,570, lo que indica que no sustituye a un modelo especifico de dehazing o de mal tiempo general.
- NIQE anomalamente alto en Test2800 y DDN-Data (789,48 y 994,14), lo que sugiere artefactos perceptuales o diferencias de calibracion en esos conjuntos; conviene validar antes de produccion.
- Rain Removal Rate bajo en SPA-Data (0,206) pese al alto PSNR, lo que puede indicar que elimina menos lluvia de la esperada en escenas reales complejas.
- Riesgo de sobrecorreccion o perdida de textura fina en imagenes con patrones que se confunden con lluvia (rayas, reflejos, cables).
- Entrenado principalmente con lluvia; no se documenta su comportamiento con nieve, granizo, niebla densa o desenfoque de movimiento.
- La model card declara idioma `en`, aunque al ser un modelo visual el idioma no afecta a la tarea; no hay soporte para texto ni instrucciones.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se recomienda conservar el aviso de licencia y citar el trabajo original.
- Metricas no verificadas de forma independiente (`verified: false` en el model-index); tratarlas como declaraciones del autor.
- No hay garantia de mantenimiento: el repo tiene 46 descargas y 0 likes en el momento de la consulta, lo que sugiere adopcion limitada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/clearview-derain-unet
- Repositorio ClearView: https://github.com/dronefreak/clearview/
- Receta de mezcla de entrenamiento: https://github.com/dronefreak/clearview/blob/main/configs/mix/rain_mixed_synthetic_real.yaml
- Receta de validacion: https://github.com/dronefreak/clearview/blob/main/configs/mix/rain_mixed_val.yaml
- Dataset SPA-Data: https://huggingface.co/datasets/dronefreak/SPA-Data
- Dataset RealRain-1k: https://huggingface.co/datasets/dronefreak/RealRain-1k
- Dataset Rain13K: https://huggingface.co/datasets/dronefreak/Rain13K
- Dataset DDN-Data: https://huggingface.co/datasets/dronefreak/DDN-Data
- Paper UNet (Ronneberger et al.): https://arxiv.org/abs/1505.04597
- Paper de referencia sobre deraining (arXiv:2206.05514): https://arxiv.org/abs/2206.05514
