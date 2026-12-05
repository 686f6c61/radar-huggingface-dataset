# ishika/Cosmos3-Edge-SO101-Busybox-FD-2400eps-1k-20261202

## Resumen

Cosmos3-Edge-SO101-Busybox-FD-2400eps-1k-20261202 es un ajuste fino (post-entrenamiento) del modelo generativo de robótica Cosmos3-Edge de NVIDIA, publicado por el usuario ishika en Hugging Face. Se trata de un modelo de dinámica directa (forward dynamics) especializado en un único dominio robótico: el brazo SO101 ejecutando la tarea de pulsar un botón verde sobre una caja BusyBox. Dado un fotograma inicial y una secuencia de acciones de control articular, el modelo predice los siguientes 16 fotogramas de vídeo a 20 Hz.

El modelo parte del checkpoint base nvidia/Cosmos3-Edge (aproximadamente 4B parámetros) y se ha entrenado durante exactamente 1.000 iteraciones de optimización en modo forward-dynamics puro, sobre 2.400 episodios de entrenamiento. El entrenamiento se realizó en dos nodos con cuatro GB200 por nodo y se exportaron los pesos EMA. El repositorio ocupa 10,6 GB y los pesos están en formato safetensors con código personalizado (librería cosmos-framework).

Su relevancia es acotada pero clara: es un ejemplo reproducible de cómo adaptar un modelo fundacional de mundo para robótica a una tarea concreta mediante ajuste fino supervisado, con métricas de validación de vídeo publicadas (PSNR, SSIM) y artefactos de inferencia incluidos. No es un modelo de propósito general, sino una pieza de investigación para evaluación de dinámica directa en manipulación robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo de vídeo (cosmos3_omni) con VAE de vídeo; modo forward dynamics |
| Parametros totales | 3.369.657.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de 17 fotogramas: 1 de condicionamiento + 16 predichos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | openmdw1.1-license (Other; enlace: https://openmdw.ai/license/1-1/) |
| Formato de pesos | safetensors (con código personalizado, librería cosmos-framework) |

## Arquitectura y entrenamiento

El modelo se basa en Cosmos3-Edge, un generador de vídeo condicionado por acciones que opera en modo forward dynamics: recibe un fotograma inicial (en una rejilla de 832x480 con cuatro vistas: cámara superior, frontal, de muñeca y una celda negra) y un bloque de 16 acciones de 6 dimensiones (posición de las seis articulaciones del SO101), y genera los 16 fotogramas siguientes a 20 Hz. El VAE de vídeo incluido procede de Wan-AI/Wan2.2-TI2V-5B en la revisión 921dbaf3f1674a56f47e83fb80a34bac8a8f203e, y conserva sus términos de licencia originales. El modelo emplea un objetivo de rectified flow escalado (flow matching).

El ajuste fino se realizó sobre 2.400 episodios del dataset AutoRLBench/so101_busybox_push_green_button_rollouts_20261123, con tamaño de lote por GPU de 250 y lote global de 2.000, consumiendo 2.000.000 de ventanas de entrenamiento (2,28 épocas de datos observadas). La validación usó 100 episodios disjuntos (IDs 25, 75, ..., 4975). La pérdida de validación de flow matching en la iteración 1.000 fue de 0,51114408 sobre 800 ventanas fijas con semillas de ruido fijas y pesos EMA. El escalado de acciones es fijo (división por 100 de los controles brutos), sin estadísticas ajustadas a los datos. La revisión base es 6afc1256321c3a8e623d89be3bc5117a1e90f96b y la del dataset d774b61a8d331dabc245223acc9f94c9a2ad78a8.

## Capacidades

- Predicción de dinámica directa: genera los 16 fotogramas de vídeo siguientes a partir de un fotograma inicial y un bloque de 16 acciones articulares.
- Condicionamiento por acciones de robot: acepta un vector de 6 dimensiones por paso (shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll, gripper).
- Generación de vídeo multi-vista: sintetiza las vistas superior, frontal y de muñeca en una rejilla concatenada.
- Rollouts recursivos de episodio completo: permite alimentar el último fotograma generado junto con el siguiente bloque de acciones para trayectorias largas.
- Modo forward dynamics puro: el ajuste se realizó exclusivamente en este modo.
- No dispone de tool calling, function calling, capacidades de agente, multilingües ni modo de razonamiento; es un modelo específico de robótica.

## Casos de uso

- Evaluación de políticas de control: dado un bloque de acciones registradas de una política candidata, el modelo predice el vídeo resultante y permite comparar contra la realidad sin ejecutar el robot físico.
- Model-based planning en simulación: usar las predicciones de vídeo como modelo de mundo para seleccionar entre bloques de acción candidatos antes de ejecutarlos en el SO101.
- Detección de fallos de política: comparar la dinámica predicha con la observada para identificar desviaciones en la tarea de pulsar el botón.
- Generación de datos sintéticos de entrenamiento: producir rollouts de vídeo etiquetados con acciones para aumentar el dataset de la tarea BusyBox.
- Validación de pipelines de percepción-acción: probar la coherencia entre el fotograma de entrada y las acciones en un entorno controlado de laboratorio.
- Investigación en modelos de mundo para robótica: servir como referencia reproducible de ajuste fino sobre Cosmos3-Edge con métricas de vídeo publicadas y artefactos de inferencia incluidos.
- Depuración de normalización de acciones: verificar el escalado (división por 100) y el formato 16x6 de los controles antes de desplegar una política real.

## Benchmarks y rendimiento

Métricas de dinámica directa de vídeo sobre 800 ventanas fijas de 100 episodios retenidos, con pesos EMA de la iteración 1.000, 30 pasos de denoising y guidance 1,0:

| Metrica | Valor |
|---|---|
| PSNR | 24,802630 dB |
| Dynamic PSNR | 19,998093 dB |
| SSIM | 0,843588 |
| PSNR de repetir primer fotograma | 23,776523 dB |
| Ganancia de PSNR del modelo | 1,026107 dB |
| Pérdida de validación flow matching (iter. 1.000) | 0,51114408 |

Las métricas se calculan solo sobre los 16 fotogramas futuros, excluyendo el fotograma de condicionamiento y la celda en blanco, promediando las tres vistas reales y luego las ventanas. El Dynamic PSNR usa una máscara de movimiento GT nativa por encima del percentil 80 por cámara, con retroceso a PSNR en casos estáticos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 10,6 GB en safetensors, por lo que se requiere al menos esa cantidad más overhead del VAE y del framework.
- GPU recomendadas: el entrenamiento usó GB200 (cuatro por nodo, dos nodos); para inferencia se espera soporte en GPUs NVIDIA de datacenter.
- Cabe en GPU de consumo: no confirmado; el tamaño de pesos (~10,6 GB) sugiere que podría caber en GPUs con 16-24 GB, pero no se documenta.
- Opciones de despliegue: NVIDIA Cosmos Framework (commit de referencia ef8a399c48c2e04d070e23d62c1287bfaa4b677b) mediante el script infer.py incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Cosmos3-Edge SO101 FD) | 3,37B | ventana de 17 fotogramas | Forward dynamics SO101 | openmdw1.1 | Hugging Face |
| nvidia/Cosmos3-Edge | ~4B (base) | no disponible | Modelo de mundo general | openmdw1.1 | Hugging Face |
| Wan-AI/Wan2.2-TI2V-5B (VAE) | 5B | no disponible | Generación de vídeo texto-imagen | upstream Wan | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo la tarea de pulsar el botón verde con el brazo SO101; no generaliza a otras tareas ni robots.
- No es una tasa de éxito de tarea robótica: la pérdida de validación y las métricas PSNR/SSIM miden calidad de vídeo, no éxito de la política.
- Requiere seguir estrictamente el formato de entrada: rejilla 832x480 con vistas concretas, acciones 16x6 en orden articular y división por 100 exacta una sola vez.
- Licencia openmdw1.1-license: revisar los términos para uso comercial; el VAE de Wan conserva su licencia upstream.
- Riesgo de alucinación visual: al ser un modelo generativo, puede producir fotogramas plausibles pero incorrectos físicamente.
- Sesgos: no documentados, pero limitados al dataset de entrenamiento de una única tarea y entorno.
- Idiomas: no aplica; el modelo no procesa lenguaje natural más allá del prompt de condicionamiento.
- Sin soporte documentado de cuantización ni de despliegue fuera del framework Cosmos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishika/Cosmos3-Edge-SO101-Busybox-FD-2400eps-1k-20261202
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Dataset: https://huggingface.co/datasets/AutoRLBench/so101_busybox_push_green_button_rollouts_20261123
- Framework Cosmos: https://github.com/NVIDIA/cosmos-framework
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- VAE upstream: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
