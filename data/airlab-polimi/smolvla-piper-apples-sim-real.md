# AIRLab-POLIMI/smolvla-piper-apples-sim-real

## Resumen

SmolVLA apple harvesting es una política robótica de tipo vision-language-action (VLA) derivada de `lerobot/smolvla_base` y ajustada por AIRLab-POLIMI para una tarea concreta: recoger manzanas de un seto una a una y depositarlas en una cesta con un brazo AgileX PiPER de 6 articulaciones y pinza paralela. El modelo opera en espacio de articulaciones y consume dos cámaras (muñeca y frontal) más un vector de estado de 8 dimensiones, produciendo acciones en bloques de 40 pasos.

Se trata de un ajuste fino sobre el checkpoint 044000 de `AIRLab-POLIMI/smolvla-piper-apples-sim-planner`, entrenado durante una época adicional sobre el dataset `Faless/piper-apples-sim-real-5m`, que mezcla episodios simulados y reales. Con 450 millones de parámetros y un repositorio de 0,9 GB en safetensors, es un modelo compacto orientado a despliegue en laboratorio o en brazos robóticos de bajo coste, no a un uso generalista.

Su relevancia radica en el enfoque de sim-a-real para manipulación agrícola: parte de un modelo base pequeño y lo especializa con datos mixtos para una tarea de recolección, demostrando que un VLA de ~450M parámetros puede alcanzar tasas de éxito superiores al 95% en escenarios simulados con 203 manzanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), política de imitación en espacio de articulaciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada compuesta por 2 imágenes de cámara + vector de estado de 8 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo robótico; no procesa lenguaje natural como salida) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA de LeRobot, una política de visión-lenguaje-acción que combina un codificador visual para las dos cámaras de entrada (`observation.images.camera1` en la muñeca y `observation.images.camera2` frontal), un vector de estado de 8 dimensiones (6 articulaciones, posición de pinza y esfuerzo de pinza) y un decodificador de acciones que produce bloques de 40 pasos de 7 dimensiones (6 articulaciones más pinza). El entrenamiento se realizó con LeRobot 0.7.0.

El ajuste fino parte del checkpoint 044000 de `smolvla-piper-apples-sim-planner` y se entrenó una época adicional sobre `Faless/piper-apples-sim-real-5m` (55.000 pasos, batch 96, schedule coseno con pico de learning rate 5e-5, optimizador AdamW manteniendo copia en float32 de los pesos). El dataset combina episodios simulados y reales, lo que constituye la innovación principal: transferencia sim-a-real para una tarea de recolección con un brazo de bajo coste.

## Capacidades

- Manipulación robótica en espacio de articulaciones para un brazo AgileX PiPER de 6 ejes con pinza paralela.
- Política de imitación que genera trayectorias de acción en bloques de 40 pasos a partir de observaciones visuales y propioceptivas.
- Percepción visual mediante dos cámaras simultáneas (muñeca y frontal).
- Ejecución de una tarea específica: recoger manzanas de un seto y depositarlas en una cesta.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual.
- No es un modelo multilingüe ni de propósito general: no genera texto ni responde a instrucciones en lenguaje natural.

## Casos de uso

- Recolección agrícola automatizada en laboratorio: el modelo ejecuta la secuencia completa de aproximación, agarre y depósito de manzanas sobre un seto simulado, con tasas de éxito del 99% (201/203) en el set principal y 96,1% (195/203) en el set reservado.
- Validación de pipelines sim-a-real: sirve como referencia para evaluar cómo el entrenamiento con datos mixtos simulados y reales mejora la transferencia de una política VLA a un brazo físico PiPER.
- Prototipado de robótica de bajo coste: al tener 450M parámetros y 0,9 GB de pesos, puede desplegarse en estaciones de laboratorio con GPUs de gama media para experimentar con manipulación diestra.
- Benchmark interno de manipulación: el escenario de 60 escenas y 203 manzanas permite comparar variantes de política (por ejemplo, frente al checkpoint base `smolvla-piper-apples-sim-planner`, que obtiene 97,2% y 93,1%).
- Investigación en políticas de imitación: como punto de partida para estudiar el efecto de épocas adicionales, mezcla de datos y schedule de learning rate sobre tareas de recolección.
- Integración en cadenas de evaluación robótica: el modelo se carga con `SmolVLAPolicy.from_pretrained` desde LeRobot y puede conectarse a un simulador o a un brazo real mediante el código del repositorio `LearningToHarvest`.

## Benchmarks y rendimiento

Resultados reportados por el autor en su laboratorio simulado (60 escenas, 203 manzanas, una pasada):

| Modelo | Set principal | Set reservado |
|---|---|---|
| smolvla-piper-apples-sim-real (este modelo) | 201/203 (99,0%) | 195/203 (96,1%) |
| smolvla-piper-apples-sim-planner (checkpoint base) | 97,2% | 93,1% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 450M parámetros en safetensors y un repositorio de 0,9 GB, la inferencia en precisión nativa (probablemente fp32/bf16) requiere del orden de 2-4 GB de VRAM, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs consumer como RTX 3060/4060 o superiores; para entrenamiento o inferencia con dos cámaras en tiempo real se recomendaría al menos una RTX 4090 o una A100/H100 en entornos de laboratorio.
- Cabe en GPU consumer: previsiblemente sí, aunque no hay confirmación oficial.
- Opciones de despliegue: librería `lerobot` (carga con `SmolVLAPolicy.from_pretrained`); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-piper-apples-sim-real | 450M | 2 cámaras + estado 8D | 99,0% / 96,1% (sim) | Apache-2.0 | Hugging Face (12 descargas) |
| smolvla-piper-apples-sim-planner | no disponible (checkpoint base) | 2 cámaras + estado 8D | 97,2% / 93,1% (sim) | Apache-2.0 | Hugging Face |
| lerobot/smolvla_base | ~450M (modelo base) | visión + estado | no disponible para esta tarea | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros VLA de manipulación (por ejemplo, OpenVLA o RT-2) en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo ejecuta la tarea de recoger manzanas con un brazo AgileX PiPER; no generaliza a otras tareas ni objetos sin reentrenamiento.
- Los resultados reportados (99,0% y 96,1%) provienen de un laboratorio simulado con 60 escenas; no hay validación publicada en robot físico ni en entornos reales diversos.
- No procesa lenguaje natural ni instrucciones textuales; no es un asistente conversacional ni un modelo de propósito general.
- No se documentan sesgos, riesgos de alucinación textual ni limitaciones idiomáticas porque el modelo no genera texto.
- Licencia Apache-2.0: permite uso comercial con atribución, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones que conviene revisar.
- El repositorio tiene solo 12 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- Requiere el ecosistema LeRobot 0.7.0 y el código del repositorio `LearningToHarvest` para reproducir el despliegue; no hay garantías de compatibilidad con versiones distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIRLab-POLIMI/smolvla-piper-apples-sim-real
- Checkpoint base del ajuste: https://huggingface.co/AIRLab-POLIMI/smolvla-piper-apples-sim-planner
- Dataset de entrenamiento: https://huggingface.co/datasets/Faless/piper-apples-sim-real-5m
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Código de simulación y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
