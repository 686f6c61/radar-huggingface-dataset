# Arm/yolov7-seg-int8-xnnpack-executorch

## Resumen

yolov7-seg-int8-xnnpack-executorch es una versión optimizada para Arm del modelo de segmentación de instancias yolov7-seg, desarrollada por Arm y publicada en Hugging Face. El modelo original fue creado por Chien-Yao Wang, Alexey Bochkovskiy y Hong-Yuan Mark Liao dentro del proyecto YOLOv7, y esta variante lo cuantiza a INT8 mediante PTQ estático y lo exporta al formato ExecuTorch (.pte) para su despliegue en sistemas Linux de borde con CPU Arm.

La relevancia de esta ficha reside en que demuestra un flujo completo de optimización hardware-aware: conversión vía torch.export, captura y preparación PT2E, bajada a XNNPACK con KleidiAI y validación de precisión y latencia sobre una Raspberry Pi 5 con Cortex-A76. El resultado es un modelo 3,59 veces más pequeño y 2,68 veces más rápido que la referencia FP32, con una pérdida de precisión en segmentación inferior a 0,3 puntos porcentuales en mAP@0.5 sobre COCO 2017.

No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una red convolucional de detección y segmentación de instancias con entrada fija de 640x640 y salida de máscaras y cajas. Su interés para desarrolladores e investigadores es práctico: permite ejecutar segmentación de instancias en tiempo casi interactivo en hardware de bajo consumo sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv7-seg (red convolucional de detección y segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 640x640) |
| Tipos de cuantizacion | INT8 estático (PTQ): pesos simétricos por canal, activaciones simétricas por tensor; cabeza de segmentación en FP32 salvo `proto.cv2`; primera convolución en FP32 |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | GPL-3.0 |
| Formato de pesos | ExecuTorch (.pte) |

## Arquitectura y entrenamiento

El modelo base es yolov7-seg, una arquitectura convolucional de la familia YOLOv7 orientada a segmentación de instancias, que produce simultáneamente cajas delimitadoras, clases y máscaras por instancia. Esta variante no reentrena el modelo: parte de los pesos originales y aplica un proceso de conversión y cuantización. La conversión se realiza con torch.export, seguida de captura, preparación y conversión PT2E y bajada a XNNPACK. La cuantización es PTQ estático con calibración sobre 2.000 imágenes de COCO 2017, con pesos simétricos por canal y activaciones simétricas por tensor. Se mantienen en FP32 la primera convolución y la mayor parte de la cabeza de segmentación, excepto `proto.cv2`, para preservar la calidad de las máscaras.

El runtime objetivo es ExecuTorch 1.1.0 con backend CPU y delegado XNNPACK más KleidiAI, ejecutando en un solo hilo. La entrada es de 640x640 y el lote es de tamaño 1. No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento original ni sobre si hubo RLHF o DPO, ya que no aplica a este tipo de modelo. La innovación técnica destacable es el flujo de optimización hardware-aware de Arm, que combina cuantización selectiva y kernels acelerados para CPU Arm.

## Capacidades

- Segmentación de instancias: genera máscaras por objeto además de cajas y clases sobre imágenes de entrada de 640x640.
- Detección de objetos: produce cajas delimitadoras y etiquetas de clase para cada instancia detectada.
- Inferencia en CPU Arm: diseñado para ejecutarse en sistemas Linux de borde sin GPU, con backend XNNPACK y KleidiAI.
- Baja huella de memoria: pico de 277,69 MB y tamaño de modelo de 40,84 MB en INT8.
- Ejecución de un solo hilo: los resultados de referencia se midieron con 1 hilo en Cortex-A76.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step; no es un modelo generativo.
- No dispone de capacidades multilingües ni de modo thinking, visión general o audio más allá de la segmentación de imágenes.

## Casos de uso

- Vigilancia y conteo de objetos en dispositivos de borde: el modelo puede ejecutarse en una Raspberry Pi 5 para segmentar personas u objetos en flujos de vídeo, con 0,53 FPS en la configuración de referencia, adecuado para análisis por muestreo en lugar de tiempo real estricto.
- Automatización industrial con visión embebida: inspección de piezas o detección de defectos en líneas de producción donde no hay GPU disponible y se requiere un modelo pequeño de 40,84 MB que quepa en memoria limitada.
- Robótica móvil de bajo consumo: segmentación de obstáculos y objetos en robots con CPU Arm, aprovechando el pico de memoria de 277,69 MB para integrarse en sistemas con 8 GB de RAM compartida.
- Análisis de imágenes médicas o agrícolas en campo: procesamiento local de imágenes en dispositivos desconectados, donde la licencia GPL-3.0 debe revisarse antes de distribuir el producto.
- Prototipado rápido en Linux de borde: uso del ejemplo `example.py` y del contrato `config.yaml` para validar pipelines de segmentación antes de portar a hardware final.
- Educación e investigación en optimización de modelos: caso de estudio reproducible de PTQ estático, PT2E y XNNPACK para comparar latencia y precisión frente al baseline FP32 en COCO 2017.

## Benchmarks y rendimiento

