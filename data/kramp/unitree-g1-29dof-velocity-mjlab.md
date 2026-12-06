# kramp/unitree-g1-29dof-velocity-mjlab

## Resumen

`kramp/unitree-g1-29dof-velocity-mjlab` es una política de control locomotor para el robot humanoide Unitree G1 de 29 grados de libertad, entrenada mediante aprendizaje por refuerzo para la tarea `Unitree-G1-Flat` (desplazamiento en terreno plano comandado por velocidad). No es un modelo de lenguaje ni un modelo generativo de texto: es un controlador neuronal que mapea observaciones propioceptivas del robot a consignas de posición articular, exportado en formato ONNX y ejecutable a 50 Hz.

El modelo lo publica el usuario `kramp` en Hugging Face y se entrena con el framework mjlab (basado en MuJoCo) a través del repositorio `unitree_rl_mjlab`, usando PPO implementado en RSL-RL. El repositorio es de tamaño mínimo (0.0 GB en la ficha, aunque contiene el ONNX y los YAML de despliegue) y está bajo licencia Apache 2.0.

Su relevancia es práctica: permite desplegar una política de locomoción lista para sim2sim y posterior sim2real en el G1 de 29 DoF usando el controlador C++ de Unitree, con metadatos embebidos en el ONNX (nombres de articulaciones, ganancias PD, pose por defecto y disposición de observaciones) que simplifican la integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (MLP, política PPO de RSL-RL); arquitectura exacta de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 98 flotantes por paso |
| Tipos de cuantizacion | no disponible; exportación en ONNX (float) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`exported/policy.onnx`), más YAML de configuración (`params/deploy.yaml`, `params/env.yaml`, `params/agent.yaml`) y `config.json` |

## Arquitectura y entrenamiento

Se trata de una política de aprendizaje por refuerzo entrenada con PPO (RSL-RL) sobre el simulador mjlab (basado en MuJoCo) mediante `unitree_rl_mjlab`. La tarea es `Unitree-G1-Flat`, orientada a locomoción comandada por velocidad en terreno plano. El repositorio incluye `params/env.yaml` y `params/agent.yaml` con la configuración completa del entorno de entrenamiento y los hiperparámetros de PPO, lo que permite reproducir el entrenamiento.

La interfaz es explícita y compacta. La entrada `obs` tiene 98 flotantes en este orden: `base_ang_vel` (3), `projected_gravity` (3), `velocity_commands` (3), `gait_phase` (2), `joint_pos_rel` (29), `joint_vel_rel` (29) y `last_action` (29). La salida `actions` son 29 consignas de posición articular, donde cada objetivo se calcula como `offset + scale * action`, con `offset` y `scale` por articulación definidos en `params/deploy.yaml`. La política se ejecuta a 50 Hz. Los metadatos ONNX (`metadata_props`) transportan nombres de articulaciones, ganancias PD, pose por defecto y disposición de observaciones, lo que reduce el riesgo de desalineación entre entrenamiento y despliegue.

## Capacidades

- Locomoción bípeda comandada por velocidad en terreno plano para el Unitree G1 de 29 DoF.
- Seguimiento de comandos de velocidad lineal y angular (3 componentes en la observación).
- Generación de marcha cíclica con fase de marcha explícita (`gait_phase`, 2 valores).
- Control de posición articular de las 29 articulaciones con ganancias PD configurables.
- Ejecución en tiempo real a 50 Hz mediante el controlador C++ de Unitree (`g1_ctrl`).
- Exportación ONNX con metadatos de despliegue embebidos.
- Verificación sim2sim en MuJoCo con el modelo `g1/scene_29dof.xml` de Unitree (paso de física de 2 ms).
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en locomoción de humanoides: sirve como política de referencia para comparar algoritmos de RL (PPO/RSL-RL) en el G1 de 29 DoF dentro de mjlab, reutilizando `params/env.yaml` y `params/agent.yaml`.
- Sim2sim previo a sim2real: el flujo documentado permite validar la política en MuJoCo (`unitree_mujoco`) antes de transferirla al robot físico, reduciendo riesgo de daños.
- Despliegue en el robot Unitree G1: el controlador `g1_ctrl` carga `deploy.yaml` y el ONNX, ejecutando la política a 50 Hz sobre la interfaz ethernet del robot.
- Base para fine-tuning de tareas derivadas: al estar todo el pipeline de entrenamiento en el repositorio, se puede partir de esta política para entrenar variantes (terrenos irregulares, transporte de carga, etc.).
- Docencia y prototipado en robótica: la interfaz de 98 entradas y 29 salidas es compacta y bien documentada, adecuada para cursos de RL aplicado a robótica.
- Integración en pipelines de evaluación automatizada: el ONNX y los metadatos permiten cargar la política en herramientas de simulación o en frameworks de inferencia sin depender del controlador C++.
- Validación de controladores propios: sirve como referencia de comportamiento (velocidad media de 0.41 m/s ante comando de 0.5 m/s) para comparar controladores alternativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El único dato de rendimiento reportado es la verificación sim2sim en MuJoCo con comando constante de 0.5 m/s: el robot se mantuvo en pie los 20 s completos de la prueba, con una velocidad media de avance de 0.41 m/s.

