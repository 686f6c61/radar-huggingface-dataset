# Aditharavind/daksha-smolvla-rl-guard

## Resumen

Daksha smolvla rl guard es la segunda entrega de un sistema robótico de manipulación bimanual construido sobre SmolVLA, un modelo visión-lenguaje-acción (VLA) de la familia Smol de Hugging Face. Lo desarrolla Aditharavind y resuelve una tarea concreta de pick-and-place: un brazo izquierdo de 7 grados de libertad recoge un paquete de una cinta transportadora y lo entrega a un brazo derecho que lo deposita en una caja. El sistema opera a 30 Hz con 16 dimensiones de estado y acción, tres cámaras y dos pinzas.

La relevancia de esta versión no está en el modelo base, sino en la capa de despliegue y en una política de aprendizaje por refuerzo que corrige un fallo observado en el primer test con robot real: los paquetes se recogían pero resbalaban, y no se completó ningún ciclo completo. El autor diagnostica que el RL reproducía el plan del VLA a unas 1,9 veces de velocidad durante los agarres, sin pausa al cerrar los dedos, y añade un "grasp guard" (regla fija sobre la velocidad de reproducción del plan) junto con un modelo de deslizamiento en simulación y un reajuste de la dinámica del brazo.

El repositorio incluye el VLA co-fine-tuned, varias políticas RL entrenadas con PPO, un script de inferencia con modos de reproducción, simulación y robot real vía ROS 2, y utilidades de calibración. Es un artefacto muy específico de investigación en robótica, no un modelo de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción) co-fine-tuned + política RL residual sobre comandos de 16 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (VLA en carpeta LeRobot 0.7.1), .pt (políticas RL) |

## Arquitectura y entrenamiento

El componente principal es un SmolVLA co-fine-tuned (carpeta `model/`, formato LeRobot 0.7.1) que genera planes de acción a partir de imágenes de tres cámaras. Sobre él se entrena una política RL con PPO en un mundo simulado (MuJoCo) que produce un residuo pequeño sobre los 16 comandos del plan, además de la velocidad de reproducción del propio plan. Las políticas RL no reciben entrada de imagen. Se publican tres variantes con distinto límite de jerk (3x, 2x y 1,5x respecto al VLA solo) y una variante en bucle cerrado (`CL3_guard.pt`) que renderiza imágenes en vivo y las pasa por el SmolVLA, siguiendo el método Piper.

La innovación central es el grasp guard, una regla fija aplicada tanto en entrenamiento como en el robot: como máximo 1,0x de velocidad cerca de cualquier evento de pinza (agarre, traspaso y suelta); antes de un cierre, el plan se detiene hasta que el brazo está quieto (máximo 8 ticks); tras un cierre, como máximo 0,25x hasta que la pinza lee un agarre firme (≥ 22 mm), durante un máximo de 1 s; y como máximo 1,5x mientras la pinza sostiene el paquete. Además se incorpora un modelo de deslizamiento en simulación (el paquete cae si la mano supera 0,15 m/s durante el cierre, si recorre más de 4 cm antes de un agarre firme o si acelera por encima de 20 m/s²) y se reajusta la respuesta del brazo a partir del log del robot (`sysid_robot.json`), fijando la latencia del VLA en 2–6 ticks según lo medido en el PC del robot.

## Capacidades

- Generación de planes de acción robóticos bimanuales para pick-and-place sobre cinta transportadora.
- Control de dos brazos de 7 grados de libertad con dos pinzas, estado y acción de 16 dimensiones a 30 Hz.
- Percepción visual mediante tres cámaras integradas en el pipeline del VLA.
- Política RL residual que modula comandos del VLA y la velocidad de reproducción del plan.
- Grasp guard configurable (velocidad de agarre, umbral de firmeza, límites de acarreo).
- Modos de ejecución: reproducción (`replay`), simulación (`fake`) y robot real vía ROS 2 (`robot`).
- Calibración de articulaciones dataset → MuJoCo mediante `joint_map.json`.
- No soporta tool calling, agentes multi-paso, ni capacidades multilingües en el sentido de modelos de lenguaje.

## Casos de uso

- Automatización de líneas de empaquetado: el sistema recoge paquetes de una cinta y los deposita en cajas con dos brazos coordinados, usando el grasp guard para garantizar agarres firmes antes de mover la carga.
- Investigación en manipulación bimanual: sirve como banco de pruebas reproducible para estudiar traspasos entre brazos, con políticas RL y métricas de éxito, ciclo y jerk publicadas.
- Desarrollo de capas de despliegue robótico: `infer_daksha.py` demuestra cómo envolver un VLA con reglas físicas de seguridad y modos de simulación/real antes de tocar hardware.
- Estudio de sim-to-real: el repositorio documenta explícitamente el gap de simulación y ofrece `sysid_robot.json` para reajustar la dinámica del brazo con datos reales.
- Evaluación de políticas RL residuales: las variantes con distinto límite de jerk permiten comparar suavidad frente a velocidad en una tarea concreta.
- Integración en stacks ROS 2: el modo `robot` publica comandos en topics ROS 2, lo que facilita su incorporación en arquitecturas de control existentes.
- Reproducción de experimentos: los scripts de descarga y ejecución permiten repetir el ciclo completo en simulación sin hardware.

