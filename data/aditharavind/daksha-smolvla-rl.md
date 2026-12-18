# Aditharavind/daksha-smolvla-rl

## Resumen

`daksha-smolvla-rl` es un paquete de robótica publicado por el usuario Aditharavind sobre Hugging Face, construido alrededor de SmolVLA (un modelo de visión-lenguaje-acción de la familia LeRobot) y afinado para una celda robótica de doble brazo Daksha (2 brazos de 7 grados de libertad, 2 pinzas, estado y acción de 16 dimensiones, 3 cámaras a 30 Hz). La tarea concreta es recoger un paquete de una cinta transportadora con el brazo izquierdo, pasarlo al brazo derecho y depositarlo en una caja.

El repositorio no contiene solo pesos: incluye el modelo SmolVLA co-ajustado, dos políticas de refuerzo (PPO con MLP, sin entrada de imagen) que emiten un residual sobre las acciones del VLA y una velocidad de reproducción del plan, el modelo base para comparativas A/B, una capa de despliegue con suavizado, filtro de seguridad y limitador de velocidad, y tablas de resultados sobre 27 episodios reservados. El tamaño del repositorio es de 1,8 GB y la licencia es Apache 2.0.

Su relevancia es metodológica más que de rendimiento bruto: documenta de forma reproducible cómo combinar imitación (co-fine-tuning con datos reales y datos renderizados en MuJoCo), una capa de despliegue sin entrenamiento y RL sobre planes precalculados, con métricas explícitas de éxito, velocidad y jerk. El autor seleccionó la variante `cft+CL_cft_piper` por ser la más rápida (ciclo de 10,4 s frente a 17,1 s de la demo humana), a costa de un aumento del jerk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción, librería LeRobot 0.7.1) + política RL PPO con MLP sin entrada de imagen |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje de propósito general; opera sobre observaciones de 3 cámaras y estado de 16 dimensiones a 30 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta LeRobot 0.7.1) y `rl_policy.pt` (PyTorch) |
| Modelo base | aiengineer56/conveyor_207_deksha |
| Dataset de entrenamiento | aiengineer56/daksha_conveyor_dataset |
| Tamaño del repositorio | 1,8 GB |
| Pipeline | robotics |
| Hardware robótico objetivo | Daksha de doble brazo: 2 × 7-DOF + 2 pinzas, 16-dim estado/acción, 3 cámaras, 30 Hz |

## Arquitectura y entrenamiento

El componente principal es un SmolVLA co-ajustado (receta Piper): se partió del modelo base `aiengineer56/conveyor_207_deksha` y se afinó sobre el dataset real más las mismas demos re-renderizadas en una escena MuJoCo de la celda, usando el mapa de articulaciones calibrado, una cámara de pecho ajustada a la vista real y las cámaras de muñeca. Los ajustes fueron 15.000 pasos, batch 16, learning rate 2e-5 con decaimiento coseno hasta 0,1x y fracción de simulación de 0,3. Los 27 episodios reservados (índices 0, 10, …, 260) no se usaron en entrenamiento.

Sobre ese modelo se añaden dos capas. Primero, una capa de despliegue sin entrenamiento que aplica 6 pasos de denoising, chunking en tiempo real, suavizado gaussiano del plan, crossfade al cambiar de plan, filtro de seguridad, protección de motores con límites de velocidad y aceleración y frenado, y un gobernador de velocidad; en reproducción abierta de 5 episodios redujo el jerk de 0,485° a 0,054° (−89%), la aceleración articular pico de 211 a 26,7 rad/s² y la latencia del VLA de 399 ms a 249 ms (−38%). Segundo, una política RL (PPO, MLP, sin imagen) que emite un residual sobre los 16 comandos y la velocidad de reproducción del plan, entrenada en un «mundo de reproducción» construido con 268 demos reales, con el jerk como restricción dura medida en un rollout de sonda determinista. La variante seleccionada, `cft+CL_cft_piper`, es de bucle cerrado: ejecuta SmolVLA sobre imágenes de cámara renderizadas en vivo durante el entrenamiento en lugar de planes precalculados.

## Capacidades

- Control robótico de manipulación bimanual para la tarea paquete → traspaso → caja sobre la celda Daksha.
- Generación de comandos articulares de 16 dimensiones (2 brazos de 7-DOF y 2 pinzas) a 30 Hz a partir de 3 cámaras y del estado actual.
- Planificación de acción por chunks con 6 pasos de denoising y reproducción con crossfade entre planes.
- Modulación de velocidad del plan mediante la política RL (hasta 1,65x en la parte del ciclo marcada por el robot).
- Filtrado de seguridad y limitación de velocidad y aceleración integrados en la capa de despliegue.
- Ejecución en tres modos: `replay`, `fake` y `robot` mediante ROS 2.
- Calibración dataset → MuJoCo mediante `sysid.json` y `joint_map.json`.
- No dispone de capacidades de lenguaje natural, visión general, tool calling ni razonamiento multilingüe: es un modelo de política robótica, no un LLM conversacional.

