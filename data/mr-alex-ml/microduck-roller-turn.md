# Mr-Alex-ml/microduck-roller-turn

## Resumen

Microduck roller turn es una política de aprendizaje por refuerzo (RL) para el robot bípedo Microduck de Pollen Robotics, equipado con patines en línea. Desarrollada por el usuario Mr-Alex-ml, extiende la política anterior microduck-roller-stride (que solo patinaba hacia delante) añadiendo la capacidad de girar cualquier ángulo solicitado, mantener una trayectoria recta y conservar la cabeza erguida para que la cámara vea el camino.

La política se distribuye como modelo ONNX (con el normalizador de observaciones integrado) y se entrenó en simulación con mjlab (MuJoCo Warp) usando PPO. Acepta 65 observaciones y devuelve 15 acciones a 50 Hz. Es relevante para la comunidad de robótica porque demuestra un control de locomoción sobre ruedas con giros precisos (error de curso de como máximo 1° en giros de 15°, 30°, 90° y 150°) entrenado con un coste computacional muy bajo (aproximadamente 1,45 USD en cuatro ejecuciones sobre una Nvidia L4).

El modelo es exclusivamente de simulación: no se ha probado en hardware real. Su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para RL (arquitectura exacta no disponible), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 65 entradas a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (policy.onnx, con normalizador de observaciones incluido) |

## Arquitectura y entrenamiento

Se trata de una política de aprendizaje por refuerzo entrenada con PPO en el simulador mjlab (MuJoCo Warp), con 4096 entidades Microduck en paralelo y una única GPU Nvidia L4 a través de Hugging Face Jobs. El entrenamiento parte de la política ya finalizada microduck-roller-stride, inicializando a cero los pesos de las nuevas entradas para que el robot patinase inicialmente igual que antes. Se realizaron cuatro ejecuciones encadenadas (cada una continúa desde un robot de la anterior) hasta llegar a las 1600 iteraciones de la política final, con un coste total aproximado de 1,45 USD.

Las referencias de movimiento se dibujaron y ajustaron hasta que un Microduck simulado con un controlador de equilibrio sencillo pudiese ejecutarlas; los giros a la derecha son imágenes especulares de los giros a la izquierda. La mayor parte del trabajo consistió en ajustar las recompensas: en la primera ejecución se obtenían ángulos exactos pero los pies deslizaban y la rueda delantera se levantaba poco y tarde; se corrigió incentivando el levantamiento desde el primer grado, premiando el pie elevado y añadiendo una pérdida de espejo para aprender izquierda y derecha conjuntamente. La técnica imita la descripción de un patinador en línea: giro grande de unos 45° por movimiento (pivote sobre la rueda trasera del pie líder con la rueda delantera levantada) y giro pequeño de unos 24° por movimiento (inclinarse y dar un paso). Los ángulos mayores se componen de varios movimientos; por debajo de 12° el robot corrige mientras rueda.

La interfaz de observación mantiene el formato estándar de 65 observaciones y 15 acciones a 50 Hz (escala de acción 1.0), pero cinco entradas cambian de significado: `obs[53]` es el error de curso en radianes (máximo ±0,5, positivo significa girar más a la izquierda); `obs[58]` y `obs[59]` son el seno y el coseno del reloj del movimiento actual; `obs[60]` indica giro pequeño (1 izquierda, −1 derecha, 0 ninguno); y `obs[61]` indica giro grande (1 izquierda, −1 derecha, 0 ninguno).

## Capacidades

- Patinaje sobre ruedas hacia delante a una velocidad de aproximadamente 0,6 m/s en línea recta.
- Giros de cualquier ángulo solicitado: giros grandes de unos 45° por movimiento y giros pequeños de unos 24°; por debajo de 12° corrige el curso mientras rueda.
- Mantenimiento de trayectoria recta y corrección de curso continuada.
- Control de orientación de la cabeza: la cámara apunta entre 8° y 11° por debajo del horizonte.
- Alternancia de piernas: patina una pierna cada vez.
- Elevación de la rueda delantera en giros grandes: ángulo máximo del pie de 18° a izquierda y 18° a derecha.
- Recepción de consigna de giro mediante la API `Steering` (módulo `steering.py`, Python puro sin simulador) que traduce la dirección del cuerpo y el rumbo deseado a las cinco entradas de control.
- Robustez moderada frente a empujones: 8 caídas en 40 pruebas con empujones de 0,5 m/s cada 2 s en recorridos de 13 s; 0 caídas en 100 arranques desde parado.
- No dispone de parada ni de seguimiento de velocidad solicitada.
- No es una política de caminado sustituible directamente: las cinco entradas mencionadas tienen un significado distinto.

## Casos de uso

