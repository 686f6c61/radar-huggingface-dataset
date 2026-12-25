# Ambarella/ConvNeXt

## Resumen

ConvNeXt es una red neuronal convolucional (CNN) moderna propuesta por Liu et al. (Meta AI, 2022) en el paper "A ConvNet for the 2020s", que revisa el diseno clasico de las CNN incorporando ideas de los Vision Transformers (kernels grandes, bloques simplificados, normalizacion tipo LayerNorm y estrategias de entrenamiento modernas) sin perder la eficiencia computacional de la convolucion.

El repositorio `Ambarella/ConvNeXt` publica una exportacion de la variante **ConvNeXt-Tiny** (entrenada sobre ImageNet a 3x224x224) en formatos binarios optimizados para los aceleradores de Ambarella (familias N1-655, X7, CV7, CV72 y CV75), junto con el SDK Cooper (3.0.0) y Cooper Foundry (3.0). El modelo se orienta a clasificacion de imagenes de alta resolucion y como backbone generalista para deteccion y segmentacion en dispositivos de borde (edge), donde prima la eficiencia de una CNN frente a un transformer.

Es relevante porque muestra el flujo tipico de despliegue de un modelo de vision en hardware especializado: se parte de los pesos oficiales de torchvision (`ConvNeXt_Tiny_Weights.IMAGENET1K_V1`), se cuantiza a activaciones de 16 bits (`act16`) y se empaqueta en ficheros `.bin` especificos por SoC. No es un modelo de lenguaje, sino un modelo de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (CNN moderna inspirada en ViT) |
| Parametros totales | no disponible en la informacion proporcionada (la variante Tiny de ConvNeXt suele rondar los 28 M, dato no confirmado en el repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 3x224x224) |
| Tipos de cuantizacion | activaciones de 16 bits (`act16`) en los binarios para SoC Ambarella; pesos originales en punto flotante (`.pth`) |
| Idiomas soportados | no aplica (vision) |
| Licencia | no disponible |
| Formato de pesos | `.bin` especificos por dispositivo (N1-655, X7, CV7, CV72, CV75); referencia original `.pth` de torchvision |

## Arquitectura y entrenamiento

ConvNeXt-Tiny es una CNN pura (sin mecanismos de atencion) que moderniza el diseno de ResNet mediante: kernels de convolucion grandes (7x7 en la primera capa, 3x3 en profundidad), bloques invertidos con expansion 4x, normalizacion LayerNorm en lugar de BatchNorm, activacion GELU y menos etapas de normalizacion. La variante Tiny tiene una profundidad de [3, 3, 9, 3] bloques y anchuras [96, 192, 384, 768].

El entrenamiento original se realizo sobre ImageNet-1K con estrategias modernas (mixup, cutmix, label smoothing, stochastic depth, AdamW y cosine schedule). El repositorio de Ambarella no documenta un reentrenamiento propio: parte de los pesos oficiales `ConvNeXt_Tiny_Weights.IMAGENET1K_V1` de torchvision y los convierte a los formatos binarios del SDK Cooper para su ejecucion en los SoC de la compania. No se menciona RLHF, DPO ni tecnicas de alineacion (no aplican a un modelo de vision).

## Capacidades

- Clasificacion de imagenes de alta resolucion (entrada de referencia 3x224x224, escalable a resoluciones mayores).
- Extraccion de caracteristicas como backbone para tareas de deteccion de objetos y segmentacion semantica/instancia.
- Inferencia en dispositivos de borde mediante los aceleradores Ambarella (N1-655, X7, CV7, CV72, CV75).
- Ejecucion cuantizada con activaciones de 16 bits (`act16`) para reducir huella de memoria y consumo.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo "thinking", vision-lenguaje ni audio.

## Casos de uso

