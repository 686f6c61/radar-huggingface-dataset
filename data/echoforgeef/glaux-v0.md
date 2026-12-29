# EchoForgeEF/Glaux-v0

## Resumen

Glaux v0 es un clasificador de imagenes de muy pequeno tamano (2,2 millones de pesos) creado por Charles Tao (EchoForgeEF) como ejercicio de aprendizaje del flujo completo de entrenamiento de un modelo de vision. Parte de MobileNetV2 con pesos `IMAGENET1K_V2` de torchvision y se reentrena mediante transfer learning sobre un conjunto propio de 220 fotos caseras para distinguir ocho etiquetas: manzana, cerveza, cuenco, dispensador de agua filtrada, jabon de manos, cuchara, yogur y "nada".

El modelo no aspira a ser un reconocedor general de objetos: solo identifica los objetos concretos con los que fue fotografiado, en el entorno donde se tomaron las imagenes. Su interes practico esta en el despliegue en el borde: se distribuye en formato Core ML (float16) para iPad, iPhone y Mac, y en dos variantes ONNX (int8 de 2,7 MB y fp32 de 9,1 MB) para Raspberry Pi y CPU.

Es relevante como referencia de un pipeline minimo, reproducible y de bajo coste (entrenado en Google Colab) para clasificacion de imagenes en tiempo real, y muestra con honestidad sus limitaciones: sobreajuste al dominio domestico de captura y escasa cobertura de la clase "nada".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (red convolucional movil con inverted residuals y linear bottlenecks), 19 bloques de backbone |
| Parametros totales | 2,2 millones de pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen 224 x 224 RGB) |
| Tipos de cuantizacion | float16 (Core ML), int8 estatico (ONNX Runtime, calibrado con 100 fotos de entrenamiento), fp32 (ONNX) |
| Idiomas soportados | No disponible (clasificacion de imagenes con etiquetas en ingles: Apple, Beer, Bowl, Filtered, Handsoap, Spoon, Yogurt, Nothing) |
| Licencia | Apache-2.0 (pesos base de torchvision bajo BSD 3-Clause) |
| Formato de pesos | Core ML (`GlauxModel.mlpackage`), ONNX (`model_int8.onnx`, `model_fp32.onnx`), mas `labels.txt` y `model_info.json` |

## Arquitectura y entrenamiento

El backbone es MobileNetV2 tal como aparece en torchvision, con pesos `IMAGENET1K_V2` preentrenados en ImageNet. Se sustituye la cabeza de 1.000 clases por una nueva de 8 etiquetas y se entrena en dos fases: primero solo la cabeza durante 6 epocas con tasa de aprendizaje 1e-3, y despues la cabeza junto con los ultimos 5 de los 19 bloques del backbone durante 6 epocas con tasa de aprendizaje 1e-4. Los primeros 14 bloques permanecen congelados con los pesos de ImageNet.

Los datos son 220 fotos tomadas en casa: 30 de manzana, 30 de cerveza, 30 de cuenco, 30 de cuchara, 30 de yogur, 26 de jabon de manos, 22 de dispensador de agua filtrada y 22 de "nada". El reparto es 80/20 aleatorio dentro de cada etiqueta (177 de entrenamiento, 43 reservadas). La aumentacion incluye recorte aleatorio, volteo horizontal y ajustes de brillo, contraste, saturacion y tono. Se conserva la epoca con mejor resultado sobre las 43 fotos reservadas. La cuantizacion int8 es estatica, con ONNX Runtime y calibracion sobre 100 fotos de entrenamiento. No se emplean tecnicas de RLHF ni DPO; el entrenamiento se realizo el 22 de diciembre de 2026 en Google Colab.

## Capacidades

- Clasificacion de imagenes en 8 clases cerradas: Apple, Beer, Bowl, Filtered, Handsoap, Spoon, Yogurt y Nothing.
- Entrada de imagen de 224 x 224 RGB; normalizacion y softmax integrados en el modelo Core ML.
- Inferencia en tiempo real: alrededor de 6 ms por fotograma en la Neural Engine de un iPad Air (M2), incluido el recorte de la imagen de camara, a 30 fotogramas por segundo.
- Despliegue en dispositivo: Core ML para iPad, iPhone y Mac (iOS 17 / macOS 14 o posterior) y ONNX Runtime para Raspberry Pi 4 y CPU.
- Integracion con el framework Vision de Apple mediante `imageCropAndScaleOption = .centerCrop`, para replicar el recorte central cuadrado usado en entrenamiento.
- No soporta generacion de texto, codigo, tool calling, agentes, razonamiento multimodal, audio ni ingreso de prompts; es exclusivamente un clasificador.

## Casos de uso

- Clasificacion en directo de objetos de cocina en iPad: la aplicacion captura la camara, recorta el cuadrado central y consulta al modelo Core ML a 30 fps, mostrando la etiqueta prevista cuando la probabilidad supera el umbral de 0,6.
- Dispensadores o estanterias domesticas con Raspberry Pi 4: el binario `model_int8.onnx` (2,7 MB) se ejecuta en CPU via ONNX Runtime para detectar que objeto se ha colocado delante de la camara en un dispositivo de bajo coste.
- Prueba de concepto de reconocimiento visual en el borde sin conexion: sirve para validar latencia, consumo y flujo de despliegue en iOS antes de invertir en un modelo mayor.
- Filtrado de falsos positivos en el pipeline de camara: la comprobacion de umbral (por debajo de 0,6 se etiqueta como "not sure") reduce buena parte de las altas confidencias erroneas observadas en imagenes fuera de dominio.
- Material didactico de transfer learning: el repositorio incluye `model_info.json`, los scripts implicados en la normalizacion y la receta de cuantizacion, lo que permite reproducir el ciclo completo desde imagenes propias hasta el paquete Core ML.
- Prototipado rapido de demostraciones con Vision en iOS o macOS: arrastrar el `.mlpackage` a un proyecto Xcode y obtener `classLabel` y `classLabel_probs` sin escribir preprocesado adicional.

