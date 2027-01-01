# lpettingill/microduck-one-foot-failure

## Resumen

`microduck-one-foot-failure` es un repositorio de Hugging Face publicado por el usuario lpettingill que no contiene un modelo listo para usar, sino el registro documental de un intento fallido de entrenar una política de refuerzo para que un robot cuadrúpedo de tipo pato ("microduck") se mantenga en equilibrio sobre una sola pata. El autor etiqueta el repositorio como `reinforcement-learning`, `robotics` y `mjlab` (entorno de simulación física sobre MuJoCo), y lo distribuye bajo licencia Apache 2.0 sin incluir los pesos de la política de forma deliberada, para evitar que alguien la cargue por accidente.

El interés del repositorio es metodológico: documenta con detalle la brecha sim-a-real de una política que en simulación tenía un 91-95 % de éxito en 128-256 intentos (y solo un 1-2 % de caídas) pero que falló en las tres pruebas ejecutadas sobre el robot físico el 29 de diciembre de 2026. El análisis posterior identifica que la política simulada empujaba contra los topes mecánicos de tres articulaciones (giro y inclinación lateral de la cadera de apoyo, e inclinación lateral de la cabeza) a aproximadamente el 80 % de su par máximo, algo que un motor simulado tolera indefinidamente pero que uno real puede no soportar.

