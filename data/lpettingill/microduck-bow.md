# lpettingill/microduck-bow

## Resumen
Microduck Bow es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot Microduck de Pollen Robotics. El modelo ejecuta una habilidad concreta: el robot se inclina hacia delante, baja la cabeza, mantiene la postura aproximadamente un segundo y vuelve a incorporarse. Lo desarrolla el usuario lpettingill sobre el entorno `microduck_rl` de Pollen Robotics, sustituyendo la tarea de sentarse y levantarse por una reverencia.

El modelo se distribuye como `policy.onnx` y funciona como una política de 65 observaciones de entrada y 15 acciones de salida, ejecutándose a 50 Hz. Su relevancia es práctica: proporciona una habilidad de bajo nivel lista para integrarse en el firmware del Microduck mediante la herramienta `duckctl`, aunque el propio autor advierte de que no debe ejecutarse todavía en un robot real por riesgo de daño mecánico en el motor de la articulación `head_pitch`.

El entrenamiento se realizó con 4.096 robots simulados durante 2.000 rondas en GPU en la nube, alcanzando un 97,7 % de éxito en simulación (256 intentos) frente a un 2,3 % de caídas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning para control robótico (entrada de 65 observaciones, salida de 15 acciones a 50 Hz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 65 observaciones; sin ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`, normalizador incluido) |

## Arquitectura y entrenamiento
Se trata de una política de aprendizaje por refuerzo entrenada en el entorno `microduck_rl` de Pollen Robotics, partiendo de la tarea de sentarse y levantarse y sustituyendo la sentada por una reverencia. El bucle de control recibe 65 observaciones sin normalizar (el normalizador está incluido dentro de `policy.onnx`) y emite 15 acciones a una frecuencia de 50 Hz. No se especifica en la información disponible la arquitectura interna de la red neuronal.

El entrenamiento usó 4.096 robots simulados durante 2.000 rondas en una GPU en la nube, con recompensas por coincidir con la pose objetivo, mantener ambos pies apoyados y moverse a un ritmo marcado, de modo que acelerar no aporta ventaja. Los datos indican que la habilidad se consolidó pronto: un 93 % de éxito en la ronda 200, dedicándose el resto del entrenamiento a reducir las caídas. El checkpoint final no se usó; la ronda 1800 superó ligeramente a la 1999. Cada intento de simulación partió de pie con peso, fricción y ruido de sensores aleatorizados.

## Capacidades
- Ejecución de una habilidad motora concreta (reverencia) sobre el robot Microduck.
- Control de postura mantenida: orden 1 para inclinarse, orden 0 para volver a incorporarse.
- Soporte de comandos temporizados: 1,8 s para ejecutar la reverencia y 1,7 s para deshacerla (`--duration` y `--unwind-s`).
- Integración con el firmware del robot mediante `duckctl`.
- No dispone de generación de texto, razonamiento lingüístico, visión ni tool calling.
- Capacidad multilingüe: no disponible (no es un modelo de lenguaje).

## Casos de uso
- Demostración de interacción con el robot: la política ejecuta una reverencia como gesto expresivo, pensada para que el Microduck "salude" durante demos de laboratorio o pruebas de producto, usando el comando `duckctl policy skill bow`.
- Investigación en aprendizaje por refuerzo: sirve como referencia reproducible de cómo adaptar el entorno `microduck_rl` de Pollen Robotics a una nueva habilidad (sustitución de la tarea de sentarse por una reverencia) con recompensas de pose, apoyos y ritmo.
- Banco de pruebas para transferencia sim-to-real: la brecha documentada entre la reverencia simulada (~65°) y la real (~40–50°) convierte este modelo en un caso de estudio para analizar deformación de la política en hardware con actuadores reales.
- Validación de pipelines de entrenamiento: los datos en `results/` (curvas de puntuación total, acierto de pose, caídas y aleatoriedad) permiten evaluar la estabilidad y la varianza del entrenamiento con RL.
- Integración en firmware de robótica: la política se despliega con `policy.onnx` en el propio robot y se invoca desde la herramienta `duckctl`, lo que permite probar el flujo completo de carga de políticas ONNX en un Microduck real.
- Control de bajo nivel en un robot con 15 grados de libertad: la combinación de 65 observaciones y 15 acciones a 50 Hz permite validar el bucle de control a tiempo real antes de incorporar habilidades más complejas.

## Benchmarks y rendimiento
Los únicos resultados publicados son de simulación y no de benchmarks estándar de modelos de lenguaje.

| Prueba | Resultado |
|---|---|
| 256 intentos simulados: reverencia, mantenimiento y vuelta a estar de pie | 97,7 % |
| Caídas en los 256 intentos simulados | 2,3 % |
| Éxito en la ronda 200 (entrenamiento) | 93 % |

Las pruebas en simulación se hicieron partiendo de estar de pie, con peso, fricción y ruido de sensores aleatorizados; no se probaron empujes, pendientes ni superficies con alfombra.

En el robot real el autor documenta 7 reverencias realizadas sin caídas el 29 de diciembre, un vuelco aproximadamente tres segundos después del inicio de un intento sin causa identificada, y una reverencia real menos profunda que la simulada (unos 40° en el vídeo antiguo y casi 50° en el reciente, frente a unos 65° en simulación).

## Requisitos de hardware
- La política se ejecuta en el propio robot Microduck a 50 Hz, por lo que no requiere GPU: el modelo es un archivo `policy.onnx` pequeño (el repositorio ocupa 0,0 GB).
- GPU para ejecución: no disponible; la inferencia se realiza como política de control de tiempo real en el controlador del robot.
- GPU recomendadas para entrenar la política: GPU en la nube alquilada (el autor indica "una GPU en la nube alquilada"; modelo concreto no disponible).
- Opciones de despliegue: `duckctl` (comando `duckctl policy skill bow --path /path/on/the/duck/policy.onnx --command 1,0,0 --duration 1.8 --unwind 0,0,0 --unwind-s 1.7` seguido de `duckctl do bow`); runtime ONNX.
- Latencia y throughput: la política opera a 50 Hz; otros datos no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entradas | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-bow (lpettingill) | Política RL para Microduck | 65 observaciones, 15 acciones a 50 Hz | Apache 2.0 | Hugging Face |
| microduck-deep-bow-failure (lpettingill) | Política RL, versión más profunda; no recomendada | no disponible | no disponible | Hugging Face |
| Políticas oficiales de Pollen Robotics (`microduck_rl`) | Políticas RL oficiales para Microduck | no disponible | Apache 2.0 | GitHub (pollen-robotics/microduck) |

No se han identificado otros modelos comparables con políticas de control para el Microduck en la información disponible. Las políticas oficiales de Pollen Robotics retiraron en diciembre su propia política de voltereta sin explicar el motivo.

## Limitaciones y advertencias
- El autor advierte explícitamente de que no se ejecute en un Microduck real por ahora: el 30 de diciembre el motor `head_pitch` del robot empezó a hacer ruido de engranajes dañados tras 12 volteretas y 17 reverencias, sin causa identificada.
- El 29 de diciembre el motor del cuello mostró tres veces una luz roja durante el proceso ordinario de incorporarse, sin que estuviese activada ninguna habilidad personalizada.
- El motor del cuello se ha sobrecalentado en una reverencia más profunda; el autor recomienda hacer pausas y vigilar la temperatura de ese motor.
- En un intento real el robot volcó aproximadamente a los tres segundos sin causa identificada; podría estar relacionado con un conector de tobillo suelto. Se recomienda suelo blando, supervisión cercana y comprobar los cables de las patas.
- La reverencia real es menos profunda que la simulada (40–50° frente a ~65°) y una postura cansada del cuello la empeora.
- No cortar la segunda fase del comando (`--unwind-s 1.7`), porque el robot volvería al sistema de control normal mientras sigue inclinado.
- La evaluación en simulación no incluyó empujes, pendientes ni alfombras, por lo que el rendimiento en condiciones no vistas no está verificado.
- Sesgos de datos, idiomas y riesgo de alucinación: no aplicable (no es un modelo de lenguaje).
- El repositorio no incluye datos de parámetros, cuantización ni requisitos de GPU porque el modelo es una política de control, no un modelo de lenguaje.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lpettingill/microduck-bow
- Vídeo en robot real (tras descanso): https://huggingface.co/lpettingill/microduck-bow/resolve/main/media/real-bow-rested.mp4
- Vídeo en robot real (tarde anterior): https://huggingface.co/lpettingill/microduck-bow/resolve/main/media/real-bow.mp4
- Replay en simulación: https://huggingface.co/lpettingill/microduck-bow/resolve/main/replay.mp4
- Modelo relacionado: https://huggingface.co/lpettingill/microduck-deep-bow-failure
- Código de entrenamiento de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Repositorio de Pollen Robotics (PR sobre retirada de la voltereta): https://github.com/pollen-robotics/microduck/pull/746
