# cetiennec/mjlab-push-test-cartpole

## Resumen

`cetiennec/mjlab-push-test-cartpole` es una política de control entrenada por refuerzo (reinforcement learning) para la tarea `Mjlab-Cartpole-Balance` del framework de simulación robótica mjlab, desarrollado por el equipo de MuJoCo (mujocolab). El autor del repositorio es `cetiennec` y se trata de un artefacto experimental de bajo perfil: 0 descargas, 0 likes y un tamaño de repositorio de 0.0 GB (solo contiene el checkpoint y ficheros auxiliares).

La política se entrenó con PPO mediante la librería RSL-RL a partir del checkpoint `model_42.pt`, correspondiente a la iteración 42, y se exporta también como grafo ONNX del actor (`policy.onnx`) para su despliegue en inferencia. No es un modelo de lenguaje ni un modelo fundacional: es un controlador específico para el problema clásico de equilibrar un poste sobre un carro, con observaciones y acciones continuas de baja dimensión.

Su relevancia es limitada y de carácter técnico: sirve como ejemplo reproducible de un pipeline completo de entrenamiento con RL en mjlab (entrenamiento, exportación a ONNX y reproducción en vídeo), útil para desarrolladores que quieran validar su flujo de trabajo antes de escalar a tareas robóticas más complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico (MLP) entrenada con PPO mediante RSL-RL; el actor se exporta a ONNX |
| Parametros totales | No disponible (no se indica el número de parámetros de la red) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de control, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en precisión de entrenamiento (`.pt`) y como ONNX sin cuantizar |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch de RSL-RL (`model_42.pt`, con actor, crítico y estado del optimizador) y actor exportado a ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política sigue el esquema estándar de actor-crítico utilizado por RSL-RL para tareas de control continuo en simulación física. El entrenamiento se realizó con PPO sobre la tarea `Mjlab-Cartpole-Balance` de mjlab, que simula el clásico problema del carro y el poste (cartpole) en MuJoCo. El checkpoint publicado corresponde a la iteración 42 (`model_42.pt`), un número muy bajo, lo que sugiere un entrenamiento corto o de prueba más que una política convergida.

El repositorio incluye la configuración del runner empleada durante el entrenamiento (`params/agent.yaml`), lo que permite reproducir la configuración de hiperparámetros. No se documentan el número de pasos de entorno, la composición de los datos de entrenamiento (generados por el simulador), ni detalles de la red neuronal (capas, activaciones, tamaño de las capas ocultas). Tampoco se indica si hubo técnicas adicionales como domain randomization, currículo de tareas o recompensas específicas.

## Capacidades

- Control continuo de un sistema dinámico de baja dimensión (equilibrio de un poste sobre un carro) mediante observaciones del estado y acciones continuas.
- Inferencia a través de dos formatos: checkpoint PyTorch de RSL-RL y actor exportado a ONNX, lo que facilita su integración en runtimes de inferencia sin dependencia de PyTorch.
- Reproducción de la política en el simulador mjlab mediante el comando `play` con carga directa desde el Hub (`hf://`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No dispone de tool calling, function calling ni capacidades de agente o razonamiento multi-paso.
- No tiene capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Validación de pipelines de RL en mjlab: el repositorio sirve como ejemplo mínimo para comprobar que el flujo de entrenamiento con PPO, exportación a ONNX y carga desde el Hub funciona correctamente antes de entrenar tareas más complejas.
- Pruebas de integración de inferencia ONNX en robótica: `policy.onnx` permite verificar el despliegue de una política exportada en un runtime ONNX Runtime dentro de un bucle de control simulado.
- Reproducción de experimentos de investigación: el fichero `params/agent.yaml` y el checkpoint permiten replicar el entrenamiento y comparar resultados con otras semillas o configuraciones.
- Benchmark de control clásico: la tarea cartpole es un problema de referencia bien conocido, útil para medir la estabilidad y velocidad de convergencia de nuevos algoritmos de RL implementados sobre mjlab.
- Material docente: el vídeo `replay.mp4` y el código de uso mínimo (`uv run play ...`) facilitan demostraciones en cursos o talleres sobre simulación física y aprendizaje por refuerzo.
- Prueba de carga de checkpoints desde Hugging Face Hub: el flujo `hf://usuario/repo/fichero` con `pip install 'mjlab[hub]'` sirve para validar la integración del Hub en flujos de trabajo de robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de recompensa, tasa de éxito ni curvas de entrenamiento, y el checkpoint corresponde a la iteración 42, por lo que no hay evidencia pública de convergencia.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, del orden de decenas de MB; la política es una red pequeña de control continuo y el checkpoint pesa una fracción de GB (el repositorio completo ocupa 0.0 GB según el Hub).
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente para la inferencia de una política de este tamaño.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y también en CPU.
- Opciones de despliegue: mjlab con `uv run play Mjlab-Cartpole-Balance --checkpoint-file ...`; inferencia del actor con ONNX Runtime a partir de `policy.onnx`; carga del checkpoint PyTorch mediante RSL-RL.
- Latencia y throughput estimados: no disponibles; al tratarse de una red pequeña, la latencia vendrá dominada por el paso de simulación física de MuJoCo más que por la inferencia de la política.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables publicados con la misma tarea (`Mjlab-Cartpole-Balance`) y el mismo formato de checkpoint RSL-RL/ONNX en el Hub.

## Limitaciones y advertencias

- Entrenamiento muy corto: el checkpoint corresponde a la iteración 42, lo que hace muy probable que la política no esté convergida y no equilibre el poste de forma fiable.
- Licencia no especificada: al no indicarse licencia, no se puede asumir permiso para uso comercial ni redistribución; conviene contactar con el autor antes de reutilizarlo.
- Sin métricas de rendimiento: no hay evidencia pública de tasa de éxito, recompensa media ni robustez ante perturbaciones.
- Específico de una tarea: la política está entrenada únicamente para `Mjlab-Cartpole-Balance` y no generaliza a otras tareas de control ni a variaciones del entorno sin reentrenamiento.
- Dependencia del simulador: el uso está ligado a la versión de mjlab y de MuJoCo con la que se entrenó; cambios en la dinámica o en la definición de observaciones pueden invalidar la política.
- Repositorio de bajo perfil: 0 descargas y 0 likes, creado y actualizado en la misma fecha (2026-12-16), lo que sugiere un artefacto de prueba personal más que un modelo mantenido.
- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (contexto, idiomas, alucinación) ni usarse para tareas de texto.

## Enlaces

- Hugging Face: https://huggingface.co/cetiennec/mjlab-push-test-cartpole
- Repositorio mjlab: https://github.com/mujocolab/mjlab
- Vídeo de reproducción: https://huggingface.co/cetiennec/mjlab-push-test-cartpole/resolve/main/replay.mp4
- Checkpoint: https://huggingface.co/cetiennec/mjlab-push-test-cartpole/resolve/main/model_42.pt
- Actor ONNX: https://huggingface.co/cetiennec/mjlab-push-test-cartpole/resolve/main/policy.onnx
- Configuración del runner: https://huggingface.co/cetiennec/mjlab-push-test-cartpole/resolve/main/params/agent.yaml
