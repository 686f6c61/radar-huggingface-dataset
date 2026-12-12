# duckyduck369/microduck-hd1910-velstand-djbob

## Resumen

microduck-hd1910-velstand-djbob es una política de control entrenada mediante aprendizaje por refuerzo para un robot cuadrúpedo de tipo Microduck equipado con servos HD-1910. Lo desarrolla el usuario duckyduck369 y se publica en Hugging Face bajo licencia Apache 2.0. El modelo resuelve el problema de locomoción y recuperación tras caída en un robot físico de bajo coste: es capaz de caminar con consignas de velocidad lineal (vx, vy) y velocidad de giro (yaw), y de levantarse por sí mismo tanto si ha caído boca abajo como boca arriba.

El artefacto es una política neuronal exportada en formato ONNX, pensada para ejecutarse a 50 Hz sobre el hardware real con ganancias de servo Kp 8.0 y Kd 20.0. No es un modelo de lenguaje: es un controlador de robótica de refuerzo, con una observación compuesta por el estado de las articulaciones, velocidades, consigna de twist y fase de marcha, y una acción de 14 valores de posición articular en el orden de articulaciones de la política.

Su relevancia actual radica en que empaqueta un pipeline completo y reproducible: incluye el modelo de planta (plant.json) con masas, rangos articulares, modelo de servo y geometría de colisión, el robot simulado en MJCF (robot.xml + assets) y el checkpoint de entrenamiento. Ello permite replicar la evaluación en simulación (256 robots, semilla 0) y desplegar la política en el robot real con el comando `robotctl policy load walk`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (actor-critic, red neuronal) exportada a ONNX; control a 50 Hz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX; se incluye además checkpoint.pt (actor, critic, optimizador) y plant.json / robot.xml |

## Arquitectura y entrenamiento

La política se entrena con un algoritmo actor-critic (checkpoint con actor, crítico y optimizador) sobre la tarea `Mjlab-VelStand-Flat-MicroDuck-HD1910-S2R3-Neck`, en el framework Mjlab, hasta la iteración 10500, lo que equivale a 252.072 pasos de entorno. La arquitectura interna de la red no se detalla en la información disponible; el modelo se distribuye como grafo ONNX listo para inferencia y como checkpoint PyTorch para continuar el entrenamiento.

El entrenamiento emplea una currícula extensa sobre pesos de recompensa y rangos de aleatorización. Destacan la relajación progresiva de la penalización `fall_penalty` (-250 inicial, 0 final), la introducción gradual de términos de recuperación (`recovery_success` de 0 a 10, `fallen_tax` de 0 a -0.5, `com_upward_velocity` de 0 a 2), el aumento del peso de `action_rate_l2` de -0.1 a -1 y la ampliación del rango de pose de cabeza hasta [-1.1, 0.347] en pitch. La aleatorización de centro de masas crece de 0.003 a 0.015 y la de cabeza de 0.003 a 0.01. La ascendencia del modelo es una cadena de calentamientos: `velstand_neck neck_3k` (iteración 10500) sobre `velstand_s2r3b` (7999), `velstand_s2r3` (run 3, 2000) y `s2r3e` (4500). El robot simulado pesa 790.6 g, con suministro de 5.6-6.8 V y una caída de tensión de 0.1-0.5 V/N·m con suelo en 3.5 V; la latencia del servo se modela entre 4 y 10 pasos de física.

## Capacidades

- Locomoción cuadrúpeda con consigna de velocidad lineal (vx, vy) y velocidad angular (yaw) en m/s y rad/s respectivamente.
- Recuperación autónoma tras caída: se levanta tanto boca abajo como boca arriba (éxito 1.0 en ambos casos en evaluación).
- Control de orientación de cabeza y cuello: la política incluye seguimiento de pose de cabeza (`head_pose_tracking`) y sesgo de pose (`head_pose_bias`), con HOME de neck_pitch a 0.569 rad.
- Robustez ante fricción baja y caídas de suministro: sin caídas registradas en los escenarios `walk_falls_low_friction` y `walk_falls_low_supply`.
- Resistencia a empujones durante la marcha: 0.988 de éxito en `push_walking_up_at_end`.
- Ejecución en tiempo real sobre hardware físico a 50 Hz con servos HD-1910.
- No soporta tool calling, agentes multi-paso, visión, audio ni capacidades multilingües: es un controlador motor, no un modelo generativo.

## Casos de uso

