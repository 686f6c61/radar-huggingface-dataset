# kavin734/onehandedact4

## Resumen

`kavin734/onehandedact4` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación publicado en el paper arXiv:2304.13705 que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real, por el usuario kavin734.

La política está especializada en una única tarea: "pick up the cube" (coger el cubo). Consume el estado del robot (vector de 8 dimensiones) y dos cámaras (`right` y `overview`, ambas a 360x360 píxeles) y produce un vector de acción de 8 dimensiones. El entrenamiento se realizó sobre el dataset `kavin734/onehandedsort3`, con 80 episodios y 19.767 fotogramas a 30 FPS.

Con 51,7 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo pequeño orientado a despliegue en robots físicos, no a inferencia de propósito general. Su relevancia radica en ser un ejemplo reproducible del flujo completo de LeRobot: grabación de datos teleoperados, entrenamiento con ACT y despliegue mediante `lerobot-rollout`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.672.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que, en lugar de predecir una acción por paso de tiempo, predice un chunk de varias acciones futuras. La arquitectura combina un codificador visual (procesa las dos imágenes de cámara) con un transformer que fusiona las observaciones y genera las acciones. Este enfoque de "action chunking" reduce el error de composición acumulado en tareas de manipulación y suele lograr tasas de éxito altas con datos teleoperados.

El entrenamiento se realizó con LeRobot 0.7.0 durante 32.000 pasos, con batch size 32, optimizador AdamW, learning rate 1e-05 y semilla 1000. El dataset de entrenamiento (`kavin734/onehandedsort3`) contiene 80 episodios, 19.767 fotogramas a 30 FPS, con la tarea "pick up the cube". No se dispone de información sobre composición del dataset, aumentos de datos ni si hubo fases adicionales de ajuste.

## Capacidades

- Control robótico por imitación: genera acciones de 8 dimensiones a partir del estado del robot y de dos vistas de cámara.
- Predicción de chunks de acción: emite secuencias cortas de acciones en lugar de pasos aislados, lo que mejora la estabilidad en manipulación.
- Percepción visual multimodal: procesa simultáneamente las cámaras `right` y `overview` a 360x360.
- Tarea especializada: entrenado exclusivamente para "pick up the cube"; no generaliza a otras tareas sin reentrenamiento.
- Integración con LeRobot: soporta despliegue mediante `lerobot-rollout` y reentrenamiento mediante `lerobot-train`.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento (no aplica a una política de robótica).

## Casos de uso

- Manipulación de objetos en laboratorio: la política ejecuta la tarea "pick up the cube" sobre un robot equipado con dos cámaras y un espacio de acción de 8 dimensiones; es adecuada porque ACT está diseñado para tareas de pick-and-place con datos teleoperados.
- Reproducción de experimentos de aprendizaje por imitación: sirve como referencia reproducible del pipeline LeRobot (dataset, entrenamiento ACT, despliegue) para validar configuraciones de hardware y cámaras.
- Base para fine-tuning en tareas similares: al estar entrenada con 80 episodios y 19.767 fotogramas, puede servir como punto de partida para reentrenar con `lerobot-train` en tareas de recogida de objetos relacionadas.
- Evaluación de infraestructura robótica: útil para probar latencia, calibración de cámaras y sincronización de observaciones antes de escalar a políticas mayores.
- Docencia y formación en robótica: ejemplo compacto (51,7 M de parámetros, 0,2 GB) para enseñar el ciclo completo de imitación con ACT.
- Integración en pipelines de investigación: al estar en formato safetensors y librería lerobot, se integra directamente en scripts de evaluación y rollout existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y pesos en safetensors (repo de 0,2 GB), la huella es pequeña y cabe holgadamente en GPUs consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: sí, por tamaño de parámetros (51,7 M), aunque no se especifican requisitos mínimos.
- Opciones de despliegue: `lerobot-rollout` con `--policy.path=kavin734/onehandedact4`; entrenamiento con `lerobot-train` y `--policy.type=act`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información recibida. Como referencia de categoría, ACT es el método descrito en arXiv:2304.13705 y la implementación de LeRobot es la referencia estándar, pero no se dispone de datos comparativos de rendimiento frente a otras políticas.

## Limitaciones y advertencias

- Especialización extrema: entrenada solo para "pick up the cube"; no se espera generalización a otras tareas sin reentrenamiento.
- Sin resultados de evaluación: no hay tasas de éxito publicadas, por lo que el rendimiento real en robot es desconocido.
- Licencia no disponible: no se especifica licencia, lo que impide confirmar si el uso comercial está permitido.
- Dataset pequeño: 80 episodios y 19.767 fotogramas; puede ser insuficiente para robustez ante variaciones de iluminación, posiciones de objetos o distractores.
- Dependencia de hardware y calibración: requiere un robot de tipo `specialist` y dos cámaras con nombres que coincidan con las claves de observación (`right`, `overview`).
- Riesgo de sobreajuste al entorno de grabación: no hay información sobre diversidad de escenarios en el dataset.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje; no aplica.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso o validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavin734/onehandedact4
- Dataset de entrenamiento: https://huggingface.co/datasets/kavin734/onehandedsort3
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kavin734/onehandedsort3
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
