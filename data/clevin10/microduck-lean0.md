# Clevin10/microduck-lean0

## Resumen

`microduck-lean0` es una política de control entrenada por refuerzo (reinforcement learning) para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario Clevin10 en Hugging Face. No es un modelo de lenguaje: es un artefacto de robótica que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz, distribuido en formato ONNX y cargable directamente en un slot de política del robot mediante el comando `robotctl policy load`.

La política se entrenó con el entorno de simulación `mjlab-microduck` (versión 0.1.0) bajo la tarea `Mjlab-Sprint2m-MicroDuck`, con 3072 entornos paralelos, 3000 iteraciones máximas y semilla 1, hasta el checkpoint 1000. Su comportamiento es "perpetuo": una marcha que se ejecuta de forma continua hasta que se le indica lo contrario.

Es relevante como ejemplo de flujo de trabajo reproducible de RL para robótica: el repositorio incluye el commit exacto, el `uv.lock`, el comando de entrenamiento y la semilla, de modo que cualquiera puede regenerar una política comparable. El modelo tiene 0 descargas y 0 likes en el momento de la consulta y el tamaño del repositorio es de 0.0 GB según la metadata de Hugging Face, lo que sugiere un artefacto muy ligero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control para robótica entrenada con reinforcement learning (arquitectura de red no especificada en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (se distribuye en ONNX; el normalizador de observaciones está integrado en `policy.onnx`) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (capas, tamaño de hidden state, tipo de red). Lo que sí especifica es la interfaz: 61 dimensiones de observación de entrada, 14 dimensiones de acción de salida y una frecuencia de control de 50 Hz. El normalizador de observaciones está embebido en `policy.onnx`, por lo que el consumidor debe alimentar observaciones en bruto.

El entrenamiento se realizó con el framework `mjlab-microduck` 0.1.0 (commit `1efd853be`) sobre el repositorio `pollen-robotics/microduck-challenges`, rama `main`, commit `b58485d44`. Los hiperparámetros registrados son: tarea `Mjlab-Sprint2m-MicroDuck`, 3072 entornos en paralelo (`--env.scene.num-envs 3072`), máximo de 3000 iteraciones (`--agent.max-iterations 3000`), semilla 1 y checkpoint 1000. El autor advierte explícitamente de que el entrenamiento con RL en GPU no es bit-reproducible entre máquinas: repetir el mismo comando produce una política comparable, no los mismos pesos.

## Capacidades

- Control locomotor continuo de un robot cuadrúpedo microduck a 50 Hz.
- Política "perpetua": ejecuta una marcha de forma indefinida hasta que se le ordena detenerse.
- Interfaz de observación de 61 dimensiones y acción de 14 dimensiones.
- Normalización de observaciones integrada en el grafo ONNX, sin preprocesado externo.
- Carga directa en un slot de política del robot mediante `robotctl policy load <slot> Clevin10/microduck-lean0`.
- Compatibilidad con el esquema 2 de manifiesto de políticas de microduck (`manifest.json`).
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso: es exclusivamente una política de control motor.

## Casos de uso

- Marcha continua en el robot microduck: cargar la política en un slot con `robotctl policy load` y dejar que el robot camine de forma indefinida; es adecuada porque la política está diseñada como marcha perpetua a 50 Hz.
- Demostración de locomoción en investigación: usar la política como línea base reproducible para comparar con otras políticas entrenadas en la misma tarea `Mjlab-Sprint2m-MicroDuck`.
- Reproducción de experimentos de RL: seguir el comando documentado (`uv sync`, `uv run train ...`) para regenerar una política comparable y validar pipelines de entrenamiento en simulación.
- Integración en el daemon de microduck: el `manifest.json` sigue el esquema 2 del manifiesto de políticas, por lo que se puede desplegar en el flujo estándar del daemon sin adaptadores adicionales.
- Evaluación de despliegue ONNX en hardware embebido: al distribuirse como `policy.onnx` con el normalizador embebido, se puede ejecutar en runtimes ONNX ligeros del propio robot.
- Benchmarking de tareas de sprint: la tarea `Mjlab-Sprint2m-MicroDuck` sugiere un objetivo de desplazamiento de 2 metros; la política sirve para medir tiempos y estabilidad de la marcha en esa tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y el artefacto es un único `policy.onnx`, por lo que la huella es mínima y previsiblemente cabe en el propio robot.
- GPU recomendadas: no disponible. El entrenamiento se realizó con 3072 entornos paralelos, lo que requiere una GPU de gama alta, pero la model card no especifica el hardware utilizado.
- Cabe en GPU de consumo: no disponible; por el tamaño del artefacto es esperable que la inferencia funcione en CPU o en hardware embebido, pero no hay datos confirmados.
- Opciones de despliegue: runtime ONNX en el robot microduck mediante `robotctl policy load <slot> Clevin10/microduck-lean0`; el normalizador va embebido en el ONNX.
- Latencia y throughput estimados: no disponible; la política opera a 50 Hz según la model card, pero no se publican cifras de latencia.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otras políticas para microduck ni de modelos comparables en la misma tarea.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de texto, visión, código ni razonamiento; cualquier uso fuera del control del robot microduck está fuera de su ámbito.
- Licencia no disponible: no se especifica el régimen de uso, por lo que el uso comercial queda sin garantía legal hasta que el autor lo aclare.
- El entrenamiento no es bit-reproducible: el propio autor advierte de que repetir el comando produce una política comparable, no los mismos pesos.
- La arquitectura interna de la red no está documentada en la model card, lo que dificulta el análisis y la modificación de la política.
- El modelo tiene 0 descargas y 0 likes y se publicó el 2026-12-15; no hay evidencia de validación por parte de la comunidad.
- La política está acoplada a la interfaz concreta de microduck (61 observaciones, 14 acciones, 50 Hz) y al esquema 2 del manifiesto; no es portable a otros robots sin reentrenamiento.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo de lenguaje.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Clevin10/microduck-lean0
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de challenges de microduck: https://github.com/pollen-robotics/microduck-challenges
