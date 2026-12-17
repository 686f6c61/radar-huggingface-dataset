# morgcb/microduck-sprint

## Resumen

microduck-sprint es una política de control entrenada mediante aprendizaje por refuerzo para el robot microduck de Pollen Robotics. El modelo se distribuye como un archivo ONNX (`policy.onnx`) acompañado de un `manifest.json` conforme al esquema 2 del manifiesto de políticas del demonio `robotctl`, y se carga directamente en una ranura de política del robot mediante el comando `robotctl policy load <slot> morgcb/microduck-sprint`.

La política es "perpetua": ejecuta una marcha (gait) de forma continua hasta que se le indique lo contrario, a 50 Hz, con una observación de 61 dimensiones y 14 acciones. El normalizador de observaciones está integrado en el propio `policy.onnx`, por lo que se alimentan observaciones en bruto. Se entrenó con el framework `mjlab-microduck` (versión 0.1.0) sobre la tarea `Mjlab-Sprint2m-MicroDuck`, con 4096 entornos paralelos y un máximo de 1500 iteraciones, partiendo del checkpoint 750 y la semilla 1.

El repositorio tiene un tamaño de 0.0 GB y no registra descargas ni "likes" en el momento de la consulta, lo que indica que es una publicación reciente y de nicho dentro del ecosistema microduck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX (no se especifica la arquitectura interna de la red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en el framework `mjlab-microduck` 0.1.0 (commit base `1efd853be`), sobre la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `5cee942d8`). El entrenamiento utilizó 4096 entornos paralelos, un máximo de 1500 iteraciones, semilla 1 y registro en TensorBoard bajo el nombre de ejecución `primeira`. El checkpoint seleccionado es el 750.

La política opera a 50 Hz con un espacio de observación de 61 dimensiones y un espacio de acción de 14 dimensiones. El normalizador de observaciones está embebido en el archivo `policy.onnx`, de modo que el consumidor debe pasar observaciones sin normalizar. La descripción del autor indica que se trata de una política "perpetua": una marcha que se ejecuta de forma continua hasta recibir una orden distinta. No se detalla la arquitectura interna de la red neuronal ni el algoritmo de RL empleado.

El autor advierte que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una política "comparable", no los mismos pesos.

## Capacidades

- Control locomotor del robot microduck mediante una marcha perpetua a 50 Hz.
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones de control.
- Normalización de observaciones integrada en el modelo ONNX (admite observaciones en bruto).
- Carga directa en una ranura de política del demonio `robotctl` mediante `robotctl policy load`.
- Ejecución continua hasta que se le indique lo contrario (comportamiento "perpetuo").
- Compatibilidad con el manifiesto de políticas de microduck, esquema 2.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Locomoción autónoma del microduck en laboratorio: cargar la política en una ranura con `robotctl policy load <slot> morgcb/microduck-sprint` y dejar que el robot ejecute la marcha de forma continua durante sesiones de prueba.
- Investigación en control con RL: usar la política como línea base reproducible (commit y semilla documentados) para comparar con otras políticas entrenadas en `microduck-challenges`.
- Demostraciones de robótica educativa: el modelo permite mostrar locomoción entrenada por RL en el robot microduck sin necesidad de reentrenar.
- Integración en pipelines de simulación a real: al exportarse a ONNX y consumir observaciones en bruto, la política puede evaluarse en el simulador `mjlab-microduck` y desplegarse después en el robot físico con el mismo artefacto.
- Benchmarking de hardware y latencia: al ejecutarse a 50 Hz con un ONNX pequeño, sirve para medir el rendimiento de inferencia en la electrónica embarcada del microduck.
- Desarrollo de políticas compuestas: combinar esta marcha perpetua con otras políticas (por ejemplo, transiciones o gestos) cargadas en ranuras distintas del demonio `robotctl`.
- Validación de manifiestos: el `manifest.json` conforme al esquema 2 puede usarse como referencia para implementar o verificar el cargador de políticas en el demonio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es un ONNX de política de control de dimensiones pequeñas (61 observaciones, 14 acciones), pero no se publica el tamaño exacto del archivo ni el número de parámetros.
- GPU recomendadas: no disponible. El entrenamiento se realizó con 4096 entornos paralelos, lo que implica GPU de gama alta, pero no se especifica el modelo utilizado.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del repositorio (0.0 GB) y la naturaleza de la política, aunque no hay confirmación explícita.
- Opciones de despliegue: ejecución en el robot mediante el demonio `robotctl` (`robotctl policy load <slot> morgcb/microduck-sprint`); inferencia ONNX en general. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; la política está diseñada para operar a 50 Hz.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas publicadas para microduck en la información proporcionada, por lo que la comparativa con alternativas concretas no está disponible. Como referencia de categoría, el propio repositorio `pollen-robotics/microduck-challenges` alberga otras tareas y políticas de RL para el mismo robot, pero no se detallan sus especificaciones.

## Limitaciones y advertencias

- Licencia no disponible: no se indica la licencia del modelo, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- Reproducibilidad limitada: el autor advierte explícitamente que el entrenamiento con RL en GPU no es reproducible bit a bit entre máquinas; el mismo comando y semilla producen una política comparable, no idéntica.
- Comportamiento perpetuo: la política ejecuta la marcha hasta que se le indique lo contrario; no se documentan mecanismos internos de parada o recuperación ante fallos.
- Ámbito muy restringido: es una política de control específica para el robot microduck; no es transferible a otros dominios ni tareas.
- Sin datos de rendimiento: no hay benchmarks publicados que permitan evaluar la robustez de la marcha en condiciones reales.
- Sin información sobre sesgos ni alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero no se documentan modos de fallo del controlador.
- Documentación mínima: no se especifican parámetros de la red, arquitectura interna, datos de entrenamiento ni requisitos de cómputo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/morgcb/microduck-sprint
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
