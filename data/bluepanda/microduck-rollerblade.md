# bluepanda/microduck-rollerblade

## Resumen

Microduck-rollerblade es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo Microduck de Pollen Robotics, configurada para desplazarse sobre patines en línea en un entorno simulado de MuJoCo. El modelo resuelve el problema de equilibrio dinámico y locomoción sobre ruedas, aprendiendo a alternar impulsos y mantener deslizamientos prolongados sobre un solo patín, algo que la política de producción de Pollen Robotics no consigue sostener. Lo desarrolla el usuario bluepanda y se publica como un único archivo `policy.onnx` que integra tanto la política de marcha como un controlador de postura para velocidad cero.

La relevancia de esta ficha radica en que ejemplifica el flujo completo de entrenamiento y despliegue de políticas robóticas en simulación: checkpoint 12800, observaciones de 65 valores a 50 Hz (IMU, posiciones y velocidades de servos, acciones previas y comandos), salida de 15 objetivos de servo, e inferencia en CPU. No es un modelo de lenguaje, sino un controlador de robótica con pipeline `robotics`, por lo que las métricas habituales de LLM (MMLU, HumanEval) no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control neuronal entrenada con RL (checkpoint 12800) para robot bípedo de 15 servos; incluye controlador de postura separado para velocidad cero |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 65 valores a 50 Hz |
| Tipos de cuantizacion | no disponible; exportado en ONNX |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |
| Entradas | 65 valores a 50 Hz: IMU, posiciones y velocidades de servos, acciones previas y comandos |
| Salidas | 15 objetivos de servo |
| Frecuencia de control | 50 Hz |
| Hardware objetivo | Robot Microduck de 15 servos (versión de producción) |
| Inferencia | CPU |

## Arquitectura y entrenamiento

El modelo es una política de aprendizaje por refuerzo entrenada en el simulador MuJoCo utilizando el entorno de Pollen Robotics (`microduck_rl`) y los modelos de motor BAM de Rhoban. El checkpoint publicado es el 12800, que según la model card aprendió impulsos alternados y deslizamientos largos. La política consume 65 valores a 50 Hz que incluyen datos de IMU, posiciones y velocidades de servo, acciones previas y comandos de velocidad y dirección; produce 15 objetivos de servo. Las velocidades de rueda, los contactos con el suelo y la posición en el mundo quedan fuera de la política.

El archivo `policy.onnx` contiene tanto la política de marcha como un controlador de postura independiente para velocidad cero y la lógica de selección entre ambos. La innovación destacable es el comportamiento emergente de equilibrio mediante oscilación de la cabeza: al no tener brazos, el robot desplaza la cabeza de lado a lado para transferir el peso entre patines, movimiento aprendido durante el entrenamiento. La evaluación compara esta política con la política de producción de Pollen Robotics en la misma escena plana de MuJoCo, con tres ensayos de 15 segundos a 0,5 m/s y semillas de retardo de motor 3100–3102.

## Capacidades

- Locomoción sobre patines en línea en simulación MuJoCo con impulsos alternados.
- Deslizamiento sostenido sobre un solo patín: hasta 0,40 segundos por pie en las pruebas, frente a 0,04 segundos de la política de producción.
- Control de velocidad solicitada de 0 a 0,6 m/s en incrementos de 0,1 m/s (a 0,5 m/s solicitados, el robot promedió unos 0,24 m/s en las pruebas en línea recta).
- Dirección (steering) mediante flechas izquierda y derecha en el runner local.
- Controlador de postura para velocidad cero que mantiene la cabeza nivelada y conserva el ajuste de dirección.
- Equilibrio dinámico emergente mediante oscilación de la cabeza.
- Inferencia en CPU mediante ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un controlador robótico, no un modelo de lenguaje.

## Casos de uso

- Investigación en locomoción bípeda sobre ruedas: la política sirve como referencia reproducible para estudiar equilibrio dinámico y transferencia de peso en robots sin brazos, ejecutando el runner local incluido en el repositorio.
- Benchmarking de políticas de control: el script `compare.py` permite repetir la comparación cuantitativa frente a la política de producción de Pollen Robotics bajo condiciones idénticas de escena, semillas y duración.
- Desarrollo de controladores híbridos: el archivo `policy.onnx` integra política de marcha y controlador de postura, lo que facilita estudiar la conmutación entre modos de locomoción y reposo.
- Validación de pipelines de simulación a hardware: el flujo de observaciones (65 valores a 50 Hz) y salidas (15 servos) documenta la interfaz necesaria para portar la política a un robot físico, aunque no se ha probado en hardware real.
- Docencia y demostraciones de RL en robótica: el replay de 18 segundos y el runner en Windows con `uv` permiten reproducir el comportamiento en un portátil con CPU, sin GPU.
- Análisis de comportamiento emergente: el movimiento de cabeza para equilibrarse es un caso de estudio de soluciones no diseñadas explícitamente que surgen del entrenamiento por refuerzo.
- Generación de vídeos de evaluación: el script `render_blade.py` (con Pillow e imageio-ffmpeg) permite recrear el replay para documentación o publicación.

