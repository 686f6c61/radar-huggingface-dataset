# Arm/nota-googlenet-int8-ethos-u-executorch-alif-dk-e8

## Resumen

Este repositorio contiene una versión optimizada de GoogLeNet, la conocida CNN de clasificación de imágenes, preparada específicamente para ejecutarse en NPUs Arm Ethos-U. El trabajo lo publica Arm, con conversión y optimización realizada por Nota AI mediante la herramienta Arm AI Model Optimizer, partiendo del modelo original qualcomm/GoogLeNet. El resultado es un programa ExecuTorch en formato `.pte` con delegado Ethos-U, cuantizado en INT8 (pesos simétricos por canal y activaciones INT8) mediante quantización estática post-entrenamiento W8A8.

El modelo resuelve un problema muy concreto: llevar inferencia de clasificación de imágenes a microcontroladores y sistemas embebidos con NPU, donde el presupuesto de memoria y cómputo es extremadamente limitado. Frente al baseline, reduce la latencia p50 de 95,84 ms a 83,17 ms (1,15x) en el kit Alif Ensemble E8 (Cortex-M55 + Ethos-U85), mantiene el tamaño en 6,45 MB y un pico de memoria de 2,34 MB, y no solo conserva sino que mejora ligeramente la precisión Top-1 en ImageNet-1k (69,70% frente a 69,38%).

Es relevante ahora porque ejemplifica el flujo de despliegue de modelos en el borde con ExecuTorch y NPUs dedicadas, un patrón cada vez más habitual en visión embebida. No obstante, conviene subrayar que no es un modelo de lenguaje ni un transformer: es una CNN clásica de 224x224 pensada para benchmarking, prototipado y evaluación de integración, no para sustituir la documentación del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GoogLeNet (CNN con módulos Inception), exportada a ExecuTorch con delegado Ethos-U |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | INT8 estática post-entrenamiento (W8A8): pesos INT8 simétricos por canal, activaciones INT8; calibración con 1.000 muestras aleatorias (imagenet1k_calib_seed42_n1000) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ExecuTorch `.pte` con delegado Ethos-U (más `metadata.yaml` y registros de benchmarks) |

## Arquitectura y entrenamiento

La arquitectura subyacente es GoogLeNet, una red convolucional con módulos Inception diseñada originalmente para clasificación de imágenes en ImageNet. En este repositorio no se ha reentrenado ni ajustado el modelo original: la model card indica explícitamente que no hubo reentrenamiento ni fine-tuning durante la conversión. El proceso consistió en exportar el modelo PyTorch a ExecuTorch (`.pte`) con el delegado Ethos-U y aplicar quantización estática post-entrenamiento W8A8, calibrada sobre 1.000 muestras aleatorias del conjunto ImageNet-1k.

La innovación técnica aquí no está en la arquitectura, sino en el pipeline de despliegue: conversión a un formato de runtime para microcontroladores, delegación de operaciones a la NPU Ethos-U85 y validación tanto de precisión (ImageNet-1k, 5.000 muestras) como de rendimiento (200 ejecuciones medidas, batch size 1, entrada 224x224). El modelo se ejecuta con ExecuTorch 1.1.0 sobre un Cortex-M55 con NPU Ethos-U85.

## Capacidades

- Clasificación de imágenes en ImageNet-1k (1.000 clases) con entrada de 224x224 píxeles.
- Inferencia en sistemas embebidos con NPU Ethos-U, incluyendo microcontroladores Cortex-M.
- Ejecución mediante el runtime ExecuTorch con delegado Ethos-U.
- Cuantización INT8 lista para despliegue con bajo consumo de memoria (pico de 2,34 MB).
- Throughput medido de 12,02 imágenes por segundo en el hardware de referencia.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni funciones multimodales.
- No es un modelo de lenguaje: no genera texto ni soporta conversación.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo procesa entradas de 224x224 en un Cortex-M55 con Ethos-U85, adecuado para cámaras inteligentes o sensores con NPU de bajo consumo que necesitan etiquetar imágenes localmente sin conexión a la nube.
- Benchmarking de NPUs Ethos-U: sirve como referencia reproducible para medir latencia (83,17 ms p50) y throughput (12,02 fps) de una NPU embebida, útil para comparar configuraciones de memoria y versiones del runtime.
- Prototipado de pipelines de visión embebida: permite validar de extremo a extremo la cadena PyTorch → ExecuTorch → Ethos-U antes de invertir en un modelo propio, gracias a su formato `.pte` y a los registros de benchmarks incluidos.
- Evaluación de quantización post-entrenamiento: con 6,45 MB de tamaño y 2,34 MB de pico de memoria, es un caso práctico para estudiar el impacto de la quantización W8A8 en precisión (69,70% Top-1) y latencia.
- Integración en sistemas con restricciones severas de memoria: el reducido pico de memoria lo hace apto para dispositivos donde no cabe un modelo en punto flotante, como wearables o electrónica de consumo con NPU integrada.
- Docencia e investigación en despliegue de IA en el borde: al ser una CNN clásica con licencia permisiva BSD-3-Clause, resulta útil para ilustrar el flujo completo de optimización y despliegue en hardware embebido.
- Clasificación previa en pipelines de visión más complejos: puede actuar como etapa de filtrado o etiquetado rápido en un sistema mayor, siempre que la tarea se limite a las 1.000 clases de ImageNet.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en el kit Alif Ensemble E8 (Cortex-M55 + Ethos-U85) con ExecuTorch 1.1.0, batch size 1, entrada 224x224 y 200 ejecuciones:

