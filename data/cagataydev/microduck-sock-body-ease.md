# cagataydev/microduck-sock-body-ease

## Resumen

Ease es una política de control robótico en simulación desarrollada por el usuario cagataydev para el robot MicroDuck, un pato impreso en 3D con 15 articulaciones. El modelo implementa una tarea de recogida de un calcetín (una tira articulada de 60 mm) mediante un controlador de cuerpo completo que coordina ambas patas, cuello, cabeza y mandíbula. Se distribuye como pesos ONNX para su uso con el simulador MuJoCo, dentro de la librería microduck.

La política procesa 65 valores de entrada a 50 Hz (lecturas de IMU, ángulos articulares, velocidades y acciones previas) y produce 15 offsets en radianes respecto a la pose de reposo. Está adaptada de las redes Pollen Robotics Ground Pick y VelStand. Su relevancia es limitada: se trata de un artefacto de simulación con 0 descargas y 0 likes, sin licencia declarada ni idiomas especificados, y con resultados de éxito parciales (0/9 ciclos completos en geometría CAD detallada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para control robótico (adaptación de Pollen Robotics Ground Pick y VelStand); topología no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 65 valores a 50 Hz) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la geometría adaptada de Pollen Robotics es CC BY-NC-SA 4.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un controlador de política para robótica simulación, adaptado de las redes Pollen Robotics Ground Pick y VelStand según indica la model card. La entrada consiste en 65 valores a 50 Hz que incluyen lecturas de IMU, ángulos articulares, velocidades y acciones previas; ambos tensores de estado se inicializan a cero. La salida son 15 offsets en radianes respecto a la pose de reposo, correspondientes a 15 articulaciones que mueven ambas patas, cuello, cabeza y mandíbula de forma coordinada.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF, DPO u otro método de ajuste. La model card indica que todas las grabaciones son sintéticas y que el controlador adapta redes de Pollen Robotics. El simulador parte de un controlador de pie establecido; un arranque en frío con acciones previas a cero suprime el alcance. La verificación offline se realiza con `verify.py`, que comprueba 420 fotogramas de acción frente a observaciones guardadas de la simulación.

## Capacidades

- Control de cuerpo completo de 15 articulaciones (patas, cuello, cabeza y mandíbula) en simulación MuJoCo.
- Ejecución de una tarea de recogida de una tira articulada de 60 mm sobre un carril impreso.
- Procesamiento de 65 valores de entrada a 50 Hz (IMU, ángulos, velocidades, acciones previas).
- Generación de 15 offsets en radianes respecto a la pose de reposo.
- Retorno estable a la postura de pie (9/9 en las tres geometrías de contacto probadas).
- No dispone de cámara ni de localización de calcetines sueltos; asume un objetivo centrado.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas de cuerpo completo en simulación: usar la Space para cambiar la pose y la semilla y ejecutar una simulación en bucle cerrado nueva, comparando el comportamiento de Ease frente a otras políticas del reto MicroDuck.
- Investigación en control de robots impresos en 3D: reproducir la tarea de recogida de una tira de 60 mm con 15 articulaciones para estudiar coordinación pata-cuello-mandíbula en un entorno físico simulado.
- Verificación offline de pesos ONNX: descomprimir el kit, instalar NumPy y ONNX Runtime y ejecutar `verify.py` para comprobar los 420 fotogramas de acción frente a las observaciones guardadas.
- Análisis de robustez ante geometrías de contacto: comparar los resultados entre CAD detallado, split pads y dashboard (6/9 holds verificados solo en split pads) para estudiar la sensibilidad de la política a la geometría de colisión.
- Desarrollo de controladores derivados: partir de la adaptación de las redes Ground Pick y VelStand para construir nuevas políticas de recogida con localización visual añadida.
- Docencia y divulgación en robótica simulación: emplear el vídeo y la Space como demostración reproducible de una tarea de manipulación con cuerpo completo, señalando explícitamente que es solo simulación.

## Benchmarks y rendimiento

Resultados de los tests publicados en la model card (nueve arranques por mandíbula: una pose fija a 65 mm, semilla 1015108, y ocho colocaciones aleatorias cerca del centro, semillas 5520000–5520007; todos con los pesos exportados; el arranque de desarrollo queda excluido):

| Geometria de contacto | Holds verificados | Ciclos completos | Retornos estables |
| --- | ---: | ---: | ---: |
| CAD detallado | 0/9 | 0/9 | 9/9 |
| Split pads | 6/9 | 0/9 | 9/9 |
| Dashboard | 0/9 | 0/9 | 9/9 |

Un hold verificado exige al menos 30 mm de holgura durante un segundo, contacto opuesto en 180 de 200 muestras, al menos 45 muestras portantes y una revisión de colisiones y liner sobre 67 mallas. El ciclo completo comprueba además la liberación, los contactos, la postura y el traspaso de pie de dos segundos. La cesta es decorado en esta prueba. La model card señala que el clip tocó el cuerpo durante el alcance ilustrado y que el levantamiento medido falló la comprobación de contacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publica el tamaño de los pesos ONNX; el repositorio ocupa 0.0 GB).
- GPU recomendadas: no disponible; al ser una política de 65 entradas y 15 salidas a 50 Hz, la inferencia es ligera y probablemente ejecutable en CPU con ONNX Runtime, pero no se confirma en la información disponible.
- Cabe en GPU consumer: no disponible (no se especifica).
- Opciones de despliegue: ONNX Runtime (verificación offline con `verify.py`), simulador MuJoCo (comando listado en `manifest.json`) y la Space de Hugging Face para simulación en bucle cerrado.
- Latencia y throughput estimados: no disponible; la política procesa 65 valores a 50 Hz en el bucle de simulación.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia de la misma familia, la model card menciona las redes Pollen Robotics Ground Pick y VelStand (repositorio `pollen-robotics/microduck-policies`), de las que Ease es una adaptación, pero no se ofrecen cifras comparativas de parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de no ejecutarlo en un pato físico.
- Sin localización: no tiene cámara ni localización de calcetines sueltos; asume un objetivo centrado.
- Rendimiento bajo en ciclos completos: 0/9 en las tres geometrías de contacto; solo 6/9 holds verificados en split pads.
- El clip ilustrado tocó el cuerpo durante el alcance y el levantamiento medido falló la comprobación de contacto.
- Arranque en frío con acciones previas a cero suprime el alcance; requiere partir de un controlador de pie establecido.
- La verificación con entradas grabadas no prueba la física ni certifica una presa física.
- Licencia no declarada en el repositorio; la geometría adaptada de Pollen Robotics está bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial.
- Repositorio sin descargas ni likes (0/0), sin idiomas declarados y con tamaño de 0.0 GB; madurez y soporte no verificables.
- Todas las grabaciones son sintéticas.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-sock-body-ease
- Space de simulación: https://cagataydev-microduck-sock-challenge.hf.space/full-body/?policy=ease
- Kit de simulación (descarga): https://huggingface.co/cagataydev/microduck-sock-models/resolve/main/full-body/ease.zip?download=true
- Resultados: https://huggingface.co/cagataydev/microduck-sock-body-ease/resolve/main/results.json
- Manifiesto: https://huggingface.co/cagataydev/microduck-sock-body-ease/resolve/main/manifest.json
- Vídeo: https://huggingface.co/cagataydev/microduck-sock-body-ease/resolve/main/pickup.mp4
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Geometría Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
