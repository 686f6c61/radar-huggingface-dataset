# Axam-industries/Birdie

## Resumen

Birdie es un clasificador de imagenes ligero publicado por Axam Industries (Alex&Amber IA Lab) dentro de su coleccion Fenix 1. Se trata de un MobileNetV3-Large preentrenado en ImageNet (pesos IMAGENET1K_V2 de torchvision) y ajustado fino sobre las 100 clases del dataset CIFAR-100, exportado directamente a ONNX en dos variantes: FP16 y INT8 estatica (QDQ por canal). El modelo resuelve el problema de clasificacion de imagenes en entornos sin GPU, con un consumo de recursos minimo y latencias de un solo digito en milisegundos sobre CPU de escritorio.

Con 4,33 millones de parametros y un peso en disco de 8,69 MB (FP16) o 5,00 MB (INT8), Birdie esta pensado para inferencia en el borde: CPUs x86_64 y ARM64, Raspberry Pi, navegadores y pipelines de video en tiempo real. No requiere PyTorch ni dependencias pesadas: solo onnxruntime y el contrato de preprocesado incluido en el repositorio (224x224 RGB NCHW con normalizacion ImageNet).

Su relevancia actual radica en la combinacion de un backbone probado en produccion con una exportacion ONNX determinista y cuantizada, lo que facilita el despliegue en dispositivos con menos de 256 MB de RAM libre. La contrapartida es un alcance limitado: 100 categorias concretas de CIFAR-100 y un rendimiento que cae de forma notable al pasar a INT8 (de 83,8 % a 74,2 % en Top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Large (CNN con bloques depthwise separable y SE, activaciones h-swish) |
| Parametros totales | 4,33 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224 RGB) |
| Tipos de cuantizacion | FP16 y INT8 estatica (QDQ por canal) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`birdie_fp16.onnx`, `birdie_int8.onnx`) |

## Arquitectura y entrenamiento

Birdie emplea MobileNetV3-Large, una red convolucional disenada para eficiencia en dispositivos moviles. La arquitectura combina convoluciones depthwise separables, bloques de atencion squeeze-and-excitation (SE) y activaciones h-swish, lo que reduce el coste computacional frente a CNNs clasicas manteniendo una capacidad de representacion razonable. El modelo parte de pesos preentrenados en ImageNet (IMAGENET1K_V2 de torchvision) y se ajusta fino sobre CIFAR-100, un dataset de 100 clases con 500 imagenes de entrenamiento y 100 de validacion por clase.

La exportacion a ONNX incluye una variante FP16 y una variante INT8 con cuantizacion estatica QDQ por canal, orientadas a onnxruntime con el proveedor de ejecucion de CPU. El repositorio distribuye ademas `preprocess_config.json` (resize a 224x224, rescale, media y desviacion estandar de ImageNet, disposicion NCHW) y `labels.json` con las 100 etiquetas, de modo que el preprocesado queda fijado y es reproducible. No se documentan en la informacion disponible detalles sobre el numero de tokens, composicion del dataset de ajuste ni el uso de RLHF/DPO, que en un clasificador de vision no aplican.

## Capacidades

- Clasificacion de imagenes en 100 categorias de CIFAR-100 (objetos, animales, plantas, vehiculos y escenas como `apple`, `bicycle`, `butterfly`, `castle`, `dolphin`, `elephant`, `mushroom`, `rocket` o `tiger`).
- Inferencia en CPU sin GPU: latencias de 5,14 ms/imagen en FP16 y 8,51 ms/imagen en INT8 sobre un Ryzen 7 5700.
- Despliegue en x86_64 y ARM64 (Windows, Linux, macOS, Raspberry Pi y dispositivos embebidos) con onnxruntime.
- Contrato de preprocesado determinista incluido en el repositorio (`preprocess_config.json`) y mapa de etiquetas (`labels.json`).
- Salida de logits sobre los que se puede calcular Top-1 y Top-5.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, vision generativa, audio ni modo thinking: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Etiquetado de fotos en aplicaciones web: el modelo puede clasificar imagenes subidas por usuarios en las 100 categorias de CIFAR-100 directamente en el navegador o en el servidor con onnxruntime, sin GPU y con un peso de 5-9 MB.
- Triaje de video en tiempo real en dispositivos de borde: con 5,14 ms por imagen en FP16 sobre CPU de escritorio, permite procesar flujos de camara a decenas de FPS en una Raspberry Pi o un mini-PC, filtrando fotogramas por categoria antes de enviarlos a un modelo mayor.
- Clasificacion en aplicaciones moviles sin conexion: la variante INT8 de 5,00 MB cabe en el almacenamiento de un telefono y se ejecuta en ARM64 mediante onnxruntime, habilitando funciones offline de reconocimiento de objetos cotidianos.
- Pre-filtro en pipelines de datos: usar Birdie como primera etapa para descartar o agrupar imagenes por clase antes de pasarlas a un modelo de vision de mayor tamano, reduciendo el coste computacional del pipeline.
- Educacion y prototipado rapido: el repositorio incluye un ejemplo completo de preprocesado e inferencia en Python, lo que lo hace util para demostrar el flujo ONNX de extremo a extremo en cursos o pruebas de concepto.
- Moderacion o catalogacion de contenido a pequena escala: clasificar imagenes en categorias controladas (animales, plantas, vehiculos, escenas) para organizar bibliotecas o detectar contenido fuera de catalogo en entornos con recursos limitados.
- Sistemas embebidos con restricciones de memoria: con un minimo de 256 MB de RAM y sin GPU, encaja en dispositivos industriales o IoT que necesitan una clasificacion visual basica y determinista.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre el split de validacion de 1.000 imagenes de CIFAR-100:

| Variante | Precision | Top-1 (%) | Top-5 (%) | Latencia CPU (Ryzen 7 5700) | Tamano en disco |
|---|---|---:|---:|---:|---:|
| `birdie_fp16.onnx` | FP16 | 83,8 | 96,1 | 5,14 ms/imagen | 8,69 MB |
| `birdie_int8.onnx` | INT8 estatica (QDQ) | 74,2 | 90,8 | 8,51 ms/imagen | 5,00 MB |

No se han publicado en la informacion disponible resultados adicionales de benchmarks (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un clasificador de vision) ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para CPU y no requiere GPU.
- GPU recomendadas: no necesarias. Cualquier GPU compatible con onnxruntime puede ejecutarlo, pero no es el objetivo del diseno.
- RAM minima: 256 MB libres.
- Cabe en GPU de consumo: si, aunque su uso previsto es CPU; tambien cabe en cualquier GPU de consumo si se desea, sin requisitos de VRAM significativos.
- Opciones de despliegue: onnxruntime (CPUExecutionProvider) en Python, C++, C#, Java o JavaScript; integrable en aplicaciones de escritorio, moviles y web.
- Latencia y throughput estimados: 5,14 ms/imagen en FP16 y 8,51 ms/imagen en INT8 sobre un Ryzen 7 5700, lo que equivale a aproximadamente 195 y 117 imagenes por segundo respectivamente en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 CIFAR-100 | Licencia | Formato |
|---|---|---:|---:|---|---|
| Birdie (MobileNetV3-Large, FP16) | 4,33 M | 224x224 | 83,8 % (declarado) | Apache 2.0 | ONNX |
| Birdie (MobileNetV3-Large, INT8) | 4,33 M | 224x224 | 74,2 % (declarado) | Apache 2.0 | ONNX |
| MobileNetV3-Large (ImageNet, torchvision) | 5,48 M | 224x224 | no disponible (entrenado en ImageNet, no en CIFAR-100) | BSD-3-Clause | PyTorch |
| ResNet-50 (ImageNet, torchvision) | 25,6 M | 224x224 | no disponible (entrenado en ImageNet, no en CIFAR-100) | BSD-3-Clause | PyTorch |

La comparacion directa con otros clasificadores sobre CIFAR-100 no esta disponible en la informacion proporcionada. Frente a los backbones de torchvision, Birdie aporta el ajuste especifico a CIFAR-100 y la exportacion ONNX cuantizada, a costa de un alcance de clases mucho mas reducido que un modelo entrenado en ImageNet (1.000 clases).

## Limitaciones y advertencias

- Alcance de clases limitado: solo reconoce las 100 categorias de CIFAR-100; cualquier imagen fuera de ese conjunto se asignara a una de esas clases, con riesgo alto de error.
- Perdida de precision con INT8: la cuantizacion reduce el Top-1 del 83,8 % al 74,2 % (casi 10 puntos), por lo que en produccion conviene validar si la variante INT8 es aceptable para el caso de uso.
- Resultados no verificados: las metricas del model-index estan marcadas como `verified: false` y proceden del propio autor; no hay evaluacion independiente.
- Resolucion de entrada fija: 224x224 con normalizacion ImageNet; imagenes de otra naturaleza o dominio (por ejemplo, radiologia o satelite) no estan cubiertas.
- Riesgo de alucinacion en sentido estricto no aplica, pero si de falsos positivos: el modelo siempre devuelve una de las 100 etiquetas, aunque la imagen no corresponda a ninguna.
- Sesgos: no se documentan analisis de sesgo; al derivar de pesos ImageNet y ajustarse en CIFAR-100, puede heredar desequilibrios de representacion de esas fuentes.
- Idioma: las etiquetas estan en ingles; no hay soporte multilingue en la salida.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base MobileNetV3-Large de torchvision tiene su propia licencia (BSD-3-Clause) que conviene revisar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Axam-industries/Birdie
- Dataset CIFAR-100: https://huggingface.co/datasets/uoft-cs/cifar100
- MobileNetV3 (paper): https://arxiv.org/abs/1905.02244
- Pesos base MobileNetV3-Large en torchvision: https://pytorch.org/vision/stable/models/mobilenetv3.html
- onnxruntime: https://onnxruntime.ai/
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos del autor.
