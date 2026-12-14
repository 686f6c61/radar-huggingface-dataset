# itsdhruvsetty/spde-gmrf-lane-perception

## Resumen

SPDE-GMRF lane perception es un artefacto de inferencia dividida (split inference) para el seguimiento de posición de carril en conducción autónoma, publicado por el usuario itsdhruvsetty. No es un modelo de lenguaje ni una red neuronal profunda convencional: combina la estimación de un campo espacial mediante factorización de precisión dispersa (SPDE) sobre GMRF (Gaussian Markov Random Field) ejecutada en GPU con cuSPARSE y cuDSS, junto con un clasificador int8 que se ejecuta en un microcontrolador Arm Cortex-M4F mediante CMSIS-NN.

El problema que aborda es la separación de cargas de trabajo entre un host con GPU y un dispositivo embebido de bajos recursos: el host realiza el trabajo pesado de estimación del campo espacial y envía al dispositivo una corrección int16 por sitio, mientras el dispositivo ejecuta una pequeña recursión (un filtro forward int8) que etiqueta cada muestra de posición de carril como calm, alert, stressed o panic. El clasificador int8 requiere 40 multiplicaciones-acumulaciones y 1.802 bytes de flash.

Es relevante por su enfoque en eficiencia extrema en el borde y por la validación cuantitativa que acompaña al artefacto, aunque todos los datos son simulados. No se trata de un modelo generativo ni de propósito general: es un componente de percepción para un pipeline concreto de detección de carril.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inferencia dividida: campo espacial SPDE-GMRF en GPU (cuSPARSE, cuDSS) + filtro forward int8 en Cortex-M4F (CMSIS-NN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa muestras secuenciales de posición de carril) |
| Tipos de cuantizacion | int8 (clasificador en dispositivo); int16 (correcciones enviadas al dispositivo); float (referencia en host) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (código fuente y artefactos de despliegue; no se especifican safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura se divide en dos etapas. En el host, la factorización de precisión dispersa (SPDE) sobre un campo gaussiano de Markov (GMRF) estima el campo espacial que modela cómo cada tramo de la ruta desplaza la posición de carril; esta etapa se ejecuta en GPU con cuSPARSE y cuDSS. El host envía al dispositivo una corrección int16 por sitio. En el dispositivo, un filtro forward int8 clasifica cada muestra de posición de carril en una de cuatro categorías (calm, alert, stressed, panic) con 40 multiplicaciones-acumulaciones y 1.802 bytes de flash.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO; el artefacto no es un modelo de lenguaje y la model card no describe un proceso de entrenamiento supervisado convencional. La innovación técnica destacable es la división de la carga de trabajo entre host y dispositivo, con una recursión mínima en el borde, y la validación de que el filtro int8 y el de referencia float coinciden en el 99,66% de las muestras. Todos los datos empleados en los estudios son simulados.

## Capacidades

- Clasificación de muestras de posición de carril en cuatro modos de comportamiento: calm, alert, stressed y panic.
- Filtro forward int8 en Arm Cortex-M4F con 40 multiplicaciones-acumulaciones y 1.802 bytes de flash.
- Estimación de campo espacial SPDE-GMRF en GPU mediante cuSPARSE y cuDSS.
- Envío de correcciones int16 por sitio desde el host al dispositivo.
- Detección de episodios de pánico: 151 de 157 episodios simulados detectados, con una tasa de falsos positivos del 0,64%.
- Recuperación de parámetros del campo: mediana de kappa_hat/kappa_true de 0,983 y de tau_hat/tau_true de 1,013 en 40 campos simulados.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Percepción de carril en vehículos con hardware embebido limitado: el clasificador int8 en Cortex-M4F permite ejecutar el seguimiento de posición de carril en el propio vehículo, delegando la estimación del campo espacial a un host con GPU cuando hay conectividad.
- Sistemas de alerta de fatiga o estrés del conductor: la clasificación en calm, alert, stressed y panic permite disparar avisos o ajustar la asistencia de conducción según el modo detectado.
- Detección temprana de pérdida de control: la capacidad de detectar 151 de 157 episodios de pánico simulados con 0,28 muestras de retardo medio permite activar protocolos de seguridad con antelación.
- Prototipado de conducción autónoma en simulación: los configs `noise_detection` y `recovery` del dataset permiten reproducir los estudios de robustez al ruido y recuperación de parámetros.
- Despliegue en microcontroladores de bajo consumo: con 1.802 bytes de flash y 40 MACs por muestra, encaja en dispositivos Cortex-M4F con recursos muy restringidos.
- Investigación en inferencia dividida host-dispositivo: sirve como referencia para arquitecturas que separan el cómputo pesado en GPU del cómputo ligero en el borde.
- Validación de robustez frente a ruido de sensores: los estudios con ruido de emisión escalado de 0,5 a 2 veces permiten evaluar el comportamiento del filtro en condiciones degradadas.

## Benchmarks y rendimiento

Los datos disponibles son estudios simulados, no benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K, etc.).

