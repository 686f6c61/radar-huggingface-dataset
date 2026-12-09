# Arm/pidnet-s-int8-xnnpack-executorch-raspberrypi5

## Resumen

PIDNet-S INT8 para ExecuTorch es una versión optimizada del modelo de segmentación semántica PIDNet small, desarrollada por Arm para su despliegue en sistemas Linux de borde basados en arquitecturas Arm. El modelo original fue creado por Jiacong Xu, Zixiang Xiong y Shankar P. Bhattacharyya, y está pensado para la segmentación de escenas urbanas, evaluado sobre el conjunto de datos Cityscapes. Esta variante cuantiza los pesos a INT8 mediante cuantización estática post-entrenamiento y los exporta al formato ExecuTorch (.pte), con el objetivo de reducir latencia, tamaño y consumo de memoria en dispositivos de bajas prestaciones.

La relevancia de esta ficha radica en que demuestra un flujo completo de optimización hardware-aware para el borde: conversión a ExecuTorch, cuantización INT8 con calibración sobre 64 muestras de Cityscapes, y uso del delegado XNNPACK con KleidiAI sobre CPU. En el dispositivo de referencia, una Raspberry Pi 5 con Cortex-A76 a 2,4 GHz, el modelo alcanza una latencia p50 de 956,286 ms y 1,05 FPS, lo que supone una mejora de 3,48x frente a la línea base FP32, con una pérdida de precisión de solo 0,16 puntos porcentuales en mIoU.

El modelo está pensado para tareas de percepción en robótica ligera, vehículos autónomos de bajo coste, sistemas de vigilancia o análisis de imágenes en el borde, donde no se dispone de aceleradores dedicados y el consumo energético es crítico. Su licencia MIT facilita la integración comercial, aunque la precisión y el rendimiento deben revalidarse sobre datos propios antes de un uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PIDNet small (red de segmentación semántica con ramas de detalle, contexto y borde) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 2048x1024) |
| Tipos de cuantizacion | INT8 estática post-entrenamiento (PTQ): pesos simétricos por canal, activaciones afines por tensor |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch (.pte) |

## Arquitectura y entrenamiento

PIDNet es una arquitectura de segmentación semántica en tiempo real que combina tres ramas especializadas: una rama de detalle de alta resolución, una rama de contexto de baja resolución y una rama de borde que guía la fusión entre ambas. La variante small (PIDNet-S) reduce la profundidad y el número de canales respecto a las variantes medianas y grandes, lo que la hace adecuada para dispositivos con recursos limitados. El modelo original fue entrenado sobre Cityscapes, un conjunto de imágenes urbanas con 19 clases semánticas, y esta versión de Arm no reentrena el modelo, sino que lo convierte y cuantiza.

El proceso de optimización aplicado por Arm incluye la conversión a ExecuTorch, la cuantización INT8 estática con calibración sobre 64 muestras seleccionadas aleatoriamente de Cityscapes, la selección del delegado XNNPACK con KleidiAI sobre CPU y la validación de precisión y rendimiento en la plataforma de referencia. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre el uso de técnicas de RLHF o DPO, ya que no aplican a un modelo de segmentación visual. La innovación principal reside en el flujo de cuantización y exportación que permite ejecutar el modelo en una Raspberry Pi 5 con un solo hilo y un consumo de memoria pico de 290,23 MB.

## Capacidades

- Segmentación semántica de escenas urbanas con 19 clases (carretera, acera, edificio, vegetación, cielo, persona, vehículo, etc.).
- Inferencia en tiempo casi real en dispositivos de borde: 1,05 FPS en Raspberry Pi 5 con un solo hilo.
- Ejecución en CPU sin acelerador dedicado, mediante el delegado XNNPACK y las optimizaciones KleidiAI para Arm.
- Modelo cuantizado a INT8 con pérdida mínima de precisión (0,16 pp de mIoU frente al baseline FP32).
- Formato ExecuTorch (.pte) listo para despliegue en sistemas Linux de borde.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni generación de texto.

## Casos de uso

- Percepción en robótica ligera: el modelo puede segmentar el entorno urbano en tiempo real desde una cámara montada en un robot o dron de bajo coste, aprovechando su latencia inferior a un segundo y su bajo consumo de memoria en una Raspberry Pi 5.
- Vehículos autónomos de bajo coste: integración en plataformas de conducción asistida basadas en Arm para identificar carreteras, peatones y obstáculos, con la ventaja de que el modelo cabe en 7,5 MB y no requiere GPU.
- Vigilancia y análisis de vídeo en el borde: procesamiento local de flujos de cámara en dispositivos IoT para detectar personas, vehículos o zonas de riesgo sin enviar datos a la nube, reduciendo latencia y preservando la privacidad.
- Agricultura de precisión: segmentación de terrenos, cultivos y obstáculos en vehículos agrícolas autónomos que operan con hardware embebido basado en Arm.
- Sistemas de asistencia a la conducción en entornos industriales: identificación de rutas y obstáculos en almacenes o puertos con vehículos de guiado automático (AGV) que emplean placas de bajo consumo.
- Prototipado e investigación en segmentación semántica: el modelo sirve como referencia reproducible para evaluar técnicas de cuantización y despliegue en ExecuTorch, gracias a los scripts de ejemplo y los registros de benchmark incluidos en el repositorio.
- Análisis de imágenes aéreas o satelitales de baja altitud: segmentación de carreteras y edificios en dispositivos de borde para aplicaciones de cartografía rápida, siempre que se revalide la precisión sobre el dominio específico.

