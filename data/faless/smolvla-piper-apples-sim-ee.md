# Faless/smolvla-piper-apples-sim-ee

## Resumen

SmolVLA apple harvesting, end-effector actions (AgileX PiPER) es un modelo de política robótica (vision-language-action, VLA) desarrollado por el usuario Faless, fine-tuneado a partir de `lerobot/smolvla_base`. Resuelve una tarea concreta de manipulación: recoger manzanas de un seto, una a una, y depositarlas en una cesta utilizando un brazo robótico AgileX PiPER. El modelo consume observaciones multimodales (dos cámaras: muñeca y frontal) junto con el estado del efector final, y produce acciones en forma de poses del efector final más el estado del gripper.

El fine-tuning se realizó sobre 600 episodios de teleoperación en simulación del dataset `Faless/piper-apples-sim-teleop-ee`, durante 55.000 pasos con batch 96, scheduler coseno y learning rate máximo de 1e-4. Cuenta con aproximadamente 450 millones de parámetros y se distribuye en formato safetensors bajo la librería LeRobot, con licencia Apache 2.0. Su relevancia radica en que demuestra la aplicación práctica de modelos VLA compactos a tareas de recolección agrícola en simulación, con resultados medibles de éxito sobre conjuntos de test y escenas no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), política de imitación con chunking de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica como modelo de lenguaje; usa ventana de observación de política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA de LeRobot, una política de vision-language-action orientada a control robótico que combina un codificador visual con un modelo de lenguaje pequeño y un cabezal de acciones. Las entradas son dos imágenes (`observation.images.camera1` de muñeca y `observation.images.camera2` frontal, renombradas desde `ego` y `front` del dataset) y el estado del efector final (pose del frame joint6 en el sistema de referencia de la base del brazo: x, y, z en metros y roll, pitch, yaw en radianes, más el gripper). La salida son acciones en chunks de 40 pasos, expresadas también como poses del efector final.

El entrenamiento parte de `lerobot/smolvla_base` y se fine-tunea sobre 600 episodios de teleoperación simulada del dataset `Faless/piper-apples-sim-teleop-ee`, durante 55.000 pasos con batch de 96, scheduler coseno y learning rate máximo de 1e-4. No se reporta en la información disponible si hubo etapas de RLHF, DPO u otras técnicas de alineación adicionales; el procedimiento descrito es aprendizaje por imitación supervisada sobre demostraciones teleoperadas.

## Capacidades

- Generación de acciones robóticas en forma de poses del efector final (posición y orientación) más control del gripper.
- Percepción visual multimodal a partir de dos cámaras simultáneas (muñeca y frontal).
- Ejecución de tareas de manipulación de largo horizonte mediante predicción de acciones en chunks de 40 pasos.
- Política de imitación entrenada específicamente para recoger manzanas y depositarlas en una cesta con un brazo AgileX PiPER.
- Capacidad de generalización a escenas no vistas (evaluada en una fila en espaldera no vista durante el entrenamiento).
- No se reporta soporte de tool calling, agentes conversacionales, razonamiento multi-paso en lenguaje natural ni capacidades multilingües; no aplica a este tipo de modelo.
- No se reporta modo de razonamiento explícito (etiquetas think) ni capacidades de audio.

## Casos de uso

- Recolección agrícola simulada: el modelo ejecuta la política completa de recoger manzanas de un seto y dejarlas en una cesta, sirviendo como referencia para entrenar o validar políticas de cosecha en entornos simulados antes de trasladarlas a hardware real.
- Evaluación de políticas VLA en simulación: permite medir tasas de éxito sobre conjuntos de test y escenas no vistas (585/609 y 554/609 en test y held-out; 288/354 en la fila en espaldera no vista), útil como baseline en experimentos de aprendizaje por imitación.
- Integración en pipelines LeRobot: al cargarse con `SmolVLAPolicy.from_pretrained`, se integra directamente en el ecosistema LeRobot para entrenamiento, evaluación y despliegue junto con el código del repositorio `LearningToHarvest`.
- Generación de datos sintéticos de manipulación: las trayectorias producidas por la política pueden utilizarse para aumentar datasets de teleoperación o para análisis de robustez frente a variaciones de escena.
- Prototipado de control por efector final: sirve como ejemplo de política que opera en espacio de efector final (no en espacio articular), útil para estudiar transferencia entre brazos o para simplificar el control de bajo nivel.
- Investigación en generalización a entornos no vistos: el resultado sobre la fila en espaldera no vista (288/354) permite estudiar la degradación de la política ante cambios de disposición del entorno.
- Benchmark de referencia para tareas de recolección con brazos de bajo coste: el uso de un AgileX PiPER y de dos cámaras lo convierte en un caso práctico para laboratorios con presupuesto reducido que quieran reproducir experimentos de VLA.

## Benchmarks y rendimiento

Los únicos resultados reportados en la información disponible son de evaluación en simulación (tres pasadas sobre 60 escenas, 609 manzanas en total):

| Conjunto de evaluacion | Manzanas entregadas | Total | Tasa de exito |
|---|---|---|---|
| Test principal | 585 | 609 | 96,1 % |
| Held-out | 554 | 609 | 91,0 % |
| Fila en espaldera no vista | 288 | 354 | 81,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es una política robótica y no un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors (repo de 0,9 GB), la inferencia en precisión nativa requiere aproximadamente 1,8-2 GB de VRAM solo para pesos, más el coste de los dos codificadores visuales y del búfer de observaciones.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo cabe en GPUs consumer modernas (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para entrenamiento o evaluación a mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: librería LeRobot (`SmolVLAPolicy.from_pretrained`); no se reportan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faless/smolvla-piper-apples-sim-ee | 450 M | Chunks de 40 acciones | 585/609 test, 554/609 held-out, 288/354 no vista | Apache 2.0 | Hugging Face (LeRobot) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face (LeRobot) |
| Otras politicas VLA (p. ej. OpenVLA, pi0) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base declarado (`lerobot/smolvla_base`), del que no se detallan parámetros, contexto ni rendimiento en la información disponible. No se dispone de datos suficientes para comparar con alternativas como OpenVLA o pi0.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea de recogida de manzanas con un brazo AgileX PiPER en simulación; no es un modelo de propósito general y no se espera que funcione fuera de ese dominio.
- Los resultados reportados provienen de simulación; no hay evidencia en la información disponible de transferencia a hardware real.
- La tasa de éxito cae al 81,4 % en la fila en espaldera no vista, lo que indica sensibilidad a cambios en la disposición del entorno.
- No se reportan sesgos conocidos, riesgos de alucinación en el sentido de modelos de lenguaje, ni limitaciones de idioma, ya que el modelo no genera texto libre.
- La licencia Apache 2.0 permite uso comercial, pero la política depende del modelo base `lerobot/smolvla_base` y del dataset `Faless/piper-apples-sim-teleop-ee`, cuyas condiciones deben verificarse por separado.
- El código de ejemplo de la model card referencia el identificador `AIRLab-POLIMI/smolvla-piper-apples-sim-ee`, distinto del ID del repositorio (`Faless/smolvla-piper-apples-sim-ee`); conviene comprobar cuál es el identificador correcto antes de usarlo en producción.
- No se especifican requisitos de hardware, latencias ni opciones de cuantización, por lo que el despliegue en tiempo real debe validarse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/Faless/smolvla-piper-apples-sim-ee
- Dataset de entrenamiento: https://huggingface.co/datasets/Faless/piper-apples-sim-teleop-ee
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio de simulación y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