Resultados medidos en Raspberry Pi 5 (Cortex-A76, 4 núcleos a 2,4 GHz, 8 GB de RAM, Raspberry Pi OS 64 bits basado en Debian 13, ExecuTorch 1.1.0, CPU a 1 hilo, INT8, lote 1, entrada 640x640, 100 ejecuciones con 10 de calentamiento).

| Metrica | Baseline FP32 | Arm optimizado | Mejora |
|---|---:|---:|---:|
| Tamano del modelo (MB) | 146,492 | 40,836 | 3,59x menor |
| Latencia p50 (ms) | 5046,218 | 1880,522 | 2,68x mas rapido |
| Latencia p90 (ms) | 5051,159 | 1883,469 | 2,68x mas rapido |
| Tiempo de carga (ms) | 300,261 | 91,748 | 3,27x mas rapido |
| Tiempo hasta primera inferencia (ms) | 5870,043 | 1944,384 | 3,02x mas rapido |
| Memoria pico (MB) | 520,83 | 277,69 | 1,88x menos |
| Memoria media (MB) | 519,98 | 276,53 | 1,88x menos |
| FPS | 0,20 | 0,53 | 2,65x |

Precisión sobre COCO 2017 val2017 (5.000 muestras, ExecuTorch 1.1.0 con XNNPACK y KleidiAI):

| Metrica | Baseline | Arm optimizado | Cambio |
|---|---:|---:|---:|
| Segm mAP@0.5 (%) | 63,83 | 63,55 | -0,28 pp |
| Segm mAP@0.75 (%) | 42,35 | 42,40 | +0,05 pp |
| Segm mAP@0.5:0.95 (%) | 40,17 | 40,09 | -0,08 pp |

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. Memoria pico medida de 277,69 MB y memoria media de 276,53 MB.
- GPU recomendadas: no aplica; el objetivo es CPU Arm. No se han publicado resultados para GPU.
- CPU de referencia: Cortex-A76 de 4 núcleos a 2,4 GHz en Raspberry Pi 5 con 8 GB de RAM.
- ¿Cabe en hardware de consumo? Sí, en placas SBC con CPU Arm como Raspberry Pi 5; no se han publicado pruebas en otras placas.
- Opciones de despliegue: ExecuTorch 1.1.0 con backend CPU y delegado XNNPACK más KleidiAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: p50 de 1880,522 ms y p90 de 1883,469 ms por imagen a 640x640; 0,53 FPS en un solo hilo. El tiempo de carga es de 91,748 ms y el tiempo hasta la primera inferencia de 1944,384 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolov7-seg-int8-xnnpack-executorch (esta ficha) | no disponible | Imagen 640x640 | Segm mAP@0.5:0.95 40,09 %; p50 1880,522 ms en Raspberry Pi 5 | GPL-3.0 | Hugging Face, formato .pte |
| yolov7-seg original (FP32) | no disponible | Imagen 640x640 | Segm mAP@0.5:0.95 40,17 %; p50 5046,218 ms en la misma plataforma | GPL-3.0 | GitHub del proyecto YOLOv7 |
| Otras variantes de segmentación de la familia YOLO | no disponible | Imagen variable | no disponible | variable según versión | no disponible |

No se dispone de datos de benchmarks de otras alternativas de segmentación de instancias en la información proporcionada, por lo que la comparativa se limita al baseline FP32 del mismo modelo.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial y la distribución de productos derivados pueden exigir la liberación del código fuente; es imprescindible revisar las implicaciones antes de integrarlo en productos propietarios.
- Precisión limitada: la segmentación de instancias alcanza 40,09 % de mAP@0.5:0.95 en COCO 2017, insuficiente para aplicaciones que requieran máscaras de alta fidelidad.
- Rendimiento bajo en la plataforma de referencia: 0,53 FPS en Raspberry Pi 5 con un solo hilo; no es apto para vídeo en tiempo real a 30 FPS sin optimizaciones adicionales o hardware superior.
- Entrada fija de 640x640 y lote de tamaño 1: no se documenta soporte para resoluciones variables ni procesamiento por lotes.
- Riesgo de alucinación y sesgos: como modelo de visión, puede producir detecciones falsas o máscaras imprecisas en clases poco representadas de COCO; no se han publicado análisis de sesgo específicos.
- Validación limitada a una plataforma: los resultados se midieron en Raspberry Pi 5 con ExecuTorch 1.1.0; no se garantiza el mismo rendimiento en otros sistemas Arm.
- Idiomas: no aplica, pero la ausencia de metadatos de idioma impide evaluar su comportamiento en dominios visuales específicos por región.
- Se recomienda reevaluar el modelo con datos propios antes de usarlo en producción, tal como indica la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arm/yolov7-seg-int8-xnnpack-executorch
- Model card en Arm AI Portal: https://developer.arm.com/ai/models/hugging-face/Arm/yolov7-seg-int8-xnnpack-executorch/yolov7-seg-int8-v2-pte
- Repositorio original de YOLOv7: https://github.com/WongKinYiu/yolov7
- Licencia GPL-3.0: https://www.gnu.org/licenses/gpl-3.0.html
