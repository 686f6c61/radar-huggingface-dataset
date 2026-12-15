# AIRLab-POLIMI/smolvla-piper-apples-sim-ee

## Resumen

SmolVLA apple harvesting, end-effector actions (AgileX PiPER) es una política de robótica basada en SmolVLA, un modelo de visión-lenguaje-acción (VLA) de la familia LeRobot, especializada en una tarea concreta: recoger manzanas de un seto una a una y depositarlas en una cesta con un brazo robótico AgileX PiPER. Lo desarrolla AIRLab-POLIMI y se ha obtenido mediante ajuste fino de `lerobot/smolvla_base` sobre el conjunto de datos `Faless/piper-apples-sim-teleop-ee`, compuesto por 600 episodios de teleoperación en simulación.

El modelo tiene 450.046.176 parámetros (unos 450 M) y un tamaño de repositorio de 0,9 GB en formato safetensors, gestionado a través de la librería `lerobot`. En lugar de predecir pares de articulaciones, opera en el espacio del efector final: estado y acción son poses del marco `joint6` respecto a la base del brazo (x, y, z en metros; roll, pitch, yaw en radianes) más el valor de la pinza. Las acciones se emiten en fragmentos (chunks) de 40 pasos.

Su relevancia radica en que demuestra cómo un VLA pequeño (450 M) puede resolver una tarea de manipulación agrícola realista en simulación con tasas de éxito superiores al 90 % en el conjunto de test, lo que lo convierte en una referencia práctica para investigadores que quieran replicar o adaptar pipelines de imitación con SmolVLA sobre hardware AgileX PiPER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política visión-lenguaje-acción de LeRobot, transformer con encoder visual y decodificador de acciones) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje con ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; no aplica idioma natural de salida) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Modelo base | lerobot/smolvla_base |
| Dataset de ajuste | Faless/piper-apples-sim-teleop-ee |
| Entradas | `observation.images.camera1` (muñeca) y `observation.images.camera2` (frontal), renombradas desde `ego` y `front` |
| Espacio de acción | pose del efector final (x, y, z en metros; roll, pitch, yaw en radianes) + pinza, en chunks de 40 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo es una política de visión-lenguaje-acción de la familia SmolVLA de LeRobot. Recibe dos cámaras (muñeca y frontal) junto con el estado del efector final y emite una secuencia de acciones (chunks de 40) que representan poses del efector final más la pinza. El estado y la acción se expresan en el marco `joint6` respecto a la base del brazo, con traslación en metros y orientación en radianes (roll, pitch, yaw).

El ajuste fino parte de `lerobot/smolvla_base` y se realizó sobre los 600 episodios teleoperados en simulación de `Faless/piper-apples-sim-teleop-ee`, con 55.000 pasos de entrenamiento, tamaño de lote 96 y una planificación de tasa de aprendizaje coseno con pico de 1e-4. No se reportan datos sobre RLHF, DPO ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de acciones robóticas en espacio de efector final (pose x, y, z, roll, pitch, yaw + pinza) para el brazo AgileX PiPER.
- Control de manipulación de objetos: agarre, traslado y depósito de manzanas desde un seto hasta una cesta.
- Percepción visual multi-cámara: procesa simultáneamente una cámara en la muñeca (`observation.images.camera1`) y una cámara frontal (`observation.images.camera2`).
- Predicción de acciones en chunks de 40 pasos, lo que reduce la frecuencia de consulta al modelo durante la ejecución.
- Inferencia en simulación y despliegue en robot real mediante el código de `AIRLab-POLIMI/LearningToHarvest`.
- No se reportan capacidades de tool calling, agentes multi-paso, razonamiento textual, matemáticas, visión generalista ni modo de pensamiento (thinking) más allá de la tarea robótica para la que fue ajustado.

## Casos de uso

