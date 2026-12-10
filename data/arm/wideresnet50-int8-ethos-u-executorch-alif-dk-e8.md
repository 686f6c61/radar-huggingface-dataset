# Arm/wideresnet50-int8-ethos-u-executorch-alif-dk-e8

## Resumen

Wide ResNet-50 INT8 para Ethos-U es una version optimizada del clasificador de imagenes `timm/wide_resnet50_2.tv_in1k`, convertida por Arm (con la colaboracion de Nota AI) mediante Arm AI Model Optimizer y exportada como programa ExecuTorch (`.pte`) con el delegado Ethos-U. El objetivo no es ofrecer un modelo nuevo, sino demostrar el flujo completo de cuantizacion W8A8 estatica y despliegue de una CNN clasica en microcontroladores y NPUs embebidas de Arm, en concreto el kit Alif Ensemble E8 (Cortex-M55 + Ethos-U85).

El modelo resuelve el problema de llevar inferencia de vision por computadora a dispositivos con memoria muy limitada: reduce el tamano de 63,98 MB a 42,70 MB (1,50x mas pequeno), el pico de memoria de 3,95 MB a 3,68 MB y la latencia p50 de 456,26 ms a 302,59 ms (1,51x mas rapido) sobre el hardware de referencia, con una perdida de precision Top-1 de solo 0,66 puntos porcentuales (77,34% a 76,68%) sobre ImageNet-1k.

