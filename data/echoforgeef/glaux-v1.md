# EchoForgeEF/Glaux-v1

## Resumen

Glaux v1 es un clasificador de imagenes compacto desarrollado por Charles Tao (EchoForgeEF) que identifica 14 objetos cotidianos especificos mas una clase "Nothing". Se basa en MobileNetV2 preentrenado con pesos `IMAGENET1K_V2` de torchvision y reentrenado mediante transfer learning sobre un conjunto propio de 508 fotografias (408 de entrenamiento, 100 de validacion). El modelo fue creado como proyecto de aprendizaje sobre el ciclo completo de entrenamiento de un modelo de vision y esta disenado para ejecutarse en tiempo real en un iPad.

El modelo destaca por su huella minima: 2,2 millones de pesos, entrada RGB de 224 x 224 y artefactos que van de 2,7 MB (ONNX int8) a 4,6 MB (Core ML float16). Su relevancia practica radica en mostrar un flujo de trabajo reproducible de transfer learning con despliegue edge en dispositivos Apple y Raspberry Pi. No obstante, el propio autor advierte que no es un reconocedor general de objetos: aprende los objetos concretos y el entorno en que fueron fotografiados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (torchvision `IMAGENET1K_V2`) |
| Parametros totales | 2,2 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes, entrada 224 x 224 RGB) |
| Tipos de cuantizacion | float16 (Core ML), int8 y float32 (ONNX) |
| Idiomas soportados | no disponible (tarea de vision sin etiquetas linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`GlauxModel.mlpackage`), ONNX (`model_int8.onnx`, `model_fp32.onnx`) |

## Arquitectura y entrenamiento

Glaux v1 emplea MobileNetV2, una red convolucional ligera con bloques residuales invertidos y convoluciones separables en profundidad. El entrenamiento parte de los pesos `IMAGENET1K_V2` de torchvision y aplica transfer learning sobre 508 fotografias propias: 408 para entrenamiento y 100 reservadas para validacion. Las clases cubiertas son Apple, Beer, Book, Bowl, Calculator, Filtered (un dispensador de agua), Handsoap, Keyboard, Lamp, Lily's Monkey, Macbook, Mouse, Spoon, Yogurt y Nothing.

El conjunto incluye 90 fotos de la clase "Nothing", 30 de ellas variadas y procedentes del dataset COCO, con el objetivo de reducir los falsos positivos. El entrenamiento se realizo el 28 de diciembre de 2026 en Google Colab. La preparacion de entrada consiste en recorte cuadrado central (`ImageOps.fit` a 224 x 224), normalizacion con media y desviacion de ImageNet (valores almacenados en `model_info.json`) y conversion a tensor `1 x 3 x 224 x 224`. En el artefacto Core ML la normalizacion y el softmax se ejecutan dentro del propio modelo.

## Capacidades

- Clasificacion de imagenes en 15 etiquetas: 14 objetos especificos mas la clase "Nothing".
- Inferencia local en dispositivos edge: iPad, iPhone, Mac (Core ML) y Raspberry Pi 4 u otras CPU (ONNX Runtime).
- Salida de probabilidades por clase (`classLabel_probs` en Core ML; logits con softmax manual en ONNX).
- Umbral de confianza utilizable: el autor recomienda tratar cualquier prediccion por debajo del 60 % como "no estoy seguro".
- Entrada estandarizada de 224 x 224 RGB con recorte cuadrado central.
- No dispone de tool calling, capacidades de agente, generacion de texto, vision generativa ni modo de razonamiento.

## Casos de uso

- Clasificacion en tiempo real desde la camara de un iPad: el modelo consume fotogramas de 224 x 224 y devuelve una etiqueta con probabilidad; el autor midio aproximadamente 6 ms por fotograma en la version v0 sobre iPad Air (M2), arquitectura identica.
- Kiosco o demostracion interactiva de aprendizaje automatico en ferias y aulas: su tamano de 2,7 MB en int8 y su dependencia de ONNX Runtime lo hacen ejecutable en Raspberry Pi 4 con un ejemplo de menos de 30 lineas.
- Filtro de "objeto presente o ausente" en una aplicacion domestica de camara: la clase "Nothing" esta entrenada para evitar etiquetar objetos desconocidos, con una tasa medida del 0,3 % en 1.000 fotos de flores y 0,7 % en 1.000 fotos cotidianas de COCO (modelo int8, umbral del 60 %).
- Prototipo de deteccion de objetos de escritorio (Macbook, teclado, raton, calculadora, libro): util para validar ideas de aplicaciones antes de invertir en un modelo mayor.
- Base de transfer learning para nuevos dominios: sirve como plantilla reproducible con `model_info.json`, `labels.txt` y los scripts de inferencia para reentrenar sobre un conjunto propio pequeno.
- Integracion en apps iOS o macOS 14+: el paquete Core ML se arrastra a Xcode y se accede a traves de Vision con `imageCropAndScaleOption = .centerCrop`, sin dependencias externas.
- Evaluacion comparativa de despliegue int8 frente a fp32: dispone de tres artefactos (Core ML float16, ONNX int8, ONNX fp32) para medir precision, tamano y latencia en el mismo modelo.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card (validacion sobre 100 fotos reservadas del mismo conjunto y pruebas de falsos positivos con conjuntos externos, todo con el modelo int8 salvo donde se indica):

