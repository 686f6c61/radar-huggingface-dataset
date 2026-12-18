# Faless/harvest_apples_xvla_v2_front

## Resumen

`Faless/harvest_apples_xvla_v2_front` es un checkpoint de política robótica basado en X-VLA (X-Vision-Language-Action), un modelo de visión-lenguaje-acción desarrollado originalmente por LeRobot y afinado por el usuario Faless para la tarea de recolección de manzanas. El modelo controla un brazo robótico AgileX PiPER de 6 articulaciones con pinza paralela en espacio de articulaciones, tomando como entrada dos cámaras (frontal y de muñeca) junto con un vector de estado de 8 dimensiones.

El modelo parte de `lerobot/xvla-base` y se ha afinado sobre 600 episodios de teleoperación en simulación del dataset `AIRLab-POLIMI/piper-apples-sim-teleop`, con un total de 879.738.545 parámetros y un tamaño de repositorio de 3,5 GB. Su relevancia radica en ser un ejemplo reproducible de transferencia de un modelo fundacional de robótica a una tarea agrícola concreta, con métricas publicadas de éxito en distintos escenarios simulados.

La ficha se centra en el checkpoint publicado en este repositorio; el estudio del autor referencia el checkpoint `checkpoints/384000` (época 3), mientras que los pesos en la raíz corresponden al paso final de 640k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | X-VLA (vision-language-action), política de LeRobot para control robótico |
| Parametros totales | 879.738.545 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de política, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 3,5 GB) |
| Libreria | lerobot (requiere versión 0.6.2 o superior con soporte X-VLA) |
| Modelo base | lerobot/xvla-base |
| Dataset de ajuste | AIRLab-POLIMI/piper-apples-sim-teleop (600 episodios simulados) |
| Entrada de estado | 8 dimensiones (6 articulaciones, posición de pinza, esfuerzo de pinza) |
| Salida de acción | 7 dimensiones (6 articulaciones + pinza), en chunks de 43 |
| Cámaras de entrada | `observation.images.image` (frontal) y `observation.images.image2` (muñeca) |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo es una política X-VLA (X-Vision-Language-Action) de LeRobot, una arquitectura de visión-lenguaje-acción que mapea observaciones multimodales (dos vistas de cámara más estado propioceptivo) a secuencias de acciones en espacio de articulaciones. No es un transformer de lenguaje generativo: es un modelo de control que produce chunks de 43 acciones de 7 dimensiones cada uno a partir de la observación actual.

El ajuste fino se realizó sobre `lerobot/xvla-base` utilizando los 600 episodios teleoperados en simulación del dataset `AIRLab-POLIMI/piper-apples-sim-teleop`. La configuración de entrenamiento fue: batch de 8, schedule coseno con pico de learning rate de 1e-4, y 640.000 pasos totales. Las cámaras del dataset (`front` y `ego`) se renombraron durante el entrenamiento a `image` e `image2` mediante el `rename_map` de `train_config.json`. El checkpoint evaluado en el estudio es `checkpoints/384000` (época 3); los pesos en la raíz del repositorio corresponden al paso 640k.

## Capacidades

- Control robótico de brazo AgileX PiPER en espacio de articulaciones (6 articulaciones más pinza paralela).
- Percepción visual multimodal mediante dos cámaras simultáneas (frontal y de muñeca).
- Generación de acciones en chunks de 43 pasos, lo que reduce la frecuencia de replanificación.
- Condicionamiento en estado propioceptivo de 8 dimensiones, incluyendo esfuerzo de pinza.
- Ejecución de una tarea específica: recoger manzanas de un seto una a una y depositarlas en una cesta.
- No soporta tool calling, ni razonamiento multi-paso textual, ni capacidades multilingües, ni modos de pensamiento: es un modelo de política puro.

## Casos de uso

