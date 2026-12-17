# mimikHF/so101-wrist-seg

## Resumen

`so101-wrist-seg` es un modelo de segmentacion semantica por pixel desarrollado por mimik para el showcase mimOE RoboPro, formado por dos brazos roboticos SO-101 que se pasan un cubo de espuma rosa. El modelo se ejecuta exclusivamente sobre la camara de muneca de cada brazo y clasifica cada pixel de una imagen de 320x240 en una de seis clases: fondo, tablero, franja, borde, robot y cubo.

La arquitectura es un encoder-decoder ligero: encoder MobileNetV3-Large de torchvision inicializado con pesos ImageNet-1k y un decoder estilo U-Net con conexiones de salto de 96/64/40/32 canales. Con 3,1 millones de parametros y 12,6 MB, esta disenado para inferencia de baja latencia en el borde, con ~5-6 ms por fotograma en un AMD Ryzen AI Max+ 395 y 8 ms de mediana en la demo en vivo con ambos brazos compartiendo GPU.

Su relevancia practica esta en la combinacion de tamano minimo, robustez frente a cambios de iluminacion (100% de deteccion del cubo en 17 condiciones de luz simuladas) y una licencia Apache 2.0 que permite uso comercial, lo que lo hace adecuado como pieza de percepcion en pipelines de robotica de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: MobileNetV3-Large (torchvision) + decoder U-Net con conexiones de salto (96/64/40/32 canales) |
| Parametros totales | 3,1 M (12,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 240x320) |
| Tipos de cuantizacion | no disponible (pesos exportados en float32) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 (Copyright 2026 mimik); encoder inicializado desde torchvision (BSD-3-Clause) e ImageNet-1k (terminos no comerciales) |
| Formato de pesos | ONNX (`so101-wrist-seg.onnx` para CPU; `so101-wrist-seg-opset17.onnx` para AMD GPU con MIGraphX) |

Detalles de entrada y salida:

| Elemento | Especificacion |
|---|---|
| Entrada | `rgb`, float32 `[1, 3, 240, 320]`, RGB en rango [0, 1] (normalizacion ImageNet integrada en el modelo) |
| Salida | `logits`, float32 `[1, 6, 240, 320]`; argmax sobre los 6 canales |
| Clases | 0 background, 1 board, 2 stripe, 3 edge (red tape), 4 robot, 5 cube |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder de segmentacion semantica. El encoder es MobileNetV3-Large de torchvision, inicializado con los pesos `IMAGENET1K_V1`, y el decoder es una pequena estructura estilo U-Net con conexiones de salto de 96, 64, 40 y 32 canales. El resultado son 3,1 millones de parametros y un fichero de 12,6 MB, pensado para ejecutarse en el borde junto al brazo robotico.

El entrenamiento se realizo sobre aproximadamente 8.600 fotogramas reales de camara de muneca de la escena de la demo, etiquetados de forma automatica. Se aplico una aumentacion agresiva de iluminacion: brillo entre x0,4 y x1,8, temperatura de color entre 2.500 y 10.000 K, tintes de escenario, contraste, gamma, focos, ruido, compresion JPEG y desenfoque, ademas de pequenos desplazamientos geometricos. Se entrenaron 25 epocas en una AMD Radeon 8060S con ROCm.

La salida de segmentacion se convierte en la posicion 3D y el angulo de guinada del cubo cruzando los rayos de pixel de la lente calibrada de la muneca (posados por la cinematica directa del brazo) con el plano de la cara superior del cubo, cuyo tamano es conocido.

## Capacidades

- Segmentacion semantica por pixel en imagenes de camara de muneca de 320x240 con seis clases.
- Deteccion robusta del cubo bajo cambios de iluminacion: 100% de acierto dentro de 8 px de la referencia en las 17 condiciones de luz simuladas.
- Estimacion de pose 3D del cubo (posicion y guinada) combinando la mascara del cubo con la lente calibrada y la cinematica directa del brazo.
- Inferencia de baja latencia apta para bucles de control robotico en tiempo real.
- Ejecucion en CPU (ONNX Runtime) y en GPU AMD (ONNX Runtime + MIGraphX, ROCm 7.2.4).
- Servicio mediante la API compatible con KServe v2 de mimOE, con id de modelo `so101-wrist-seg`.
- No dispone de capacidades linguisticas, de generacion de texto, de tool calling ni de agentes.

## Casos de uso

