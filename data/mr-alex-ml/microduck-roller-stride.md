# Mr-Alex-ml/microduck-roller-stride

## Resumen

Microduck roller stride es una política de aprendizaje por refuerzo (RL) para el robot bípedo Microduck de Pollen Robotics equipado con patines en línea. En lugar de mantener ambos pies en el suelo, la política alterna las piernas como lo haría un patinador: rueda, empuja con una pierna, se equilibra sobre la otra y cambia. El modelo lo publica el usuario Mr-Alex-ml en Hugging Face bajo el identificador `Mr-Alex-ml/microduck-roller-stride`.

La política se entrenó con PPO en el simulador mjlab (MuJoCo Warp), con 4096 entornos en paralelo durante 1700 iteraciones. El artefacto final es un grafo ONNX (`policy.onnx`, iteración 1699) que consume 65 observaciones y devuelve 15 acciones a 50 Hz, con la normalización de observaciones ya embebida. Alcanza 0,44-0,49 m/s en simulación sin caídas en 12 arranques de 8 segundos, aunque con limitaciones claras: ignora la velocidad solicitada, deriva lateralmente y no ha sido probada en hardware real.

Su relevancia radica en que documenta de forma transparente un caso de locomoción dinámica con RL sobre un robot open source de bajo coste, incluyendo el código de entrenamiento, la función de recompensa y el análisis de sensibilidad al rozamiento de las ruedas. Es un punto de partida reproducible para quien quiera experimentar con control de robots bípedos sobre ruedas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para RL (PPO); arquitectura interna de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 65 valores a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico, no de lenguaje) |
| Licencia | Apache 2.0 (vídeos bajo CC BY-NC-SA 4.0 por los modelos 3D de Pollen Robotics) |
| Formato de pesos | ONNX (`policy.onnx`); código de entrenamiento en Python |

## Arquitectura y entrenamiento

La política es una red entrenada con PPO (Proximal Policy Optimization) que mapea 65 observaciones a 15 acciones a 50 Hz con escala de acción 1,0. Dos de las observaciones (índices 58 y 59) no son comandos de pose corporal, sino un metrónomo sinusoidal que indica a la red en qué fase del ciclo de patinaje se encuentra: `angle = 2π · (step % 140) / 140`, con salidas `sin(angle)` y `cos(angle)`. La normalización de observaciones está embebida dentro del propio fichero ONNX.

El entrenamiento se realizó en mjlab (MuJoCo Warp) partiendo de la tarea de patinaje de `microduck_rl` de Pollen Robotics, con 4096 robots en paralelo durante 1700 iteraciones. La recompensa principal premia coincidir con la pose que señala el metrónomo; sin término de velocidad solo se paga el 20% de la recompensa. El 95% de los intentos comenzaban ya rodando en una pose aleatoria del ciclo (80% a partir de la iteración 1000). Se aplicó aleatorización de dominio sobre centro de masas, masa corporal, fricción de servos, retardos de sensores, voltaje de batería, empujones y fricción de ruedas. Para que las ruedas rueden de forma realista se sustituyeron las mallas facetadas originales por elipsoides suaves.

## Capacidades

- Locomoción bípeda sobre patines en línea: alternancia de piernas con fases de rodadura, empuje y equilibrio.
- Seguimiento de un ciclo de patinaje de 140 poses de referencia sincronizado mediante metrónomo sinusoidal.
- Arranque desde posición de pie normal hasta velocidad de crucero (0,44 m/s en el segundo 2, luego 0,44-0,49 m/s).
- Estabilidad en simulación: ninguna caída en 12 arranques rodantes de 8 s.
- Control a 50 Hz con 65 observaciones y 15 acciones, compatible con el runner de `microduck_rl`.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es una política de control numérico.
- No soporta comandos de velocidad efectivos, parada ni giro (limitaciones documentadas por el autor).

## Casos de uso

- Investigación en locomoción dinámica con RL: usar la política y su código de entrenamiento (`toe_push.py`, `ride_poses.py`) como banco de pruebas para estudiar recompensas basadas en fase y metrónomos en robots bípedos.
- Reproducción de experimentos de sim-to-real: el paquete incluye aleatorización de dominio y análisis de sensibilidad a la fricción, útil para diseñar protocolos de transferencia a hardware antes de tocar el robot físico.
- Docencia y formación en robótica: el repositorio permite ejecutar la política en MuJoCo con `play.py` (modo ventana o headless) y observar métricas de velocidad y ciclo sin necesidad de hardware.
- Desarrollo de tareas derivadas en `microduck_rl`: el autor indica cómo registrar nuevas tareas (`Mjlab-Velocity-Flat-MicroDuck-Rollers-ToePush`) copiando los ficheros de entrenamiento, lo que sirve de plantilla para experimentos propios.
- Comparación de políticas de patinaje: junto con `microduck-roller-turn` y la política previa `bluepanda/microduck-rollerblade`, permite estudiar distintas estrategias de control sobre el mismo robot.
- Análisis de robustez al rozamiento: la tabla de velocidad frente a fricción del rodamiento (0,0005 / 0,001 / 0,003 N·m) sirve para calibrar modelos de fricción de ruedas reales antes de pruebas en hardware.

