# aegean-ai/picovla-d-clawgrab-v6-ppo-400k

## Resumen

picovla-d-clawgrab-v6-ppo-400k es un modelo de vision-language-action (VLA) de tipo política robótica desarrollado por aegean-ai, obtenido mediante ajuste fino con PPO sobre el checkpoint de imitación picovla-d-clawgrab-v6-bc durante 400.000 pasos de simulación. El modelo resuelve una tarea concreta: en el simulador ClawGrab, una máquina de garra de pequeñas dimensiones, recibe una instrucción que nombra uno de tres cuadrados de colores y debe depositar ese cuadrado en la tolva. La observación consiste en una única imagen de 64 x 64 píxeles junto con la instrucción textual.

Con 915.853 parámetros en los pesos, es un modelo extremadamente compacto pensado para investigación en aprendizaje por refuerzo aplicado a control robótico y para validar pipelines de entrenamiento con LeRobot. Su relevancia radica en que demuestra que un VLA de menos de un millón de parámetros puede alcanzar un 75,8% de éxito (media intercuartílica) en la tarea cuando parte de la posición de referencia, superando al experto programado (70,4%) en ese mismo arranque.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) para política robótica; detalles internos no disponibles |
| Parámetros totales | 915.853 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (instrucciones en inglés con vocabulario reducido) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato LeRobot 0.7.1) |

## Arquitectura y entrenamiento

El modelo es una política de visión-lenguaje-acción que consume una imagen de 64 x 64 píxeles y una instrucción textual, y produce acciones de control de la garra. El checkpoint parte del modelo base picovla-d-clawgrab-v6-bc (clonación de política por imitación) y se ajusta con PPO sobre la recompensa de entrega durante 400.000 pasos de simulador. El repositorio incluye los ficheros `training.json` (ajustes, versiones y mediciones) y `scores.json` (resultado de cada episodio de test).

La innovación técnica principal es el propio tamaño del modelo (menos de un millón de parámetros) combinado con un ciclo de imitación seguido de refuerzo por PPO en un entorno simulado reproducible. El entrenamiento se ejecuta mediante el paquete `lerobot_policy_picovla` con el comando `python -m lerobot_policy_picovla.train ppo out --start aegean-ai/picovla-d-clawgrab-v6-bc --start-revision seed0 --seed 0`. No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens ni sobre el uso de RLHF o DPO.

## Capacidades

- Control robótico simulado: ejecuta la tarea ClawGrab de recoger un cuadrado de color nombrado y depositarlo en la tolva.
- Comprensión de instrucciones con vocabulario reducido: interpreta instrucciones que nombran uno de tres cuadrados de colores; rechaza instrucciones con palabras fuera de su vocabulario.
- Procesamiento de visión de baja resolución: consume una imagen de 64 x 64 píxeles por paso.
- Política de acciones continua o discreta (no especificada) para el control de la garra.
- No dispone de soporte documentado de tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio.

## Casos de uso

- Investigación en aprendizaje por refuerzo aplicado a robótica: sirve como banco de pruebas reproducible para comparar algoritmos de RL (PPO frente a otras variantes) sobre una tarea con recompensa clara y un entorno simulado de bajo coste computacional.
- Validación de pipelines de LeRobot: el checkpoint y el entorno ClawGrab permiten verificar la integración de `lerobot[evaluation]==0.7.1` y `lerobot_policy_picovla` en flujos de evaluación automatizados con 500 episodios de test.
- Estudio de la brecha entre imitación y refuerzo: al partir de un checkpoint de clonación de política y ajustar con PPO, permite analizar cuánto mejora el rendimiento al pasar de BC a RL en una tarea de manipulación simulada.
- Evaluación de robustez ante condiciones iniciales: el modelo está entrenado solo desde la posición de referencia, por lo que es útil para medir la degradación al cambiar el arranque (de 75,8% a 9,5% en media intercuartílica).
- Educación y divulgación: por su tamaño (menos de un millón de parámetros) y la simplicidad del entorno, es adecuado para explicar conceptos de VLA, PPO y evaluación por semillas en cursos o talleres.
- Generación de datos sintéticos de evaluación: los ficheros `scores.json` y `training.json` permiten reproducir y auditar los resultados por semilla, útil para estudios de reproducibilidad en aprendizaje automático.

