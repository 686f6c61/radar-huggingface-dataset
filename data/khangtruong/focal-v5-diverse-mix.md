# KhangTruong/focal-v5-diverse-mix

## Resumen

focal-v5-diverse-mix es un checkpoint de un modelo de segmentacion de imagenes basado en la arquitectura SID-UNet, desarrollado por el usuario KhangTruong y publicado en Hugging Face bajo licencia Apache 2.0. Su proposito es la deteccion y segmentacion a nivel de pixel de imagenes sinteticas o manipuladas, es decir, localizar las regiones de una imagen que han sido generadas por difusion o modificadas mediante tecnicas de inpainting.

El modelo se distribuye como pesos de PyTorch (formato `.pt`) con un tamano de repositorio de 1,4 GB, lo que sugiere un backbone de tipo UNet de tamano medio. La model card indica que la version activa es `v1`, entrenada durante 3 epocas, con una mejor puntuacion de validacion de 0,7374. No se especifican parametros totales, longitud de contexto ni idiomas, ya que no es un modelo de lenguaje sino un modelo de vision.

La relevancia actual del modelo radica en el auge de la generacion de imagenes por difusion y la necesidad de herramientas forenses capaces de localizar manipulaciones a nivel de pixel. Los resultados publicados muestran un AUROC pixel-level de 0,8113 y una precision de pixel de 0,8707 sobre el protocolo de evaluacion MVSS-v1, con un rendimiento muy desigual segun el subconjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SID-UNet (UNet para segmentacion de imagenes sinteticas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en punto flotante) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura SID-UNet, una variante de red UNet disenada para la segmentacion de imagenes sinteticas y la deteccion de manipulaciones por difusion. La libreria asociada es `sid-unet` y el pipeline declarado es `image-segmentation`, lo que confirma que la salida es una mascara de segmentacion por pixel que indica que regiones de la imagen son sinteticas o manipuladas.

Segun la model card, el checkpoint `v1` se entreno durante 3 epocas y alcanzo su mejor puntuacion de validacion (0,7374) en la epoca 3. No se detallan el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO, algo esperable en un modelo de vision. La evaluacion cruzada se realizo sobre el dataset `KhangTruong/Tampered-Images-Combined-Dataset-Fake` con la configuracion `eval_mvss_v1_protocol` y 1660 muestras. Cabe senalar que la matriz de evaluacion cruzada hace referencia al checkpoint `focal_v4_manifold_casia`, por lo que los resultados publicados corresponden a una version previa y no directamente a `focal-v5-diverse-mix`.

## Capacidades

- Segmentacion a nivel de pixel de imagenes generadas por difusion o manipuladas mediante inpainting.
- Deteccion de regiones sinteticas en imagenes, con salida de mascara binaria o probabilistica.
- Evaluacion forense de imagenes para identificar manipulaciones localizadas.
- Clasificacion implicita de imagenes reales frente a sinteticas a traves de la mascara de segmentacion.
- No soporta tool calling, function calling ni razonamiento multi-paso, al no ser un modelo de lenguaje.
- No dispone de capacidades multilingues, de generacion de texto ni de modo de razonamiento.
- No se documentan capacidades de vision mas alla de la segmentacion (sin OCR, VQA ni captioning).

## Casos de uso

- Verificacion forense de imagenes en medios de comunicacion: el modelo genera una mascara por pixel que permite a un periodista o verificador localizar las zonas manipuladas de una fotografia antes de publicarla, gracias a su salida de segmentacion a nivel de pixel.
- Moderacion de contenido en plataformas: integrado en un pipeline de subida de imagenes, el modelo puede marcar automaticamente imagenes generadas por IA o con regiones inpainted para revision humana, usando el AUROC de 0,8113 como umbral de cribado.
- Deteccion de fraude documental: en la verificacion de documentos escaneados o fotografias de identificacion, el modelo puede senalar regiones alteradas por inpainting, aunque su rendimiento en subconjuntos como COCO_Inpaint (IoU 0,0188) exige cautela.
- Analisis de contenido en redes sociales: para detectar imagenes sinteticas virales, el modelo puede procesar lotes de imagenes y producir mascaras que alimenten un sistema de alertas, aprovechando su precision de pixel de 0,8707.
- Investigacion en deteccion de deepfakes de imagen: como baseline reproducible con licencia Apache 2.0, el modelo sirve para comparar tecnicas de segmentacion de manipulaciones sobre el protocolo MVSS-v1.
- Automatizacion de auditorias de datasets: al evaluar conjuntos de imagenes de entrenamiento, el modelo puede identificar muestras sinteticas contaminantes mediante la segmentacion de regiones generadas.
- Prototipado de sistemas de autenticacion de imagenes: el modelo puede integrarse como componente de un pipeline de procedencia de contenido, generando mapas de calor de manipulacion para su inspeccion.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al checkpoint `focal_v4_manifold_casia` sobre la configuracion `eval_mvss_v1_protocol` (1660 muestras). No se han publicado resultados especificos de `focal-v5-diverse-mix` en la informacion disponible.