| Estudio | Resultado |
|---|---|
| Concordancia int8 vs float | 99,66% de las muestras |
| Robustez al ruido (0,5x a 2x ruido de emisión) | Precisión int8 dentro de 0,04 puntos de float, de 99,49% a 79,68%; concordancia mínima entre filtros del 99,25% de los pasos |
| Detección de pánico (ruido por defecto) | 151 de 157 episodios simulados detectados; retardo medio de 0,28 muestras tras la entrada; tasa de falsos pánicos del 0,64% |
| Recuperación de parámetros (40 campos simulados) | Mediana kappa_hat/kappa_true = 0,983; mediana tau_hat/tau_true = 1,013; todos dentro del 20% del valor real |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- Clasificador en dispositivo: Arm Cortex-M4F con 1.802 bytes de flash y 40 multiplicaciones-acumulaciones por muestra; no requiere GPU.
- Host: GPU NVIDIA compatible con cuSPARSE y cuDSS para la factorización de precisión dispersa; no se especifican modelos concretos ni VRAM estimada.
- No se documenta si el artefacto cabe en GPU de consumo ni qué modelos concretos (A100, H100, RTX 4090) son compatibles.
- Opciones de despliegue: CUDA con cuSPARSE y cuDSS en el host; CMSIS-NN en el dispositivo Cortex-M4F. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el retardo de detección se expresa en muestras (0,28 muestras), no en unidades de tiempo.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (inferencia dividida SPDE-GMRF para percepción de carril en Cortex-M).

## Limitaciones y advertencias

- Todos los datos y estudios son simulados; no hay validación sobre datos reales de conducción.
- No es un modelo de lenguaje ni de propósito general: su aplicación está restringida al seguimiento de posición de carril en el pipeline descrito.
- No se documentan sesgos conocidos, pero al tratarse de datos simulados el comportamiento en dominios reales puede diferir.
- La detección de pánico tiene una tasa de falsos positivos del 0,64% y no detecta todos los episodios (151 de 157 en simulación).
- El rendimiento se degrada con el ruido: la precisión int8 baja del 99,49% al 79,68% al duplicar el ruido de emisión.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El artefacto tiene 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en producción.
- No se especifican formatos de pesos ni procedimientos de entrenamiento, lo que dificulta la reproducibilidad más allá del código fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsdhruvsetty/spde-gmrf-lane-perception
- Dataset: https://huggingface.co/datasets/itsdhruvsetty/spde-gmrf-lane-perception-vectors
- Demo: https://huggingface.co/spaces/itsdhruvsetty/split-spde-gmrf-lane-perception
- Código fuente, tests y clips de demo: https://github.com/dhruv-setty/spde-gmrf-lane-perception
- Write-up: https://dhruv-setty.github.io
