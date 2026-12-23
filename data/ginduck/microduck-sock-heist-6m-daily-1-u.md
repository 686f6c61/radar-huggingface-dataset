# GinDuck/microduck-sock-heist-6m-daily-1-u

## Resumen

microduck-sock-heist-6m-daily-1-u es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot microduck de Pollen Robotics. El modelo recibe observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, funcionando como una política perpetua que controla la marcha del robot de forma continua hasta que se le indique lo contrario. Se distribuye como un archivo ONNX con el normalizador de observaciones integrado.

El checkpoint 210 corresponde a un entrenamiento con semilla 3 sobre la tarea Mjlab-SockHeist6m-MicroDuck, en la que el robot debe recorrer aproximadamente 6 metros en unos 10 segundos. El modelo se enmarca en el ecosistema microduck-challenges, un conjunto de retos de robótica simulada con mjlab (simulación basada en MuJoCo) y entrenamiento con 4096 entornos paralelos durante 600 iteraciones.

Su relevancia radica en que ejemplifica el flujo completo de entrenamiento y despliegue de políticas de locomoción en robots de bajo coste: simulación masiva, exportación a ONNX y carga directa en el daemon del robot mediante `robotctl`. No es un modelo de lenguaje, sino un controlador de robótica especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal para control robótico); arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control reactiva; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con aprendizaje por refuerzo en el framework mjlab (simulación física basada en MuJoCo). La tarea `Mjlab-SockHeist6m-MicroDuck` entrena al robot microduck para recorrer 6 metros, con una observación de 61 dimensiones y 14 acciones a 50 Hz. El entrenamiento se ejecutó con 4096 entornos paralelos, 600 iteraciones máximas, semilla 3 y registro en TensorBoard, sobre la rama `daily-1` del repositorio microduck-challenges (commit 32c69bc64), partiendo de mjlab-microduck 0.1.0.

La política se exporta a ONNX con el normalizador de observaciones integrado, de modo que el robot puede alimentar observaciones en bruto directamente. El autor advierte de que el entrenamiento con RL en GPU no es reproducible bit a bit: repetir el mismo comando con la misma semilla produce una política comparable, pero no los mismos pesos. No se documenta la arquitectura interna de la red (capas, tamaño, tipo de red), ni el algoritmo de RL empleado, ni la composición del dataset de entrenamiento (al ser RL en simulación, no hay dataset supervisado).

## Capacidades

- Control de locomoción del robot microduck: genera una marcha continua (política perpetua) que se ejecuta hasta recibir una orden de parada.
- Entrada de observaciones de 61 dimensiones y salida de 14 acciones a 50 Hz.
- Normalización de observaciones integrada en el ONNX, permitiendo alimentar observaciones sin procesar.
- Carga directa en el robot mediante el comando `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-u`.
- Compatibilidad con el manifiesto de políticas microduck schema 2.
- No dispone de capacidades de generación de texto, visión, tool calling, razonamiento multi-paso ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Locomoción autónoma del microduck en simulaciones de competición: la política puede cargarse en un slot y ejecutar la marcha de 6 metros para participar en las carreras y copas de Arena del ecosistema microduck, midiendo tiempos de recorrido de aproximadamente 10 segundos.
- Evaluación comparativa de políticas: al ser un checkpoint concreto (210, semilla 3), sirve como referencia para comparar tiempos y estabilidad de marcha frente a otros checkpoints de la misma tarea.
- Despliegue en robot físico: mediante `robotctl policy load`, la política se carga en el daemon del robot para pruebas de locomoción real con el microduck.
- Reproducción de experimentos de RL: el comando de entrenamiento documentado permite regenerar una política comparable y validar la metodología de entrenamiento masivo (4096 entornos) en mjlab.
- Base para fine-tuning o continuación del entrenamiento: el checkpoint puede servir como punto de partida para nuevas semillas o tareas del repositorio microduck-challenges.
- Integración en pipelines de investigación en robótica: el formato ONNX facilita la carga en distintos runtimes y la inspección del modelo fuera del entorno del robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la política recorre aproximadamente 6 metros en unos 10 segundos (checkpoint 210, semilla 3), sin métricas comparativas formales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y la política es de dimensiones reducidas (61 observaciones, 14 acciones), por lo que previsiblemente cabe en cualquier GPU e incluso en CPU.
- GPU recomendadas: no disponible; para inferencia de una política de este tamaño no se requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el reducido tamaño de entrada y salida.
- Opciones de despliegue: ONNX Runtime (formato `policy.onnx`), y el daemon del robot microduck mediante `robotctl policy load`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la política opera a 50 Hz según la model card.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible. Como referencia contextual, el propio ecosistema microduck-challenges contiene otras políticas de la misma tarea y rama (`daily-1`), pero no se dispone de sus fichas ni métricas para establecer una comparativa.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia, por lo que el uso comercial queda sin clarificar y debe consultarse con el autor antes de emplearlo en producción.
- Especialización extrema: la política está entrenada para una única tarea (recorrer 6 metros con el microduck); no generaliza a otras tareas, morfologías ni robots.
- Reproducibilidad no bit a bit: el autor advierte de que el entrenamiento en GPU no es reproducible bit a bit; repetir el comando produce una política comparable, no idénticos pesos.
- Sin métricas formales: no hay benchmarks publicados ni evaluación de robustez ante perturbaciones, terrenos variables o fallos del robot.
- Dependencia del entorno de simulación: el rendimiento en el robot físico puede diferir del obtenido en mjlab/MuJoCo.
- Sin documentación de arquitectura interna: no se conocen el tamaño ni la estructura de la red, lo que dificulta el análisis y la auditoría del modelo.
- Sin información de sesgos ni de alucinación: no aplica en el sentido habitual al no ser un modelo de lenguaje, pero tampoco se documenta el comportamiento ante observaciones fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-u
- Repositorio microduck (robot): https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges (entrenamiento): https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (Arena): https://www.imundo.ch/quackpack/