| Prueba | Entorno | Comando | Duracion | Resultado |
|---|---|---|---|---|
| Sim2sim | MuJoCo (`g1/scene_29dof.xml`, paso 2 ms) | 0.5 m/s avance | 20 s | Robot en pie, velocidad media 0.41 m/s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0.0 GB) y la naturaleza de la política (entrada de 98 flotantes, salida de 29), la huella es mínima y probablemente inferior a unos pocos MB en ONNX.
- GPU recomendadas: no se especifican; la inferencia a 50 Hz de una política de este tamaño es viable en CPU. Una GPU consumer (por ejemplo, RTX 4090) o incluso integradas sería suficiente, aunque no hay datos publicados.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el reducido tamaño del modelo; no hay cifras oficiales.
- Opciones de despliegue: controlador C++ de Unitree (`g1_ctrl`, requiere `unitree_sdk2`), ONNX Runtime para inferencia genérica, y simulación en MuJoCo (`unitree_mujoco`) para sim2sim.
- Latencia y throughput: la política se ejecuta a 50 Hz (periodo de 20 ms); no se publican cifras de latencia por inferencia ni de throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas comparables del mismo autor o de terceros para el Unitree G1 de 29 DoF, ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Entrenada específicamente para la tarea `Unitree-G1-Flat` (terreno plano); no hay evidencia de generalización a terrenos irregulares, escaleras o perturbaciones externas.
- Solo se ha validado en sim2sim (MuJoCo); no se documenta una validación sim2real en el robot físico en la información disponible.
- El rendimiento reportado (0.41 m/s ante comando de 0.5 m/s) indica un error de seguimiento no despreciable; no debe asumirse un seguimiento exacto de comandos.
- El modelo no tiene capacidades lingüísticas, de visión ni de razonamiento; cualquier uso en esos ámbitos es inadecuado.
- Depende de la correspondencia exacta entre la disposición de observaciones, los nombres de articulaciones y las ganancias PD del `deploy.yaml` y del robot; un desajuste puede provocar comportamientos inestables o daños.
- No se documentan sesgos, alucinaciones ni riesgos de contenido, por no ser un modelo generativo; el riesgo principal es de seguridad física en el despliegue.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero no se ofrece garantía alguna; el despliegue en hardware real es responsabilidad del usuario.
- El autor del repositorio (`kramp`) no parece coincidir con Unitree; conviene verificar la procedencia y reproducibilidad antes de usar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kramp/unitree-g1-29dof-velocity-mjlab
- Repositorio de entrenamiento y despliegue (unitree_rl_mjlab): https://github.com/unitreerobotics/unitree_rl_mjlab
- Framework de simulación mjlab: https://github.com/mujocolab/mjlab
- Simulador y modelo sim2sim de Unitree (unitree_mujoco): https://github.com/unitreerobotics/unitree_mujoco
- Vídeo de replay: https://huggingface.co/kramp/unitree-g1-29dof-velocity-mjlab/resolve/main/replay.mp4
- Vídeo de sim2sim en MuJoCo: https://huggingface.co/kramp/unitree-g1-29dof-velocity-mjlab/resolve/main/media/sim2sim_mujoco.mp4
