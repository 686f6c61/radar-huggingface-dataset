# EchoForgeEF/Glaux-v0

## Resumen

Glaux v0 es un clasificador de imágenes pequeno desarrollado por Charles Tao bajo el perfil EchoForgeEF. Se basa en MobileNetV2 (pesos `IMAGENET1K_V2` de torchvision) y ha sido reentrenado mediante transfer learning sobre 220 fotografias caseras para reconocer ocho etiquetas: Apple, Beer, Bowl, Filtered (un dispensador de agua), Handsoap, Spoon, Yogurt y Nothing. El modelo esta pensado para ejecutarse en tiempo real sobre una camara en un iPad, con un tiempo de inferencia de aproximadamente 6 ms por fotograma en el Neural Engine de un iPad Air (M2), lo que permite sostener 30 fps.

El modelo tiene 2,2 millones de pesos y una entrada RGB de 224 x 224. Se distribuye en tres formatos: un paquete Core ML en float16 (`GlauxModel.mlpackage`, 4,6 MB) para iPad, iPhone y Mac, y dos variantes ONNX (`model_int8.onnx`, 2,7 MB, y `model_fp32.onnx`, 9,1 MB) para CPU, Raspberry Pi 4 y cualquier entorno con ONNX Runtime. La licencia es Apache-2.0.

Es relevante como ejemplo didactico de transfer learning extremo a extremo en un dispositivo: demuestra como adaptar una red convolucional ligera a un dominio muy concreto con muy pocos datos y desplegarla en hardware de consumo. No es un reconocedor general de objetos y el propio autor advierte de que solo conoce los objetos concretos con los que fue entrenado, en el lugar donde se fotografiaron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (red convolucional ligera con bloques residuales invertidos y conexiones de salto) |
| Parametros totales | 2,2 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224 x 224 RGB) |
| Tipos de cuantizacion | float16 (Core ML), int8 estatica (ONNX Runtime), float32 (ONNX) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes; las etiquetas estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`GlauxModel.mlpackage`), ONNX (`model_int8.onnx`, `model_fp32.onnx`) |

## Arquitectura y entrenamiento

La base es MobileNetV2 segun Sandler et al. (2018), con los pesos preentrenados `IMAGENET1K_V2` de torchvision, bajo licencia BSD 3-Clause. El modelo original tiene 19 bloques de backbone; en este reentrenamiento los 14 primeros bloques permanecen sin cambios respecto a ImageNet y solo se ajustan la cabeza de clasificacion y los 5 ultimos bloques.

El entrenamiento se realizo en Google Colab el 22 de diciembre de 2026 con 220 fotografias caseras: Apple 30, Beer 30, Bowl 30, Spoon 30, Yogurt 30, Handsoap 26, Filtered 22 y Nothing 22. El reparto fue 80 % entrenamiento (177 imagenes) y 20 % reservado (43 imagenes), aleatorio dentro de cada etiqueta. La aumentacion incluyo recorte aleatorio, volteo horizontal, brillo, contraste, saturacion y tono. El proceso tuvo dos etapas: en la primera se entreno solo una cabeza nueva de 8 etiquetas durante 6 epocas con tasa de aprendizaje 1e-3; en la segunda se ajustaron la cabeza y los 5 ultimos bloques del backbone durante 6 epocas con tasa de aprendizaje 1e-4. Se conservo la epoca con mejor resultado sobre las imagenes reservadas. La cuantizacion int8 es estatica, realizada con ONNX Runtime y calibrada sobre 100 fotos de entrenamiento.

## Capacidades

- Clasificacion de imagenes en ocho clases cerradas: Apple, Beer, Bowl, Filtered, Handsoap, Spoon, Yogurt y Nothing.
- Inferencia en tiempo real sobre camara: aproximadamente 6 ms por fotograma en el Neural Engine de un iPad Air (M2), sosteniendo 30 fps.
- Ejecucion en dispositivos de consumo: Core ML para iPad, iPhone y Mac (iOS 17 o macOS 14 en adelante) y ONNX Runtime para CPU y Raspberry Pi 4.
- Normalizacion y softmax integrados en el paquete Core ML; la API devuelve `classLabel` y `classLabel_probs`.
- Umbral de confianza sugerido por el autor: mostrar "not sure" cuando la probabilidad maxima es inferior a 0,6.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Clasificacion en tiempo real de objetos de cocina en un iPad: el modelo procesa fotogramas de camara a 30 fps y puede integrarse en una app Swift que muestre la etiqueta detectada con un umbral de confianza del 60 %.
- Prototipo educativo de transfer learning: sirve para demostrar el ciclo completo de reentrenar una CNN preentrenada con un dataset propio y desplegarla en un dispositivo, incluyendo la conversion a Core ML y ONNX.
- Inventario domestico ligero en Raspberry Pi 4: con `model_int8.onnx` (2,7 MB) y ONNX Runtime se puede desplegar un sistema de reconocimiento de articulos del hogar en hardware de bajo coste.
- Automatizacion de etiquetado en un entorno controlado: clasificar fotos de productos concretos tomadas siempre en el mismo lugar y con la misma iluminacion.
- Prueba de concepto de vision en el borde para investigacion aplicada: validar pipelines de captura, preprocesado (recorte central 224 x 224, normalizacion con media y desviacion de `model_info.json`) e inferencia antes de escalar a un modelo mayor.
- Demo de aplicacion movil con Core ML: usar el paquete `GlauxModel.mlpackage` en Xcode con `imageCropAndScaleOption = .centerCrop` para mantener el mismo preprocesado que en entrenamiento.

