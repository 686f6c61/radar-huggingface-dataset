# Arm/rtdetr-l-onnx-raspberry

## Resumen

rtdetr-l-onnx-raspberry es una versión cuantizada y optimizada para Arm del detector de objetos RT-DETR-L, publicada por Arm en Hugging Face. RT-DETR-L es un detector end-to-end en tiempo real que combina un backbone convolucional con un encoder-decoder transformer y predice un conjunto fijo de 300 queries de objeto sin necesidad de supresión de no máximos (NMS). El modelo original lo desarrolla Ultralytics y se distribuye bajo licencia AGPL-3.0.

El repositorio contiene un único artefacto ONNX (`.onnx`) pensado para ejecutarse con ONNX Runtime sobre sistemas Edge Linux con CPU Arm. La cuantización no es uniforme: el backbone y el neck convolucionales usan convoluciones INT8 estáticas por canal, las matmuls del transformer usan INT8 dinámico y los heads de predicción, los componentes de muestreo de atención deformable y la primera convolución del stem se mantienen en FP32.

Su relevancia práctica está en que reduce el tamaño del modelo de 125,8 MB a 38,4 MB (3,28x) y la latencia p50 de 1782 ms a 673 ms (2,65x) en una Raspberry Pi 5 con Cortex-A76, con una pérdida de precisión de solo 0,17 puntos de mAP@0.5:0.95 sobre COCO 2017 val. Es, por tanto, una opción realista para detección de objetos en dispositivos de borde sin acelerador dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR-L: backbone convolucional + encoder-decoder transformer, 300 object queries, end-to-end sin NMS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | PTQ híbrida: INT8 estático por canal simétrico en convoluciones de backbone y neck; INT8 dinámico en matmuls del transformer; 9 componentes en FP32 |
| Idiomas soportados | no disponible (no aplica; tarea de detección de objetos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`.onnx`), archivo `rtdetr-l_onnx_optimized.onnx` |

## Arquitectura y entrenamiento

RT-DETR-L es un detector transformer end-to-end. Un backbone convolucional extrae características multiescala, un neck las fusiona y un encoder-decoder transformer con atención deformable procesa las features para producir un conjunto fijo de 300 predicciones de objeto directamente, eliminando el post-procesado NMS típico de los detectores tipo YOLO. El modelo original fue entrenado por Ultralytics sobre COCO; esta versión no reentrena, sino que aplica cuantización post-entrenamiento (PTQ) sobre el modelo exportado a ONNX.

La innovación técnica de esta release es la estrategia de cuantización selectiva por región: se calibran las convoluciones estáticas con 64 imágenes aleatorias de COCO 2017, se dejan en FP32 las partes sensibles a la precisión (heads de predicción, muestreo de atención deformable y la primera convolución del stem) y se usa cuantización dinámica para las matmuls del transformer. El runtime emplea el execution provider CPU de ONNX Runtime 1.27.0 con las librerías MLAS y KleidiAI, orientadas a kernels optimizados para Arm. No se documenta en la información disponible ningún proceso de RLHF, DPO ni ajuste fino adicional.

## Capacidades

- Detección de objetos en imágenes: salida de cajas delimitadoras y clases sobre las 80 categorías de COCO.
- Inferencia end-to-end sin NMS: predicción directa de 300 queries, lo que simplifica el pipeline de post-procesado.
- Ejecución en CPU Arm de borde: optimizada para Cortex-A76 y arquitecturas arm64 similares mediante KleidiAI y MLAS.
- Inferencia por lotes de tamaño 1: la configuración de referencia y los benchmarks publicados corresponden a batch size 1.
- Integración con ONNX Runtime: el modelo se carga con el execution provider CPU estándar, sin necesidad de aceleradores propietarios.
- Ejemplo de inferencia incluido: `example.py` con contrato de entrada/salida documentado en `config.yaml`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de detección.

## Casos de uso

- Vigilancia y videovigilancia en el borde: desplegar el modelo en una Raspberry Pi 5 junto a una cámara IP para detectar personas y vehículos localmente, sin enviar vídeo a la nube, aprovechando los 1,48 FPS y los 390 MB de pico de memoria.
- Automatización industrial y control de calidad: inspección de piezas en líneas de producción con cámaras conectadas a gateways Arm, usando la detección de clases COCO como base y reentrenando sobre el dominio específico si es necesario.
- Robótica móvil de bajo coste: percepción de obstáculos y objetos en robots con CPU Arm, donde el tamaño de 38,4 MB permite incluirlo en imágenes de sistema embebido sin penalizar el almacenamiento.
- Análisis de imágenes en dispositivos IoT con conectividad limitada: procesamiento local de capturas en sensores remotos o agrícolas, enviando solo metadatos de detección en lugar de imágenes completas.
- Prototipado rápido de pipelines de visión: usar el ejemplo incluido y ONNX Runtime para validar una arquitectura de detección end-to-end antes de invertir en hardware acelerado.
- Puerta de entrada a despliegues híbridos borde-nube: ejecutar la detección primaria en el dispositivo Arm y escalar a un modelo mayor en servidor solo para los frames que requieran análisis fino.
- Educación y evaluación de técnicas de cuantización: el repositorio incluye registros de benchmark FP32 e INT8 en `benchmarks/`, útil para estudiar el impacto de la PTQ híbrida en un detector transformer.