## Casos de uso

- Automatización de clasificación en cinta transportadora: el modelo ejecuta el ciclo completo de recogida, traspaso entre brazos y depósito en caja sobre la celda Daksha, con la capa de despliegue limitando velocidad y aceleración para proteger los motores.
- Investigación en RL sobre políticas VLA: el repositorio sirve como banco de pruebas reproducible para comparar RL en bucle abierto sobre planes precalculados frente a RL en bucle cerrado con renderizado en vivo, con 12 candidatos y métricas tabuladas.
- Desarrollo de capas de despliegue para robots reales: el código `infer_daksha.py` y los ajustes de `sysid.json` y `joint_map.json` permiten reutilizar el suavizado, el filtro de seguridad y el gobernador de velocidad en otros modelos VLA de la misma celda.
- Evaluación A/B de ajuste fino con datos simulados: el repositorio incluye el modelo base y `rl_policy_base.pt` para medir el efecto del co-fine-tuning con datos renderizados en MuJoCo frente a datos exclusivamente reales.
- Prototipado de control bimanual con ROS 2 Humble: los modos `fake` y `robot` permiten validar la integración con `rclpy`, `sensor_msgs` y `trajectory_msgs` antes de mover hardware.
- Análisis de compromiso velocidad–suavidad en producción: las tablas de `results/` permiten elegir entre variantes conservadoras (por ejemplo `base+C_strict`, 1,01x de velocidad y jerk 0,99x) y la variante rápida seleccionada (1,65x de velocidad y jerk 2,13x).
- Generación de datos sintéticos de la celda: la escena MuJoCo calibrada con cámara de pecho y cámaras de muñeca puede reutilizarse para aumentar demos de entrenamiento.

## Benchmarks y rendimiento

Resultados sobre 27 episodios reservados (la escena simulada usa los 23 que contienen un ciclo completo de recogida, traspaso y depósito). La simulación es cinemática con una regla de agarre; incluso las demos humanas reproducidas con sus propias acciones alcanzan solo ~65 % en esa escena, por lo que los valores deben compararse entre filas y no leerse como tasas absolutas.

| Candidato | En caja (sim) | Recogido | Traspasado | Depositado | Aceleración | Ciclo (s) | Jerk (°) | Jerk vs VLA | Acierto de evento | Elegible |
|---|---|---|---|---|---|---|---|---|---|---|
| base | 34,8 % | 96 % | 57 % | 57 % | 1,00x | 17,1 | 0,0444 | 1,00x | 70,0 % | no |
| base+C_strict | 43,5 % | 96 % | 52 % | 52 % | 1,01x | 16,9 | 0,0442 | 0,99x | 69,5 % | sí |
| base+D_speed | 39,1 % | 96 % | 61 % | 52 % | 1,13x | 15,1 | 0,0496 | 1,12x | 67,3 % | sí |
| base+F_sim_speed | 43,5 % | 87 % | 61 % | 39 % | 1,09x | 15,6 | 0,0479 | 1,08x | 65,9 % | sí |
| base+I_sim_mid | 47,8 % | 96 % | 57 % | 48 % | 1,06x | 16,2 | 0,0471 | 1,06x | 65,0 % | sí |
| cft | 39,1 % | 96 % | 57 % | 57 % | 1,00x | 17,1 | 0,0454 | 1,00x | 59,5 % | sí |
| cft+G_cft_sim | 39,1 % | 96 % | 57 % | 57 % | 1,01x | 16,9 | 0,0451 | 0,99x | 58,2 % | sí |
| cft+H_cft_replay | 43,5 % | 96 % | 57 % | 52 % | 1,13x | 15,1 | 0,0510 | 1,12x | 62,7 % | sí |
| cft+CL_cft_piper (seleccionado) | 34,8 % | 96 % | 52 % | 57 % | 1,65x | 10,4 | 0,0967 | 2,13x | 51,4 % | no |
| cft2 | 34,8 % | 91 % | 52 % | 57 % | 1,00x | 17,1 | 0,0484 | 1,00x | 35,5 % | no |
| cft2+J_cft2_sim | 47,8 % | 78 % | 57 % | 30 % | 1,10x | 15,5 | 0,0529 | 1,09x | 28,6 % | sí |
| cft2+CL2_cft2 | 43,5 % | 87 % | 48 % | 39 % | 1,06x | 16,1 | 0,0526 | 1,09x | 39,5 % | sí |