- Clasificacion de imagenes en camaras IP y dispositivos de vigilancia: el binario `act16` se ejecuta directamente sobre el SoC Ambarella (X7, CV7, CV72, CV75), permitiendo clasificar escenas o detectar objetos sin enviar video a la nube.
- Backbone para deteccion de objetos en sistemas embebidos: se usa la salida de las etapas intermedias de ConvNeXt-Tiny como features para cabezales de deteccion (por ejemplo, variantes tipo YOLO o SSD) en pipelines de vision industrial.
- Segmentacion en automocion y robotica: la eficiencia de una CNN frente a un ViT reduce la latencia en tareas de segmentacion semantica sobre imagenes de camara.
- Control de calidad en fabricacion: clasificacion de defectos en lineas de produccion con inferencia local en el dispositivo, evitando latencia de red.
- Analisis de imagenes medicas o cientificas de alta resolucion: ConvNeXt-Tiny escala bien a resoluciones superiores a 224x224 y sirve como extractor de caracteristicas para clasificacion fine-tuned.
- Prototipado rapido en PyTorch: los pesos originales de torchvision permiten validar el modelo en GPU antes de desplegar la version cuantizada en el hardware Ambarella.
- Sistemas de vision en drones o camaras corporales: el bajo coste computacional de la variante Tiny encaja en plataformas con restricciones termicas y de bateria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de precision (top-1/top-5 en ImageNet), latencia ni throughput para los distintos SoC. Cualquier cifra de rendimiento deberia obtenerse de la documentacion oficial del paper original (Liu et al., 2022) o de las fichas de producto de Ambarella.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible en el repositorio; para la variante Tiny en punto flotante suele bastar con menos de 1 GB, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no especificadas. Al ser un modelo de vision pequeno, es ejecutable en cualquier GPU consumer (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problemas, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU moderna; no confirmado por el autor.
- Opciones de despliegue: los binarios `.bin` estan pensados para el SDK Cooper 3.0.0 y Cooper Foundry 3.0 sobre SoC Ambarella (N1-655, X7, CV7, CV72, CV75). Para ejecucion generica en PyTorch se puede usar la implementacion de referencia de torchvision (`torchvision.models.convnext_tiny`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt-Tiny (Ambarella) | CNN | no disponible en el repo (variante Tiny) | 3x224x224 | no disponible | Hugging Face (binarios Ambarella) + torchvision |
| ResNet-50 | CNN | ~25 M (referencia externa) | 3x224x224 | BSD (torchvision) | torchvision |
| Swin-T | Vision Transformer | ~28 M (referencia externa) | 3x224x224 | MIT (torchvision) | torchvision |
| ConvNeXt-Tiny (torchvision) | CNN | ~28 M (referencia externa) | 3x224x224 | BSD (torchvision) | torchvision |

Nota: los datos de parametros de los modelos comparables provienen de conocimiento general de torchvision y no de la informacion proporcionada en este repositorio; se incluyen solo como referencia orientativa.

## Limitaciones y advertencias

- El repositorio no declara licencia, lo que impide confirmar si el uso comercial de los binarios `.bin` esta permitido; conviene consultar con Ambarella antes de desplegar en produccion.
- Los binarios estan acoplados a SoC concretos de Ambarella y al SDK Cooper 3.0.0 / Cooper Foundry 3.0; no son portables a otras plataformas sin reconversion.
- La cuantizacion a activaciones de 16 bits (`act16`) puede introducir perdida de precision frente a los pesos originales en punto flotante; no se documenta el impacto numerico.
- Es un modelo de clasificacion de imagenes: no genera texto, no razona, no soporta tool calling ni agentes. No debe evaluarse con criterios de LLM.
- El rendimiento en dominios distintos de ImageNet (imagenes medicas, industriales, nocturnas) no esta validado en el repositorio y requerira fine-tuning.
- No se documentan sesgos ni riesgos de alucinacion (no aplican en el sentido habitual de los LLM), pero si los sesgos propios de un clasificador entrenado sobre ImageNet.
- No hay informacion sobre resolucion maxima soportada ni sobre el comportamiento con imagenes de entrada distintas de 3x224x224.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ambarella/ConvNeXt
- Paper original: https://arxiv.org/abs/2201.03545
- Implementacion de referencia en torchvision: https://pytorch.org/vision/stable/models/generated/torchvision.models.convnext_tiny.html
- Pesos originales (torchvision): https://download.pytorch.org/models/convnext_tiny-983f1562.pth
- Dataset ImageNet: https://image-net.org
- Binario N1-655: https://huggingface.co/Ambarella/ConvNeXt/blob/main/n1-655_convnext_tiny_act16.bin
- Binario X7: https://huggingface.co/Ambarella/ConvNeXt/blob/main/x7_convnext_tiny_act16.bin
- Binario CV7: https://huggingface.co/Ambarella/ConvNeXt/blob/main/cv7_convnext_tiny_act16.bin
- Binario CV72: https://huggingface.co/Ambarella/ConvNeXt/blob/main/cv72_convnext_tiny_act16.bin
- Binario CV75: https://huggingface.co/Ambarella/ConvNeXt/blob/main/cv75_convnext_tiny_act16.bin