## Benchmarks y rendimiento

| Artefacto | Plataforma de ejecucion | Tamano | Fotos reservadas correctas |
|---|---|---|---|
| `GlauxModel.mlpackage` | iPad, iPhone, Mac | 4,6 MB | 43 de 43 (medido antes de la conversion) |
| `model_int8.onnx` | Raspberry Pi 4 y otras CPU | 2,7 MB | 43 de 43 |
| `model_fp32.onnx` | Cualquier entorno con ONNX Runtime | 9,1 MB | 43 de 43 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ImageNet top-1, etc.) en la informacion disponible. El dato de 43 de 43 no debe interpretarse como una precision del 100 %: las fotos reservadas se eligieron al azar de las mismas sesiones que las de entrenamiento, probablemente incluyen copias cercanas de imagenes vistas y se usaron para seleccionar la mejor epoca. En un test fuera de dominio, con 1.000 fotos de flores, el modelo int8 asigno una de sus etiquetas con confianza igual o superior al 60 % en el 11 % de los casos, casi siempre "Apple".

## Requisitos de hardware

- VRAM estimada: no disponible como VRAM (el modelo no requiere GPU). En memoria, el paquete Core ML float16 ocupa 4,6 MB y los ONNX 2,7 MB (int8) y 9,1 MB (fp32), por lo que puede ejecutarse en dispositivos con recursos muy limitados.
- GPU recomendadas: no requiere GPU. Las plataformas objetivo son la Neural Engine de chips Apple M2 y CPU ARM de Raspberry Pi 4.
- Consumer: cabe sobradamente en cualquier dispositivo Apple con Neural Engine, en Raspberry Pi 4 y en cualquier CPU con ONNX Runtime; no se necesita tarjeta grafica dedicada.
- Opciones de despliegue: Core ML en Xcode (iOS 17 / macOS 14 o posterior), ONNX Runtime en Python o en el dispositivo, Vision de Apple para la captura de camara. No se distribuyen pesos en GGUF ni safetensors, por lo que no procede usar llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: aproximadamente 6 ms por fotograma en iPad Air (M2), incluido el recorte de camara, sosteniendo 30 fps. Para Raspberry Pi y otras CPU los tiempos no estan publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glaux v0 | 2,2 M | Imagen 224 x 224 RGB, 8 clases | 43/43 en test interno; 11 % de altas confidencias falsas en 1.000 fotos de flores | Apache-2.0 | Core ML y ONNX en Hugging Face |
| MobileNetV2 (torchvision `IMAGENET1K_V2`) | 3,4 M | Imagen 224 x 224 RGB, 1.000 clases | Metricas publicadas en la documentacion de torchvision (no reproducidas aqui) | BSD 3-Clause | PyTorch y ONNX |
| MobileNetV2 reentrenado en ImageNet-1K (variantes publicas) | Alrededor de 3,4 M | Imagen 224 x 224 RGB, 1.000 clases | No disponible | Variable segun el autor | Hugging Face y torchvision |

No se han localizado en la informacion disponible otros clasificadores de 8 etiquetas especificos para este conjunto domestico con los que hacer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- No conoce el limite de su dominio: debe elegir una de las ocho etiquetas, y en 1.000 fotos de flores fuera de dominio acerto a emitir una etiqueta con al menos 60 % de confianza en el 11 % de los casos, casi siempre "Apple". El umbral de "not sure" por debajo de 0,6 mitiga la mayoria, pero no todos.
- La clase "Nothing" esta poco representada (22 fotos), por lo que una escena vacia en un lugar nuevo puede clasificarse como otro objeto.
- Ha aprendido objetos concretos, no categorias: otra marca de yogur o un cuenco distinto pueden no reconocerse.
- Evaluacion muy debil: 43 fotos reservadas de las mismas sesiones que las de entrenamiento y usadas para seleccionar la epoca; no se ha probado en fotos de otro dia u otra habitacion, donde se espera un rendimiento peor.
- Las 220 fotos de entrenamiento no se publican, lo que impide auditar sesgos de captura, iluminacion o encuadre.
- Licencia Apache-2.0 en el modelo propio, con los pesos base de torchvision bajo BSD 3-Clause (copia en `LICENSE-torchvision.txt`); el uso comercial esta permitido, pero conviene conservar las atribuciones.
- Es una version 0 de aprendizaje; el autor indica que la version nueva es `EchoForgeEF/Glaux-v1`. No usar esta version en produccion con decisiones sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/EchoForgeEF/Glaux-v0
- Version posterior: https://huggingface.co/EchoForgeEF/Glaux-v1
- Paper de MobileNetV2 (Sandler et al., 2018): https://arxiv.org/abs/1801.04381
- Repositorio de torchvision: https://github.com/pytorch/vision
- Web del autor: https://stickmancharles.com
- Web del proyecto: https://echoforgeef.com
- Perfil de la colaboradora: https://huggingface.co/lily-luna-tao
