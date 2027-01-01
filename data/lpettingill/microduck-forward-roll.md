# lpettingill/microduck-forward-roll

## Resumen

Microduck Forward Roll es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo de código abierto MicroDuck de Pollen Robotics. El modelo ejecuta una maniobra acrobática concreta: el robot repliega la cabeza, rueda por encima de ella y vuelve a quedar de pie en aproximadamente un segundo. Lo desarrolla el usuario de Hugging Face lpettingill y se distribuye en formato ONNX bajo licencia Apache 2.0.

La relevancia del modelo radica en que demuestra una política de locomoción acrobática entrenada íntegramente en simulación con la receta Mjlab-Roulade-Flat-MicroDuck, sin ajuste posterior en hardware real. En 512 intentos simulados, el modelo completa el giro y termina de pie en el 100 % de los casos, con una mediana de 1,08 segundos y un jerkiness de 2,25 grados. El repositorio ocupa 0,0 GB y el modelo cuenta con 43 descargas y 1 like en el momento de la consulta.

El autor advierte explícitamente de que no se ejecute en un MicroDuck físico: el motor de cabeceo de su propia unidad mostró signos de daño en los engranajes tras 12 giros, y Pollen Robotics retiró su propio giro de las políticas oficiales el 21 de diciembre sin explicar el motivo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de redes neuronales para control robótico (entrenada con Mjlab-Roulade-Flat-MicroDuck); topología interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: control reactivo a 50 Hz; observación de 65 entradas, acción de 15 salidas |
| Tipos de cuantizacion | no disponible (pesos en ONNX, el normalizador va embebido en policy.onnx) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (policy.onnx) |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con aprendizaje por refuerzo siguiendo la receta Mjlab-Roulade-Flat-MicroDuck de Pollen Robotics, sin modificaciones y desde cero. El entrenamiento se realizó con 4.096 patos simulados durante 4.000 rondas en una GPU de nube alquilada; el diseño del reward es atribuido a Pollen Robotics. La política recibe 65 observaciones y emite 15 acciones a 50 Hz durante 2 segundos, sin necesidad de comandos adicionales.

El proceso mostró un salto brusco en el rendimiento: en la ronda 250 ningún giro terminaba de pie y en la ronda 500 lo hacía el 98 %. Las 3.500 rondas restantes apenas mejoraron la tasa de éxito, pero redujeron el jerkiness. El modelo publicado corresponde a la ronda 3750: tanto la 3750 como la 3999 lograban completar todos los giros, pero la 3750 resultó ligeramente más suave y menos agresiva. Los tres descensos abruptos de las curvas de entrenamiento corresponden a reinicios de la máquina de entrenamiento, no a olvido del modelo. Las pruebas se iniciaron siempre desde posición de pie, con peso, fricción y ruido de sensores aleatorizados; no se probaron empujones, pendientes ni alfombras en simulación.

## Capacidades

- Ejecución de un giro completo hacia delante (forward roll) con repliegue de la cabeza y recuperación de la posición de pie en una mediana de 1,08 segundos.
- Control a 50 Hz con 65 observaciones de entrada y 15 acciones de salida.
- Inferencia mediante ONNX con normalizador embebido: acepta observaciones en crudo.
- Integración con la herramienta robotctl del robot MicroDuck (`robotctl policy add forward-roll lpettingill/microduck-forward-roll` y `robotctl robot do forward-roll`).
- Entrenamiento con la librería microduck_rl de Pollen Robotics (Apache 2.0).
- No dispone de generación de texto, razonamiento simbólico, tool calling ni capacidades multilingües: es una política de control especializada en una única habilidad.

## Casos de uso

- Demostración de locomoción acrobática en un robot bípedo: útil para verificar que una política entrenada solo en simulación generaliza a hardware real, con la salvedad de que en el propio MicroDuck tiene riesgos mecánicos.
- Investigación en sim-to-real: permite estudiar por qué los giros fallan cuando se añaden alfombras u otras superficies no vistas en simulación (en pruebas reales, dos de cuatro giros sobre alfombra quedaron atascados en la cabeza hasta agotar los 2 segundos).
- Evaluación de robustez de políticas RL: los 512 intentos simulados con peso, fricción y ruido de sensores aleatorizados sirven como caso de estudio de métricas de retorno y control (jerkiness, aceleración máxima, tasa de recuperación).
- Desarrollo de plataformas de entrenamiento en Mjlab: la receta y los resultados intermedios en la carpeta `results/` permiten reproducir el pipeline de 4.096 entornos y 4.000 rondas.
- Educación y divulgación en robótica: la maniobra visible y de corta duración (2 segundos) es ilustrativa, siempre que se ejecute en simulación.
- Estudio de seguridad mecánica: documenta el coste de estas maniobras (dos motores de la cabeza empujaron habitualmente al 80 % de su máximo durante un segundo completo en 24 intentos simulados; se observaron sobrecalentamiento del cuello, apagado de un motor y engranajes con signos de daño).

