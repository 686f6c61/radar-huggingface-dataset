# herbertyfreire/microduck-sprint-2m-auto6

## Resumen

`microduck-sprint-2m-auto6` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo implementa una marcha perpetua (se ejecuta de forma continua hasta que se le indica lo contrario) que consume observaciones de 61 dimensiones y produce 14 acciones a una frecuencia de 50 Hz, pensada para cargarse en una ranura de política del robot.

El autor es `herbertyfreire` y el modelo se publica en Hugging Face bajo la librería `microduck`, con el fichero principal `policy.onnx` (el normalizador de observaciones está embebido en el propio ONNX, por lo que se alimentan observaciones en bruto) y un `manifest.json` conforme al esquema 2 de manifiestos de políticas de microduck. El entrenamiento se realizó con el framework `mjlab-microduck` (versión 0.1.0) sobre la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, partiendo de un checkpoint previo (`model_2746.pt`) y entrenando hasta el checkpoint 2995 con semilla 16.

Es relevante ahora porque muestra el flujo completo de extremo a extremo para políticas de robótica en simulación con MuJoCo/mjlab, exportadas a ONNX y desplegables directamente en un robot real mediante el comando `robotctl policy load`. El tamaño del repositorio es de 0,0 GB (prácticamente vacío en disco), coherente con una política pequeña de red neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de redes neuronales entrenada con RL en mjlab; no se especifica la topología) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (política de control; observación de 61 dimensiones) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

El modelo es una política de control robótico entrenada con aprendizaje por refuerzo dentro del entorno `mjlab-microduck` (versión 0.1.0, commit base `1efd853be`), construido sobre mjlab y MuJoCo. La tarea de entrenamiento es `Mjlab-Sprint2m-MicroDuck`, del repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `ecc1d0651`). La política consume un vector de observación de 61 dimensiones y emite 14 acciones a 50 Hz.

El entrenamiento se ejecutó con 4096 entornos en paralelo, un máximo de 250 iteraciones del agente, semilla 16, registro en TensorBoard con nombre de ejecución `auto6`, y reanudación desde el checkpoint `model_2746.pt` de la ejecución `2026-12-15_01-42-13_auto5`. El checkpoint final publicado es el 2995. El autor advierte que el entrenamiento con GPU no es reproducible bit a bit entre máquinas: repetir el mismo comando con la misma semilla produce una política comparable, no los mismos pesos.

La innovación práctica destacable es el empaquetado: el normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que el consumidor final alimenta observaciones en bruto sin preprocesado adicional, y el manifiesto sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon.

## Capacidades

- Control locomotor continuo de un robot cuadrúpedo microduck: genera una marcha perpetua que se ejecuta hasta que se le indica lo contrario.
- Entrada de 61 dimensiones y salida de 14 acciones a 50 Hz, compatible con el bucle de control del robot.
- Normalización de observaciones embebida en el ONNX, sin necesidad de pipeline de preprocesado externo.
- Carga directa en una ranura de política del robot mediante `robotctl policy load <slot> herbertyfreire/microduck-sprint-2m-auto6`.
- Distribución en formato ONNX, apta para inferencia en el propio robot o en un host cercano.
- No dispone de generación de texto, razonamiento, código, visión, audio, tool calling ni capacidades multilingües: es exclusivamente una política de control motor.

## Casos de uso

- Marcha continua en el robot microduck: cargar la política en una ranura con `robotctl policy load` y dejar que el robot camine de forma indefinida hasta recibir una orden de parada, aprovechando que la política está diseñada como marcha perpetua.
- Demostración de locomoción en investigación: usar la política como línea base reproducible (mismo commit, mismo `uv.lock`, misma semilla) para comparar experimentos de RL en la tarea `Mjlab-Sprint2m-MicroDuck`.
- Punto de partida para fine-tuning: reanudar el entrenamiento desde el checkpoint 2995 o desde `model_2746.pt` para explorar variantes de marcha o velocidades, dado que el autor documenta el comando exacto de reproducción.
- Integración en pipelines de robótica con ONNX Runtime: al distribuirse como `policy.onnx` con normalizador embebido, puede ejecutarse en un runtime ONNX en el host del robot sin dependencias de Python específicas de entrenamiento.
- Validación de manifiestos de política: servir como ejemplo de referencia del esquema 2 de manifiestos (`manifest.json`) para desarrolladores que implementen el cargador de políticas del daemon.
- Benchmarking de simulación a realidad: evaluar la transferencia de una política entrenada con 4096 entornos paralelos en mjlab a un robot físico microduck, midiendo estabilidad y consumo a 50 Hz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política es un ONNX pequeño, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no disponible. Para el entrenamiento se usó RL con 4096 entornos paralelos en GPU (el autor indica que el entrenamiento con GPU no es reproducible bit a bit), pero no se especifica el modelo de GPU empleado.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño mínimo del artefacto; no se detalla un modelo concreto.
- Opciones de despliegue: ONNX Runtime (formato `policy.onnx`) y el daemon `robotctl` del robot microduck; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la política está diseñada para ejecutarse a 50 Hz (periodo de 20 ms por paso de control).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia cualitativa, otras políticas de la misma familia se publican en el repositorio `pollen-robotics/microduck-challenges` y en el espacio de Hugging Face del mismo autor, pero no se han proporcionado datos de parámetros, contexto, rendimiento ni licencia de esas alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sprint-2m-auto6 | no disponible | no aplica (obs. 61-D) | no disponible | no disponible | Hugging Face + `robotctl` |
| Alternativas de la familia microduck | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de un despliegue productivo.
- Sesgos conocidos: no disponibles; al ser una política de RL entrenada en simulación, es esperable una brecha simulación-realidad no cuantificada en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de comportamientos no previstos fuera de la distribución de observaciones de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; la política opera sobre observaciones de 61 dimensiones y no procesa texto.
- Reproducibilidad: el propio autor advierte que el entrenamiento con GPU no es reproducible bit a bit; repetir el comando con la misma semilla produce una política comparable, no idéntica.
- Dependencia de infraestructura: el despliegue requiere el daemon `robotctl` y el esquema 2 de manifiestos de microduck; no se documenta compatibilidad con otros runtimes distintos de ONNX.
- Documentación escasa: no se especifican parámetros totales, arquitectura de la red, datos de entrenamiento ni métricas de rendimiento, lo que dificulta evaluar su calidad frente a otras políticas.

## Enlaces

- Hugging Face: https://huggingface.co/herbertyfreire/microduck-sprint-2m-auto6
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de desafíos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
