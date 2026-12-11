# GinDuck/microduck-sock-heist-6m-continue-1-o

## Resumen

microduck-sock-heist-6m-continue-1-o es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo resuelve una tarea concreta de manipulación y locomoción: acercarse a un calcetín, esquivar a los guardias y agarrarlo sin ser detectado en aproximadamente 10 segundos según las pruebas del autor. Se distribuye como un checkpoint de una política perpetua que se ejecuta de forma continua a 50 Hz hasta que se le indique lo contrario.

El modelo lo desarrolla el usuario GinDuck y se publica bajo la librería microduck, con pesos en formato ONNX. La observación consta de 61 dimensiones y la acción de 14 dimensiones, con el normalizador de observaciones integrado directamente en el fichero `policy.onnx`, de modo que se alimenta con observaciones en bruto. Es relevante para quienes trabajan en robótica de refuerzo porque ofrece un artefacto reproducible (mismo commit, mismo `uv.lock`, misma semilla) y un manifiesto conforme al esquema 2 del daemon de microduck.

El checkpoint corresponde a la iteración 200 de un entrenamiento de hasta 1500 iteraciones con 4096 entornos paralelos, sobre la base mjlab-microduck 0.1.0. La información pública disponible es muy escasa: no hay datos sobre número de parámetros, licencia ni benchmarks, por lo que esta ficha marca explícitamente esos campos como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de aprendizaje por refuerzo para control robótico) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2) |
| Frecuencia de control | 50 Hz |
| Dimensión de observación | 61 |
| Dimensión de acción | 14 |
| Tarea | Mjlab-SockHeist6m-MicroDuck |
| Checkpoint | 200 |
| Semilla | 1 |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red en la información proporcionada; se trata de una política de aprendizaje por refuerzo entrenada con el entorno mjlab-microduck 0.1.0. El entrenamiento se realizó con 4096 entornos paralelos, un máximo de 1500 iteraciones y semilla 1, registrando con TensorBoard bajo el nombre de ejecución `continue-1`. El checkpoint publicado corresponde a la iteración 200, lo que sugiere que se seleccionó un punto intermedio del entrenamiento en lugar del final.

La política es de tipo perpetuo: una marcha que se carga en una ranura de política y se ejecuta de forma continua hasta recibir una orden en contrario. El normalizador de observaciones está integrado en el propio ONNX, por lo que la inferencia se realiza sobre observaciones en bruto. La reproducibilidad es parcial: con el mismo código, `uv.lock`, comando y semilla se obtiene una política comparable, pero no pesos idénticos, porque el entrenamiento por refuerzo con GPU no es bit-reproducible entre máquinas.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck a 50 Hz.
- Ejecución de una tarea de sigilo y manipulación: acercarse a un calcetín, esquivar guardias y agarrarlo sin ser detectado.
- Política perpetua: se ejecuta de forma continua hasta que se le indique lo contrario.
- Carga en una ranura de política del daemon mediante `robotctl policy load`.
- Inferencia en formato ONNX con normalización de observaciones integrada.
- No dispone de capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en aprendizaje por refuerzo robótico: sirve como referencia reproducible de una tarea de sigilo con múltiples agentes, ya que el autor documenta commit, semilla y comando exactos para regenerar una política comparable.
- Demostración de políticas perpetuas en microduck: permite cargar una marcha continua en una ranura del daemon y observar su comportamiento en bucle sin reinicios.
- Evaluación de pipelines de despliegue ONNX en robótica: al incluir el normalizador en el grafo, se puede probar la cadena completa de observación en bruto a acción sin preprocesado externo.
- Pruebas de integración del daemon microduck: el `manifest.json` conforme al esquema 2 permite validar la carga y el ciclo de vida de políticas en el sistema.
- Benchmarking de tareas de manipulación con obstáculos: la tarea SockHeist6m incluye guardias y un objetivo, lo que la hace útil para comparar estrategias de evasión y agarre.
- Docencia y divulgación en robótica de refuerzo: el modelo y su receta de entrenamiento sirven como ejemplo práctico de entrenamiento masivamente paralelo (4096 entornos) con mjlab.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es cualitativo: el autor indica que completa la tarea en aproximadamente 10 segundos en sus propias pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política de control en ONNX, el requisito depende del tamaño de la red, que no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinada por falta de datos de tamaño del modelo; las políticas de control para robots pequeños suelen ser ligeras, pero no se confirma.
- Opciones de despliegue: ejecución en el robot mediante el daemon microduck y `robotctl policy load`; inferencia ONNX con el normalizador integrado.
- Latencia y throughput estimados: no disponibles; la política opera a 50 Hz por diseño.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada políticas comparables de la misma categoría con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede confirmar el uso comercial ni la redistribución.
- No hay información sobre sesgos, robustez ante condiciones no vistas ni tasa de éxito fuera de las pruebas del autor.
- El rendimiento de aproximadamente 10 segundos es una observación cualitativa del autor, no un benchmark sistemático.
- La reproducibilidad es limitada: el mismo entrenamiento produce políticas comparables pero no pesos idénticos.
- El modelo está especializado en una única tarea (SockHeist6m) y no es transferible a otras tareas sin reentrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente publicados o que el modelo es muy reciente.
- No debe interpretarse como un modelo de lenguaje: no procesa texto ni proporciona razonamiento general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-1-o
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos microduck: https://github.com/pollen-robotics/microduck-challenges
- Enlace externo mencionado por el autor (QuackPack): https://www.imundo.ch/quackpack/