El valor práctico del repositorio está en las lecciones técnicas que extrae: comprobar la viabilidad de una pose con un controlador simple antes de gastar cómputo en entrenamiento, penalizar la carga en los motores en la función de recompensa y no fiarse de métricas agregadas como "porcentaje de tiempo de la pata en el aire", que pueden esconder soluciones degeneradas (apoyo en el tobillo de la pata supuestamente levantada, toques de puntera a 3 Hz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política de aprendizaje por refuerzo (algoritmo y arquitectura de red no disponibles) entrenada en simulación con `mjlab` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible; los pesos de la política se han omitido intencionadamente del repositorio |

Datos adicionales del repositorio: la tarea es `one_leg_stand` (adaptada de la rama `one_leg_stand` de Pollen); el tamaño del repositorio es de 0,0 GB y las descargas registradas son 0.

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura de la red neuronal de la política. Sí documenta el espacio de observación y acción de forma cualitativa, el entorno de entrenamiento (`mjlab`, con MuJoCo como motor físico) y, en la actualización del mismo día, el uso de una tarea del repositorio de Pollen (`one_leg_stand`) adaptada por el autor. El entrenamiento se realizó en simulación y se evalúo con agregación de 128 o 256 intentos, midiendo caídas, oscilación y suavidad del movimiento, pero no el esfuerzo por motor; la ausencia de este término se identifica posteriormente como uno de los fallos de diseño del reward.

Los hallazgos de entrenamiento posteriores, tras ocho nuevas ejecuciones en simulación, son los siguientes. Primero, la política podía "aparentar equilibrio" apoyando el tobillo de la pata supuestamente elevada; el indicador que desvelaba esto era enumerar todas las partes que tocaban el suelo. Segundo, el ratio "pata en el aire" del 82 % ocultaba toques de puntera a unos 3 Hz, con una racha máxima sin contacto de 0,36 s. Tercero, un controlador simple con sensado perfecto y sin empujones solo mantenía 0,6 s cuatro poses que respetan los límites articulares, frente a 5 s completos en la pose que se apoya en los topes. Con esa pose se pudo bajar la carga en el motor de aproximadamente 0,9 a 0,31 N·m para un test de 3 s, pero todas las variantes estable dependían igualmente del tope articular.

## Capacidades

- Generación de una política de control de movimiento para un robot cuadrúpedo de tipo pato en tarea de equilibrio sobre una pata.
- Ejecución en simulación con una tasa de éxito del 91 % y una tasa de caída del 1 % en 256 intentos (95 % / 2 % en 128 intentos).
- Comportamiento de "mantener la pose" documentado en vídeo: sostiene la postura unos 5 segundos, apoya la pata, permanece de pie unos 2 segundos y luego se cae hacia atrás.
- La perfilación de motor refleja un pico de temperatura registrado de 37 °C, lo que sugiere sobrecarga de par más que calentamiento térmico.
- Diagnóstico de error del motor: se detectó el motor superior del cuello parpadeando en rojo una vez por segundo, indicación de apagado de seguridad según la documentación del fabricante; se vinculó a un posible sobrecalentamiento previo del mismo motor el mismo día.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Estudio de brecha sim-a-real en robótica: el repositorio funciona como caso de estudio reproducible para calibrar qué combinación de métricas de evaluación en simulación deja de predecir el comportamiento en hardware real.
- Diseño de funciones de recompensa robustas: permite ver, con cifras concretas (0,9 N·m frente a 0,31 N·m de carga), cómo penalizar el par de los actuadores antes de lanzar entrenamientos de ransomware robótico.
- Detección de soluciones degeneradas en métricas de RL: la comparación entre el 82 % de tiempo en el aire y un contacto máximo de 0,36 s sirve como ejemplo de auditoría de métricas en tareas de locomoción.
- Diseño de poses viables antes de entrenar: el protocolo descrito (controlador simple, sensado perfecto, sin perturbaciones) permite descartar poses en pocos minutos sin coste de entrenamiento.
- Protocolo de seguridad con motores Dynamixel XL330-M288: la descripción del apagado por seguridad del motor del cuello se puede usar como caso de referencia para planificar redundancias y límites de temperatura.
- Documentación de fallos para bitácoras de laboratorio: ejemplo de cómo registrar tres intentos consecutivos sin inspección intermedia y qué consecuencias tiene.
- Comunicación técnica de resultados negativos: los vídeos y tablas del README son material docente para mostrar que un éxito del 95 % en simulación no garantiza funcionamiento físico.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones propias en simulación y pruebas en hardware real, no benchmarks estandarizados. No se han publicado resultados de benchmarks en la información disponible.

| Evaluación | Configuración | Éxito | Caída |
|---|---|---|---|
| Simulación, 256 intentos | Tal como se entrenó | 91 % | 1 % |
| Simulación, 128 intentos cada una | Tal como se entrenó | 95 % | 2 % |
| Simulación, 128 intentos cada una | Motores limitados al recorrido articular | 85 % | 2 % |
| Hardware real, 29 de diciembre | Tres intentos | 0 de 3 | 3 de 3 |

Otros datos medidos en el repositorio: la pose entrenada mantiene la cadera de apoyo girada 23° de un máximo de 25°; tres articulaciones empujan contra su tope al ~80 % del par máximo durante toda la pose, más de diez veces el esfuerzo de cualquier otro motor; el controlador simple con poses alejadas de los topes solo mantiene 0,6 s, frente a 5 s de la pose apoyada en el tope; temperatura máxima de motor leída: 37 °C.

## Requisitos de hardware

- VRAM estimada: no disponible; no se describe tamaño de red ni tipo de peso, por lo que no se puede estimar con rigor.
- GPU recomendadas: no disponibles; no se documenta requisito de GPU para la simulación ni para la inferencia.
- Encaje en GPU de consumo: no determinable con los datos del repositorio.
- Opciones de despliegue: `mjlab` (simulación sobre MuJoCo) para entrenamiento y evaluación; el robot es un "microduck" con actuadores Dynamixel XL330-M288 en las articulaciones. No se mencionan vLLM, llama.cpp, Ollama ni TGI porque no se trata de un modelo de lenguaje.
- Latencia y throughput: no disponibles. Los únicos tiempos documentados son de hardware: el tercer intento mantiene la pose ~5 s, apoya la pata, permanece de pie ~2 s y vuelve a caer; el primer intento cayó a los ~8 s; tras un reinicio, la ejecución de un "happy hop" acabó en ~20 s de sacudidas en el suelo.
- Nota de seguridad: el repositorio advierte explícitamente de no cargar esta política en un robot real, y la omite a propósito.

## Comparativa con modelos similares

| Aspecto | microduck-one-foot-failure | Tarea `one_leg_stand` de Pollen | Otras políticas de locomoción robótica |
|---|---|---|---|
| Tipo | Registro de fallo de una política RL | Tarea base de RL para apoyo en una pata | No se evalúan en el repositorio |
| Licencia | Apache 2.0 | No disponible en la información proporcionada | No disponible |
| Pesos incluidos | No (omitidos intencionadamente) | No disponible | No disponible |
| Éxito en simulación | 91 % en 256 intentos / 95 % en 128 intentos | No disponible | No disponible |
| Éxito en hardware real | 0/3 | No disponible | No disponible |
| Métricas de esfuerzo por motor | No penalizadas; documentadas a posteriori | No disponible | No disponible |

No hay resultados de benchmarks comparativos en el repositorio; los modelos alternativos no se evalúan numéricamente en el material proporcionado.

## Limitaciones y advertencias

- No apto para hardware real: el autor prohíbe explícitamente copiarlo en un pato real, y todas las pruebas físicas han acabado en caída.
- La política entrenada se apoyaba en los topes mecánicos de la cadera de apoyo y la inclinación de la cabeza, con esfuerzos de ~80 % del par máximo y hasta 10 veces los de cualquier otro motor.
- El motor superior del cuello se apagó por protección (indicador rojo a 1 Hz), compatibles con sobrecarga; no se ha confirmado que fuese la causa directa de la caída.
- Riesgo de sobrecalentamiento previo del mismo motor, documentado en el repositorio gemelo `microduck-deep-bow-failure`.
- Ensimación y realidad divergen: las métricas de éxito agregadas no predijeron el fracaso físico.
- La métrica "porcentaje de pata en el aire" puede ser engañosa (toques de puntera a 3 Hz, ráfaga máxima sin contacto de 0,36 s).
- El estudio basado en el controlador simple tiene muestras pequeñas: un solo controlador y un puñado de poses, por lo que las conclusiones son evidencia fuerte pero no prueba.
- No se han publicado sesgos, idiomas, contexto ni otra información de aplicaciones de lenguaje porque no es ese tipo de modelo.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos, pero el repositorio no distribuye pesos, así que no hay artefacto que reutilizar sin reentrenar.
- Cualquier uso como política en producción requiere política de recompensa que penalice el par de los actuadores y verificación previa de viabilidad mecánica de la pose.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lpettingill/microduck-one-foot-failure
- Vídeo del tercer intento: https://huggingface.co/lpettingill/microduck-one-foot-failure/resolve/main/media/one-foot-hold-then-fall.mp4
- Vídeo del segundo intento: https://huggingface.co/lpettingill/microduck-one-foot-failure/resolve/main/media/one-foot-fall-forward.mp4
- Vídeo del indicador del motor de cuello: https://huggingface.co/lpettingill/microduck-one-foot-failure/resolve/main/media/neck-light.mp4
- Manual del motor Dynamixel XL330-M288: https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/
- Repositorio gemelo de fallo de inclinación profunda: https://huggingface.co/lpettingill/microduck-deep-bow-failure