- Recolección agrícola simulada: el modelo se ejecuta en el simulador del repositorio `AIRLab-POLIMI/LearningToHarvest` para validar políticas de cosecha antes de transferirlas a hardware real, gracias a que el checkpoint está entrenado íntegramente en simulación.
- Investigación en transferencia sim-a-real: sirve como punto de partida para experimentos de domain randomization o fine-tuning con datos reales, dado que la arquitectura X-VLA y el pipeline LeRobot son abiertos y reproducibles.
- Evaluación comparativa de políticas VLA: el modelo permite comparar el rendimiento de X-VLA frente a otras políticas (por ejemplo, ACT o Diffusion Policy) en una tarea agrícola concreta con métricas publicadas (558/609 en test principal).
- Punto de partida para fine-tuning en tareas afines: al estar bajo Apache 2.0 y sobre `lerobot/xvla-base`, se puede reentrenar con nuevos episodios teleoperados en otras tareas de manipulación con brazos PiPER.
- Integración en pipelines de LeRobot: el código de carga (`XVLAPolicy.from_pretrained`) permite desplegar el modelo dentro de un bucle de control LeRobot con observaciones de cámara y estado, útil para prototipos de laboratorio.
- Análisis de robustez a escenarios no vistos: el estudio reporta caídas de rendimiento en filas en espaldera (143/354) y filas densas (53/294), lo que convierte al modelo en un caso de estudio para medir la generalización fuera de distribución.
- Banco de pruebas para benchmarking de hardware robótico: al ser un checkpoint ligero (3,5 GB) y con código de simulación público, se puede usar para medir latencia de inferencia en distintas GPU antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados para el checkpoint `checkpoints/384000` (época 3) en el estudio del autor:

| Escenario | Resultado |
|---|---|
| Laboratorio simulado, test principal (3 pasadas, 60 escenas, 609 manzanas) | 558/609 entregadas |
| Laboratorio simulado, conjunto held-out (609 manzanas) | 534/609 entregadas |
| Fila en espaldera simulada (nunca vista en entrenamiento) | 143/354 |
| Fila densa simulada | 53/294 manzanas objetivo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 879,7 M de parámetros en safetensors, el peso bruto ronda los 1,7 GB en fp16 y los 3,5 GB del repo incluyen checkpoints adicionales.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería poder cargar el modelo en fp16, aunque no se especifican requisitos oficiales.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060, RTX 4070 o superiores), pero no hay confirmación en la información disponible.
- Opciones de despliegue: LeRobot 0.6.2 o superior mediante `lerobot.policies.xvla.modeling_xvla.XVLAPolicy`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faless/harvest_apples_xvla_v2_front | 879,7 M | no aplica | Recolección de manzanas con PiPER | Apache 2.0 | Hugging Face |
| lerobot/xvla-base | no disponible | no aplica | Modelo base VLA de LeRobot | no disponible en la información | Hugging Face |
| AIRLab-POLIMI/xvla-piper-apples-sim | no disponible | no aplica | Checkpoints del estudio original | no disponible en la información | Hugging Face |

No se dispone de datos suficientes para comparar con políticas como ACT o Diffusion Policy en las mismas métricas; la información proporcionada solo cubre el modelo y su base.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación (600 episodios teleoperados); el rendimiento en robot real no está validado en la información disponible.
- Caída notable de rendimiento fuera de distribución: 143/354 en fila en espaldera y 53/294 en fila densa, frente a 558/609 en el test principal.
- Los pesos en la raíz del repositorio corresponden al paso 640k, no al checkpoint `checkpoints/384000` evaluado en el estudio; hay que descargar explícitamente el checkpoint si se quiere reproducir las métricas publicadas.
- Requiere LeRobot 0.6.2 o superior con soporte X-VLA; versiones anteriores no cargarán el modelo.
- Depende de un mapeo de nombres de cámara concreto (`image` frontal, `image2` de muñeca) y de un vector de estado de 8 dimensiones; cualquier discrepancia en la interfaz de observación romperá la inferencia.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales del dataset de origen (`AIRLab-POLIMI/piper-apples-sim-teleop`) en la información disponible.
- Sin datos de sesgos, alucinación o comportamiento en idiomas, al no ser un modelo de lenguaje.
- El modelo tiene 21 descargas y 0 likes en el momento de la consulta; es un checkpoint de investigación, no un artefacto con soporte de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Faless/harvest_apples_xvla_v2_front
- Modelo base: https://huggingface.co/lerobot/xvla-base
- Dataset de ajuste: https://huggingface.co/datasets/AIRLab-POLIMI/piper-apples-sim-teleop
- Repositorio del estudio y código de simulación: https://github.com/AIRLab-POLIMI/LearningToHarvest
- Checkpoint del estudio: https://huggingface.co/AIRLab-POLIMI/xvla-piper-apples-sim