## Benchmarks y rendimiento

Resultados medidos en simulación MuJoCo, política final, sin ruido de exploración, fricción de ruedas de 0,0005 N·m:

| Medida | Resultado |
|---|---|
| Velocidad desde parado | 0,44 m/s en el segundo 2; después 0,44-0,49 m/s |
| Caídas | 0 en 12 arranques rodantes de 8 s |
| Tiempo sobre una pierna | 21% (el ciclo objetivo tiene 28%) |
| Rodadura más larga sobre una pierna | 0,32 s |
| Puntuación de ciclo de patinaje | 44% de un ciclo ideal |

Sensibilidad a la fricción del rodamiento (velocidad tras 12 s):

| Fricción por rueda | Velocidad tras 12 s |
|---|---|
| 0,0005 N·m (rango de entrenamiento 0,0003-0,0007) | 0,47 m/s |
| 0,001 N·m | 0,14 m/s |
| 0,003 N·m (valor por defecto del script de inferencia de Pollen) | 0,04 m/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a una política de control robótico.

## Requisitos de hardware

- Inferencia en CPU: el grafo ONNX es pequeño (el repositorio ocupa 0,0 GB) y la política se ejecuta a 50 Hz; no se dispone de cifras de latencia medidas.
- No requiere GPU para la inferencia en tiempo real de un único robot; el entrenamiento con 4096 entornos en paralelo en MuJoCo Warp sí requiere GPU (modelo concreto no disponible).
- Cabe en cualquier GPU de consumo para inferencia; no se especifican modelos recomendados en la documentación.
- Despliegue: script `play.py` sobre el simulador de Pollen (`microduck_rl`, commit 5cb94ac) con MuJoCo; en macOS se usa `mjpython`. Modo headless disponible para ejecución sin ventana.
- Entorno de ejecución: Python con dependencias de `microduck_rl` y descarga del modelo mediante `hf download tinkerloop/microduck-roller-stride --local-dir roller-stride`. Nótese que la model card enlaza al repositorio `tinkerloop/microduck-roller-stride`, mientras que el identificador listado en Hugging Face es `Mr-Alex-ml/microduck-roller-stride`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Estado | Notas |
|---|---|---|---|---|
| `Mr-Alex-ml/microduck-roller-stride` | Política RL para patinaje en línea (Microduck) | Apache 2.0 | Simulación únicamente | Alterna piernas; 0,44-0,49 m/s; deriva lateral de 69 cm en 12 s |
| `microduck-roller-turn` (tinkerloop) | Política RL derivada | no disponible | Simulación únicamente | Mantiene línea recta y gira a velocidad según el autor |
| `bluepanda/microduck-rollerblade` | Política RL previa de patinaje | no disponible | no disponible | Política anterior de una pierna sobre ruedas, consultada como referencia |

No se dispone de datos cuantitativos de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación numérica de rendimiento.

## Limitaciones y advertencias

- Solo simulación: no ha sido probada en un Microduck real. El autor recomienda sujetar el robot y tener preparado el corte de corriente en las primeras pruebas.
- Ignora la velocidad solicitada: con comandos de 0,3, 0,45 o 0,6 m/s patina a unos 0,45 m/s. No fue entrenada para parar ni girar.
- Deriva lateral: 69 cm de media en 12 s (unos 5 m recorridos). Su entrada de orientación fue siempre cero durante el entrenamiento, por lo que no percibe que ha girado.
- Rodadura sobre una pierna corta: 0,32 s como máximo, frente al 28% del ciclo objetivo; logra un 21%.
- Ruedas idealizadas: se sustituyeron las mallas facetadas originales por elipsoides suaves; el comportamiento con las ruedas reales no está caracterizado.
- Alta sensibilidad a la fricción del rodamiento: pasar de 0,0005 a 0,003 N·m reduce la velocidad de 0,47 a 0,04 m/s.
- No es sustituible directamente por una política de caminata: aunque usa 65 observaciones y 15 acciones a 50 Hz, los índices 58 y 59 tienen un significado nuevo (metrónomo). Un runtime que envíe solo un comando constante no funcionará.
- Licencia: la política y el código son Apache 2.0, pero los vídeos muestran modelos 3D de Pollen Robotics bajo CC BY-NC-SA 4.0, lo que restringe su uso comercial.
- Los comentarios del fichero de entrenamiento están en ruso; puede dificultar su mantenimiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Mr-Alex-ml/microduck-roller-stride
- Model card de referencia (mismo contenido): https://huggingface.co/tinkerloop/microduck-roller-stride
- Repositorio del robot Microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Simulador mjlab: https://github.com/mujocolab/mjlab
- Política previa de patinaje: https://huggingface.co/bluepanda/microduck-rollerblade
- Política derivada con giro: https://huggingface.co/tinkerloop/microduck-roller-turn
- Licencia de los vídeos: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Vídeo de la política: https://huggingface.co/tinkerloop/microduck-roller-stride/resolve/main/media/ride.mp4
- Vídeo detalle a media velocidad: https://huggingface.co/tinkerloop/microduck-roller-stride/resolve/main/media/ride_closeup_half_speed.mp4