- Investigación en locomoción con ruedas: usar la política como referencia o punto de partida para estudiar el control de giros en robots bípedos con patines dentro de MuJoCo, aprovechando los movimientos de referencia ya validados (giro grande y pequeño) y las recompensas ajustadas.
- Desarrollo de controladores de rumbo para hardware real: portar `steering.py` (Python puro, sin simulador) al Microduck físico junto con la lectura del giroscopio para generar las entradas `obs[53]`, `obs[58]`, `obs[59]`, `obs[60]` y `obs[61]`, teniendo en cuenta la deriva del giroscopio.
- Evaluación comparativa de políticas de RL: emplear las métricas publicadas (error de curso máximo de 1°, 0 caídas en 100 arranques, 8 caídas en 40 con empujones) como línea base frente a nuevas políticas entrenadas con mjlab u otros simuladores.
- Simulación de rutas con consigna de rumbo: ejecutar `play.py --headless` para recorrer una ruta fija y registrar errores de curso y velocidad en pruebas de regresión automatizadas.
- Estudio de currículos de entrenamiento por refinamiento: replicar el esquema de cuatro ejecuciones encadenadas con inicialización a cero de las nuevas entradas y pérdida de espejo para aprender habilidades simétricas izquierda/derecha con bajo coste (aproximadamente 1,45 USD).
- Prototipado de aplicaciones de robótica educativa: validar en simulación comportamientos de patinaje y giro antes de invertir en pruebas con el Microduck físico, usando la vista de la cámara del robot incluida en los vídeos de demostración.

## Benchmarks y rendimiento

Resultados medidos en simulación (sin ruido de exploración, fricción de rueda de 0,0005 N·m):

| Medida | Resultado |
|---|---|
| Error de curso tras giros de 15°, 30°, 90° y 150° | como máximo 1° |
| Velocidad en línea recta | aproximadamente 0,6 m/s |
| Caídas arrancando desde parado | 0 en 100 |
| Caídas con empujones de 0,5 m/s cada 2 s, recorridos de 13 s | 8 en 40 |
| Elevación de rueda delantera en giro grande (ángulo máximo del pie) | 18° izquierda, 18° derecha |
| Dirección de la cámara | 8–11° por debajo del horizonte |
| Pie trasero en el aire durante giros (respecto a lo esperado) | 71% |
| Pie delantero en el aire durante giros (respecto a lo esperado) | 59% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, por tratarse de una política de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser una política pequeña exportada a ONNX (repositorio de 0,0 GB), es previsible que quepa en cualquier GPU consumer, aunque no se confirma el dato.
- GPU recomendadas: no disponible para inferencia; para entrenamiento se usó una única Nvidia L4 a través de Hugging Face Jobs (4096 entidades en paralelo).
- Cabe en GPU consumer: no disponible (no se especifica el tamaño de la red).
- Opciones de despliegue: inferencia con ONNX Runtime mediante `play.py` del repositorio pollen-robotics/microduck_rl (commit 5cb94ac), en modo ventana (control con flechas izquierda y derecha; en macOS con mjpython) o `--headless` para una ruta fija. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: la política se ejecuta a 50 Hz (paso de 0,02 s); no se proporcionan cifras de latencia o throughput adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|
| Microduck roller turn (este modelo) | Política RL para Microduck con patines | Patinaje, giros de cualquier ángulo, mantenimiento de curso, cámara erguida | Apache 2.0 | ONNX en Hugging Face |
| microduck-roller-stride | Política RL predecesora para Microduck con patines | Solo patinaje hacia delante | no disponible | Hugging Face (modelo base) |
| Otras políticas para Microduck | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la misma categoría (locomoción con patines del robot Microduck).

## Limitaciones y advertencias

- Solo simulación: no se ha probado en un Microduck físico. El autor advierte de que, si se prueba en hardware real, hay que sujetar el robot y estar preparado para cortar la alimentación.
- Un giro no comienza de inmediato: el robot primero rueda hasta el punto adecuado de su ciclo, lo que puede tardar hasta 2,8 s.
- Los empujones fuertes siguen tumbándolo: una caída por cada cinco recorridos en la prueba de empujones (8 en 40).
- A veces añade un giro pequeño para corregir el curso.
- El paso no está completo: en los giros, el pie trasero está en el aire el 71% del tiempo que debería y el delantero el 59%.
- No puede detenerse ni sigue una velocidad solicitada.
- Las ruedas están idealizadas: las ruedas de colisión originales son mallas facetadas que apenas ruedan, por lo que se sustituyeron por elipsoides suaves; la fricción de los rodamientos es una suposición y, para la política anterior, cambiaba mucho la velocidad.
- Necesita la dirección del cuerpo: en simulación es exacta, pero en un robot real procedería del giroscopio y derivaría lentamente.
- No es una política de caminado sustituible directamente: cinco de las 65 observaciones (`obs[53]`, `obs[58]`, `obs[59]`, `obs[60]`, `obs[61]`) tienen un significado nuevo.
- Licencia Apache 2.0: no se indican restricciones adicionales para uso comercial en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mr-Alex-ml/microduck-roller-turn
- Modelo base (microduck-roller-stride): https://huggingface.co/Mr-Alex-ml/microduck-roller-stride
- Repositorio del robot Microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento microduck_rl: https://github.com/pollen-robotics/microduck_rl (commit 5cb94ac)
- Simulador mjlab (MuJoCo Warp): https://github.com/mujocolab/mjlab
- Vídeo de giros: https://huggingface.co/Mr-Alex-ml/microduck-roller-turn/resolve/main/media/turns.mp4
- Vídeo detalle de giros de 90°: https://huggingface.co/Mr-Alex-ml/microduck-roller-turn/resolve/main/media/turns_closeup_half_speed.mp4
- Vídeo de la cámara del robot: https://huggingface.co/Mr-Alex-ml/microduck-roller-turn/resolve/main/media/robot_camera_half_speed.mp4