Comparación del seleccionado frente al VLA solo (mismo modelo): ciclo de 10,4 s frente a 17,1 s (−39 % de tiempo), 35 % frente a 39 % en caja, y jerk de 0,0967° frente a 0,0454° (+113 %). Frente al modelo crudo sin capa de despliegue, el jerk es un 80 % menor; frente a los comandos de la demo humana (0,080°) es un 21 % mayor.

Precisión de imitación en bucle abierto sobre los episodios reservados (6 pasos de denoising):

| Modelo | MAE de brazo | Concordancia de pinza | Jerk del plan |
|---|---|---|---|
| Modelo base | 1,18° | 97,3 % | 0,472° |
| Co-fine-tuned v1 | 1,25° | 97,0 % | 0,584° |
| Co-fine-tuned v2 (receta del base) | 1,59° | 95,6 % | 0,630° |
| Demos humanas | — | — | 0,078° |

## Requisitos de hardware

- GPU CUDA obligatoria para la inferencia del VLA según la model card; no se especifica VRAM mínima.
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,8 GB e incluye el modelo co-ajustado, el modelo base y dos políticas RL, por lo que el peso del VLA es sustancialmente menor que ese total.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Software: Python 3.10, `lerobot==0.7.1`, ROS 2 Humble (`rclpy`, `sensor_msgs`, `trajectory_msgs`, `std_msgs`) para el modo `robot`, y MuJoCo para las escenas simuladas.
- Opciones de despliegue: script propio `infer_daksha.py` con modos `replay`, `fake` y `robot`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de política robótica).
- Latencia: 249 ms con la capa de despliegue frente a 399 ms sin ella (−38 %) en reproducción abierta de 5 episodios.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| daksha-smolvla-rl (este) | SmolVLA + RL PPO sobre celda Daksha | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Resultados detallados en 27 episodios reservados |
| aiengineer56/conveyor_207_deksha | SmolVLA base de la misma celda | no disponible | no disponible | no disponible | Hugging Face (referenciado como base_model) | 34,8 % en caja en la escena cinemática; jerk de plan 0,472° |
| SmolVLA (modelo original de LeRobot) | VLA de propósito general para robótica | no disponible | no disponible | no disponible | Librería LeRobot | No evaluado en esta celda |
| Políticas de imitación clásicas (ACT, Diffusion Policy) | Políticas de imitación | no disponible | no disponible | no disponible | Ecosistema LeRobot | No hay comparación numérica en la información disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la celda Daksha y la tarea paquete → traspaso → caja; no es transferible sin reentrenamiento.
- La variante seleccionada (`cft+CL_cft_piper`) es más rápida pero más brusca: jerk de 0,0967° frente a 0,0454° del VLA solo y 0,080° de las demos humanas (+21 %). El autor recomienda arrancar las pruebas en robot con `--rho-max 1.5` y subir hasta el tope de entrenamiento (2.0, valor por defecto con `--rl`) solo cuando el movimiento parezca seguro.
- La variante seleccionada figura como no elegible en la tabla de resultados (51,4 % de acierto de evento frente a 70,0 % del base).
- La escena MuJoCo de evaluación es cinemática con una regla de agarre y satura en torno al 65 % incluso con demos humanas; las tasas de éxito no deben interpretarse como absolutas.
- El co-fine-tuning con datos simulados no mejoró la precisión de imitación en bucle abierto: el MAE de brazo pasó de 1,18° (base) a 1,25° (v1) y 1,59° (v2), y el jerk del plan empeoró de 0,472° a 0,584° y 0,630°.
- La política RL no usa imagen: depende de los planes precalculados o renderizados del VLA y de la identificación del sistema real, por lo que su robustez ante cambios de iluminación, posición de cámara o piezas distintas no está documentada.
- Requiere ROS 2 Humble y `lerobot==0.7.1` exactos, lo que limita la portabilidad del stack.
- No hay datos publicados sobre sesgos, alucinación, idiomas ni comportamiento fuera de la distribución de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de validación por terceros.
- Licencia Apache 2.0: permite uso comercial con atribución, pero la licencia del modelo base `aiengineer56/conveyor_207_deksha` no está indicada en la información disponible y conviene verificarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aditharavind/daksha-smolvla-rl
- Modelo base: https://huggingface.co/aiengineer56/conveyor_207_deksha
- Dataset: https://huggingface.co/datasets/aiengineer56/daksha_conveyor_dataset
- Librería LeRobot: https://github.com/huggingface/lerobot (referenciada como `library_name: lerobot`, versión 0.7.1)
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