## Benchmarks y rendimiento

| Prueba de 512 intentos simulados | Forward Roll (este modelo) | Política oficial de Pollen |
|---|---|---|
| Completa el giro y termina de pie | 100 % | 97,9 % |
| De pie tras el giro (mediana) | 1,08 s | 1,22 s |
| Jerkiness (menor es más suave) | 2,25° | 3,13° |
| Sacudida máxima (mediana) | 4,27 g | 4,41 g |
| Se levanta, se hunde y vuelve a levantarse | 0,2 % | 11,2 % |

Todas las pruebas partieron de posición de pie con peso, fricción y ruido de sensores aleatorizados. En hardware real no hay benchmarking sistemático publicado: en las pruebas del 29 de diciembre, dos de cuatro giros sobre alfombra quedaron atascados; los otros dos y los anteriores observados terminaron de pie.

## Requisitos de hardware

- Ejecución en el MicroDuck físico: los 15 comandos de motor a 50 Hz y los 65 inputs de esta política no detallan el hardware interno; el modelo se administra mediante `robotctl` (no requiere GPU dedicada en el robot, datos de consumo no disponibles).
- Inferencia simulada: no disponible VRAM estimada (no se publica el tamaño de los pesos ni el número de parámetros).
- GPU recomendadas para entrenamiento: el autor usó una GPU de nube alquilada no especificada durante 4.000 rondas con 4.096 patos simulados.
- Opciones de despliegue: ONNX Runtime (policy.onnx con normalizador embebido, sincronía de lecturas a 50 Hz), y la herramienta robotctl del MicroDuck.
- Latencia y throughput: la política ejecuta una acción cada 20 ms (50 Hz) durante 2 segundos por episodio.

## Comparativa con modelos similares

| Modelo | Tipo | Dato comparado | Licencia | Disponibilidad |
|---|---|---|---|---|
| Forward Roll | Política de giro de MicroDuck | 100 % de éxito en 512 intentos, 1,08 s, jerkiness 2,25° | Apache 2.0 | ONNX en Hugging Face |
| Política de giro oficial de Pollen | Giro entrenado por Pollen | 97,9 % de éxito en 512 intentos, 1,22 s, jerkiness 3,13° | no disponible | Retirada el 21 de diciembre de las políticas oficiales |
| Deep bow de lpettingill (microduck-deep-bow-failure) | Política de reverencia | Documentada por el autor como fallo (nombre del repo) | Apache 2.0 | Hugging Face |
| One foot de lpettingill (microduck-one-foot-failure) | Política de apoyo a un pie | Documentada por el autor; el motor del cuello se apagó | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El autor pide explícitamente no ejecutarlo en un pato real por ahora: el motor head_pitch de su unidad empezó a crujir el 30 de diciembre tras 12 giros, 17 reverencias y otras acrobacias; sospecha daño en los engranajes.
- Pollen Robotics retiró su propio giro de las políticas oficiales el 21 de diciembre sin dar motivo, lo que es una señal de riesgo.
- Las pruebas reales son escasas y contradictorias: sobre alfombra, 2 de 4 giros quedaron atascados con la cabeza en el suelo hasta agotar los 2 segundos; la política de normalización del robot lo recuperó después.
- Se usan superficies, inclinaciones, empujones y obstáculos que no se incluyeron en simulación (sin alfombra, sin pendientes, sin empujones).
- Riesgo de sobrecalentamiento del cuello: en 24 intentos simulados, dos motores de la cabeza operaron al 80 % de su máximo durante un segundo completo; el cuello del robot real se sobrecalentó la misma mañana tras cuatro giros y una reverencia profunda.
- Riesgo de desconexión de cables: hay que comprobar los conectores de las patas; el autor reportó un enchufe de tobillo flojo.
- Antes de probar: despejar medio metro alrededor, usar suelo blando.
- El modelo es de un único propósito y no admite lenguaje natural ni otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lpettingill/microduck-forward-roll
- Vídeo de la maniobra en simulación: https://huggingface.co/lpettingill/microduck-forward-roll/resolve/main/replay.mp4
- Vídeo del giro real: https://huggingface.co/lpettingill/microduck-forward-roll/resolve/main/media/real-roll.mp4
- Vídeo del giro atascado: https://huggingface.co/lpettingill/microduck-forward-roll/resolve/main/media/roll-stuck.mp4
- Resultados en `results/` del repositorio: https://huggingface.co/lpettingill/microduck-forward-roll/tree/main/results
- Código de entrenamiento (microduck_rl, Apache 2.0): https://github.com/pollen-robotics/microduck_rl
- Pull request de Pollen donde se retira el giro oficial: https://github.com/pollen-robotics/microduck/pull/746
- Política de reverencia profunda relacionada: https://huggingface.co/lpettingill/microduck-deep-bow-failure
- Política de un pie relacionada: https://huggingface.co/lpettingill/microduck-one-foot-failure
