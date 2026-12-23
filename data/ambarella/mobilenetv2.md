# Ambarella/MobileNetV2

## Resumen

MobileNetV2 es una arquitectura de red neuronal convolucional publicada originalmente en 2018 por Google (Sandler et al., arXiv:1801.04381) y que Ambarella redistribuye en este repositorio de Hugging Face como implementacion de referencia en PyTorch, junto con compilaciones optimizadas para sus propios SoC de vision. El modelo resuelve clasificacion de imagenes en dispositivos con recursos muy limitados, empleando bloques residuales invertidos y cuellos de botella lineales que reducen drasticamente el coste computacional y el numero de parametros frente a arquitecturas como ResNet.

La version publicada usa un multiplicador de anchura de 1.0, entrada de 3x224x224 y pesos preentrenados en ImageNet (variante IMAGENET1K_V2 de torchvision). Ademas del checkpoint PyTorch, el repositorio incluye artefactos binarios (`.bin`) especificos para los chips Ambarella N1-655, X7, CV7, CV72 y CV75, en dos variantes de compresion ("Amba_optimized" y "Activation_fp16"). Es relevante ahora porque Ambarella esta distribuyendo activamente modelos de vision optimizados para sus aceleradores de borde, lo que facilita desplegar clasificacion y backbones de deteccion en camaras y dispositivos de vigilancia sin pasar por un pipeline de conversion propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV2, bloques residuales invertidos y cuellos de botella lineales), width multiplier 1.0 |
| Parametros totales | No disponible en la informacion proporcionada (la arquitectura MobileNetV2 estandar ronda los 3,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada 3x224x224) |
| Tipos de cuantizacion | No disponible; el repo ofrece binarios "Amba_optimized" y "Activation_fp16" para SoC Ambarella |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (checkpoint de torchvision) y binarios `.bin` por dispositivo Ambarella |

## Arquitectura y entrenamiento

MobileNetV2 es una red convolucional disenada para inferencia en movil y embebido. Su bloque clave es el residual invertido: una convolucion 1x1 que expande los canales, una convolucion 3x3 en profundidad (depthwise) y una proyeccion 1x1 que comprime la salida, con una conexion residual entre entrada y salida cuando las dimensiones coinciden. Los cuellos de botella son lineales (sin ReLU) para evitar la perdida de informacion que provoca la activacion en espacios de baja dimension. La red usa ReLU6 y no emplea sesgos en las convoluciones.

Los pesos de referencia corresponden a ImageNet con la receta IMAGENET1K_V2 de torchvision; el numero exacto de imagenes, epocas, aumentos de datos y si hubo destilacion o tecnicas adicionales no se detalla en la model card. Ambarella no describe un reentrenamiento propio: redistribuye el checkpoint PyTorch y anade compilaciones para su SDK Cooper (Cooper SDK 3.0.0, Cooper Foundry 3.0) dirigidas a sus SoC N1-655, X7, CV7, CV72 y CV75.

## Capacidades

- Clasificacion de imagenes en 224x224 con las 1000 clases de ImageNet.
- Extraccion de caracteristicas (backbone) para tareas de deteccion, segmentacion y clasificacion transferida.
- Inferencia de baja latencia y bajo consumo en hardware de borde, tanto en CPU/GPU como en los aceleradores Ambarella.
- Ejecucion en PyTorch mediante `torchvision.models.mobilenet_v2` con pesos `IMAGENET1K_V2`.
- Despliegue en SoC Ambarella mediante binarios precompilados (variantes Amba_optimized y Activation_fp16).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser una CNN de vision.

## Casos de uso

- Clasificacion de imagenes en camaras IP y dispositivos de vigilancia: el modelo cabe en los SoC Ambarella CV7, CV72, CV75 y N1-655 con los binarios ya optimizados, lo que permite clasificar escenas o detectar presencia sin enviar el video a la nube.
- Backbone de deteccion de objetos en tiempo real: al ser una CNN ligera con extraccion de caracteristicas multiescala, se usa como tronco en detectores tipo SSD o YOLO ligeros para embarcar en drones o camaras de bajo consumo.
- Segmentacion semantica en dispositivos de borde: combinado con cabezales ligeros, resulta adecuado para tareas como segmentacion de carreteras o suelos en robots moviles con presupuesto de computo reducido.
- Clasificacion de imagenes en aplicaciones moviles: integrado via torchvision o exportado a formatos de inferencia, sirve para tareas como identificacion de productos, plantas o animales en apps de smartphone.
- Preprocesado inteligente en pipelines de video: filtrar fotogramas relevantes antes de enviarlos a un modelo mayor o a un servidor, reduciendo ancho de banda y coste de computo.
- Prototipado rapido y transfer learning: como checkpoint de ImageNet bien conocido, es una base habitual para ajustar tareas de clasificacion con pocos datos en entornos academicos o de investigacion aplicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de top-1/top-5 en ImageNet, latencia ni throughput para los distintos SoC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano tipico de MobileNetV2 (pocos millones de parametros) la huella es muy reducida y cabe en cualquier GPU moderna.
- GPU recomendadas: no hay recomendaciones especificas en la model card; al ser un modelo de borde, el objetivo principal son los SoC Ambarella N1-655, X7, CV7, CV72 y CV75.
- Cabe en GPU consumer: si, aunque no se detallan modelos concretos; el modelo puede ejecutarse en CPU y en GPUs de gama baja.
- Opciones de despliegue: PyTorch/torchvision, SDK Cooper 3.0.0 y Cooper Foundry 3.0 para los binarios Ambarella; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una CNN de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV2 (Ambarella) | No disponible (aprox. 3,4 M en la arquitectura estandar) | 3x224x224 | No disponible | No disponible | Hugging Face + binarios Ambarella |
| MobileNetV3 | No disponible | 3x224x224 | No disponible | No disponible | torchvision, Hugging Face |
| EfficientNet-B0 | No disponible | 3x224x224 | No disponible | No disponible | torchvision, Hugging Face |
| ResNet-50 | No disponible | 3x224x224 | No disponible | No disponible | torchvision, Hugging Face |

No se han proporcionado metricas comparativas en la informacion disponible; la tabla refleja unicamente la categoria y la disponibilidad conocida de alternativas habituales.

## Limitaciones y advertencias

- La licencia no esta indicada en el repositorio, por lo que el uso comercial debe verificarse antes de desplegar el modelo o los binarios.
- Es un modelo de vision entrenado en ImageNet; no tiene capacidades de lenguaje, razonamiento ni generacion de texto.
- El rendimiento fuera del dominio de ImageNet (imagenes medicas, industriales, condiciones de baja luz) no esta documentado y puede degradarse.
- Los binarios `.bin` estan atados a versiones concretas de Cooper SDK (3.0.0) y Cooper Foundry (3.0) y a SoC especificos; no son portables a otro hardware.
- No se documentan sesgos, riesgos de alucinacion (no aplica) ni limitaciones de idioma; al ser clasificacion de imagenes, los sesgos relevantes son los del dataset ImageNet.
- El repositorio tiene un tamano declarado de 0.0 GB y muy pocas descargas, lo que sugiere que los artefactos pueden no estar completos o que el repo es reciente; conviene verificar los ficheros antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ambarella/MobileNetV2
- Paper original: https://arxiv.org/abs/1801.04381
- Implementacion de referencia en torchvision: https://pytorch.org/vision/stable/models/generated/torchvision.models.mobilenet_v2.html
- Pesos originales: https://download.pytorch.org/models/mobilenet_v2-7ebf99e0.pth
- Dataset ImageNet: https://image-net.org
