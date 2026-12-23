# cagataydev/microduck-sock-body-unfold

## Resumen

Unfold es una política de control robótico para el robot simulado MicroDuck, publicada por el usuario cagataydev en Hugging Face. Se trata de un controlador de 15 articulaciones que coordina ambas patas, el cuello, la cabeza y la mandíbula para realizar una tarea de recogida de un calcetín («sock pickup») en un entorno de simulación MuJoCo. El modelo se distribuye en formato ONNX y se integra en el pipeline `robotics` de Hugging Face.

La política procesa 65 valores de observación a 50 Hz (lecturas de IMU, ángulos articulares, velocidades y acciones previas) y produce 15 offsets en radianes respecto a la pose de reposo. No es un modelo de lenguaje ni un modelo generativo de propósito general: es un controlador de redes neuronales adaptado de las redes Ground Pick y VelStand de Pollen Robotics. Su relevancia es acotada al ámbito de la robótica simulada y la investigación en control de cuerpo completo.

El autor advierte explícitamente de que el modelo es solo para simulación y no debe ejecutarse en un MicroDuck físico. El repositorio tiene un tamaño de 0,0 GB y no registra descargas ni «likes» en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (adaptación de Ground Pick y VelStand de Pollen Robotics); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (controlador de 65 entradas a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en la ficha del repositorio; la geometría adaptada de Pollen Robotics se distribuye bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX |
| Entrada | 65 valores (IMU, ángulos articulares, velocidades y acciones previas) |
| Salida | 15 offsets en radianes respecto a la pose de reposo |
| Frecuencia de control | 50 Hz |
| Articulaciones controladas | 15 (patas, cuello, cabeza y mandíbula) |

## Arquitectura y entrenamiento

La información disponible indica que Unfold adapta las redes Ground Pick y VelStand de Pollen Robotics para una tarea de recogida de cuerpo completo. El controlador ajusta la trayectoria de retorno y el calendario de apertura en función del alcance previo y de la resistencia simulada de la mandíbula. El objetivo es una tira articulada recortada de 60 mm situada en un carril impreso, con el objetivo centrado; la política no dispone de cámara ni de localización de calcetines sueltos.

No se especifican en la información proporcionada el número de parámetros, la arquitectura interna concreta (capas, dimensiones), el número de tokens o episodios de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La geometría de Pollen Robotics se adaptó para la película bajo licencia CC BY-NC-SA 4.0, y los objetos impresos proceden de MicroDuck Objects. Todas las grabaciones son sintéticas. El modelo procesa 65 valores a 50 Hz y ambos tensores de estado parten de cero; una arranque en frío con acciones previas a cero suprime el alcance.

## Capacidades

- Control de cuerpo completo de 15 articulaciones: ambas patas, cuello, cabeza y mandíbula de forma coordinada.
- Ajuste adaptativo de la trayectoria de retorno y del calendario de apertura según el alcance previo y la resistencia simulada de la mandíbula.
- Procesamiento de observaciones de 65 valores a 50 Hz, incluyendo lecturas de IMU, ángulos articulares, velocidades y acciones previas.
- Generación de 15 offsets en radianes respecto a la pose de reposo como salida de control.
- Inferencia offline mediante ONNX Runtime y NumPy, con verificación de 420 fotogramas de acción frente a observaciones de simulación guardadas.
- Ejecución en el Space de Hugging Face para cambiar pose y semilla y lanzar una simulación en bucle cerrado.
- No dispone de visión por computador, localización de objetos ni capacidad de lenguaje.

## Casos de uso

- Investigación en control de cuerpo completo simulado: Unfold sirve como política de referencia para estudiar la coordinación de 15 articulaciones en tareas de manipulación con patas, cuello y mandíbula en MuJoCo.
- Evaluación de políticas de agarre en entornos simulados: el modelo permite comparar configuraciones de geometría de contacto (CAD detallado, almohadillas divididas, salpicadero) mediante los resultados de retención verificada y ciclos completos.
- Reproducción de experimentos de robótica: el kit de simulación incluye `verify.py` y `replay.json` para validar los 420 fotogramas de acción frente a las observaciones guardadas, lo que facilita la reproducibilidad de resultados.
- Docencia y formación en robótica: el Space permite modificar la pose y la semilla y ejecutar simulaciones en bucle cerrado, lo que resulta útil para ilustrar conceptos de control adaptativo y planificación de trayectorias.
- Desarrollo de controladores derivados: al adaptar las redes Ground Pick y VelStand, Unfold puede servir como punto de partida para investigar variantes de la política en tareas de recogida con objetivos centrados.
- Validación de pipelines de inferencia ONNX: el modelo permite probar flujos de inferencia offline con ONNX Runtime y NumPy a 50 Hz sobre entradas de 65 valores, útil para integrar controladores en sistemas de simulación propios.
- Benchmarking de robustez ante variaciones de geometría: los resultados por geometría de contacto (0/9, 6/9 y 0/9 retenciones verificadas) permiten estudiar la sensibilidad de la política a cambios en el modelo de contacto.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a nueve arranques por mandíbula: una pose fija a 65 mm (semilla 1015108) y ocho colocaciones aleatorias cercanas al centro (semillas 5520000–5520007). Todos los tests usan los pesos exportados y excluyen el arranque de desarrollo.

| Geometria de contacto | Retenciones verificadas | Ciclos completos | Retornos estables |
|---|---:|---:|---:|
| CAD detallado | 0/9 | 0/9 | 9/9 |
| Almohadillas divididas | 6/9 | 0/9 | 9/9 |
| Salpicadero | 0/9 | 0/9 | 9/9 |

Una retención verificada exige al menos 30 mm de holgura durante un segundo, contacto opuesto en 180 de 200 muestras, al menos 45 muestras portantes y una revisión de colisiones y revestimiento en 67 mallas. El ciclo completo comprueba además la liberación, los contactos, la postura y el traspaso de pie de dos segundos. La cesta es decorado para esta prueba. El clip ilustrado tocó el cuerpo durante el alcance y el levantamiento medido no superó la comprobación de contacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo se ejecuta con NumPy y ONNX Runtime, por lo que es probable que quepa en CPU y en cualquier GPU consumer, aunque no se especifican requisitos concretos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible de forma explícita; por el tamaño del repositorio (0,0 GB) y el uso de ONNX Runtime, es plausible su ejecución en hardware modesto, pero no se confirma en la información proporcionada.
- Opciones de despliegue: ONNX Runtime con NumPy para inferencia offline (`python verify.py`); Space de Hugging Face para simulación en bucle cerrado; simulación MuJoCo según el manifiesto del kit.
- Latencia y throughput estimados: no disponibles; el control opera a 50 Hz según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Articulaciones | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unfold (cagataydev/microduck-sock-body-unfold) | Política de control robótico | 15 | ONNX | No disponible (geometría base CC BY-NC-SA 4.0) | Hugging Face |
| Ground Pick (Pollen Robotics) | Red de política base adaptada | no disponible | no disponible | no disponible | Hugging Face (pollen-robotics/microduck-policies) |
| VelStand (Pollen Robotics) | Red de política base adaptada | no disponible | no disponible | no disponible | Hugging Face (pollen-robotics/microduck-policies) |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento de las redes base de Pollen Robotics en la información proporcionada. No se identifican otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor advierte de forma explícita de que no debe ejecutarse en un MicroDuck físico.
- Sin visión ni localización: la política no tiene cámara ni capacidad de localizar calcetines sueltos; asume un objetivo centrado.
- Rendimiento limitado en retención: 0/9 retenciones verificadas con CAD detallado y salpicadero, y 6/9 con almohadillas divididas; 0/9 ciclos completos en las tres geometrías.
- El clip ilustrado muestra un contacto con el cuerpo durante el alcance y un levantamiento que no supera la comprobación de contacto.
- Arranque en frío: con acciones previas a cero se suprime el alcance; el simulador parte de un controlador de pie establecido.
- La verificación con entradas grabadas no prueba la física ni certifica un agarre físico.
- Licencia no disponible en la ficha del repositorio; la geometría adaptada de Pollen Robotics está bajo CC BY-NC-SA 4.0, lo que puede restringir el uso comercial.
- Repositorio sin descargas ni «likes» en el momento de la consulta, lo que limita la evidencia de uso en producción.
- Todos los datos de entrenamiento y grabaciones son sintéticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-body-unfold
- Space de simulación: https://cagataydev-microduck-sock-challenge.hf.space/full-body/?policy=unfold
- Kit de simulación (descarga): https://huggingface.co/cagataydev/microduck-sock-models/resolve/main/full-body/unfold.zip?download=true
- Resultados (scores): https://huggingface.co/cagataydev/microduck-sock-body-unfold/resolve/main/results.json
- Manifiesto: https://huggingface.co/cagataydev/microduck-sock-body-unfold/resolve/main/manifest.json
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Geometría de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
