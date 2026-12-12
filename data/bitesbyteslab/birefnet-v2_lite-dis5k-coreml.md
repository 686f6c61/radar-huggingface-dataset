# BitesBytesLab/BiRefNet-V2_lite-DIS5K-CoreML

## Resumen

BiRefNet-V2_lite-DIS5K-CoreML es la conversion a formato CoreML (MLProgram, iOS 18+ / macOS 15+) del modelo de segmentacion dicotomica de imagenes BiRefNet-V2_lite-DIS5K, desarrollado originalmente por ZhengPeng7 y convertido por BitesBytesLab. El modelo resuelve la tarea de segmentacion de primer plano de alta resolucion (dichotomous image segmentation, DIS), es decir, separar el sujeto principal del fondo en fotografias naturales, estructuras finas y escenas complejas.

La arquitectura subyacente es BiRefNet-V2 con un backbone DINOv3-S+ de aproximadamente 35,4 millones de parametros. Esta version CoreML esta optimizada especificamente para Apple Silicon, con residencia del 99,9 % en el Neural Engine en iPhone 17 Pro (A19 Pro) y del 100 % en la GPU Metal, lo que la hace adecuada para inferencia en dispositivo en aplicaciones iOS y macOS.

La relevancia actual radica en su enfoque de cuantizacion: sustituye el INT8 per-channel de la version V1 por un esquema LUT8 lineal con agrupacion (group_size=32) que mantiene las convoluciones en FP16 puro, reduciendo el tamano en disco un 38 % sin degradar la robustez en condiciones adversas (baja luminosidad, sobreexposicion, estructuras finas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 con backbone DINOv3-S+ (transformer de segmentacion) |
| Parametros totales | ~35,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 puro; LUT8 lineal (group_size=32) con convoluciones en FP16 |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | MIT y DINOv3 (mit-and-dinov3) |
| Formato de pesos | CoreML `.mlpackage` (MLProgram) |

## Arquitectura y entrenamiento

BiRefNet-V2 es una red de segmentacion dicotomica basada en un transformer con backbone DINOv3-S+. El modelo original fue entrenado sobre el conjunto DIS5K (dichotomous image segmentation), orientado a separar objetos de alta complejidad del fondo con bordes precisos, incluyendo estructuras finas y escenas de alta frecuencia. La version lite reduce el tamano del backbone a DINOv3-S+ (~35,4 M de parametros) manteniendo la calidad de mascara del modelo completo.

La conversion a CoreML introduce varias innovaciones tecnicas respecto a la version V1: un grafo FP16 puro sin operaciones FP32 de guarda (layer_norm, sdpa, conv), con reescalado de pesos calibrado para el ANE (`backbone_residual_stream = 4.0` y 16 pares bidireccionales `conv_before_layernorm`); una cuantizacion LUT8 lineal con K-Means por canal agrupado que evita los problemas de los pesos atipicos de DINOv3 (8,5x–14,6x) que degradaban el INT8 per-channel; y una salida de mascara `Float16` con soporte de zero-copy mediante `MLPredictionOptions.outputBackings`. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF/DPO, dado que es un modelo de vision.

## Capacidades

- Segmentacion dicotomica de imagenes (DIS): separacion de primer plano y fondo en fotografias naturales.
- Generacion de mascaras de alta resolucion a 512x512 y 1024x1024.
- Manejo de estructuras finas, escenas de alta frecuencia y condiciones adversas (5 % de baja luminosidad, sobreexposicion, patrones de tablero de 2 px).
- Inferencia en dispositivo en Apple Silicon: Neural Engine (ANE) y GPU Metal.
- Salida de mascara en `Float16` con soporte de zero-copy.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Eliminacion de fondo en aplicaciones iOS: el modelo puede generar mascaras de primer plano en tiempo real (57,2 ms en GPU a 512x512 en iPhone 17 Pro) para editores de fotos y apps de retoque.
- Segmentacion en macOS para herramientas de diseno: con 76,36 ms en GPU a 512x512, permite previsualizacion interactiva de recortes en apps de escritorio.
- Procesamiento por lotes en dispositivo: el bajo consumo de memoria residente (53,6–81,5 MB en ANE) permite ejecutar la segmentacion en segundo plano sin agotar la RAM del dispositivo.
- Extraccion de sujetos para catalogos de e-commerce: la robustez en condiciones de baja luminosidad (IoU 0,8143–0,9929 segun variante) permite generar imagenes de producto con fondo limpio a partir de fotos no controladas.
- Segmentacion de estructuras finas en imagenes medicas o tecnicas: el modelo mantiene IoU cercano a 1,0 en pruebas de ruedas y patrones de alta frecuencia, util para aislar componentes en imagenes de inspeccion.
- Integracion en pipelines de vision por computador en el borde: al ejecutarse integramente en ANE/GPU sin conexion, es adecuado para aplicaciones de realidad aumentada que necesitan separar al sujeto del fondo en tiempo real.
- Automatizacion de recortes en apps de videollamada o streaming: la latencia de 57,2 ms a 512x512 en GPU permite generar mascaras por fotograma para efectos de fondo virtual.

## Benchmarks y rendimiento

Los datos disponibles comparan las variantes CoreML contra la referencia PyTorch FP32 del modelo original, medidos en iPhone 17 Pro (A19 Pro, iOS 26.2) y en Mac Apple Silicon (macOS 26.2).

| Variante | Entrada | Unidades de computo | Latencia en caliente | Memoria residente | IoU vs PyTorch FP32 (regular / extremo) |
|---|---|---|---:|---:|---|
| 512 fp16 | 512x512 | ANE | 99,68 ms | 58,0 MB | dog 0,9974 · wheel 1,0000 · overexp 0,9897 · low5% 0,8143 |
| 512 fp16 | 512x512 | GPU | 57,20 ms | ~409 MB pico | dog 0,9930 · wheel 1,0000 · overexp 0,9804 · low5% 0,9374 |
| 512 lut8 | 512x512 | ANE | 102,75 ms | 53,6 MB | dog 0,9909 · wheel 1,0000 · overexp 0,9498 · low5% 0,7838 |
| 512 lut8 | 512x512 | GPU | 57,73 ms | no disponible | dog 0,9847 · wheel 1,0000 · overexp 0,9645 · low5% 0,7775 |
| 1024 fp16 | 1024x1024 | ANE | 871,56 ms | 79,4 MB | freq 0,9898 · wheel 1,0000 · low5% 0,9889 |
| 1024 fp16 | 1024x1024 | GPU | 286,72 ms | 234,9 MB | freq 0,9817 · wheel 1,0000 · low5% 0,9929 |
| 1024 lut8 | 1024x1024 | ANE | 873,85 ms | 81,5 MB | freq 0,9537 · wheel 0,9999 · low5% 0,9848 |
| 1024 lut8 | 1024x1024 | GPU | 288,20 ms | no disponible | freq 0,9388 · wheel 0,9999 · low5% 0,9817 |

En Mac Apple Silicon, las variantes de 512x512 alcanzan 76,36 ms (fp16) y 77,50 ms (lut8) en GPU; las de 1024x1024 alcanzan 415,45 ms (fp16) y 467,56 ms (lut8) en GPU, con caida a CPU en el ANE de la serie M por la atencion de 4101 tokens. La referencia PyTorch bfloat16 obtiene IoU 0,6558 en la prueba de baja luminosidad al 5 % a 512x512, inferior a todas las variantes CoreML V2.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 53,6–81,5 MB de memoria residente en ANE; hasta ~409 MB de pico en GPU para 512x512 y 234,9 MB para 1024x1024.
- GPU recomendadas: Apple Neural Engine (A19 Pro y superiores) y GPU Metal en Apple Silicon; en Mac serie M, la variante de 1024x1024 cae a CPU en ANE.
- Cabe en dispositivos consumer Apple: iPhone 17 Pro y Mac Apple Silicon; no esta pensado para GPU NVIDIA.
- Opciones de despliegue: CoreML (`MLProgram`), con `MLPredictionOptions.outputBackings` para salida zero-copy; requiere iOS 18+ / macOS 15+.
- Latencia y throughput: 17,5 fps a 512x512 en GPU de iPhone 17 Pro; 3,5 fps a 1024x1024 en GPU de iPhone 17 Pro; 48–61 ms de recarga en cache en ANE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| BiRefNet-V2_lite-DIS5K-CoreML | ~35,4 M | 512x512 y 1024x1024 | MIT y DINOv3 | CoreML para Apple Silicon |
| BiRefNet-V2_lite-DIS5K (original) | ~35,4 M | no disponible | no disponible | PyTorch en Hugging Face |
| BiRefNet-V2 (completo) | no disponible | no disponible | no disponible | PyTorch en Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en segmentacion de imagenes; no genera texto, codigo ni razonamiento.
- La variante de 1024x1024 no se ejecuta en el ANE de la serie M de Mac y cae a CPU, con la consiguiente penalizacion de latencia.
- La cuantizacion LUT8 reduce la precision en escenas de baja luminosidad (IoU 0,7775–0,7838 frente a 0,8143–0,9374 en FP16 a 512x512).
- Requiere iOS 18+ / macOS 15+; no es compatible con versiones anteriores del sistema.
- La licencia combina MIT y DINOv3, con restricciones adicionales que deben revisarse en el archivo LICENSE-DINOv3.md antes de uso comercial.
- Riesgo de degradacion en imagenes muy alejadas de la distribucion de entrenamiento (DIS5K), como ilustraciones, capturas de pantalla o imagenes sinteticas.
- No se dispone de informacion sobre sesgos demograficos o de otro tipo del modelo original.
- El repo tiene solo 17 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/BitesBytesLab/BiRefNet-V2_lite-DIS5K-CoreML
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Licencia DINOv3: https://huggingface.co/twn39/BiRefNet-V2_lite-DIS5K-CoreML/blob/main/LICENSE-DINOv3.md
- Paper BiRefNet (arxiv:2508.10104): https://arxiv.org/abs/2508.10104
- Paper referenciado (arxiv:2611.11272): https://arxiv.org/abs/2611.11272
- Apple Developer Forums (incidencia NaN en Metal): https://developer.apple.com/forums/thread/814557