| Metrica | v0 | v1 |
|---|---:|---:|
| Objetos, ademas de Nothing | 7 | 14 |
| Fotos totales | 220 | 508 |
| Fotos de Nothing | 22 | 90 |
| Fotos reservadas correctas | 43 de 43 | 99 de 100 |
| Nombra un objeto ausente: 1.000 fotos de flores | 11,3 % | 0,3 % |
| Nombra un objeto ausente: 1.000 fotos cotidianas de COCO | 11,0 % | 0,7 % |

| Artefacto | Plataforma | Tamano | Validacion |
|---|---|---:|---:|
| `GlauxModel.mlpackage` | iPad, iPhone, Mac | 4,6 MB | 98 de 100 (medido antes de la conversion) |
| `model_int8.onnx` | Raspberry Pi 4 y otras CPU | 2,7 MB | 99 de 100 |
| `model_fp32.onnx` | ONNX Runtime | 9,1 MB | 98 de 100 |

El autor advierte de que estas cifras no deben leerse como una precision del 99 %: las fotos de validacion se escogieron al azar de las mismas sesiones que las de entrenamiento, algunas pueden ser casi copias y se usaron para seleccionar la mejor epoca. En un subconjunto de 109 fotos de COCO donde un objeto de otra persona ocupa al menos un tercio de la imagen, el modelo nombro la categoria correcta en 9 casos y respondio "Nothing" en 92.

## Requisitos de hardware

- VRAM estimada: no disponible explicitamente, pero por tamano de artefactos (2,7 MB int8, 9,1 MB fp32) puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; el documento fuente cita Raspberry Pi 4 como objetivo CPU.
- Cabe en cualquier GPU consumer; tambien en Apple Neural Engine a traves de Core ML.
- Opciones de despliegue: Core ML (Xcode, Vision) para iOS 17+ y macOS 14+; ONNX Runtime para Python y dispositivos ARM/x86.
- Latencia y throughput: no medidos para v1; el autor indica que v0, con la misma arquitectura, tardo aproximadamente 6 ms por fotograma en iPad Air (M2) incluyendo el recorte de la imagen de camara.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glaux v1 | 2,2 M | 224 x 224 RGB | 99/100 en validacion propia (entorno controlado); 0,3-0,7 % falsos positivos en pruebas COCO/flores | Apache 2.0 | Hugging Face (EchoForgeEF/Glaux-v1), artefactos Core ML y ONNX |
| MobileNetV2 ImageNet | 3,5 M aprox. (estandar torchvision) | 224 x 224 RGB | No disponible en esta ficha | BSD-3-Clause (torchvision) | Amplia, via torchvision |
| Glaux v0 | 2,2 M (misma arquitectura) | 224 x 224 RGB | 43/43 validacion propia; 11,3 % y 11,0 % falsos positivos | Apache 2.0 | Hugging Face (EchoForgeEF/Glaux-v0) |

La contrapartida frente a MobileNetV2 estandar es el alcance: Glaux v1 reconoce 15 clases muy especificas, mientras que el modelo base reconoce 1.000 clases de ImageNet. Frente a Glaux v0, v1 amplia el numero de clases y reduce drasticamente los falsos positivos sobre objetos desconocidos.

## Limitaciones y advertencias

- El modelo aprende objetos concretos (la lampara de casa, el raton concreto), no categorias generales; en fotos de COCO con objetos externos solo acerto 9 de 109.
- Riesgo de falsos positivos por similitud visual: en pruebas con fotos cotidianas etiqueto osos de peluche como "Lily's Monkey", una naranja como "Apple" (con 98 % de confianza) y dos telefonos como "Calculator" y "Book".
- La evaluacion de validacion proviene de las mismas sesiones que el entrenamiento y se uso para seleccionar epoca: la precision real sobre fotos nuevas sera menor.
- El modelo debe elegir siempre una etiqueta; por debajo del 60 % de confianza la respuesta debe considerarse incierta.
- Las pruebas de robustez con fotos de internet (COCO, flores) favorecen a v1 respecto a escenarios de camara real.
- No se han medido latencia ni precision en condiciones reales de produccion sobre fotos de otro dia o habitacion.
- Licencia Apache 2.0: uso comercial permitido con atribucion y sin necesidad de compartir derivados; verificar los terminos completos antes de redistribuir artefactos.
- No soporta tareas de deteccion de multiples objetos simultaneos ni segmentacion; solo devuelve una etiqueta por imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EchoForgeEF/Glaux-v1
- Version anterior: https://huggingface.co/EchoForgeEF/Glaux-v0
- Paper MobileNetV2: https://arxiv.org/abs/1801.04381
- Paper COCO: https://arxiv.org/abs/1405.0312
- Web del autor (Charles Tao): https://stickmancharles.com
- Sitio del proyecto: https://echoforgeef.com
- Imagen de portada: https://huggingface.co/EchoForgeEF/Glaux-v1/resolve/main/assets/glaux.jpg
