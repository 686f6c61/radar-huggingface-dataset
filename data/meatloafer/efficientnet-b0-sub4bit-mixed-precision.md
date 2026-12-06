# meatloafer/efficientnet-b0-sub4bit-mixed-precision

## Resumen

El modelo `efficientnet-b0-sub4bit-mixed-precision` es un conjunto de artefactos de investigación publicados por el autor `meatloafer` (Michael Schroeder) que acompaña al artículo «Why Sub-4-Bit Vision CNNs Collapse and Where Mixed-Precision Recovery Stops» (arXiv:2611.23445). No es un modelo base nuevo, sino una colección de checkpoints Keras, perfiles de asignación de bits por capa y FlatBuffers LiteRT/TFLite derivados de EfficientNet-B0, orientados a estudiar la cuantización por debajo de 4 bits en clasificación de imágenes sobre ImageNet-1k.

El problema que aborda es la degradación catastrófica de las CNN de visión compactas al cuantizar por debajo de 8 bits: la cuantización uniforme a 4 bits (W4) hace caer la precisión top-1 de EfficientNet-B0 del 72,86 % al 23,03 %, y a 3 bits (W3) hasta el 0,30 %. El repositorio aísla los mecanismos físicos de ese colapso (sensibilidad espacial en las primeras depthwise 3x3, interacción entre clipping MSE por canal y recalibración de BatchNorm, y asignación de bits por programación dinámica) y publica los checkpoints que recuperan buena parte de la precisión.

