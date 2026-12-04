# dathouzz/da3mono-large-onnx

## Resumen

DA3MONO-LARGE ONNX fp16 es una conversion de formato del modelo Depth Anything 3 (DA3MONO-LARGE) desarrollado por ByteDance Seed, orientado a la estimacion de profundidad monoculo (monocular depth estimation). Este repositorio, publicado por el usuario dathouzz, no contiene pesos reentrenados ni ajustados: se trata exclusivamente de un export a ONNX (opset 17) de los pesos originales convertidos a fp16, con modificaciones a nivel de grafo para preservar el tamano de entrada dinamico. Su relevancia radica en que permite ejecutar el modelo sin PyTorch, unicamente con ONNX Runtime (DirectML, CUDA o CPU), lo que facilita el despliegue en entornos de produccion ligeros o en hardware sin stack de PyTorch.

El modelo original emplea un backbone DINOv2 (Meta, licencia Apache-2.0) y una cabeza DPT para la prediccion de profundidad relativa. La conversion mantiene la fidelidad numerica respecto al modelo PyTorch en fp16: con el mismo preprocesamiento y desactivando el paso de cielo, la correlacion de Pearson es igual o superior a 0,9998 en mapas de profundidad completos, con un error relativo maximo tipico inferior al 2,5 %. El repositorio ocupa 0,7 GB y contiene un unico archivo ONNX de aproximadamente 671 MB.

La innovacion principal respecto al export convencional es la eliminacion del paso de postprocesamiento de cielo del grafo: la probabilidad de cielo se devuelve como segunda salida, dejando al consumidor la decision de aplicar su propia regla. Ademas, el embedding posicional de DINOv2 se redimensiona bicubicamente al grid de parches real, lo que permite procesar imagenes de cualquier tamano cuyos lados sean multiplos de 14.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone DINOv2 y cabeza DPT para profundidad (Depth Anything 3) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16 (pesos y computo interno en fp16; entrada y salidas en float32) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), archivo `da3mono_large_fp16_v3.onnx` |

## Arquitectura y entrenamiento

El modelo subyacente es Depth Anything 3 (DA3MONO-LARGE) de ByteDance Seed, descrito en el paper arXiv:2511.10647. La arquitectura combina un backbone DINOv2 (transformer de vision de Meta, licencia Apache-2.0) con una cabeza DPT (Dense Prediction Transformer) que produce un mapa de profundidad relativa. El export ONNX preserva esta estructura pero introduce tres cambios a nivel de grafo: (1) pesos y computo interno en fp16 con entradas y salidas en float32; (2) embedding posicional dinamico, redimensionado bicubicamente al grid de parches real `(w/14, h/14)` en lugar de usar un factor de escala fijo que congelaria el export a un unico tamano; y (3) tamano de salida trazable, manteniendo el `int(...)` de altura y anchura en la cabeza DPT como valor trazado (`floor`) y usando `Resize` por escala para el upsampling x2.

El paso de postprocesamiento de cielo del modelo monoculo original (que empuja los pixeles de cielo a la profundidad mas lejana mediante muestreo aleatorio y cuantiles) no esta incluido en el grafo. En su lugar, la probabilidad de cielo se expone como segunda salida, permitiendo al consumidor aplicar su propia regla. No se realizo reentrenamiento ni fine-tuning: es una conversion pura de formato. El export se genero con `torch.onnx.export` (opset 17) a partir del `model.safetensors` original (revision `f465978`) cargado con el codigo oficial de ByteDance-Seed/Depth-Anything-3 en el commit `3d835ec`.

## Capacidades

- Estimacion de profundidad relativa monoculo a partir de una imagen RGB, con salida `(1, H, W)` donde valores mayores indican mayor distancia (lejos = mayor); para convencion "cerca = mayor" debe usarse `1 / depth`.
- Prediccion de probabilidad de cielo como salida independiente `(1, H, W)` en rango 0..1, no aplicada al mapa de profundidad.
- Entrada de tamano dinamico: altura y anchura deben ser multiplos de 14, sin restriccion de resolucion fija.
- Ejecucion sin PyTorch mediante ONNX Runtime (DirectML, CUDA o CPU).
- Preprocesamiento requerido: escala a 0..1, normalizacion ImageNet con media `(0.485, 0.456, 0.406)` y desviacion `(0.229, 0.224, 0.225)`, layout NCHW, batch 1.
- No soporta tool calling, agentes, texto, audio ni capacidades multilingues: es un modelo exclusivamente de vision.

## Casos de uso