## Benchmarks y rendimiento

| Archivo | Plataforma | Tamano | Fotos reservadas correctas |
|---|---|---:|---:|
| `GlauxModel.mlpackage` | iPad, iPhone, Mac | 4,6 MB | 43 de 43 (medido antes de la conversion) |
| `model_int8.onnx` | Raspberry Pi 4 y otras CPU | 2,7 MB | 43 de 43 |
| `model_fp32.onnx` | cualquier entorno con ONNX Runtime | 9,1 MB | 43 de 43 |

El autor advierte explicitamente de que 43 de 43 no debe interpretarse como una precision del 100 %: las fotos reservadas se eligieron al azar de las mismas sesiones que las de entrenamiento, por lo que algunas son probablemente casi copias de fotos estudiadas; ademas se usaron para seleccionar la mejor epoca y la muestra es pequena. No se han publicado resultados sobre fotos nuevas de otro dia u otra habitacion.

En cuanto a rendimiento de inferencia, en un iPad Air (M2) el Neural Engine tarda aproximadamente 6 ms por fotograma, incluyendo el recorte de la imagen de camara, y mantiene 30 fps. No se han publicado datos de latencia o throughput para las variantes ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Notas |
|---|---:|---|---|---|
| Glaux v0 | 2,2 M | 224 x 224 RGB | Apache-2.0 | 8 clases cerradas, reentrenado sobre 220 fotos caseras |
| MobileNetV2 (ImageNet) | ~3,5 M | 224 x 224 RGB | BSD 3-Clause (torchvision) | 1000 clases generales de ImageNet; base del modelo |
| MobileNetV3-Small | ~2,5 M | 224 x 224 RGB | Apache-2.0 (segun implementacion) | Clasificador general ligero; requiere reentrenamiento para un dominio concreto |
| EfficientNet-B0 | ~5,3 M | 224 x 224 RGB | Apache-2.0 (torchvision) | Mayor precision en ImageNet a costa de mas parametros y latencia |

La comparativa se limita a modelos de la misma familia de clasificadores convolucionales ligeros; no se dispone de datos de benchmarks comparativos publicados para Glaux v0 frente a estas alternativas en el dominio de las ocho clases.

## Limitaciones y advertencias

- No es un reconocedor general de objetos: solo conoce los ocho objetos concretos con los que se entreno, en el lugar donde se fotografiaron. Otra marca de yogur o un cuenco distinto puede no reconocerse.
- El modelo no sabe lo que no sabe: siempre elige una de las ocho etiquetas. Sobre 1.000 fotos de flores (ninguna de ellas de las clases entrenadas), el modelo int8 nombro uno de sus objetos con al menos 60 % de confianza en el 11 % de los casos, casi siempre "Apple". El umbral de 60 % sugerido por el autor captura la mayoria de estos falsos positivos, pero no todos.
- La clase "Nothing" tiene solo 22 fotos, por lo que una escena vacia en un lugar nuevo puede clasificarse erroneamente.
- El conjunto de prueba de 43 fotos proviene de las mismas sesiones que el de entrenamiento y se uso para seleccionar la mejor epoca; la precision real sobre fotos nuevas sera previsiblemente inferior.
- Los datos de entrenamiento (fotos caseras) no se publican, lo que limita la reproducibilidad del reentrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero los pesos base de torchvision estan bajo BSD 3-Clause; el repositorio incluye una copia en `LICENSE-torchvision.txt`.
- No hay informacion sobre sesgos de genero, raza u otros atributos, ni evaluaciones de robustez fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/EchoForgeEF/Glaux-v0
- Paper de MobileNetV2 (Sandler et al., 2018): https://arxiv.org/abs/1801.04381
- Repositorio torchvision: https://github.com/pytorch/vision
- Sitio del autor: https://stickmancharles.com
- Sitio del autor: https://echoforgeef.com
- Imagen de portada: https://huggingface.co/EchoForgeEF/Glaux-v0/resolve/main/assets/glaux.jpg