Es relevante ahora porque el ecosistema ExecuTorch con backend Ethos-U permite ejecutar modelos PyTorch en NPUs embebidas sin reentrenamiento ni cambios de comportamiento, algo impensable hace pocos anos en el segmento Cortex-M. La licencia BSD-3-Clause y la disponibilidad de los artefactos de benchmark lo convierten en una referencia util para prototipado y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wide ResNet-50-2 (CNN residual, familia ResNet) |
| Parametros totales | no disponible (el modelo base wide_resnet50_2 ronda los 68,9 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes, entrada 224x224) |
| Tipos de cuantizacion | INT8 simetrica per-tensor en pesos, activaciones INT8 (W8A8 estatica, post-training) |
| Idiomas soportados | no disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ExecuTorch `.pte` con delegado Ethos-U (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Wide ResNet-50-2, una ResNet-50 con el doble de canales por bloque (factor de ensanchamiento 2), preentrenada por el proyecto timm sobre ImageNet-1k (`tv_in1k`, pesos torchvision). Es una CNN residual convencional con conexiones skip, sin mecanismos de atencion ni componentes MoE.

No hubo reentrenamiento ni fine-tuning: la conversion consistio en exportar el grafo PyTorch a ExecuTorch con el delegado Ethos-U y aplicar cuantizacion estatica W8A8. La calibracion se realizo sobre 1.000 muestras aleatorias del conjunto `imagenet1k_calib_seed42_n1000`. La validacion de precision se hizo sobre 5.000 imagenes del split de validacion de ImageNet-1k, y la de rendimiento con 200 ejecuciones medidas en el kit Alif Ensemble E8. El runtime de referencia es ExecuTorch 1.1.0, batch size 1 y resolucion de entrada 224x224.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k a partir de entradas RGB de 224x224.
- Inferencia INT8 de baja latencia en NPU Ethos-U85 y CPU Cortex-M55.
- Ejecucion en dispositivos embebidos con pico de memoria de 3,68 MB.
- Despliegue mediante runtime ExecuTorch 1.1.0 con backend Ethos-U.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, audio ni funcionalidades multimodales.

## Casos de uso

- Clasificacion de imagenes en el borde para domotica: el modelo cabe en 3,68 MB de pico de memoria, por lo que puede ejecutarse en un microcontrolador con NPU para etiquetar fotogramas de camaras de bajo consumo sin enviar datos a la nube.
- Control de calidad industrial en linea: con 3,30 frames por segundo sobre el kit Alif Ensemble E8, es viable inspeccionar piezas en cintas transportadoras lentas o en estaciones de verificacion por muestreo.
- Referencia de benchmarking para plataformas Cortex-M55 + Ethos-U85: sirve para medir latencia y memoria de un flujo ExecuTorch completo antes de portar modelos propios.
- Prototipado de wearables con vision: la reduccion de tamano a 42,70 MB y la cuantizacion INT8 permiten integrar el modelo en dispositivos con almacenamiento y RAM restringidos.
- Sensorizacion agricola o medioambiental: clasificacion de imagenes de trampas de insectos o cultivos en dispositivos alimentados por bateria o panel solar, donde el consumo energetico de la NPU es critico.
- Educacion e investigacion en sistemas embebidos: como ejemplo reproducible de cuantizacion post-training W8A8 y exportacion a `.pte` con delegado Ethos-U para cursos y laboratorios.
- Deteccion de presencia o categorizacion de objetos en robots de bajo coste: la latencia p50 de 302,59 ms encaja en bucles de control de baja frecuencia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Alif Ensemble E8 (Cortex-M55 + Ethos-U85), ExecuTorch 1.1.0, batch 1, entrada 224x224, INT8:

| Metrica | Baseline | Optimizado | Mejora |
|---|---:|---:|---:|
| Latencia p50 extremo a extremo | 456,26 ms | 302,59 ms | 1,51x |
| Throughput | no disponible | 3,30 fps | no disponible |
| Pico de memoria | 3,95 MB | 3,68 MB | 1,07x menos |
| Tamano del modelo | 63,98 MB | 42,70 MB | 1,50x mas pequeno |
| Top-1 accuracy (ImageNet-1k, 5.000 muestras) | 77,34% | 76,68% | -0,66 pp |
| Top-5 accuracy (ImageNet-1k, 5.000 muestras) | no disponible | 93,68% | no disponible |

## Requisitos de hardware

- Dispositivo de referencia: kit Alif Ensemble E8 con Cortex-M55 y NPU Ethos-U85.
- Memoria: pico de 3,68 MB durante la inferencia; almacenamiento de 42,70 MB para el `.pte`.
- No esta pensado para GPU de escritorio (A100, H100, RTX 4090); el artefacto es especifico para NPU Ethos-U.
- Runtime obligatorio: ExecuTorch 1.1.0 con delegado Ethos-U.
- Opciones de despliegue: ExecuTorch sobre el backend Ethos-U; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- Latencia medida: 302,59 ms p50 y 3,30 fps en la configuracion de referencia; el rendimiento varia segun dispositivo, version de runtime, soporte del backend, configuracion de memoria y carga del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Precision | Hardware objetivo |
|---|---|---|---|---|---|---|
| Wide ResNet-50 INT8 Ethos-U (este) | no disponible | 224x224 | `.pte` (ExecuTorch) | BSD-3-Clause | INT8 W8A8 | Cortex-M55 + Ethos-U85 |
| timm/wide_resnet50_2.tv_in1k (base) | no disponible | 224x224 | PyTorch | BSD-3-Clause | FP32 | GPU/CPU |
| Otras variantes INT8 de ResNet en ExecuTorch | no disponible | 224x224 | `.pte` | variable | INT8 | CPU/NPU Arm |

No se dispone en la informacion proporcionada de resultados comparativos con otros modelos de clasificacion embebida (MobileNetV3, EfficientNet-Lite, etc.) sobre el mismo hardware; esos datos figuran como no disponibles.

## Limitaciones y advertencias

- La precision se midio sobre 5.000 imagenes del split de validacion de ImageNet-1k, no sobre las 50.000 completas; puede haber desviacion respecto al valor real.
- El rendimiento depende del dispositivo, la version de runtime, el soporte del backend, la configuracion de memoria y la carga del sistema; no se garantiza en todos los sistemas Arm.
- Solo clasifica las 1.000 clases de ImageNet-1k; no es un modelo generalista ni detecta objetos o segmenta.
- Riesgo de sesgo heredado del dataset ImageNet-1k y del modelo original de timm; no se documentan analisis de sesgo especificos.
- No se realizo reentrenamiento ni fine-tuning, por lo que se mantienen las limitaciones del modelo original.
- La licencia BSD-3-Clause permite uso comercial, pero se deben conservar los avisos de copyright y las condiciones de la licencia; el repositorio no sustituye la documentacion del modelo original.
- El formato `.pte` con delegado Ethos-U no es portable a GPUs ni a otros runtimes sin reconversion.
- Se recomienda reevaluar el modelo con datos propios antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Arm/wideresnet50-int8-ethos-u-executorch-alif-dk-e8
- Model card en Arm AI Portal: https://developer.arm.com/ai/models/hugging-face/Arm/wideresnet50-int8-ethos-u-executorch-alif-dk-e8/wide-resnet-50-int8-pte
- Arm AI Model Optimizer: https://developer.arm.com/dev-docs/ai-model-optimizer/
- Modelo original: https://huggingface.co/timm/wide_resnet50_2.tv_in1k
- Licencia BSD-3-Clause: https://opensource.org/license/bsd-3-clause
