# lerobot-projects/act_nest_cups

## Resumen

`lerobot-projects/act_nest_cups` es una política de control robótico basada en ACT (Action Chunking Transformer) entrenada para un brazo SO-101. Resuelve una tarea concreta de manipulación: coger la taza más cercana al robot y apilarla dentro de otra, repitiendo el movimiento hasta formar una única pila. El modelo se publica como checkpoint final de 100.000 pasos dentro del ecosistema LeRobot, con licencia Apache 2.0.

No es un modelo de lenguaje: es un modelo de imitación (behavior cloning) que mapea observaciones visuales y de estado articular a acciones de 6 articulaciones. Su relevancia radica en que ejemplifica el flujo actual de entrenamiento de políticas robóticas de bajo coste: dataset pequeño (75 episodios, 40.901 fotogramas a 30 FPS), backbone ResNet-18 con pesos ImageNet y entrenamiento de poco más de una hora en una única GPU L40S por unos 3 dólares.

El repositorio ocupa 0,2 GB e incluye el checkpoint de 100.000 pasos y el `train_config.json` con la configuración completa. La política está pensada para ejecutarse con `--policy.path=lerobot-projects/act_nest_cups` en LeRobot 0.7.x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet-18 (pesos ImageNet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acciones de 50 pasos (1,7 s a 30 FPS) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (checkpoint LeRobot; el repo ocupa 0,2 GB) |

## Arquitectura y entrenamiento

ACT es una política de imitación que combina un codificador visual (ResNet-18 preentrenado en ImageNet) con un transformer que predice un chunk de acciones futuras en lugar de una sola acción. En esta configuración, `chunk_size` es 50 (1,7 s a 30 FPS, frente al valor por defecto de 100) y `n_action_steps` es 1, de modo que se genera una nueva predicción en cada paso de control. Se activa `temporal_ensemble_coeff=0.01`, que suaviza y promedia las predicciones solapadas de los chunks.

El entrenamiento usa 75 episodios y 40.901 fotogramas del dataset `lerobot-projects/nest_cups`, con una única cámara frontal (`observation.images.front`, 640×480) montada en el gripper y estado/acción de 6 articulaciones en posición. Se entrenó durante 100.000 pasos (aproximadamente 20 épocas) con batch size 8, learning rate 1e-5 tanto para la política como para el backbone y `kl_weight=10`. La aumentación de imagen se limitó a transformaciones de color (brillo, contraste, saturación, tono y nitidez), sin desplazamientos ni rotaciones, para no romper la geometría fija de la cámara del gripper. El entrenamiento se ejecutó en Modal con 1× L40S, 8 núcleos de CPU y 32 GB de RAM, en 1 h 17 min (21,6 pasos/s), con un coste aproximado de 3 dólares. Se guardaron checkpoints cada 20.000 pasos (20k–100k), y este repo contiene el de 100.000 pasos.

## Capacidades

- Control robótico de manipulación: genera comandos de posición para 6 articulaciones del brazo SO-101.
- Ejecución de la tarea de apilado de tazas: coger la taza más cercana y colocarla dentro de otra, repetidamente.
- Percepción visual desde cámara de gripper a 640×480, con robustez a variaciones de color gracias a la aumentación aplicada en entrenamiento.
- Predicción de chunks de acción con solapamiento temporal y suavizado mediante ensemble temporal.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Automatización de tareas de apilado en laboratorio: el modelo ejecuta el ciclo "coger taza y apilar" sobre el brazo SO-101, útil para validar pipelines de imitación con datasets pequeños antes de escalar a tareas más complejas.
- Banco de pruebas para investigación en behavior cloning: sirve como referencia reproducible de configuración ACT (chunk_size reducido, n_action_steps=1, ensemble temporal) sobre un dataset de 75 episodios.
- Evaluación de aumentación de color en políticas visuales: al limitar la aumentación a transformaciones de color, permite medir el impacto de la robustez cromática sin alterar la geometría de la cámara del gripper.
- Prototipado de flujos LeRobot 0.7.x: el checkpoint y el `train_config.json` permiten reproducir el entrenamiento completo en una sola GPU L40S en poco más de una hora por unos 3 dólares.
- Demostraciones de robótica de bajo coste: el modelo cabe en un repo de 0,2 GB y se carga con un único flag (`--policy.path`), lo que facilita montar demos en hardware modesto.
- Generación de datos sintéticos o de evaluación para tareas de apilado: puede usarse como política base para comparar variantes de configuración (chunk size, ensemble, aumentación) en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: 1× L40S, 8 núcleos de CPU y 32 GB de RAM (Modal), 1 h 17 min para 100.000 pasos a 21,6 pasos/s.
- Inferencia: no se especifica VRAM; el repo ocupa 0,2 GB y el backbone es ResNet-18, por lo que el checkpoint es ligero y cabe en GPU consumer, aunque no se indica un modelo concreto.
- Despliegue: LeRobot 0.7.x (`lerobot[training]==0.7.*`), cargando con `--policy.path=lerobot-projects/act_nest_cups`.
- Latencia y throughput de inferencia: no disponibles.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no aplican, es un modelo de robótica, no de lenguaje.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, dentro del ecosistema LeRobot existen otras políticas ACT y de imitación entrenadas para brazos SO-101, pero no se han aportado datos de parámetros, contexto ni rendimiento para comparar.

## Limitaciones y advertencias

- La tarea está acotada a "apilar tazas": el modelo no generaliza a otras tareas de manipulación.
- El dataset no contiene episodios de "ya apilado", por lo que el robot debe detenerse manualmente tras el último movimiento.
- Solo se entrenó con una cámara frontal montada en el gripper a 640×480; cambiar la cámara o su montaje invalida la política.
- La aumentación se limitó a color para preservar la geometría; no hay evidencia de robustez a cambios de iluminación extremos, oclusiones o fondos distintos.
- No hay benchmarks publicados ni métricas de éxito de la tarea en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrecen garantías sobre el comportamiento del modelo en producción.
- Riesgo de sobreajuste al entorno del dataset: 75 episodios es un conjunto pequeño, y el rendimiento fuera de las condiciones de entrenamiento no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lerobot-projects/act_nest_cups
- Dataset: `lerobot-projects/nest_cups` (referenciado en la model card; no se ha proporcionado URL directa)
