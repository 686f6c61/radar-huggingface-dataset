# aegean-ai/picovla-d-clawgrab-v6-grpo-g4

## Resumen

picovla-d-clawgrab-v6-grpo-g4 es un checkpoint de política vision-language-action (VLA) desarrollado por aegean-ai, ajustado con GRPO (Group Relative Policy Optimization) sobre una recompensa de entrega en el simulador ClawGrab. Parte de la política clonada por comportamiento picovla-d-clawgrab-v6-bc y se ha entrenado durante 400.000 pasos de simulador con grupos de 4 episodios. El modelo resuelve una tarea concreta: una instrucción nombra uno de tres cuadrados de color y la política debe depositar ese cuadrado en la tolva de una máquina de garra simulada.

La arquitectura es una política VLA pequeña (915.853 parámetros en los pesos completos según los metadatos del Hub) que recibe una única imagen de 64 x 64 píxeles junto con la instrucción textual. Su relevancia es metodológica más que de escala: sirve como banco de pruebas reproducible para evaluar ajuste por refuerzo (GRPO) en políticas robóticas de visión-lenguaje-acción, con resultados medidos sobre 500 layouts de test y comparados frente a un experto programado y una política aleatoria.

El checkpoint se distribuye en formato LeRobot 0.7.1 y requiere paquetes adicionales para su evaluación. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política vision-language-action (VLA) sobre LeRobot; detalles internos de la red no disponibles |
| Parametros totales | 915.853 (pesos completos según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: una imagen de 64 x 64 píxeles e instrucción textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (vocabulario de instrucciones muy reducido, según el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato LeRobot 0.7.1) |

## Arquitectura y entrenamiento

El modelo es una política VLA de pequeño tamaño orientada a control robótico en simulación. Recibe como entrada una imagen de 64 x 64 píxeles y una instrucción en lenguaje natural que identifica uno de tres cuadrados de color, y produce acciones para la garra de la máquina simulada ClawGrab. No se dispone de detalles sobre el backbone visual, el codificador de texto ni la cabeza de acciones en la información proporcionada.

El entrenamiento consta de dos fases: primero un clonado por comportamiento (checkpoint base picovla-d-clawgrab-v6-bc, revisión seed0), y después un ajuste con GRPO sobre la recompensa de entrega, con grupos de 4 episodios y 400.000 pasos de simulador. Se entrenaron cinco semillas (seed0 a seed4); la rama `main` contiene seed0, fijada antes del entrenamiento y no seleccionada por puntuación. Los ficheros `training.json` y `scores.json` del repositorio registran ajustes, versiones y resultados por episodio de test.

## Capacidades

- Control robótico simulado: ejecuta la tarea de coger un cuadrado de color indicado y soltarlo en la tolva de una máquina de garra.
- Comprensión de instrucciones con vocabulario reducido: acepta instrucciones que nombran uno de tres cuadrados de color; rechaza palabras fuera de su vocabulario.
- Política condicionada por visión: procesa una imagen de 64 x 64 píxeles junto con la instrucción.
- Evaluación reproducible: integración con LeRobot 0.7.1 y el entorno ClawGrab para ejecutar 500 episodios de test.
- No dispone de generación de texto, tool calling, capacidades de agente, multilingüismo ni modos de razonamiento, según la información disponible.

## Casos de uso

- Evaluación de métodos de RL para políticas robóticas: el checkpoint permite reproducir el ajuste con GRPO (`python -m lerobot_policy_picovla.train grpo out --start aegean-ai/picovla-d-clawgrab-v6-bc --start-revision seed0 --seed 0 --set group=4`) y comparar frente al clonado por comportamiento y al experto programado en los 500 layouts de test.
- Banco de pruebas de investigación en VLA de bajo coste: con menos de un millón de parámetros y observaciones de 64 x 64, se puede entrenar y evaluar en hardware modesto, lo que facilita experimentos de ablación sobre recompensas y tamaños de grupo.
- Estudio de robustez ante condiciones iniciales: el contraste entre inicio de referencia (79,6 % de éxito intercuartílico) e inicio aleatorio (8,2 %) lo convierte en un caso de análisis de generalización fuera de la distribución de entrenamiento.
- Validación de pipelines LeRobot: sirve para verificar la integración de `lerobot[evaluation]==0.7.1` con políticas personalizadas (`lerobot_policy_picovla`) y entornos remotos vía `envhub` con `trust_remote_code`.
- Referencia para comparación de políticas: el experto programado (70,4 % desde inicio de referencia) y la política aleatoria (0,0 %) proporcionan líneas base cuantitativas para calibrar nuevas políticas en la misma tarea.
- Docencia y demostraciones de RL en robótica: la tarea de garra con tres cuadrados y recompensa binaria de entrega es un escenario acotado para ilustrar GRPO con grupos de episodios.

## Benchmarks y rendimiento

Resultados sobre los 500 layouts de test de ClawGrab v6 en el último checkpoint. La métrica es la proporción de episodios que terminan con el cuadrado nombrado en la tolva.

| Revisión | Inicio de referencia | Inicio aleatorio |
|---|---|---|
| seed0 | 77,6 % | 9,2 % |
| seed1 | 82,4 % | 7,0 % |
| seed2 | 81,0 % | 5,6 % |
| seed3 | 75,8 % | 8,8 % |
| seed4 | 80,2 % | 8,8 % |
| Media intercuartílica (intervalo del 95 %) | 79,6 % (76,4 a 81,9) | 8,2 % (6,1 a 9,1) |
| Experto programado | 70,4 % | 80,8 % |
| Política aleatoria | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 915.853 parámetros y observaciones de 64 x 64, el checkpoint es de tamaño muy reducido.
- GPU recomendadas: no disponibles; no se especifican requisitos de GPU en la model card.
- GPU de consumo: no se indica compatibilidad explícita; el tamaño del modelo y de las observaciones sugiere que no requiere hardware de datacenter, pero no hay confirmación del autor.
- Opciones de despliegue: LeRobot 0.7.1 con `lerobot[evaluation]==0.7.1`, el paquete `lerobot_policy_picovla` y el paquete `clawgrab` desde el repositorio `pantelis/eng-ai-agents` (commit `dfdc1dd76343e64249ec0c33d1cb32ad907c8c26`); evaluación vía `lerobot-eval` con el entorno `aegean-ai/clawgrab-env@e5039c9ca61b95748a6ef9b74ef1b3e150b72413` y `--env.trust_remote_code=true`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en ClawGrab v6 (inicio de referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| picovla-d-clawgrab-v6-grpo-g4 | 915.853 | Imagen 64 x 64 + instrucción | 79,6 % (media intercuartílica, 5 semillas) | Apache 2.0 | Hugging Face (aegean-ai) |
| picovla-d-clawgrab-v6-bc | No disponible | Imagen 64 x 64 + instrucción | No disponible en la información proporcionada (es el punto de partida del GRPO) | Apache 2.0 (según el repositorio base) | Hugging Face (aegean-ai) |
| Experto programado (scripted expert) | No aplica (política programada) | Estado del simulador | 70,4 % (inicio de referencia); 80,8 % (inicio aleatorio) | No disponible | Incluido en el entorno ClawGrab |
| Política aleatoria | No aplica | No aplica | 0,0 % en ambos inicios | No disponible | Línea base del entorno |

No se dispone de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo desde el inicio de referencia (garra suspendida sobre la tolva): desde inicio aleatorio falla en la mayoría de episodios (8,2 % de éxito).
- Vocabulario de instrucciones muy limitado: rechaza instrucciones con palabras fuera de su vocabulario.
- Funciona únicamente en el simulador ClawGrab; el autor indica explícitamente que no sirve para un robot real.
- Dependencias de evaluación no estándar: requiere instalar paquetes desde un commit concreto de un repositorio de GitHub y ejecutar el entorno con `trust_remote_code=true`, lo que implica ejecutar código remoto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto libre); el fallo se manifiesta como acciones que no completan la tarea.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las dependencias externas (`lerobot_policy_picovla`, `clawgrab`) tienen sus propias licencias no especificadas en la información disponible.
- Repositorio con 1 descarga y 0 likes en el momento de la consulta; el tamaño del repo figura como 0.0 GB en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-v6-grpo-g4
- Modelo base (clonado por comportamiento): https://huggingface.co/aegean-ai/picovla-d-clawgrab-v6-bc
- Dataset ClawGrab v6: https://huggingface.co/datasets/aegean-ai/clawgrab
- Entorno ClawGrab: https://huggingface.co/aegean-ai/clawgrab-env (revisión `e5039c9ca61b95748a6ef9b74ef1b3e150b72413`)
- Repositorio con los paquetes `lerobot_policy_picovla` y `clawgrab`: https://github.com/pantelis/eng-ai-agents (commit `dfdc1dd76343e64249ec0c33d1cb32ad907c8c26`)
