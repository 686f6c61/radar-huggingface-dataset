# giuvilasvito/microduck-moonwalk

## Resumen

microduck-moonwalk es una política de control por refuerzo (reinforcement learning) para el robot bípedo Microduck de Pollen Robotics, publicada por el usuario giuvilasvito. Implementa una habilidad de "moonwalk": el robot se desliza hacia atrás durante más de 5 segundos, apoyando un pie sobre la punta con el talón elevado (33–35°) mientras el otro pie se desliza plano hacia atrás unos 5 cm por deslizamiento, a dos deslizamientos por segundo. Tras la fase de deslizamiento, una red de parada de 2 segundos junta los pies, mantiene el rumbo y devuelve el control a la red de bipedestación.

El artefacto principal es un único grafo ONNX (`policy.onnx`) que compone dos redes entrenadas por separado: una red de marcha (moonwalk-v195, a 50 Hz) y una red de parada (moonwalk-v258, a 20 Hz), con normalizador integrado en el grafo. La entrada son 61 observaciones y la salida 14 acciones. El modelo está entrenado con PPO (rsl_rl) sobre el entorno `pollen-robotics/microduck_rl` en MuJoCo Warp / mjlab.

Es relevante porque documenta de forma inusualmente transparente el proceso completo de una habilidad de locomoción aprendida, incluyendo las condiciones de simulación (fricción de suelas, holgura de engranajes, ruido de observación), los resultados medidos y los riesgos conocidos al transferir a hardware real. El autor advierte explícitamente de que solo se ha probado en simulación y nunca en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (MLP, red neuronal) compuesta en un grafo ONNX con dos subredes: marcha (moonwalk-v195 @ 50 Hz) y parada (moonwalk-v258 @ 20 Hz) |
| Parametros totales | No disponible (no se indica el número de parámetros de las redes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 61 observaciones, salida de 14 acciones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con PPO mediante la librería rsl_rl sobre el entorno `pollen-robotics/microduck_rl` (familia de tareas `Mjlab-Moonwalk-Clock-…`), ejecutado en mjlab / MuJoCo Warp con actuadores BAM XL330 simulados, 2° de holgura de engranajes, ruido de observación y randomización de dominio. El entrenamiento se realizó en local con TensorBoard (sin wandb) sobre cambios locales de la rama `develop` (commit b02fdea4) que no estaban integrados en upstream en el momento de la publicación.

La red de marcha imita una referencia cinemática generada por IK (`moonwalk_reference_glide_h45to30_s15.npz`: talón de 45° a 30°, zancada de 1,5 cm, centro de masas dentro del polígono de apoyo en cada fotograma), con recompensas de seguimiento de rumbo, simetría, uso de "zapatos" (fricción de suela), holgura de engranajes y un rango de μ de suela para el desplazamiento. La red de parada se entrena con una señal de parada (slots de fase a cero durante 2 s) y se recompensa por mantener el rumbo, bloquear el yaw de los pies, terminar en la pose de reposo de la red de bipedestación y hacerlo sobre suelas más adherentes. El grafo ONNX enruta entre ambas redes según `|obs[48:50]|² < 0.25`.

## Capacidades

- Locomoción bípeda aprendida: deslizamiento hacia atrás ("moonwalk") de más de 5 s con patrón de talón elevado y deslizamiento plano del pie contrario.
- Parada controlada de 2 s que junta los pies, mantiene el rumbo y cede el control a la red de bipedestación.
- Seguimiento de rumbo mediante observación de error de heading inyectada en el tercer slot de twist.
- Composición de dos políticas en un único grafo ONNX con normalizador integrado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un controlador de bajo nivel para un robot concreto.

## Casos de uso

- Investigación en locomoción bípeda: sirve como caso de estudio reproducible de cómo se compone una habilidad cíclica (marcha) con una habilidad transitoria (parada) entrenadas por separado y empaquetadas en un grafo ONNX.
- Demostración de habilidades en Microduck: el autor lo publica para que alguien con un robot físico pueda probar la habilidad, siempre que añada las "moonwalk shoes" (cinta de PTFE en las suelas y tira de goma en las puntas) y un daemon robotd con las claves `ground_pick_*` necesarias.
- Banco de pruebas de transferencia sim-a-real: los riesgos documentados (latencia de bucle, fricción de suelo, modelo de actuadores) lo convierten en un caso útil para medir la brecha entre simulación y hardware.
- Base para entrenamiento de habilidades relacionadas: el pipeline (referencia IK, recompensas de rumbo y simetría, randomización de fricción) es reutilizable para otras habilidades cíclicas del mismo robot.
- Evaluación de robustez frente a latencia: el autor documenta que la marcha sobrevive a +20 ms de retardo observación→acción pero falla mayoritariamente a +40 ms, lo que permite usar el modelo como test de latencia del bucle de control.
- Estudio de composición de políticas: la experiencia de que una red única que marcha y para perdía la marcha, frente a dos redes separadas, es un resultado metodológico aplicable a otros controladores.

## Benchmarks y rendimiento

Resultados en simulación (mjlab / MuJoCo Warp, actuadores BAM XL330, 2° de holgura, ruido de observación y randomización de dominio, sin empujones; 128 robots por celda, ninguno cayó):

| Metrica | Valor |
|---|---|
| Desplazamiento en deslizamiento (5 s) | −0,22 a −0,30 m con μ de suela 0,12–0,40 |
| Rumbo tras parada y bipedestación, μ 0,12 | mediana 2,04° / 1,53° (seed 0 / seed 1); 88 / 90 % ≤ 5° |
| Rumbo tras parada y bipedestación, μ 0,25 | mediana 1,92° / 2,23°; 88 / 85 % ≤ 5° |
| Rumbo tras parada y bipedestación, μ 0,40 | mediana 2,28° / 2,79°; 77 / 78 % ≤ 5° |
| Señal de parada tardía (5,25 s, μ 0,12) | mediana 2,35°; 85 % ≤ 5° |
| A través del daemon real (robotd 0.17.8, parada a 5,0 s) | mediana 1,45°, peor 2,7°, 10/10 ≤ 5° |
| A través del daemon real (parada a 5,25 s) | mediana 4,8°, 5/10 ≤ 5° |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el grafo ONNX es un controlador de bajo nivel de 61 entradas y 14 salidas, por lo que el requisito de cómputo es mínimo (CPU suficiente).
- GPU recomendadas: no aplica; la inferencia del grafo ONNX no requiere GPU. El entrenamiento se realizó en mjlab / MuJoCo Warp, que sí aprovecha GPU, pero no se especifican modelos concretos.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: runtime ONNX en el daemon `robotd` de Microduck (`robotctl policy load ground_pick giuvilasvito/microduck-moonwalk`), con las claves `allow_community`, `ground_pick_period`, `ground_pick_end_phase`, `ground_pick_heading` y `ground_pick_settle_s` en la sección `[policy]` (requiere build de robotd desde la rama del PR pollen-robotics/microduck#628; no están en robotd 0.23.1).
- Latencia y throughput: la marcha sobrevive a +20 ms de retardo observación→acción y falla mayoritariamente a +40 ms (1–4 de 64 supervivientes). No se publican cifras de throughput.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (políticas de RL para el robot Microduck) con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que nunca se ha ejecutado en un robot físico.
- Latencia de bucle: es el primer punto de fallo; con +40 ms de retardo la mayoría de las ejecuciones caen.
- Fricción de suelo: con μ de suela alto (0,40) la parada gira unos −3,5° por sí sola, y el traspaso a la red de bipedestación añade unos +1,5° en todos los valores de μ.
- Actuadores y zapatos son modelos simulados: el ajuste del BAM XL330, la holgura de engranajes y la fricción de las suelas son suposiciones, no medidas reales.
- Requiere "moonwalk shoes" (PTFE en suelas y tira de goma en las puntas) y un suelo liso y duro; sin ellas la habilidad no funciona.
- Requiere un daemon robotd con las claves `ground_pick_*` (PR #628, no integrado en robotd 0.23.1); sin ellas el robot devuelve el control a los 0,7 s, a mitad del deslizamiento.
- La habilidad desactiva el reflejo de caída mientras se ejecuta; el autor recomienda una superficie blanda y tener una mano lista.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Sesgos conocidos: no aplica en el sentido habitual de modelos de lenguaje; el equivalente son las condiciones de entrenamiento (rango de fricción, holgura, ruido) fuera de las cuales el comportamiento no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/giuvilasvito/microduck-moonwalk
- PR de robotd con las claves ground_pick: https://github.com/pollen-robotics/microduck/pull/628
- Repositorio de entrenamiento (referenciado en la model card): `pollen-robotics/microduck_rl` (no se proporciona URL directa en la información disponible)
