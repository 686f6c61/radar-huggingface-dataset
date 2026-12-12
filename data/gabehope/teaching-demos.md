# gabehope/teaching-demos

## Resumen

`gabehope/teaching-demos` no es un modelo de lenguaje, sino un repositorio de pesos preentrenados de clasificadores de imagen de ImageNet que se utilizan en las demos docentes "Pretrained CNN" y "Fine-tuning" del profesor Gabe Hope. Las demos ejecutan estas redes directamente en el navegador mediante WebGPU, de modo que el repositorio actúa como infraestructura de distribución de pesos para un material educativo interactivo. Los pesos son los checkpoints oficiales de torchvision (`IMAGENET1K_V1`), convertidos sin reentrenamiento y mantenidos en float32.

El repositorio incluye tres arquitecturas convolucionales clásicas: SqueezeNet 1.1 (5 MB), ResNet-18 (47 MB) y AlexNet (244 MB). Cada modelo se empaqueta como un archivo zip en el formato de red propio de las demos, dividido en partes de 16 MiB (`<modelo>-NN.bin`) que deben concatenarse en orden para reconstruir el archivo original; un `manifest.json` recoge las partes, el número de bytes y el SHA-256 del archivo reensamblado.

Su relevancia es acotada y de carácter didáctico: no compite con modelos de visión de propósito general, sino que sirve como ejemplo reproducible de inferencia de CNN en el navegador y como material de partida para demostrar fine-tuning. No hay información sobre un modelo de lenguaje, parámetros en el sentido de LLM ni ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (SqueezeNet 1.1, ResNet-18 y AlexNet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen) |
| Tipos de cuantizacion | no disponible; los pesos se mantienen en float32 |
| Idiomas soportados | no disponible (modelo de visión; etiquetas de ImageNet en inglés) |
| Licencia | BSD 3-Clause |
| Formato de pesos | archivos zip en formato de red propio de las demos, divididos en partes `.bin` de 16 MiB; checkpoints originales `.pth` de torchvision |

## Arquitectura y entrenamiento

El repositorio agrupa tres arquitecturas convolucionales de referencia para clasificación de imágenes, todas ellas con pesos de ImageNet: SqueezeNet 1.1 (diseñada para reducir parámetros mediante módulos fire), ResNet-18 (red residual con conexiones skip) y AlexNet (CNN clásica de ocho capas). Los pesos son los checkpoints oficiales de torchvision `IMAGENET1K_V1`, convertidos al formato de las demos sin reentrenamiento y conservados en precisión float32.

No se documenta ningún proceso adicional de entrenamiento, ajuste fino, RLHF ni innovación técnica propia: el valor del repositorio está en el empaquetado (partes de 16 MiB con manifiesto y hash SHA-256) y en su integración con un runtime de inferencia en WebGPU dentro del navegador. El dataset de entrenamiento declarado es `ILSVRC/imagenet-1k`, sujeto a los términos de acceso de ImageNet.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet.
- Extracción de características visuales mediante las capas convolucionales (útil como base para fine-tuning).
- Inferencia en el navegador a través de WebGPU, sin servidor ni backend Python en tiempo de ejecución.
- Tres puntos de equilibrio distintos entre tamaño y coste computacional: SqueezeNet 1.1 (5 MB), ResNet-18 (47 MB) y AlexNet (244 MB).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No ofrece capacidades multilingües ni generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Docencia de visión por computador: las demos "Pretrained CNN" y "Fine-tuning" permiten al alumnado cargar un clasificador en el navegador y observar predicciones sobre imágenes propias sin instalar dependencias.
- Demostración de inferencia en el navegador con WebGPU: sirve para ilustrar el pipeline completo de descarga por partes, verificación de hash y ejecución de una CNN en el cliente.
- Comparación de arquitecturas en clase: con SqueezeNet 1.1, ResNet-18 y AlexNet disponibles, se puede contrastar el coste (5 MB frente a 47 MB frente a 244 MB) y el comportamiento de cada red sobre las mismas imágenes.
- Punto de partida para ejercicios de fine-tuning: ResNet-18 es una base habitual para adaptar un clasificador a un dataset pequeño en prácticas guiadas.
- Validación de pipelines de empaquetado y distribución de pesos: el `manifest.json` con recuento de bytes y SHA-256 permite practicar la verificación de integridad de artefactos descargados en partes.
- Pruebas de compatibilidad de WebGPU: útil para comprobar el soporte y el rendimiento de WebGPU en distintos navegadores y GPUs ejecutando cargas de trabajo de visión reales.
- Material de referencia para réplicas educativas: otros docentes pueden reutilizar los pesos y el formato como base de sus propias demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión top-1/top-5 en ImageNet ni datos de latencia o throughput para las demos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de pesos, SqueezeNet 1.1 ronda los 5 MB, ResNet-18 los 47 MB y AlexNet los 244 MB en float32, cantidades muy por debajo de cualquier GPU de consumo actual.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabe en GPU de consumo: sí, con margen amplio, dado el reducido tamaño de los tres modelos; también es plausible su ejecución en GPUs integradas compatibles con WebGPU.
- Opciones de despliegue: el runtime previsto es el de las demos del autor sobre WebGPU en el navegador; los checkpoints originales `.pth` pueden cargarse con torchvision en Python. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SqueezeNet 1.1 (incluido) | no disponible | no aplica | no disponible | BSD 3-Clause | incluido en el repo (5 MB) |
| ResNet-18 (incluido) | no disponible | no aplica | no disponible | BSD 3-Clause | incluido en el repo (47 MB) |
| AlexNet (incluido) | no disponible | no aplica | no disponible | BSD 3-Clause | incluido en el repo (244 MB) |

No se dispone de datos de rendimiento ni de comparaciones con alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- Solo clasifica imágenes en las 1000 clases de ImageNet; cualquier uso fuera de ese dominio requiere fine-tuning.
- Los pesos son conversiones de los checkpoints oficiales de torchvision sin reentrenamiento; los posibles sesgos y errores son los del dataset ImageNet y de cada arquitectura original.
- Riesgo de alucinación en el sentido de clasificaciones erróneas o seguras pero incorrectas, habitual en CNN sobre imágenes fuera de distribución.
- El formato de pesos es específico de las demos (zip por partes de 16 MiB); no es directamente cargable por frameworks estándar sin reconstruir y convertir el archivo.
- La licencia BSD 3-Clause cubre el código y los pesos de torchvision, pero el uso comercial debe revisar además los términos de acceso del dataset ImageNet.
- No hay información sobre idiomas soportados ni sobre mantenimiento a largo plazo del repositorio (0 descargas y 0 likes en el momento de la consulta).
- El repositorio está pensado para enseñanza; no se documentan garantías de soporte ni de estabilidad de la API del formato.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gabehope/teaching-demos
- Demos docentes: https://gabehope.github.io/teaching-demos/
- Checkpoint SqueezeNet 1.1: https://download.pytorch.org/models/squeezenet1_1-b8a52dc0.pth
- Checkpoint ResNet-18: https://download.pytorch.org/models/resnet18-f37072fd.pth
- Checkpoint AlexNet: https://download.pytorch.org/models/alexnet-owt-7be5be79.pth
- Dataset ImageNet-1k: https://huggingface.co/datasets/ILSVRC/imagenet-1k