| Metrica | Baseline | Optimizado | Mejora |
|---|---:|---:|---:|
| Latencia p50 extremo a extremo | 95,84 ms | 83,17 ms | 1,15x |
| Throughput | no disponible | 12,02 fps | no disponible |
| Pico de memoria | 2,34 MB | 2,34 MB | 1,00x |
| Tamano del modelo | 6,45 MB | 6,45 MB | 1,00x |

Precisión en ImageNet-1k (split val, 5.000 muestras, runtime ExecuTorch):

| Metrica | Baseline | Optimizado | Cambio |
|---|---:|---:|---:|
| Top-1 accuracy | 69,38% | 69,70% | +0,32 pp |
| Top-5 accuracy | no disponible | 89,66% | no disponible |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para memoria de sistema embebido. Pico de memoria medido de 2,34 MB.
- Tamaño en disco del artefacto: 6,45 MB (archivo `.pte`).
- Hardware de referencia: kit de desarrollo Alif Ensemble E8 con CPU Cortex-M55 y NPU Ethos-U85.
- GPU: no aplica; no está diseñado para GPU de escritorio ni para aceleradores de centro de datos.
- No cabe ni está pensado para GPUs de consumo (RTX 4090, etc.); su objetivo son microcontroladores y NPUs embebidas.
- Despliegue: runtime ExecuTorch 1.1.0 con delegado Ethos-U. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 83,17 ms p50 y 12,02 fps en la configuración de referencia; el rendimiento depende del dispositivo, la versión del runtime, el soporte del backend, la configuración de memoria y la carga del sistema.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. Como referencia cualitativa, el propio baseline incluido en la model card (el modelo sin optimizar) muestra la ganancia de la conversión:

| Modelo | Formato | Precision | Latencia p50 | Top-1 | Licencia |
|---|---|---|---:|---:|---|
| GoogLeNet INT8 Ethos-U (este) | ExecuTorch `.pte` | INT8 W8A8 | 83,17 ms | 69,70% | BSD-3-Clause |
| GoogLeNet baseline | no disponible | no disponible | 95,84 ms | 69,38% | BSD-3-Clause |
| Otras alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento depende del dispositivo objetivo, la versión del runtime, el soporte del backend, la configuración de memoria y la carga del sistema; los resultados no garantizan el mismo comportamiento en todos los sistemas Arm.
- La precisión se midió sobre un subconjunto de 5.000 imágenes del conjunto de validación de ImageNet-1k, no sobre las 50.000 completas; puede no representar el rendimiento en el conjunto completo.
- No hubo reentrenamiento ni fine-tuning: la conversión no pretendía cambiar el comportamiento ni el uso previsto del modelo original.
- El repositorio no sustituye la documentación del modelo original; la información sobre entrenamiento, datos y limitaciones debe consultarse en qualcomm/GoogLeNet.
- La información del modelo original no ha sido verificada de forma independiente por Arm, según indica la propia model card.
- Se recomienda reevaluar el modelo con datos propios antes de usarlo en producción.
- Licencia BSD-3-Clause: permisiva para uso comercial, pero sujeta a los términos y restricciones de las licencias aplicables al modelo original y a los repositorios correspondientes; la publicación del modelo optimizado no concede derechos adicionales más allá de lo indicado.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y su ámbito se limita a clasificación de imágenes en 1.000 clases.
- No se dispone de información sobre sesgos del modelo original en esta ficha; deben consultarse en la documentación de qualcomm/GoogLeNet.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Arm/nota-googlenet-int8-ethos-u-executorch-alif-dk-e8
- Model card en Arm AI Portal: https://developer.arm.com/ai/models/hugging-face/Arm/nota-googlenet-int8-ethos-u-executorch-alif-dk-e8/googlenet-int8-pte
- Arm AI Model Optimizer: https://developer.arm.com/dev-docs/ai-model-optimizer/
- Modelo original qualcomm/GoogLeNet: https://huggingface.co/qualcomm/GoogLeNet
- Licencia BSD-3-Clause: https://opensource.org/license/bsd-3-clause
