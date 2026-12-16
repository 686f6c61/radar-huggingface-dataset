# GinDuck/microduck-sock-heist-6m-daily-1-c

## Resumen

`sock-heist-6m-daily-1-c` es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo de bajo coste microduck de Pollen Robotics. El modelo pertenece a la familia de checkpoints diarios del autor GinDuck dentro de la tarea `Mjlab-SockHeist6m-MicroDuck`, que consiste en que el robot camine aproximadamente 6 metros en unos 10 segundos dentro del entorno de simulación mjlab. Se distribuye como un fichero `policy.onnx` con el normalizador de observaciones ya integrado, de modo que el robot puede consumir observaciones en bruto directamente.

La política es perpetua: una vez cargada en una ranura del daemon `robotctl`, se ejecuta de forma continua a 50 Hz con 61 dimensiones de observación y 14 acciones de control. Este checkpoint corresponde al día 1 (iteración 30) con semilla 3, entrenado sobre `mjlab-microduck 0.1.0` y el commit `32c69bc64` de `microduck-challenges`. Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de robótica concreto pensado para reproducir y comparar políticas de locomoción dentro de las competiciones Arena y las demos de QuackPack.

El repositorio ocupa 0.0 GB según Hugging Face y no declara licencia ni idiomas, lo que limita su reutilización comercial y su evaluación fuera del entorno previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (no se especifica la red interna; entrenada con mjlab) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones integrado, más `manifest.json` (schema 2) |

Datos adicionales de la política: 61 dimensiones de observación, 14 acciones, frecuencia de control de 50 Hz, comportamiento perpetuo (se ejecuta hasta que se detiene externamente).

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red neuronal en la información disponible. Lo que sí se especifica es el marco de entrenamiento: aprendizaje por refuerzo en simulación sobre `mjlab-microduck 0.1.0` (commit `1efd853be`), dentro de la tarea `Mjlab-SockHeist6m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, rama `daily-1`, commit `32c69bc64`. El entrenamiento se ejecutó con 4096 entornos en paralelo, un máximo de 600 iteraciones del agente, semilla 3 y registro en TensorBoard, con nombre de ejecución `daily-1`. El checkpoint publicado es el 30, iniciado el 2026-12-15T07:43:15Z.

La reproducibilidad es aproximada, no exacta: el propio autor advierte que el aprendizaje por refuerzo con GPU no es reproducible bit a bit entre máquinas, por lo que repetir el comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no los mismos pesos. No se mencionan técnicas como RLHF, DPO ni decodificación especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Locomoción bípeda aprendida: la política genera una marcha que recorre aproximadamente 6 metros en unos 10 segundos en el entorno de la tarea SockHeist.
- Control continuo a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Ejecución perpetua: la política no tiene condición de parada interna; corre hasta que el daemon la descarga o la detiene.
- Normalización integrada: `policy.onnx` incluye el normalizador de observaciones, por lo que se alimenta con observaciones en bruto sin preprocesado externo.
- Integración con el daemon `robotctl` mediante carga en una ranura de política (`robotctl policy load <slot> ...`).
- Compatibilidad con el manifiesto de políticas de microduck en schema 2 (`manifest.json`).
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: es exclusivamente una política de control motor.

## Casos de uso

- Competiciones Arena de microduck: la política se carga en una ranura del robot y compite en las carreras de la tarea SockHeist, donde el objetivo es recorrer 6 metros en el menor tiempo posible; el checkpoint está pensado precisamente para ese circuito.
- Demostración de locomoción en QuackPack: sirve como política de referencia para visualizar la marcha del robot en la aplicación QuackPack en iPhone, tal y como indica el autor.
- Reproducción de experimentos de RL: investigadores pueden clonar `microduck-challenges`, hacer checkout del commit `32c69bc64` y relanzar el entrenamiento con la misma semilla para obtener políticas comparables y estudiar la variabilidad entre ejecuciones.
- Línea base para comparación de checkpoints: al ser un checkpoint diario con iteración y semilla documentadas, permite comparar el efecto de más iteraciones o semillas distintas sobre el tiempo de recorrido de los 6 metros.
- Validación de la cadena de despliegue `robotctl`: útil para probar el flujo completo de carga de políticas, el manifiesto schema 2 y la ejecución perpetua a 50 Hz en el robot físico.
- Evaluación de robustez de la marcha: al ejecutarse de forma indefinida, permite observar el comportamiento de la política más allá de los 10 segundos nominales de la tarea y detectar derivas o fallos de estabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento mencionado en la model card es cualitativo y de tarea: aproximadamente 10 segundos para recorrer 6 metros en el entorno SockHeist, sin comparación numérica con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y no se publican parámetros de la red, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizó con 4096 entornos en paralelo, lo que requiere una GPU de gama alta, pero no se especifica el modelo concreto.
- Cabe en GPU de consumo: no disponible; al ser una política de control de tamaño reducido en ONNX, es plausible que se ejecute en CPU o en GPU modesta, pero no hay datos confirmados.
- Opciones de despliegue: el despliegue previsto es en el robot microduck mediante el daemon `robotctl` con `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-c`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: la política opera a 50 Hz (20 ms por paso de control) según la especificación de la tarea; no se publican medidas de latencia real en el robot ni throughput.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas de la misma tarea ni de sus métricas, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el propio autor indica que este checkpoint es una continuación del entrenamiento de `sock-heist` con una semilla nueva y unas 10 segundos de recorrido sobre 6 metros, dentro de la rama `daily-1` de `microduck-challenges`; no se ofrecen cifras de checkpoints alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-sock-heist-6m-daily-1-c | no disponible | no aplica | ~10 s sobre 6 m (dato del autor) | no disponible | Hugging Face |
| Otras políticas `daily-*` de microduck-challenges | no disponible | no aplica | no disponible | no disponible | Repositorio `microduck-challenges` |

## Limitaciones y advertencias

- Licencia no declarada: no se especifican términos de uso, por lo que no puede asumirse permiso para uso comercial ni redistribución.
- Sin idiomas ni capacidades de lenguaje: no es un modelo de texto; cualquier uso fuera del control del robot microduck queda fuera de su diseño.
- Arquitectura interna no documentada: no se publican parámetros, capas ni detalles de la red, lo que dificulta el análisis y la auditoría técnica.
- Reproducibilidad no exacta: el entrenamiento por RL en GPU no es reproducible bit a bit; repetir el comando produce una política comparable, no idéntica.
- Rendimiento acotado a una tarea concreta: el dato de ~10 s sobre 6 m corresponde al entorno simulado de SockHeist y no garantiza el mismo comportamiento en el robot físico ni en otras condiciones.
- Ejecución perpetua sin parada interna: la política corre hasta que se detiene externamente, lo que exige supervisión y mecanismos de parada en el daemon.
- Sesgos y alucinaciones: no aplican en el sentido habitual de modelos de lenguaje, pero sí existe el riesgo de fallos de estabilidad o derivas de la marcha en ejecuciones prolongadas, no evaluadas en la información disponible.
- Advertencia de seguridad: cargar una política en un robot físico implica riesgo de movimiento inesperado; debe validarse en un entorno controlado antes de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-c
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