## Benchmarks y rendimiento

La model card proporciona una comparación directa con la política de producción de Pollen Robotics en MuJoCo, con tres ensayos de 15 segundos a 0,5 m/s y semillas de retardo de motor 3100–3102:

| Metrica | Microduck-rollerblade | Politica de produccion (Pollen Robotics) |
|---|---|---|
| Deslizamiento continuo maximo sobre un patin | 0,40 s por pie | 0,04 s por pie |
| Deslizamiento sostenido de 0,15 s | Si | No |
| Velocidad media en linea recta (solicitud 0,5 m/s) | ~0,24 m/s | no disponible |
| Escala de accion usada | propia del runner | 0,8 |

El evaluador comprueba soporte sobre un solo pie, ambos wheels en contacto, avance hacia delante y rodadura con deslizamiento limitado, excluyendo movimientos que solo recuperan terreno perdido por una inversión. La model card advierte que las dos políticas alcanzaron velocidades distintas, por lo que la comparación no aísla el efecto del entrenamiento. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: la model card indica explícitamente que la inferencia se ejecuta en CPU mediante ONNX.
- GPU recomendadas: no disponible; no se requiere GPU para el runner local.
- Cabe en cualquier equipo consumer capaz de ejecutar Python 3.12 y MuJoCo en tiempo real; el replay de 18 segundos se reproduce en tiempo real.
- Opciones de despliegue: runner local incluido en el repositorio (`setup_windows.ps1`, `skate.bat`) con Python 3.12, el simulador de Pollen Robotics fijado a un commit concreto y los modelos de motor BAM también fijados a commit. Requiere el runner local; el simulador de navegador oficial (política de 14 servos) tiene una interfaz distinta y no es compatible.
- Latencia y throughput: no disponibles de forma numérica; el control opera a 50 Hz y el replay es en tiempo real.
- Entorno de ejecución documentado: Windows con Git y `uv`.

## Comparativa con modelos similares

| Modelo | Tipo | Interfaz | Deslizamiento sobre un patin | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bluepanda/microduck-rollerblade | Política RL para Microduck 15 servos | 65 entradas / 15 salidas a 50 Hz, ONNX | 0,40 s | no disponible | Hugging Face |
| pollen-robotics/microduck-policies (roller.onnx) | Política de producción para Microduck | Interfaz propia, escala de acción 0,8 | 0,04 s | no disponible | Hugging Face |
| Política roller de 14 servos del simulador de navegador oficial | Política RL para Microduck 14 servos | Interfaz distinta | no disponible | no disponible | Simulador oficial |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es un experimento de simulación: no se ha probado en hardware físico.
- El robot puede caerse, especialmente ante cambios abruptos de velocidad o dirección.
- La velocidad configurada es una solicitud, no una garantía: a 0,5 m/s el promedio real fue de unos 0,24 m/s en las pruebas en línea recta.
- Dependencia de una interfaz concreta: usa el robot de producción de 15 servos; la política roller de 14 servos del simulador de navegador oficial tiene una interfaz diferente y no es intercambiable.
- Requiere el runner local incluido, con versiones fijadas del simulador de Pollen Robotics y de los modelos de motor BAM; no hay garantía de compatibilidad con otras versiones.
- La comparación con la política de producción no aísla el efecto del entrenamiento, ya que ambas alcanzaron velocidades distintas y usaron ajustes de runner diferentes.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Sesgos conocidos y riesgo de alucinación: no aplican en el sentido habitual de modelos de lenguaje; el riesgo relevante es la generalización limitada fuera de las condiciones de entrenamiento (suelo plano, escena MuJoCo).
- El repositorio tiene un tamaño de 0,0 GB y 0 descargas, lo que sugiere un artefacto pequeño y de reciente publicación; la disponibilidad a largo plazo no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/bluepanda/microduck-rollerblade
- Política de producción de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies/blob/main/roller.onnx
- Simulador de Pollen Robotics (commit fijado): https://github.com/pollen-robotics/microduck_rl/tree/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf
- Modelos de motor BAM de Rhoban (commit fijado): https://github.com/Rhoban/bam/tree/7aa9bb8c2d6d926fb60972e3de121893a3d7d6ec
- Instalador de `uv`: https://docs.astral.sh/uv/
