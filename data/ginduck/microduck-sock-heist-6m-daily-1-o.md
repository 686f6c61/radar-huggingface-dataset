# GinDuck/microduck-sock-heist-6m-daily-1-o

## Resumen

microduck-sock-heist-6m-daily-1-o es una política de control entrenada mediante aprendizaje por refuerzo para el robot microduck de Pollen Robotics, un pequeño robot caminante. El modelo ha sido publicado por el usuario GinDuck como parte de una serie de checkpoints diarios ("daily-1") dentro de los retos de microduck, y corresponde al checkpoint 150 de un entrenamiento con semilla 3.

La política resuelve una tarea concreta de locomoción: desplazarse aproximadamente 6 metros en unos 10 segundos sobre el entorno "sock-heist". Se trata de una política perpetua (se ejecuta de forma continua hasta que se detiene) que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, diseñada para cargarse directamente en una ranura de política del robot mediante el demonio `robotctl`.

Su relevancia es limitada fuera del ecosistema microduck: es un artefacto de investigación/competición con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y sin idiomas especificados, orientado exclusivamente a robótica embebida y evaluación en carreras de la Arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal; arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política perpetua; ventana de observación de 61 dimensiones por paso, 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con aprendizaje por refuerzo en el entorno `Mjlab-SockHeist6m-MicroDuck`, perteneciente al repositorio `pollen-robotics/microduck-challenges` (rama `daily-1`, commit `32c69bc64`). La base de entrenamiento es `mjlab-microduck 0.1.0` en el commit `1efd853be`. La política opera a 50 Hz con 61 dimensiones de observación y 14 acciones, y el normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que se alimentan observaciones en bruto.

El entrenamiento se realizó con 4096 entornos en paralelo, hasta 600 iteraciones máximas del agente, semilla 3 y registro en TensorBoard, con el nombre de ejecución `daily-1`. El checkpoint publicado es el 150, descrito por el autor como un entrenamiento ligeramente más avanzado con una nueva semilla que logra recorrer unos 6 metros en aproximadamente 10 segundos. El autor advierte que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el comando con el mismo código, `uv.lock` y semilla produce una política comparable, no los mismos pesos. No se dispone de información sobre la arquitectura interna de la red ni sobre el número de parámetros.

## Capacidades

- Control de locomoción del robot microduck: política perpetua que genera una marcha continua hasta recibir orden de parada.
- Interfaz de observación/acción fija: 61-D de observación, 14 acciones a 50 Hz.
- Normalización de observaciones integrada en el ONNX, permitiendo alimentar observaciones en bruto.
- Carga directa en el robot mediante `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-o`.
- Compatibilidad con el manifiesto de políticas microduck (schema 2).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación en carreras de la Arena de microduck: la política está entrenada específicamente para el reto "sock-heist" con objetivo de recorrer 6 metros en unos 10 segundos, por lo que puede cargarse en una ranura del robot y usarse directamente en competiciones o pruebas cronometradas.
- Experimentación en robótica con aprendizaje por refuerzo: sirve como checkpoint de referencia para comparar políticas entrenadas con distintas semillas y checkpoints dentro de la misma rama `daily-1`.
- Reproducción de entrenamientos: el repositorio `microduck-challenges` y el comando documentado permiten regenerar políticas comparables con el mismo `uv.lock`, semilla y configuración de entornos.
- Desarrollo de pipelines de despliegue embebido: el formato ONNX con normalizador integrado y el manifiesto JSON facilitan integrar la política en el demonio `robotctl` del robot sin preprocesado adicional.
- Investigación en control continuo a 50 Hz: la política ilustra un caso de control reactivo de alta frecuencia con observaciones y acciones de baja dimensión, útil como banco de pruebas para técnicas de RL.
- Integración en la aplicación QuackPack: el autor enlaza la app para seguir carreras y copas de la Arena en iPhone, por lo que la política puede emplearse como contenido de demostración en ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado por el autor es cualitativo y aproximado: recorrer unos 6 metros en aproximadamente 10 segundos en el entorno "sock-heist" (checkpoint 150, semilla 3).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y el modelo se ejecuta como política ONNX de baja dimensión en el propio robot.
- GPU recomendadas: no aplica para inferencia; el despliegue previsto es en el hardware embebido del microduck mediante `robotctl`.
- Cabe en consumer GPU: no disponible (no está pensado para GPU; la inferencia es en robot).
- Opciones de despliegue: demonio `robotctl` del microduck (`robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-o`); el entrenamiento se realiza con `mjlab` (GPU) a través de `uv run train`.
- Latencia y throughput estimados: no disponible; la política está diseñada para ejecutarse a 50 Hz en el robot.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Dentro del propio ecosistema microduck existirían otras políticas de la serie "daily" del autor y de otros participantes en `microduck-challenges`, pero no se han facilitado datos de parámetros, contexto, rendimiento ni licencia para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-6m-daily-1-o | no disponible | no disponible | ~6 m en ~10 s (dato del autor) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas microduck | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una política de RL entrenada en un entorno simulado concreto, su comportamiento fuera de la distribución de entrenamiento (terrenos, fricciones o perturbaciones distintas) no está garantizado.
- Riesgo de alucinación: no aplica como modelo de lenguaje; el riesgo equivalente es la generalización pobre de la política a condiciones no vistas.
- Limitaciones de contexto o idioma: no aplica; la política no procesa lenguaje ni tiene ventana de contexto textual. Su "contexto" es una observación de 61 dimensiones por paso a 50 Hz.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveat de producción: el autor advierte que el entrenamiento no es reproducible bit a bit entre máquinas; el checkpoint 150 con semilla 3 produce una política concreta, pero regenerarla dará pesos distintos aunque comparables.
- El modelo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; se trata de un artefacto de competición/experimentación, no de un componente validado para producción.
- El checkpoint es el 150 de un entrenamiento planificado hasta 600 iteraciones, por lo que no representa el resultado final de la ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-o
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Retos microduck (entrenamiento): https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