- Reconstruccion 3D y fotogrametria: el mapa de profundidad relativa por pixel permite generar nubes de puntos o mallas a partir de imagenes individuales, util para pipelines de captura 3D donde no se dispone de estereo.
- Efecto bokeh y desenfoque selectivo en postproduccion: la profundidad relativa permite separar primer plano y fondo para aplicar desenfoque gaussiano dependiente de la distancia, con la salida de cielo como mascara adicional.
- Realidad aumentada y sustitucion de fondo: la profundidad por pixel posibilita oclusion correcta de objetos virtuales y segmentacion de primer plano sin necesidad de un modelo de segmentacion adicional.
- Navegacion de robots y drones: estimacion de distancia relativa a obstaculos en tiempo real (aproximadamente 1,3 s por frame a 1008 px en RTX 3090 con DirectML), adecuada para planificacion de trayectorias en entornos con GPU.
- Generacion de mapas de disparidad para vision estereo y control de profundidad de campo en camaras computacionales: la salida continua y positiva se integra en pipelines de calibracion o en modelos generativos condicionados por profundidad (ControlNet, por ejemplo).
- Procesamiento de imagenes aereas o de satelite: la entrada dinamica permite procesar teselas de alta resolucion (por ejemplo, lado largo de 1680 px, aproximadamente 4,6 s y 11,9 GB de VRAM en RTX 3090) y la salida de cielo ayuda a filtrar regiones nubosas.
- Preprocesamiento para modelos de difusion condicionados por profundidad: el mapa de profundidad se usa como condicion en generacion de imagen o video, con la ventaja de ejecutarse sin PyTorch en el mismo entorno de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (como MMLU, HumanEval o GSM8K, no aplicables a un modelo de vision) en la informacion disponible. La model card unicamente reporta metricas de fidelidad del export respecto al modelo PyTorch original:

| Metrica | Valor |
|---|---|
| Correlacion de Pearson (mapas de profundidad completos) | >= 0,9998 |
| Error relativo maximo tipico | < 2,5 % |

Rendimiento de inferencia reportado en RTX 3090 con ONNX Runtime + DirectML:

| Lado largo | Tiempo | VRAM pico |
|---|---|---|
| 1008 px | aproximadamente 1,3 s | aproximadamente 3 GB |
| 1680 px | aproximadamente 4,6 s | aproximadamente 11,9 GB |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB con lado largo de 1008 px y aproximadamente 11,9 GB con lado largo de 1680 px (medido en RTX 3090 con DirectML).
- GPU recomendadas: RTX 3090 (referencia de las mediciones), asi como cualquier GPU con soporte para DirectML o CUDA y al menos 3 GB de VRAM para resoluciones moderadas.
- Cabe en GPU de consumo: si, con al menos 3 GB de VRAM a 1008 px; resoluciones mayores requieren GPUs de gama alta (RTX 3090, RTX 4090) o profesionales (A100, H100).
- Opciones de despliegue: ONNX Runtime con ejecucion DirectML, CUDA o CPU. No requiere PyTorch.
- Latencia y throughput: aproximadamente 1,3 s por imagen a 1008 px y aproximadamente 4,6 s a 1680 px en RTX 3090; no se han publicado cifras de throughput por lotes ni de latencia en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DA3MONO-LARGE ONNX fp16 (este) | no disponible | Imagen dinamica, lados multiplos de 14 | Apache 2.0 | ONNX en Hugging Face | Export sin PyTorch, salida de cielo separada |
| depth-anything/DA3MONO-LARGE (original) | no disponible | Imagen dinamica | Apache 2.0 | PyTorch en Hugging Face | Modelo base; incluye postprocesamiento de cielo en el grafo |
| Otros modelos de profundidad monoculo (por ejemplo, Depth Anything V2, MiDaS) | no disponible | Imagen | variable (MIT, Apache 2.0, etc.) | PyTorch, ONNX en algunos casos | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion no oficial: no esta afiliada ni respaldada por ByteDance. La responsabilidad sobre el export recae en el autor del repositorio.
- El paso de postprocesamiento de cielo esta eliminado del grafo; si se necesita el comportamiento original, el consumidor debe aplicar su propia regla sobre la salida `sky`.
- La salida es profundidad relativa, no metrica: no proporciona distancias absolutas en metros sin calibracion adicional.
- Restriccion de entrada: altura y anchura deben ser multiplos de 14; otros tamanos requieren redimensionado previo.
- Preprocesamiento obligatorio: normalizacion ImageNet con media y desviacion especificas; un preprocesamiento distinto degrada la fidelidad.
- Riesgo de alucinacion en regiones ambiguas (superficies reflectantes, texturas repetitivas, objetos transparentes) inherente a los modelos de profundidad monoculo.
- Sesgos del dataset de entrenamiento original no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de atribucion a ByteDance y a Meta (DINOv2) segun los archivos `LICENSE` y `NOTICE`.
- No dispone de descargas ni likes en el momento de la consulta; la validacion en produccion corre por cuenta del integrador.
- Solo batch 1 en la firma de entrada; no se documenta soporte para lotes mayores.

## Enlaces

- Repositorio ONNX: https://huggingface.co/dathouzz/da3mono-large-onnx
- Modelo base: https://huggingface.co/depth-anything/DA3MONO-LARGE
- Codigo oficial: https://github.com/ByteDance-Seed/Depth-Anything-3
- Paper: https://arxiv.org/abs/2511.10647