- Localizacion de objetos para manipulacion robotica: el modelo segmenta el cubo en la imagen de la camara de muneca y, cruzando los rayos de pixel con la cinematica directa, obtiene la posicion 3D y la guinada para planificar la agarradura.
- Demostraciones de brazos duales coordinados: en el showcase de CES 2026 dos brazos SO-101 comparten una GPU y ejecutan el modelo a 8 ms de mediana, lo que permite pasarse el cubo sin colisiones.
- Robotica educativa y prototipado con SO-101: al ser un ONNX de 12,6 MB y Apache 2.0, se puede desplegar en un portatil o en un mini-PC con CPU y ejecutar a 2,3 ms por fotograma.
- Percepcion en el borde con hardware AMD: la variante `so101-wrist-seg-opset17.onnx` corre sobre Radeon 8060S con MIGraphX, adecuada para estaciones de trabajo con Ryzen AI Max+ 395.
- Servicios de inferencia compatibles con KServe v2: cualquier cliente que haga `POST /mimik-ai/kserve/v2/models/so101-wrist-seg/infer` con el tensor `rgb` obtiene las mascaras sin acoplarse a un runtime concreto.
- Deteccion de objetos sobre superficies de trabajo: las clases `board`, `stripe` y `edge` permiten delimitar el area de trabajo y las marcas de referencia en la escena.
- Control de calidad en celulas robotizadas: la mascara de la clase `robot` (IoU 0,91) sirve para verificar oclusión y evitar colisiones entre el brazo y el cubo.

## Benchmarks y rendimiento

Resultados en episodios de validacion reservados:

| Metrica | Valor |
|---|---|
| Cubo detectado a menos de 8 px de la referencia | 100% en las 17 luces simuladas |
| Comparativa con umbral de color | 1-87% de fotogramas bajo luces distintas a la de sala |
| IoU clase cube | 0,98 |
| IoU clase robot | 0,91 |
| IoU clase background | 0,91 |
| IoU clase board | 0,89 |
| IoU clase edge | 0,89 |
| IoU clase stripe | 0,87 |

Rendimiento de inferencia:

| Entorno | Latencia |
|---|---|
| mimOE KServe en Ryzen AI Max+ 395 (GPU Radeon 8060S o CPU) | ~5-6 ms por fotograma |
| Show en vivo con dos brazos compartiendo GPU | 8 ms de mediana |
| ONNX Runtime en CPU (solo modelo) | 2,3 ms |

## Requisitos de hardware

- VRAM estimada: el modelo pesa 12,6 MB en float32; la huella en memoria es minima (decenas de MB contando activaciones de 240x320).
- Cabe en cualquier GPU de consumo e incluso en CPU; no requiere acelerador dedicado.
- GPU recomendadas: Radeon 8060S (Ryzen AI Max+ 395) con ROCm 7.2.4 y MIGraphX para la variante opset 17; cualquier CPU x86 sirve para la variante estandar.
- Opciones de despliegue: mimOE (`mimoe model push` y `mimoe model load`) con API KServe v2; ONNX Runtime CPU; ONNX Runtime + MIGraphX en AMD GPU.
- Latencia: 2,3 ms en CPU (modelo aislado), 5-6 ms por fotograma a traves de mimOE KServe, 8 ms de mediana con dos brazos compartiendo GPU.
- Throughput: no se ha publicado una cifra explicita de fotogramas por segundo; a partir de las latencias indicadas se situa en el orden de 125-435 fps segun el entorno.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, este modelo se situa en la liga de segmentadores ligeros tipo MobileNetV3/U-Net para robotica de borde, pero no hay datos de terceros en la informacion proporcionada para una tabla comparativa fiable.

## Limitaciones y advertencias

- El entrenamiento proviene de una unica sala; las 17 condiciones de luz de test son simulaciones de desplazamiento de color, no escenas reales distintas.
- Las etiquetas de entrenamiento son automaticas, por lo que los IoU reportados miden concordancia con esas etiquetas y no con anotacion humana.
- El modelo esta especializado en la escena de la demo (tablero, franja, borde, robot y cubo); no generaliza a objetos o entornos fuera de ese dominio.
- La licencia del modelo es Apache 2.0, pero el encoder se inicializo con pesos ImageNet-1k cuyas imagenes tienen terminos de investigacion no comercial; conviene revisar esa cadena de licencias antes de un uso comercial estricto.
- No dispone de cuantizaciones publicadas; el despliegue en hardware muy limitado requiere exportar y validar una cuantizacion propia.
- No hay informacion sobre sesgos, alucinacion (no aplica a un segmentador) ni sobre el rendimiento con camaras distintas a la lente calibrada de la muneca.
- La estimacion de pose 3D depende de la calibracion de la lente y de la cinematica directa del brazo; errores en esos parametros degradan directamente la precision.

## Enlaces

- Hugging Face: https://huggingface.co/mimikHF/so101-wrist-seg
- Fichero ONNX CPU: https://huggingface.co/mimikHF/so101-wrist-seg/blob/main/so101-wrist-seg.onnx
- Fichero ONNX opset 17 (AMD GPU): https://huggingface.co/mimikHF/so101-wrist-seg/blob/main/so101-wrist-seg-opset17.onnx
- Licencia: https://huggingface.co/mimikHF/so101-wrist-seg/blob/main/LICENSE
- Aviso de copyright: https://huggingface.co/mimikHF/so101-wrist-seg/blob/main/NOTICE