## Benchmarks y rendimiento

Los datos de rendimiento y precisión proporcionados por Arm se midieron en una Raspberry Pi 5 (Cortex-A76, 4 núcleos a 2,4 GHz, 8 GB de RAM, Raspberry Pi OS 64-bit basado en Debian 13 "Trixie"), con ExecuTorch 1.1.0, delegado XNNPACK + KleidiAI, 1 hilo, batch size 1, entrada 2048x1024 y precisión INT8.

| Metrica | Baseline FP32 | Arm optimizado | Mejora |
|---|---:|---:|---:|
| Tamano del modelo (MB) | 29,173 | 7,536 | 3,87x menor |
| Latencia p50 (ms) | 3324,178 | 956,286 | 3,48x más rápida |
| Latencia p90 (ms) | 3331,712 | 961,969 | 3,46x más rápida |
| Latencia p99 (ms) | 3336,645 | 965,431 | 3,46x más rápida |
| Frames por segundo | 0,3 | 1,05 | 3,50x |
| Tiempo de carga (ms) | 47,83 | 18,039 | 2,65x más rápido |
| Tiempo hasta primera inferencia (ms) | 3515,942 | 1032,721 | 3,40x más rápido |
| Memoria pico (MB) | 545,95 | 290,23 | 1,88x menos |
| Memoria media (MB) | 545,42 | 289,67 | 1,88x menos |

| Metrica de precision | Baseline | Arm optimizado | Cambio |
|---|---:|---:|---:|
| Mean IoU (%) en Cityscapes val (500 muestras) | 78,76 | 78,6 | -0,16 pp |

No se han publicado resultados comparativos con otros modelos de segmentación en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo se ejecuta en CPU; la memoria pico medida es de 290,23 MB en Raspberry Pi 5.
- GPU recomendadas: no requiere GPU; está diseñado para CPU Arm. Puede ejecutarse en cualquier CPU Arm con soporte para XNNPACK y KleidiAI.
- Cabe en GPU de consumo: no aplica, pero cabe holgadamente en la memoria de cualquier dispositivo de borde con al menos 512 MB libres.
- Opciones de despliegue: ExecuTorch 1.1.0 con delegado XNNPACK + KleidiAI; el repositorio incluye un ejemplo de inferencia en Python (`example.py`) con dependencias gestionadas mediante `uv`.
- Latencia y throughput estimados: p50 de 956,286 ms, p90 de 961,969 ms, p99 de 965,431 ms y 1,05 FPS en Raspberry Pi 5 con 1 hilo; el rendimiento puede variar en otras plataformas Arm.
- Plataformas de referencia validadas: Raspberry Pi 5 con Raspberry Pi OS 64-bit basado en Debian 13 "Trixie"; no se han validado otras plataformas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mIoU (Cityscapes) | Licencia | Formato |
|---|---|---|---|---|---|
| PIDNet-S INT8 (Arm, este modelo) | no disponible | 2048x1024 | 78,6% | MIT | ExecuTorch (.pte) |
| PIDNet-S original (FP32) | no disponible | 2048x1024 | 78,76% | MIT | PyTorch |
| Otros modelos de segmentación en tiempo real (p. ej., DDRNet, BiSeNet) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos de segmentación en la información proporcionada. La comparación más directa es con el PIDNet-S original en FP32, del que se diferencia por la cuantización INT8 y el formato ExecuTorch, con una pérdida de 0,16 pp de mIoU y una mejora de 3,48x en latencia.

## Limitaciones y advertencias

- La cuantización INT8 introduce una pérdida de precisión de 0,16 pp en mIoU sobre Cityscapes; en dominios distintos al urbano la degradación podría ser mayor y requiere revalidación.
- El modelo está entrenado y evaluado exclusivamente sobre Cityscapes; su rendimiento en otros conjuntos de datos o condiciones de iluminación no está garantizado.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, por lo que no debe emplearse en tareas de lenguaje.
- El rendimiento medido corresponde a una Raspberry Pi 5 con un solo hilo; en otras plataformas Arm los tiempos pueden diferir significativamente.
- La licencia MIT permite uso comercial, pero el autor recomienda reevaluar el modelo sobre datos propios antes de desplegarlo en producción.
- No se dispone de información sobre sesgos del modelo original ni sobre su comportamiento en escenas no urbanas.
- El repositorio tiene un tamaño de 0,0 GB y solo 128 descargas, lo que sugiere que se trata de un artefacto reciente y con poca validación comunitaria.
- El modelo no incluye información sobre idiomas soportados porque no procesa lenguaje natural.

## Enlaces

- [Hugging Face: Arm/pidnet-s-int8-xnnpack-executorch-raspberrypi5](https://huggingface.co/Arm/pidnet-s-int8-xnnpack-executorch-raspberrypi5)
- [Model card en Arm AI Portal](https://developer.arm.com/ai/models/hugging-face/Arm/pidnet-s-int8-xnnpack-executorch-raspberrypi5/pidnet-s-int8-pte)
- [Repositorio original de PIDNet](https://github.com/XuJiacong/PIDNet)
- [Licencia MIT](https://opensource.org/license/mit)
