# Clevin10/microduck-head0-750

## Resumen
`Clevin10/microduck-head0-750` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: es un controlador que recibe una observación de 61 dimensiones y emite 14 acciones a 50 Hz, con comportamiento "perpetuo" (mantiene la marcha indefinidamente hasta que se le indica lo contrario). Se distribuye como `policy.onnx` con el normalizador de observaciones integrado y un `manifest.json` conforme al esquema 2 de microduck.

El modelo corresponde al checkpoint 750 de la tarea `Mjlab-Sprint2m-MicroDuck`, entrenada con el framework mjlab (versión 0.1.0) sobre el repositorio `microduck-challenges`. Su relevancia es acotada: es un artefacto de investigación con 0 descargas y 0 likes, publicado el 15 de diciembre de 2026, orientado a experimentación en robótica con refuerzo y despliegue en hardware microduck mediante `robotctl`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (no disponible el detalle de red) exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Pipeline | robotics |
| Libreria | microduck |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna de la red (capas, tamaño, tipo de política). Se sabe que es una política de control entrenada con refuerzo en el entorno `Mjlab-Sprint2m-MicroDuck` del repositorio `microduck-challenges` (rama `main`, commit `0d7673cfa`), usando `mjlab-microduck 0.1.0` en el commit `1efd853be`. El entrenamiento se lanzó con 3072 entornos paralelos, un máximo de 3000 iteraciones, semilla 1 y registro en TensorBoard bajo el nombre `head0`.

El autor advierte explícitamente que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el mismo comando con el mismo `uv.lock` y semilla produce una política comparable, no los mismos pesos. El normalizador de observaciones está embebido en `policy.onnx`, de modo que se alimentan observaciones en bruto.

## Capacidades
- Control locomotor del robot microduck: 61 observaciones de entrada, 14 acciones de salida a 50 Hz.
- Política "perpetua": mantiene la marcha hasta recibir instrucción de parada.
- Carga directa en una ranura de política del daemon mediante `robotctl policy load <slot> Clevin10/microduck-head0-750`.
- Normalización de observaciones integrada en el propio ONNX.
- Compatibilidad con el manifiesto de políticas microduck (esquema 2).
- No dispone de generación de texto, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Investigación en locomoción con refuerzo: usar la política como línea base para comparar con otras políticas entrenadas en `microduck-challenges` bajo el mismo entorno y semilla.
- Validación de pipelines de entrenamiento: servir como checkpoint de referencia (iteración 750) para comprobar que una réplica del entorno produce políticas de rendimiento comparable.
- Despliegue en hardware microduck: cargar la política en una ranura mediante `robotctl` para ejecutar una marcha continua en el robot físico.
- Pruebas de integración del daemon: verificar el esquema 2 del manifiesto y el flujo de carga de políticas en el daemon de microduck.
- Simulación en mjlab: ejecutar la política exportada a ONNX dentro del simulador para evaluar estabilidad de la marcha antes de pasarla al robot.
- Experimentos de sim-to-real: medir la brecha entre el entorno de entrenamiento (3072 entornos paralelos) y el robot real con esta política concreta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; al ser una política de control de 61 entradas y 14 salidas en ONNX, la huella esperada es mínima, pero no hay datos publicados.
- GPU recomendadas: no disponible; el entrenamiento se realizó con refuerzo en GPU (3072 entornos paralelos), pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido de la política, aunque no está confirmado en la documentación.
- Opciones de despliegue: runtime ONNX en el daemon microduck mediante `robotctl`; también ejecutable en simulación con mjlab.
- Latencia y throughput: no disponibles; la política está diseñada para operar a 50 Hz.

## Comparativa con modelos similares
No disponible. No se han identificado en la información proporcionada otras políticas microduck comparables (mismo robot, misma tarea `Mjlab-Sprint2m-MicroDuck`) con las que contrastar parámetros, rendimiento o licencia.

## Limitaciones y advertencias
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas de rendimiento publicadas: no hay evidencia de éxito de la marcha en simulación ni en hardware.
- Reproducibilidad limitada: el propio autor indica que el entrenamiento no es bit a bit reproducible entre máquinas.
- Modelo de nicho con 0 descargas y 0 likes: no hay validación comunitaria ni soporte documentado más allá de la model card.
- Dependencia estricta del ecosistema microduck: requiere el daemon y `robotctl` con el esquema 2 de manifiesto; no es portable a otros robots sin adaptación.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.
- El checkpoint 750 es intermedio (máximo de 3000 iteraciones): puede no representar una política convergida.

## Enlaces
- Hugging Face: https://huggingface.co/Clevin10/microduck-head0-750
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
