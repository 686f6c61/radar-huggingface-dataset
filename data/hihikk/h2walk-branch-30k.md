# hihikk/H2walk-branch-30k

## Resumen

H2walk-branch-30k es un conjunto de checkpoints de una política de aprendizaje por refuerzo entrenada con IsaacLab y RSL-RL, publicado por el usuario hihikk en Hugging Face. No se trata de un modelo de lenguaje ni de un modelo fundacional: es el resultado de un entrenamiento de control (probablemente locomoción de un robot bípedo o humanoide, a juzgar por el nombre "walk" y la rama "branch") que se ha exportado para su reutilización o inspección.

El repositorio contiene 16 checkpoints que cubren las iteraciones 0 a 29999 de un único run identificado como `2026-10-23_04-48-02`, junto con los ficheros `params/env.yaml` y `params/agent.yaml`, que congelan la configuración del entorno y del algoritmo PPO empleada en el lanzamiento. Cada checkpoint incluye el estado del actor, del crítico, el normalizador de observaciones y el contador de iteración, lo que permite reanudar el entrenamiento.

Su relevancia es acotada y muy específica: sirve como material reproducible para quien quiera continuar el entrenamiento, analizar la evolución de la política a lo largo de 30 000 iteraciones o reutilizar el actor entrenado en un entorno IsaacLab equivalente. No hay información pública sobre la tarea exacta, el robot objetivo ni los resultados obtenidos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico de RSL-RL (red neuronal, detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en FP32/PyTorch nativo) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch `torch.save`, 16 checkpoints) |

## Arquitectura y entrenamiento

La política se entrena con RSL-RL, una implementación de PPO para aprendizaje por refuerzo en robótica, sobre el simulador IsaacLab. El checkpoint contiene un actor y un crítico separados (`actor.*` y `critic.*` en `model_state_dict`), además de un normalizador de observaciones con media y desviación móviles (`obs_norm_state_dict`). No se especifica el número de capas, el tamaño de las capas ocultas, la dimensión del espacio de observación ni la del espacio de acciones.

El run se congeló el 2026-10-23 y se exportaron 16 checkpoints a lo largo de 30 000 iteraciones de PPO. No hay información sobre el número de entornos paralelos, la composición de recompensas, el dominio de aleatorización ni si se aplicaron técnicas adicionales como curriculum learning. La configuración exacta está en `params/env.yaml` y `params/agent.yaml`, pero su contenido no se ha publicado en la model card.

## Capacidades

- Control de políticas de locomoción o tareas de robótica simulada en IsaacLab, siempre que se use el mismo entorno y la misma configuración que en `params/env.yaml`.
- Reanudación del entrenamiento desde cualquier checkpoint mediante `--resume`, ya que cada `.pt` guarda el contador de iteración y el estado del crítico.
- Extracción del actor para despliegue en inferencia: el diccionario `actor_state` se obtiene filtrando las claves que empiezan por `actor.` y excluyendo `actor.std`.
- Normalización de observaciones en tiempo de inferencia usando `obs_norm_state_dict` (media y desviación móviles).
- No soporta generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No hay capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Reanudar el entrenamiento de PPO: cargar `model_29999.pt` con `--resume` en RSL-RL permite continuar desde la iteración 30 000 sin reiniciar el currículo ni perder el estado del crítico.
- Análisis de curvas de aprendizaje: los 16 checkpoints permiten reconstruir la evolución de la recompensa y de la política a lo largo de las 30 000 iteraciones para diagnosticar inestabilidad o estancamiento.
- Evaluación comparativa de checkpoints: cargar varios modelos y medir su rendimiento en el mismo entorno IsaacLab para seleccionar el mejor punto de la trayectoria de entrenamiento.
- Despliegue del actor en un bucle de control: extraer `actor_state` y ejecutar la política en un simulador o en un robot real, aplicando antes la normalización de observaciones con `obs_norm_state_dict`.
- Reproducibilidad de experimentos: al estar congelados `env.yaml` y `agent.yaml`, se puede replicar exactamente el mismo run y comparar con variantes modificadas.
- Estudio de robustez de políticas: evaluar cómo cambia el comportamiento entre checkpoints tempranos y tardíos para analizar la convergencia y la posible sobreespecialización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 1,4 GB y los checkpoints suman 270 MB, por lo que la inferencia del actor cabe holgadamente en cualquier GPU consumer con al menos 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA compatible con PyTorch (RTX 3060 o superior es suficiente para inferencia); para reentrenar con IsaacLab se recomienda una GPU con más VRAM (RTX 4090, A100 o H100) por el coste del simulador y de los entornos paralelos.
- Cabe en GPU consumer: sí, la inferencia del actor es trivial en términos de memoria.
- Opciones de despliegue: PyTorch nativo (`torch.load`), exportación a TorchScript u ONNX si se necesita, e integración en IsaacLab/RSL-RL para entrenamiento.
- Latencia y throughput: no disponibles; dependen del tamaño de la red y del hardware, pero al ser una política pequeña la latencia por paso debería ser de milisegundos.

## Comparativa con modelos similares

No disponible. No se conocen políticas públicas comparables con la misma configuración de IsaacLab/RSL-RL y el mismo run, y la model card no ofrece métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse para generación de texto, código ni tareas de NLP.
- La licencia no está especificada, por lo que no se puede garantizar su uso comercial; conviene contactar con el autor antes de reutilizarlo en producción.
- La política solo es válida para el entorno y la configuración exactos de `params/env.yaml`; fuera de ese dominio su comportamiento es impredecible.
- No se documenta el robot, la tarea ni las métricas de éxito, lo que impide evaluar su calidad sin ejecutarla.
- Riesgo de sobreajuste al simulador: no hay información sobre aleatorización de dominio ni sobre transferencia a hardware real.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; trátese como material experimental.
- Los checkpoints incluyen el crítico y el normalizador, pero no se documenta el tamaño de la red ni la dimensión de observación/acción.

## Enlaces

- Hugging Face: https://huggingface.co/hihikk/H2walk-branch-30k
- IsaacLab: https://github.com/isaac-sim/IsaacLab
- RSL-RL: https://github.com/leggedrobotics/rsl_rl