## Benchmarks y rendimiento

Resultados medidos en Raspberry Pi 5 (Cortex-A76, 4 núcleos, arm64, Linux), ONNX Runtime 1.27.0, batch size 1, 5000 ejecuciones:

| Metrica | Baseline FP32 | Arm optimizado | Mejora |
|---|---:|---:|---:|
| Tamano del modelo (MB) | 125,845 | 38,422 | 3,28x menor |
| Latencia p50 (ms) | 1782,475 | 673,121 | 2,65x mas rapido |
| Latencia p90 (ms) | 1805,594 | 692,716 | 2,61x mas rapido |
| Latencia p99 (ms) | 1811,622 | 702,155 | 2,58x mas rapido |
| Frames por segundo | 0,56 | 1,48 | 2,64x |
| Memoria pico (MB) | 540,14 | 390,45 | 1,38x menos |
| Memoria media (MB) | 447,11 | 294,78 | 1,52x menos |

Precisión sobre COCO 2017 val2017 (5000 muestras):

| Metrica | Baseline | Arm optimizado | Cambio |
|---|---:|---:|---:|
| mAP@0.5:0.95 (%) | 50,92 | 50,75 | -0,17 pp |
| mAP@0.5 (%) | 69,63 | 69,44 | -0,19 pp |
| mAP@0.75 (%) | 54,76 | 54,53 | -0,23 pp |

No se han publicado en la información disponible comparaciones con otros modelos en la misma tabla de benchmarks.

## Requisitos de hardware

- Memoria: pico de 390,45 MB y media de 294,78 MB en la configuración de referencia; el archivo ONNX ocupa 38,4 MB.
- Dispositivo de referencia validado: Raspberry Pi 5 con Cortex-A76 de 4 núcleos, arm64, Linux.
- GPU: no se documenta uso de GPU; el modelo está pensado para CPU Arm con el execution provider CPU de ONNX Runtime.
- Cabe en hardware de consumo de bajo coste: la Raspberry Pi 5 es el objetivo declarado y validado.
- Despliegue: ONNX Runtime 1.27.0 con MLAS y KleidiAI; las dependencias del ejemplo están fijadas en `pyproject.toml` y `uv.lock`.
- Latencia y throughput: p50 de 673 ms, p90 de 692 ms, p99 de 702 ms y 1,48 FPS en el dispositivo de referencia; no se garantiza rendimiento idéntico en otros sistemas Arm.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de detección.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas directas con otros detectores (por ejemplo, variantes de YOLO u otros RT-DETR) bajo las mismas condiciones de evaluación. Los únicos datos comparativos son los del propio baseline FP32 frente a la versión optimizada, recogidos en la sección de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rtdetr-l-onnx-raspberry | no disponible | no aplica | 50,75 mAP@0.5:0.95; 1,48 FPS en RPi 5 | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el código fuente bajo los términos de la AGPL; conviene revisarlo con asesoría legal antes de producción.
- Pérdida de precisión por cuantización: entre 0,17 y 0,23 puntos de mAP respecto al baseline FP32; Arm recomienda reevaluar sobre datos propios antes de desplegar.
- Rendimiento no garantizado: los resultados corresponden a una Raspberry Pi 5 concreta; otras plataformas Arm pueden mostrar latencias y consumo de memoria distintos.
- Orientado a batch size 1: no se documenta comportamiento con lotes mayores ni throughput agregado.
- Solo 80 clases de COCO: no detecta categorías fuera del dataset original sin reentrenamiento.
- Modelo puramente visual: no procesa texto, no razona y no soporta tool calling ni agentes; no debe confundirse con un modelo de lenguaje.
- Sin datos de sesgos: no se documenta análisis de sesgo demográfico o de dominio para el detector.
- Riesgo de falsos positivos y negativos inherente a la detección de objetos, especialmente en condiciones de iluminación adversas u oclusiones.
- No se especifican scripts de conversión ni configuración de calibración detallada en la información disponible, lo que dificulta reproducir el proceso de optimización paso a paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arm/rtdetr-l-onnx-raspberry
- Model card en Arm AI Portal: https://developer.arm.com/ai/models/hugging-face/Arm/rtdetr-l-onnx-raspberry/rtdetr-l-int8-onnx
- Documentación del modelo original (Ultralytics RT-DETR): https://docs.ultralytics.com/models/rtdetr
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.en.html
