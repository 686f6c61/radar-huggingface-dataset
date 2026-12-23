# Faless/piper_apples_c03_std_polso_smolvla_base_bs96

## Resumen

SmolVLA fine-tuned para recolección de manzanas con un brazo robótico AgileX PiPER en espacio de articulaciones. Lo desarrolla el usuario Faless a partir del modelo base `lerobot/smolvla_base`, y se ha entrenado sobre el dataset de demostraciones en simulación `AIRLab-POLIMI/piper-apples-sim-planner`. El modelo ejecuta una política visuomotora que recoge manzanas de un seto una a una y las deposita en una cesta.

El checkpoint publicado corresponde al paso 44k (época 4) de un entrenamiento con batch 96 y schedule coseno con pico de learning rate 1e-4. Recibe dos cámaras (muñeca y frontal) más un estado de 8 dimensiones (6 articulaciones, posición y esfuerzo del gripper) y predice acciones de 7 dimensiones en chunks de 40 pasos.

Es relevante porque demuestra la aplicación de SmolVLA, un modelo de visión-lenguaje-acción compacto de 450 millones de parámetros, a una tarea agrícola realista en simulación, con resultados medidos sobre escenas de test y conjuntos retenidos. El modelo está bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción, transformer; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `lerobot/smolvla_base`, una política de visión-lenguaje-acción de 450 millones de parámetros. La información proporcionada no detalla la arquitectura interna del backbone ni la composición del dataset de preentrenamiento del modelo base.

El fine-tune se realizó sobre el dataset `AIRLab-POLIMI/piper-apples-sim-planner`, con demostraciones de un recolector automático en simulación. Hiperparámetros conocidos: batch 96, schedule coseno con pico de learning rate 1e-4, checkpoint en el paso 44k (época 4). Las entradas son la cámara de muñeca (`observation.images.camera1`), la cámara frontal (`observation.images.camera2`) y un estado de 8 dimensiones (6 articulaciones, posición del gripper y esfuerzo del gripper), renombradas durante el entrenamiento desde `ego` y `front` del dataset. La salida son acciones de 7 dimensiones (6 articulaciones y gripper) en chunks de 40.

## Capacidades

- Control robótico visuomotor: genera comandos de articulación y gripper a partir de dos cámaras y del estado propioceptivo.
- Ejecución de tareas de manipulación: recoger manzanas de un seto una a una y depositarlas en una cesta.
- Predicción de acciones en chunks de 40 pasos.
- Integración con el ecosistema LeRobot (`SmolVLAPolicy.from_pretrained`).
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en la información disponible.

## Casos de uso

- Recolección agrícola simulada: el modelo controla un brazo AgileX PiPER en simulación para recolectar manzanas de un seto, usando las dos cámaras y el estado de 8 dimensiones como entrada; es adecuado porque se ha entrenado específicamente sobre demostraciones de esa tarea.
- Evaluación de políticas visuomotoras: sirve como checkpoint de referencia para comparar estrategias de entrenamiento (batch, learning rate, número de épocas) en tareas de cosecha simulada.
- Investigación en manipulación con espacio de articulaciones: útil para estudiar el control en espacio de articulaciones frente a espacio cartesiano en brazos de 6 ejes con gripper.
- Transferencia sim-a-real en robótica agrícola: el checkpoint puede servir de punto de partida para fine-tuning con datos reales del mismo brazo PiPER, aprovechando que la política ya está adaptada a la cinemática y a las cámaras de la configuración.
- Benchmarking de modelos VLA compactos: con 450 millones de parámetros, es un candidato ligero para comparar frente a políticas más grandes en tareas de manipulación con presupuesto de cómputo reducido.
- Automatización de tareas de recogida y clasificación en entornos estructurados: el modelo aprende a depositar objetos en un contenedor, patrón extensible a otras tareas de pick-and-place en línea de producción.

## Benchmarks y rendimiento

Resultados en el laboratorio simulado del autor (tres pasadas sobre 60 escenas, 609 manzanas):

| Conjunto | Manzanas recogidas |
|---|---|
| Test principal | 592/609 |
| Conjunto retenido (held-out) | 567/609 |
| Fila en espaldera no vista (unseen trellised row) | 155/354 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 2,7 GB en safetensors, lo que da una cota inferior del orden de 2-3 GB en fp32/bf16 según el formato de los pesos.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; por tamaño de pesos (450 M de parámetros) es plausible en GPUs de consumo, pero no se ha confirmado en la información.
- Opciones de despliegue: librería `lerobot` (`SmolVLAPolicy.from_pretrained`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Faless/piper_apples_c03_std_polso_smolvla_base_bs96 | 450.046.176 | no disponible | Apache 2.0 | Hugging Face (45 descargas) |
| lerobot/smolvla_base (modelo base) | no disponible en la información | no disponible | no disponible en la información | Hugging Face |
| Otras políticas VLA de manipulación | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en simulación; el rendimiento en robot real no está documentado.
- El rendimiento cae notablemente en la fila en espaldera no vista (155/354 frente a 592/609 en test principal), lo que indica poca generalización a configuraciones fuera de la distribución de entrenamiento.
- No hay información sobre sesgos, alucinación (no aplica en el sentido de generación de texto, pero sí en cuanto a errores de predicción de acciones) ni idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `lerobot/smolvla_base` y del dataset de entrenamiento.
- El checkpoint corresponde a un paso concreto (44k) y a una configuración de entrenamiento específica; no se documentan variantes ni curvas de aprendizaje.
- Solo se ha probado con la configuración de cámaras y estado descrita; cambios en el número de cámaras, en el orden de las articulaciones o en el gripper requieren reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faless/piper_apples_c03_std_polso_smolvla_base_bs96
- Dataset de entrenamiento: https://huggingface.co/datasets/AIRLab-POLIMI/piper-apples-sim-planner
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Código de simulación y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
- Checkpoint referenciado en la model card (distinto del repo publicado): https://huggingface.co/AIRLab-POLIMI/smolvla-piper-apples-sim-planner
