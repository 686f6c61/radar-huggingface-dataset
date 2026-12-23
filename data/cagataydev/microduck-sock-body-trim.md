# cagataydev/microduck-sock-body-trim

## Resumen

Trim es un controlador de política (policy) para el robot simulado MicroDuck, desarrollado por el usuario cagataydev y publicado en Hugging Face. Se trata de un modelo de robótica en formato ONNX que controla 15 articulaciones (ambas patas, cuello, cabeza y mandíbula) para realizar una tarea de recogida de una tira de 60 mm con bisagra ("sock pickup") en un entorno simulado con MuJoCo. No es un modelo de lenguaje: es una política de control entrenada para una tarea motora concreta en simulación.

La relevancia de esta ficha es limitada fuera de su nicho: el propio autor advierte explícitamente que es "simulation only" y que no debe ejecutarse en un robot físico. El modelo adapta las redes Pollen Robotics Ground Pick y VelStand, y el repositorio tiene un tamaño de 0.0 GB (solo contiene los artefactos de simulación y verificación). La licencia no está declarada en la información disponible, aunque el código de geometría de origen se distribuye bajo CC BY-NC-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política neuronal para control robótico (adaptación de Pollen Robotics Ground Pick y VelStand); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 65 valores a 50 Hz (lecturas IMU, ángulos articulares, velocidades y acciones previas) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en el repositorio; la geometría de origen Pollen Robotics es CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una política de control de 15 articulaciones que procesa 65 valores de observación a 50 Hz y produce 15 offsets en radianes respecto a la pose home. La entrada incluye lecturas de IMU, ángulos articulares, velocidades y acciones previas; ambos tensores de estado se inicializan a cero. El autor indica que adapta las redes Pollen Robotics Ground Pick y VelStand, pero no se proporcionan detalles sobre el número de capas, tokens de entrenamiento, composición del dataset ni si se empleó RL, imitación u otro método.

La innovación destacable es de dominio, no de arquitectura: el controlador coordina patas, cuello, cabeza y mandíbula para una tarea de agarre y elevación con verificación de contactos, y se distribuye junto con un kit de verificación offline (`verify.py`) que comprueba 270 frames de acción contra observaciones guardadas. El autor advierte que la verificación con entradas grabadas no prueba la física ni certifica un agarre físico.

## Capacidades

- Control motor de 15 articulaciones (dos patas, cuello, cabeza y mandíbula) en simulación MuJoCo.
- Ejecución de una tarea de recogida y elevación de una tira con bisagra de 60 mm centrada.
- Procesamiento de observaciones a 50 Hz con 65 valores de entrada (IMU, ángulos, velocidades, acciones previas).
- Generación de 15 offsets en radianes respecto a la pose home.
- Verificación offline de acciones mediante ONNX Runtime y NumPy (`verify.py`).
- No dispone de visión ni localización de objetos sueltos; asume un objetivo centrado.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en control robótico simulado: usar Trim como política de referencia para comparar estrategias de agarre en MuJoCo antes de transferir a hardware, aprovechando que el kit incluye verificación offline reproducible.
- Evaluación de robustez ante variaciones de pose: el Space permite cambiar la pose y la semilla para lanzar simulaciones en bucle cerrado y medir tasas de éxito con las nueve posiciones de inicio documentadas.
- Benchmarking de políticas de manipulación: los resultados publicados (holds verificados, ciclos completos, retornos estables) sirven como línea base para comparar nuevas políticas sobre la misma tarea y geometría.
- Docencia en robótica: el modelo y su kit de verificación permiten ilustrar el ciclo observación-acción a 50 Hz y la validación de contactos con criterios medibles (30 mm de holgura durante un segundo, contacto opuesto en 180 de 200 muestras).
- Desarrollo de pipelines de verificación: `verify.py` y `replay.json` permiten integrar comprobaciones de regresión de políticas en flujos de CI para detectar cambios en las acciones exportadas.
- Exploración de adaptación de redes existentes: el autor documenta la adaptación de Ground Pick y VelStand, lo que sirve de ejemplo para reutilizar políticas de Pollen Robotics en nuevas tareas de recogida.

## Benchmarks y rendimiento

Resultados publicados por el autor (nueve inicios por mandíbula, incluida una pose fija a 65 mm con semilla 1015108 y ocho colocaciones aleatorias cerca del centro con semillas 5520000–5520007):

| Geometria de contacto | Holds verificados | Ciclos completos | Retornos estables |
|---|---:|---:|---:|
| CAD detallado | 0/9 | 0/9 | 9/9 |
| Split pads | 6/9 | 0/9 | 9/9 |
| Dashboard | 0/9 | 0/9 | 9/9 |

Un hold verificado exige al menos 30 mm de holgura durante un segundo, contacto opuesto en 180 de 200 muestras, al menos 45 muestras portantes y revisión de colisiones y liner en 67 mallas. El ciclo completo comprueba además liberación, contactos, postura y entrega de pie durante dos segundos. El autor señala que en el alcance ilustrado la tira tocó el cuerpo y la elevación medida falló la comprobación de contacto.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y el modelo es una política ONNX de tamaño reducido, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; al ser una política de 65 entradas y 15 salidas a 50 Hz, no requiere GPU dedicada.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer o incluso en CPU, aunque no hay cifras publicadas.
- Opciones de despliegue: ONNX Runtime con NumPy para inferencia offline (`verify.py`); simulación en MuJoCo; ejecución interactiva en el Space de Hugging Face.
- Latencia y throughput: no disponibles; la frecuencia de control documentada es de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Contexto o frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trim (microduck-sock-body-trim) | Política robótica ONNX | 65 valores / 15 offsets | 50 Hz | no disponible | Hugging Face |
| Pollen Robotics Ground Pick | Política robótica base | no disponible | no disponible | no disponible | Hugging Face (microduck-policies) |
| Pollen Robotics VelStand | Política robótica base | no disponible | no disponible | no disponible | Hugging Face (microduck-policies) |

No se dispone de datos de benchmarks comparativos entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente: "Simulation only. Do not run on a physical duck". No debe ejecutarse en hardware físico.
- Asume un objetivo centrado; no tiene cámara ni localización de objetos sueltos.
- En la geometría CAD detallada y en Dashboard los holds verificados son 0/9; solo en Split pads alcanza 6/9, y los ciclos completos son 0/9 en las tres geometrías.
- El arranque en frío con acciones previas a cero suprime el alcance; el simulador debe partir de un controlador de pie asentado.
- La verificación con entradas grabadas no prueba la física ni certifica un agarre físico.
- Licencia no declarada en el repositorio; la geometría de origen Pollen Robotics está bajo CC BY-NC-SA 4.0, lo que puede restringir el uso comercial de componentes derivados.
- No es un modelo de lenguaje: no aplican consideraciones de sesgo, alucinación o multilingüismo, pero tampoco ofrece capacidades de texto, código o visión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-body-trim
- Space de ejecución: https://cagataydev-microduck-sock-challenge.hf.space/full-body/?policy=trim
- Kit de simulación (trim.zip): https://huggingface.co/cagataydev/microduck-sock-models/resolve/main/full-body/trim.zip?download=true
- Resultados (results.json): https://huggingface.co/cagataydev/microduck-sock-body-trim/resolve/main/results.json
- Manifiesto (manifest.json): https://huggingface.co/cagataydev/microduck-sock-body-trim/resolve/main/manifest.json
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Geometría Pollen Robotics (microduck_rl): https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