- Locomoción autónoma de un robot cuadrúpedo de bajo coste: la política recibe consignas de twist (vx, vy, yaw) y genera posiciones articulares a 50 Hz, lo que permite integrarla en un bucle de navegación de alto nivel que envíe comandos de velocidad.
- Recuperación tras caída en operación real: dado que `getup_facedown_success` y `getup_faceup_success` valen 1.0 y el tiempo de levantamiento boca abajo es de 0.44 s, el robot puede reincorporarse sin intervención humana tras un tropiezo, algo crítico en despliegues desatendidos.
- Investigación en aprendizaje por refuerzo sim-a-real: el paquete incluye `plant.json` con masas, rangos, modelo de servo y geometría, además de `robot.xml`, lo que permite reproducir la simulación en MuJoCo y comparar políticas bajo las mismas condiciones.
- Docencia y prototipado de robótica: el modelo sirve como ejemplo completo de pipeline (entrenamiento, exportación ONNX, evaluación con 256 robots y despliegue con `robotctl`) para cursos de control y RL.
- Pruebas de robustez frente a perturbaciones: los escenarios de baja fricción, bajo suministro y empujón permiten validar la política antes de llevarla al robot físico, reduciendo el riesgo de dañar el hardware.
- Base para fine-tuning o continuación de entrenamiento: al incluir `checkpoint.pt` con actor, crítico y optimizador, un equipo puede reanudar el entrenamiento desde la iteración 10500 y adaptar la política a otra planta o a nuevas tareas.
- Control de cuello y cabeza en tareas de percepción: el seguimiento de pose de cabeza con HOME a 0.569 rad permite orientar una cámara montada en el cuello mientras el robot camina.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (evaluación `velstand eval v1.0`, 256 robots, semilla 0). Ninguno está verificado de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| getup_facedown_success | 1.0 |
| getup_faceup_success | 1.0 |
| getup_facedown_time_s | 0.44 s |
| yaw_+0.3_achieved | 0.258 |
| yaw_-0.3_achieved | -0.331 |
| vx_0.2_achieved | 0.186 |
| walk_falls_low_friction | 0.0 |
| walk_falls_low_supply | 0.0 |
| push_walking_up_at_end | 0.988 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y la política es un grafo ONNX de tamaño reducido, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; al tratarse de una política de control a 50 Hz, una GPU integrada o una CPU moderna bastan para cumplir el ciclo de control.
- Cabe en GPU consumer: sí, con margen amplio; también en placas embebidas tipo Raspberry Pi o Jetson, siempre que se valide la latencia del runtime ONNX.
- Opciones de despliegue: ONNX Runtime para la política, MuJoCo (`python -m mujoco.viewer --mjcf robot.xml`) para simulación, y `robotctl` (`robotctl policy load walk duckyduck369/microduck-hd1910-velstand-djbob`) para el robot real.
- Latencia y throughput: la política debe ejecutarse a 50 Hz (20 ms por ciclo); la latencia del servo se modela en 4-10 pasos de física. No se publican cifras de throughput del runtime ONNX.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma familia o categoría en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-hd1910-velstand-djbob | no disponible | no aplica | getup 1.0 / 0.44 s; push 0.988 | Apache 2.0 | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en todas las métricas).
- La política está entrenada para una planta concreta (hash `8cab365632f68d40`, servo `hd1910_m6_2026-10-10.json`, 790.6 g); cambios de masas, servos o geometría pueden degradar el comportamiento.
- El rango de suministro entrenado es 5.6-6.8 V (pack 2S antiguo); fuera de ese rango el rendimiento no está garantizado.
- Las consignas deben recortarse al rango articular; el firmware lo hace, pero un integrador que omita ese recorte puede generar comandos inválidos.
- El seguimiento de yaw y vx presenta error: para consigna yaw +0.3 se alcanza 0.258 y para vx 0.2 se alcanza 0.186, por lo que no debe esperarse un tracking exacto.
- El modelo no es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión ni multilingües, y no admite tool calling ni razonamiento multi-paso.
- No se detalla la arquitectura interna de la red ni el número de parámetros, lo que dificulta el análisis de capacidad y la comparación con otras políticas.
- El código de entrenamiento (rama local `hd1910-s2r3`, commit `a47c8aa6e`) no está publicado, lo que limita la reproducibilidad completa del pipeline.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en hardware distinto al modelado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckyduck369/microduck-hd1910-velstand-djbob
- Vídeo de replay: https://huggingface.co/duckyduck369/microduck-hd1910-velstand-djbob/resolve/main/replay.mp4
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