## Benchmarks y rendimiento

Los resultados se evalúan sobre los 500 layouts de test de ClawGrab v6 en el último checkpoint. La métrica es la proporción de episodios que terminan con el cuadrado nombrado en la tolva.

| Revisión | Inicio de referencia | Inicio aleatorio |
|---|---|---|
| seed0 | 78,8% | 8,4% |
| seed1 | 79,6% | 10,0% |
| seed2 | 73,8% | 5,6% |
| seed3 | 74,8% | 11,6% |
| seed4 | 70,6% | 10,0% |
| Media intercuartílica (intervalo 95%) | 75,8% (71,7 a 79,3) | 9,5% (6,5 a 11,1) |
| Experto programado | 70,4% | 80,8% |
| Política aleatoria | 0,0% | 0,0% |

La rama `main` contiene seed0, fijada antes del entrenamiento y no seleccionada por puntuación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 915.853 parámetros en safetensors, el modelo es del orden de unos pocos megabytes, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo RTX 3060 o superior) es suficiente. No se requiere A100 ni H100.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: `lerobot-eval` con `lerobot[evaluation]==0.7.1`, `lerobot_policy_picovla` y `clawgrab` instalados desde el repositorio `pantelis/eng-ai-agents` en el commit `dfdc1dd76343e64249ec0c33d1cb32ad907c8c26`. El entorno se carga desde `aegean-ai/clawgrab-env@e5039c9ca61b95748a6ef9b74ef1b3e150b72413` con `--env.task=clawgrab` y `--env.trust_remote_code=true`.
- Latencia y throughput: no disponibles. La evaluación de referencia usa 500 episodios con `--eval.batch_size=50` y `--seed=0`.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables de la misma categoría (VLA de menos de un millón de parámetros entrenados con PPO en un simulador de garra). La única referencia interna es el checkpoint base de imitación picovla-d-clawgrab-v6-bc, del que este modelo parte, y el experto programado del entorno, cuyos resultados se incluyen en la tabla de benchmarks.

| Modelo | Parámetros | Contexto | Rendimiento (inicio de referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| picovla-d-clawgrab-v6-ppo-400k | 915.853 | no disponible | 75,8% (media intercuartílica) | apache-2.0 | Hugging Face |
| picovla-d-clawgrab-v6-bc (base) | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| Experto programado (ClawGrab) | no aplica | no aplica | 70,4% | no aplica | entorno ClawGrab |

## Limitaciones y advertencias

- Entrenado solo desde la posición de referencia (la garra suspendida sobre la tolva): desde un inicio aleatorio falla en la mayoría de episodios (9,5% de media intercuartílica frente al 80,8% del experto programado).
- Vocabulario de instrucciones muy reducido: rechaza instrucciones con palabras fuera de su vocabulario.
- Funciona únicamente en el simulador ClawGrab, no en un robot real.
- Riesgo de sobreajuste al entorno y a los 500 layouts de test de ClawGrab v6; no hay evidencia de generalización a otras tareas o resoluciones de imagen.
- No se han documentado sesgos, pero al ser un modelo entrenado en un simulador con tres colores y una tarea concreta, su comportamiento fuera de ese dominio no está caracterizado.
- Licencia apache-2.0: permite uso comercial, pero el modelo depende de paquetes externos (`lerobot_policy_picovla`, `clawgrab`) instalados desde un repositorio Git con commit fijo, lo que introduce una dependencia de disponibilidad de ese repositorio.
- Requiere `--env.trust_remote_code=true` para cargar el entorno, lo que implica ejecutar código remoto en la evaluación.
- El repositorio tiene 0,0 GB de tamaño y 1 descarga en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-v6-ppo-400k
- Modelo base (BC): https://huggingface.co/aegean-ai/picovla-d-clawgrab-v6-bc
- Dataset ClawGrab v6: https://huggingface.co/datasets/aegean-ai/clawgrab
- Entorno ClawGrab: https://huggingface.co/aegean-ai/clawgrab-env
- Repositorio de paquetes (lerobot_policy_picovla y clawgrab): https://github.com/pantelis/eng-ai-agents/tree/dfdc1dd76343e64249ec0c33d1cb32ad907c8c26