Es relevante ahora porque cuantifica empíricamente el «hardware reality gap»: aunque los formatos sub-8-bit reducen el tamaño del artefacto, en CPU estándar sin kernels nativos sub-byte ejecutan más lento que INT8. El artefacto INT8 (6,00 MB, 6,65 ms) domina al FP32 (9,81 ms) en tamaño y velocidad, mientras que el formato WI4 de 3,59 MB tarda 15,43 ms. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN con bloques MBConv y depthwise separable convolutions) |
| Parametros totales | no disponible (el modelo base EfficientNet-B0 ronda los 5,3 M, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32, INT8 full-integer, W8/W4/W3 mixto (DP_0.5, 3,56 bits medios), WI4 mixto (4 bits) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras H5 (`.weights.h5`) y LiteRT/TFLite FlatBuffer (`.tflite`) |

## Arquitectura y entrenamiento

La arquitectura base es EfficientNet-B0, una CNN con compound scaling y bloques MBConv con convoluciones depthwise separables. El checkpoint de referencia se denomina «B0 A4, e86» y se entrena sobre ImageNet-1k; el repositorio publica un checkpoint FP32 de referencia (20,43 MB de pesos, 41,13 MB de fichero H5) con 72,864 % de top-1 y 91,110 % de top-5 sobre el split de validacion de 50.000 imagenes.

La innovacion tecnica del trabajo es el estudio sistematico del colapso sub-4-bit y sus fronteras de recuperacion. Primero, se demuestra que proteger solo el 0,34 % de los pesos (13.952 parametros, 14 KB) correspondientes a las primeras depthwise 3x3 a 8 bits, manteniendo el 99,66 % restante a 4 bits, recupera la precision top-1 del 23,03 % al 65,95 % (+42,92 pp). Segundo, se combina busqueda de umbrales de clipping MSE por canal (alpha en [0,50, 1,00]) con recalibracion de estadisticas de BatchNorm sobre 1.000 imagenes de entrenamiento balanceadas por clase, lo que eleva un modelo W8/W4/W3 de 3,55 bits del 51,15 % al 64,09 % (+12,94 pp). Tercero, se resuelve un problema de mochila (knapsack) mediante programacion dinamica sobre las 82 capas con pesos, eligiendo entre W3, W4 y W8, alcanzando 67,94 % post-training a 3,56 bits medios y 68,984 % tras una epoca de QAT (quantization-aware training) seguida de recalibracion de BatchNorm. No se documenta en la informacion disponible el uso de RLHF ni de datos adicionales mas alla de ImageNet-1k.

## Capacidades

- Clasificacion de imagenes sobre ImageNet-1k (1.000 clases) con precision top-1 declarada entre 63,27 % y 72,86 % segun el artefacto.
- Inferencia en CPU de baja latencia mediante LiteRT/TFLite: 6,65 ms p50 para INT8 y 9,81 ms para FP32.
- Despliegue en dispositivos con presupuesto de memoria muy reducido: artefactos de 2,35 MB (sub-4-bit), 3,59 MB (WI4) y 6,00 MB (INT8).
- Perfiles de asignacion de bits por capa reutilizables para reproducir la cuantizacion mixta.
- Manifiestos de verificacion SHA-256 para integridad de los artefactos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Clasificacion de imagenes en el borde (edge): el artefacto INT8 de 6,00 MB con 6,65 ms p50 en CPU permite clasificar imagenes en dispositivos embebidos o moviles sin GPU, manteniendo 72,806 % de top-1.
- Investigacion en cuantizacion: los perfiles DP de 82 capas y los checkpoints permiten reproducir y extender el estudio del colapso sub-4-bit en otras CNN compactas.
- Prototipado de pipelines de vision de bajo consumo: el checkpoint sub-4-bit de 2,35 MB sirve para validar si una precision del 68,984 % es suficiente en aplicaciones con memoria muy restringida.
- Filtrado y etiquetado previo en lotes: usar el modelo FP32 o INT8 como clasificador de primera etapa en pipelines de datos de imagen, aprovechando su bajo coste computacional.
- Benchmarking de runtimes: comparar latencia y precision entre FP32, INT8 y WI4 en distintas CPUs para decidir el formato de despliegue segun el hardware objetivo.
- Educacion y docencia: ilustrar de forma concreta los efectos de la cuantizacion mixta, el clipping MSE y la recalibracion de BatchNorm con artefactos verificables por SHA-256.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de ImageNet-1k (50.000 imagenes). Ninguno figura como verificado en la model card.

| Artefacto | Precision media | Tamano | Top-1 (%) | Top-5 (%) | Latencia CPU p50 |
|---|---|---|---|---|---|
| FP32 referencia (e86) | 32,00 bits | 20,43 MB | 72,864 | 91,110 | 9,81 ms |
| INT8 full-integer LiteRT | 8 bits | 6,00 MB | 72,806 | no disponible | 6,65 ms |
| DP_0.5 3,56 bits + QAT + BN recal | 3,56 bits | 2,35 MB | 68,984 | 88,684 | no disponible |
| DP_0.5 3,56 bits PTQ + MSE clip + BN recal | 3,56 bits | 2,35 MB | 67,940 | no disponible | no disponible |
| WI4 mixto LiteRT | 4 bits | 3,59 MB | 63,268 | no disponible | 15,43 ms |

Datos adicionales citados en la model card: la cuantizacion uniforme W4 cae al 23,03 % y W3 al 0,30 %; proteger las primeras depthwise 3x3 a 8 bits recupera de 23,03 % a 65,95 %; y el clipping MSE mas recalibracion de BatchNorm eleva un modelo de 3,55 bits de 51,15 % a 64,09 %.

## Requisitos de hardware

- Inferencia en CPU: los artefactos LiteRT estan disenados para CPU. INT8 requiere 6,00 MB de almacenamiento y unos 6,65 ms p50 por imagen; FP32 requiere 20,43 MB y 9,81 ms.
- GPU: no se documentan requisitos de GPU en la informacion disponible; el modelo es lo bastante pequeno para ejecutarse en cualquier GPU consumer, pero los artefactos publicados son de CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en dispositivos moviles y microcontroladores con suficiente memoria, dado el tamano de 2,35 a 6,00 MB.
- Opciones de despliegue: LiteRT/TFLite (formato publicado) y Keras/TensorFlow para los checkpoints `.weights.h5`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Throughput y latencia: solo se publica la latencia p50 en CPU (6,65 ms INT8, 9,81 ms FP32, 15,43 ms WI4); el throughput no esta disponible.
- Advertencia de rendimiento: los formatos sub-8-bit pueden ser mas lentos que INT8 en CPUs sin kernels nativos sub-byte por el coste de desempaquetado en tiempo de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientnet-b0-sub4bit-mixed-precision (INT8) | no disponible | no aplica | 72,806 % | Apache 2.0 | Hugging Face, 103 descargas |
| efficientnet-b0-sub4bit-mixed-precision (sub-4-bit) | no disponible | no aplica | 68,984 % | Apache 2.0 | Hugging Face, 103 descargas |
| EfficientNet-B0 original (TensorFlow/Keras) | ~5,3 M (dato no confirmado en la informacion) | no aplica | no disponible en la informacion | Apache 2.0 | TensorFlow Hub / Keras Applications |
| EfficientNet-B0 stage-attention (repo complementario del mismo autor) | no disponible | no aplica | no disponible | no disponible | Hugging Face (`meatloafer/efficientnet-b0-stage-attention`) |

No se dispone en la informacion proporcionada de resultados de benchmarks de las alternativas para una comparacion cuantitativa completa; los datos de EfficientNet-B0 original y del repo complementario no estan detallados.

## Limitaciones y advertencias

- Es un conjunto de artefactos de investigacion, no un modelo de proposito general: solo clasifica imagenes de ImageNet-1k en 1.000 clases.
- Los resultados de benchmarks estan declarados por el autor y no figuran como verificados en la model card.
- Existe un suelo de precision de aproximadamente 3,9 puntos por debajo del FP32 (68,984 % frente a 72,864 %) incluso con QAT y recalibracion.
- Los formatos sub-8-bit pueden ejecutarse mas lentos que INT8 en CPUs sin kernels nativos sub-byte, lo que limita su uso en produccion pese al menor tamano.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de ImageNet-1k; el modelo hereda los sesgos del dataset de entrenamiento.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificaciones erroneas en clases visualmente similares o dominios distintos al de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y la naturaleza experimental de los artefactos desaconsejan su uso en produccion sin validacion propia.
- No hay soporte multilingue, de texto, audio ni de agentes; cualquier caso de uso fuera de la clasificacion de imagenes queda fuera de alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meatloafer/efficientnet-b0-sub4bit-mixed-precision
- Articulo principal (arXiv:2611.23445): https://arxiv.org/abs/2611.23445
- PDF del articulo principal: https://arxiv.org/pdf/2611.23445
- Articulo complementario (arXiv:2611.23446): https://arxiv.org/abs/2611.23446
- Repositorio complementario stage-attention: https://huggingface.co/meatloafer/efficientnet-b0-stage-attention