| Metrica | Valor |
|---|---|
| Loss | 0,4813 |
| IoU | 0,4397 (IC 95%: 0,4200-0,4594) |
| Dice / F1 | 0,4934 |
| AUROC pixel-level | 0,8113 |
| Precision de pixel | 0,8707 |
| Precision | 0,5166 |
| Recall | 0,5661 |
| Especificidad | 0,9261 |

Desglose por subconjunto (checkpoint `focal_v4_manifold_casia`):

| Sub-dataset | IoU | Dice / F1 | AUROC | Pixel Acc |
|---|---|---|---|---|
| CASIA_V1 | 0,8429 | 0,8912 | 0,9847 | 0,9785 |
| CASIA_V2 | 0,8979 | 0,9281 | 0,9927 | 0,9853 |
| COCO_Inpaint | 0,0188 | 0,0332 | 0,5300 | 0,8859 |
| CocoGlide | 0,4909 | 0,5728 | 0,8298 | 0,7955 |
| Columbia_Gray | 0,9460 | 0,9603 | 0,9805 | 0,9775 |
| Coverage | 0,6241 | 0,6970 | 0,9418 | 0,9290 |
| HiFi_IFDL | 0,3882 | 0,4638 | 0,8227 | 0,7455 |
| IMD2020 | 0,0506 | 0,0721 | 0,6622 | 0,8908 |
| IMD2020_RealLife | 0,6181 | 0,7029 | 0,9830 | 0,9595 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,4 GB, por lo que la inferencia en precision completa requiere aproximadamente 2-3 GB de VRAM, y menos con cuantizacion a FP16 o INT8.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. Para procesamiento por lotes a gran escala se recomiendan A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas consumer con 4 GB o mas de VRAM.
- Opciones de despliegue: al ser un modelo PyTorch con libreria `sid-unet`, el despliegue se realiza mediante scripts de PyTorch o TorchScript; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos de deteccion de imagenes sinteticas (como MVSS-Net, TruFor o PSCC-Net). Los unicos datos comparativos disponibles son los del propio checkpoint `focal_v4_manifold_casia` frente a si mismo en la matriz de evaluacion cruzada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| focal-v5-diverse-mix | no disponible | no aplica | no disponible (v5); v4: AUROC 0,8113 | Apache 2.0 | Hugging Face |
| Alternativas (MVSS-Net, TruFor, PSCC-Net) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados publicados corresponden al checkpoint `focal_v4_manifold_casia`, no a `focal-v5-diverse-mix`; no hay evidencia directa del rendimiento de la version v5.
- Rendimiento muy desigual segun el tipo de manipulacion: IoU de 0,0188 en COCO_Inpaint y 0,0506 en IMD2020, frente a 0,9460 en Columbia_Gray. El modelo falla en inpainting de escenas naturales.
- Riesgo de falsos positivos y negativos en imagenes fuera de la distribucion de entrenamiento; la precision de 0,5166 indica que aproximadamente la mitad de los pixeles marcados como manipulados no lo estan.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento, lo que dificulta evaluar su robustez frente a sesgos de genero, raza o tipo de imagen.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias de idoneidad forense; el modelo no debe usarse como unica fuente de decision en contextos legales.
- No es un modelo de lenguaje: no soporta instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.
- El repositorio tiene solo 14 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.
- No se especifican requisitos de preprocesado (resolucion de entrada, normalizacion) en la informacion disponible, lo que puede afectar a la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/KhangTruong/focal-v5-diverse-mix
- Dataset de evaluacion: https://huggingface.co/datasets/KhangTruong/Tampered-Images-Combined-Dataset-Fake
- Checkpoint previo referenciado: https://huggingface.co/KhangTruong/focal-v4-manifold-casia
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