- **Recolección automatizada de manzanas en simulación**: el modelo ejecuta la tarea completa de agarrar una manzana del seto y soltarla en la cesta; en el banco de pruebas del autor alcanzó 585/609 manzanas en el conjunto de test principal y 554/609 en el conjunto retenido, lo que lo hace adecuado para validar pipelines de aprendizaje por imitación antes de pasar a hardware real.
- **Despliegue en brazo AgileX PiPER real**: gracias a que estado y acción se expresan en poses del efector final en el marco de la base, la política se puede integrar en el código de control del robot publicado en el repositorio `LearningToHarvest` sin reentrenar el mapeo cinemático.
- **Evaluación de generalización a entornos no vistos**: el autor reporta 288/354 manzanas en una fila de espaldera no vista, por lo que el modelo sirve como referencia para medir la robustez de SmolVLA frente a cambios de escena en tareas agrícolas.
- **Punto de partida para ajuste fino en otras tareas de cosecha**: al estar construido sobre `lerobot/smolvla_base` y usar la librería `lerobot`, se puede reentrenar con nuevos datasets de teleoperación (por ejemplo, otras frutas o cultivos) reutilizando la misma interfaz de observaciones y acciones.
- **Investigación en políticas VLA pequeñas**: con 450 M de parámetros y 0,9 GB de pesos, permite estudiar el comportamiento de SmolVLA en un caso concreto sin necesidad de clústeres de GPU de gran escala.
- **Generación de datos sintéticos y benchmarking interno**: los resultados reportados (585/609, 554/609, 288/354) permiten usarlo como línea base en comparativas internas de políticas de manipulación en simulación.
- **Prototipado de pipelines de teleoperación a política**: el modelo documenta el mapeo desde episodios teleoperados (`Faless/piper-apples-sim-teleop-ee`) hasta una política desplegable, útil como plantilla para equipos que quieran replicar el flujo con su propio hardware.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de la tarea de recolección de manzanas en el laboratorio simulado del autor (tres pasadas sobre 60 escenas, 609 manzanas):

| Conjunto de evaluación | Manzanas recogidas | Tasa de éxito |
|---|---|---|
| Test principal | 585 / 609 | 96,1 % |
| Conjunto retenido (held-out) | 554 / 609 | 91,0 % |
| Fila de espaldera no vista | 288 / 354 | 81,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de una política robótica y no de un modelo de lenguaje.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; con 450 M de parámetros en safetensors (0,9 GB de repositorio), la inferencia en precisión completa requiere del orden de 1-2 GB de VRAM, más el coste de los dos encoders visuales.
- **GPU recomendadas**: no disponible en la información proporcionada. Por tamaño del modelo, cabría esperar que funcione en GPUs de consumo (RTX 3060, RTX 4090) y en aceleradores de datacenter (A100, H100), pero el autor no publica requisitos.
- **Cabe en GPU de consumo**: previsiblemente sí por tamaño de pesos, aunque no se confirma en la documentación.
- **Opciones de despliegue**: la librería oficial es `lerobot`, con carga mediante `SmolVLAPolicy.from_pretrained("AIRLab-POLIMI/smolvla-piper-apples-sim-ee")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica de este tipo).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIRLab-POLIMI/smolvla-piper-apples-sim-ee | 450 M | no aplica | Recogida de manzanas con AgileX PiPER (efector final) | apache-2.0 | Hugging Face (5 descargas) |
| lerobot/smolvla_base | no disponible | no aplica | Política VLA base de LeRobot, ajustable a múltiples tareas | no disponible | Hugging Face |
| Otras políticas VLA de la familia LeRobot (p. ej. variantes de SmolVLA ajustadas a tareas concretas) | no disponible | no aplica | Manipulación robótica diversa | no disponible | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas (parámetros, contexto, rendimiento). La comparación más directa es con su modelo base `lerobot/smolvla_base`, del que este modelo es un ajuste fino específico para la tarea de recolección de manzanas.

## Limitaciones y advertencias

- **Dominio muy restringido**: el modelo está ajustado exclusivamente para recoger manzanas de un seto y depositarlas en una cesta con un brazo AgileX PiPER; no se ha validado para otras tareas, objetos ni robots.
- **Dependencia del espacio de acción**: estado y acción se definen en el marco `joint6` respecto a la base del brazo (x, y, z en metros; roll, pitch, yaw en radianes) más la pinza; cambiar de robot o de convención de marcos requiere reentrenamiento o adaptación.
- **Dependencia de las cámaras**: asume dos cámaras con los nombres `observation.images.camera1` (muñeca) y `observation.images.camera2` (frontal); la calibración y colocación de las cámaras afectan al rendimiento.
- **Generalización limitada a escenas no vistas**: la tasa de éxito cae del 96,1 % en test principal al 81,4 % en la fila de espaldera no vista, lo que indica sensibilidad a cambios de escena.
- **Entrenamiento solo en simulación**: los 600 episodios provienen de teleoperación simulada; no se reportan resultados en robot real, por lo que existe una brecha sim-to-real no cuantificada.
- **Sesgos conocidos**: no disponibles en la información proporcionada.
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto; en robótica el riesgo equivalente es ejecutar acciones incorrectas o inseguras, no cuantificado en la documentación.
- **Licencia**: apache-2.0, permisiva para uso comercial, pero el modelo base `lerobot/smolvla_base` y el dataset `Faless/piper-apples-sim-teleop-ee` tienen sus propias condiciones que conviene revisar antes de un despliegue comercial.
- **Madurez**: el repositorio tiene 5 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo de investigación reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIRLab-POLIMI/smolvla-piper-apples-sim-ee
- Dataset de ajuste: https://huggingface.co/datasets/Faless/piper-apples-sim-teleop-ee
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Código de simulación y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