## Benchmarks y rendimiento

Resultados publicados por el autor en 23 episodios retenidos con ciclo completo pick → traspaso → suelta, 2 repeticiones cada uno, con dinámica del robot, modelo de deslizamiento y grasp guard activos. La métrica "in bin (sim)" procede de una escena cinemática MuJoCo; cada episodio vale unos 4 puntos, por lo que deben compararse las filas entre sí y no como tasas absolutas.

| Candidato | In bin (sim) | Recogido | Traspasado | Soltado | Ciclo (s) | Jerk (°) | Jerk vs VLA |
|---|---|---|---|---|---|---|---|
| VLA solo (cft) | 43,5% | 96% | 70% | 48% | 19,5 | 0,0385 | 1,00x |
| cft + L_j30 (principal) | 52,2% | 96% | 70% | 43% | 16,4 | 0,0493 | 1,28x |
| cft + L_j20 | 52,2% | 91% | 61% | 39% | 16,7 | 0,0488 | 1,27x |
| cft + L_j15 | 43,5% | 96% | 61% | 52% | 16,5 | 0,0486 | 1,26x |
| cft + CL3_guard | 39,1% | 96% | 65% | 57% | 15,4 | 0,0624 | 1,62x |
| cft + CL_cft_piper (primera entrega, guard on) | 26,1% | 91% | 43% | 65% | 15,8 | 0,0614 | 1,59x |

Referencias: el ciclo de demostración humana es de 17,1 s; el jerk de los comandos de demostración humana es 0,080°; el modelo crudo sin capa de despliegue alcanza 0,485° de jerk. La política principal mejora al VLA solo en "in bin" (52% frente a 43%), reduce el ciclo un 16% (16,4 s frente a 19,5 s) y queda un 38% por debajo del jerk de las demostraciones humanas. Es más lenta que la primera entrega (10,4 s en simulación), decisión deliberada para priorizar agarres fiables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,9 GB, lo que da una cota inferior del espacio en disco, pero no se publican requisitos de memoria de GPU.
- GPU recomendadas: no disponible. El autor no especifica hardware de entrenamiento ni de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: script propio `infer_daksha.py` con modos `replay`, `fake` y `robot` (ROS 2); VLA en formato LeRobot 0.7.1; políticas RL en PyTorch (`.pt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el sistema opera a 30 Hz; la latencia del VLA se fija en 2–6 ticks según mediciones en el PC del robot. No se publican cifras de throughput adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Aditharavind/daksha-smolvla-rl-guard | SmolVLA + RL + grasp guard | no disponible | no disponible | Pick-and-place bimanual | no disponible | Hugging Face |
| Aditharavind/daksha-smolvla-rl (primera entrega) | SmolVLA + RL en bucle cerrado | no disponible | no disponible | Pick-and-place bimanual | no disponible | Hugging Face |
| aiengineer56/conveyor_207_deksha (modelo base) | SmolVLA co-fine-tuned | no disponible | no disponible | Tarea de cinta transportadora | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría fuera de la propia familia del autor; la comparación se limita a las variantes internas publicadas.

## Limitaciones y advertencias

- El propio autor reconoce un gap de simulación: el mundo simulado reproduce planes precalculados a partir de las imágenes de demostración y no captura todos los fallos de agarre del robot real; el grasp guard mitiga esto porque limita físicamente la velocidad en los agarres, pero no elimina el riesgo.
- Solo se ha validado en una tarea muy concreta (cinta transportadora → caja) con una configuración de hardware específica (2 brazos de 7 DOF, 2 pinzas, 3 cámaras, 30 Hz); no hay evidencia de generalización a otras tareas o robots.
- La tasa de éxito en simulación es modesta (52,2% en la política principal) y se mide en una escena cinemática con reglas de agarre y deslizamiento; no debe interpretarse como tasa absoluta de éxito en el robot.
- El modelo base es un fine-tune de `aiengineer56/conveyor_207_deksha`; hereda sus sesgos y limitaciones, que no se documentan.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- No se documentan idiomas soportados ni capacidades de lenguaje natural; el sistema es un VLA orientado a acción, no un modelo conversacional.
- Las políticas RL no reciben entrada de imagen (salvo la variante en bucle cerrado), lo que limita su capacidad de reacción ante cambios visuales no previstos.
- El rendimiento es más lento que la primera entrega por decisión de diseño; no debe esperarse velocidad de producción sin trabajo adicional.
- Riesgo de alucinación en el sentido de planes de acción inválidos o no ejecutables: el VLA puede generar comandos que el grasp guard debe filtrar; desactivar el guard (`--grasp-guard off`) se marca explícitamente como no recomendado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aditharavind/daksha-smolvla-rl-guard
- Primera entrega: https://huggingface.co/Aditharavind/daksha-smolvla-rl
- Modelo base: https://huggingface.co/aiengineer56/conveyor_207_deksha
- LeRobot (librería): no se proporciona enlace en la información disponible
- SmolVLA (modelo original): no se proporciona enlace en la información disponible
- Artículo o blog del autor: no disponible
- Repositorio de código adicional: no disponible
