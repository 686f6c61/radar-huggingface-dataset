# Menlo/asimov1-locomotion-26-10-26-lower-body-27dof

## Resumen

Asimov 1 locomotion policy es una política de locomoción para el robot humanoide Asimov 1, desarrollada por Menlo. Se trata de un controlador de velocidad que genera acciones de posición para las 12 articulaciones de las piernas, entrenado en Isaac Lab con PPO y adversarial motion priors (AMP). El checkpoint corresponde al run `2026-10-26_18-59-36_lower_body_27dof_4gpu_4096` y se exporta en formato ONNX y TorchScript para inferencia.

La política opera sobre el modelo de 27 grados de libertad de Asimov 1, pero solo controla y observa las 12 articulaciones de las piernas. Las 15 articulaciones restantes (cintura, brazos, muñecas de 6 DOF y cuello de 2 DOF) siguen un movimiento aleatorizado durante el entrenamiento y son controladas por un controlador separado en tiempo de ejecución. Una particularidad relevante es que la IMU se lee en el torso (`waist_yaw_link`), no en la pelvis, lo que exige transformar las lecturas si el runtime usa una IMU pélvica.

El modelo es relevante para desarrolladores de robótica que necesitan una política de locomoción lista para desplegar en el humanoide Asimov 1, con una receta de observación de 45 valores y una tasa de control de 50 Hz. No es un modelo de lenguaje ni procesa texto: es un controlador neuronal para robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal actor-critic entrenada con PPO y AMP (política de control continuo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, sin contexto textual) |
| Tipos de cuantizacion | no disponible (exportación ONNX float32 y TorchScript) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (`policy.onnx`) y TorchScript (`policy.pt`) |

## Arquitectura y entrenamiento

La política es una red neuronal de control continuo entrenada con PPO (Proximal Policy Optimization) y adversarial motion priors (AMP) en Isaac Lab sobre PhysX. El entrenamiento se realizó con 4096 entornos paralelos distribuidos en 4 GPUs. El actor recibe una observación de 45 valores float32: velocidad angular del torso (3), gravedad proyectada en el torso (3), comando de velocidad `vx, vy, wz` (3), posiciones de las 12 articulaciones de las piernas (12), velocidades de esas mismas articulaciones (12) y las 12 acciones crudas previas de las piernas. La salida son 12 acciones de posición articular en el orden: cadera pitch, roll, yaw, rodilla, tobillo pitch y tobillo roll, para pierna izquierda y luego derecha.

El entrenamiento incluye un muestreador de movimiento del tren superior (movimientos independientes, espejados, poses predefinidas y neutros, con yaw de cintura en `[-0.5, 0.5]` rad) que el actor no observa directamente pero cuya respuesta sí percibe a través de la IMU del torso. Los grippers permanecen bloqueados en su pose cero. El critic sí recibe realimentación de las articulaciones del tren superior durante el entrenamiento, pero el actor exportado no la requiere. La escala de acción del tobillo-roll es `0.08` frente a `0.25` del resto, y los objetivos de posición del tobillo-roll se recortan a `[-0.09, 0.09]` rad. La rigidez y amortiguación del tobillo-pitch son `224.42` / `10.201`, y las del tobillo-roll `35.2` / `1.6`. La tasa de control es de 50 Hz (`sim.dt = 0.005`, `decimation = 4`).

## Capacidades

- Generación de comandos de locomoción a partir de una velocidad deseada `vx, vy, wz` para el humanoide Asimov 1.
- Control de las 12 articulaciones de las piernas (cadera, rodilla y tobillo en pitch, roll y yaw) mediante acciones de posición articular.
- Robustez ante movimiento aleatorizado del tren superior durante el entrenamiento, observando la respuesta del torso vía IMU.
- Ejecución en tiempo real a 50 Hz mediante ONNX Runtime o PyTorch.
- Integración con un controlador separado del tren superior que suministra objetivos de posición para cintura, brazos, muñecas y cuello.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Locomoción por comandos de velocidad en el humanoide Asimov 1: el runtime construye la observación de 45 valores a 50 Hz y ejecuta `policy.onnx` para obtener las 12 acciones de las piernas, convirtiéndolas en objetivos de posición con `default_joint_pos + action_scale * action`.
- Investigación en control de humanoides: sirve como política base para estudiar el efecto del movimiento del tren superior sobre el equilibrio, ya que la IMU del torso captura la respuesta del robot a perturbaciones de la parte superior.
- Despliegue en simulación Isaac Lab: el checkpoint se puede recargar en el mismo entorno de entrenamiento para reproducir la evaluación con las 4096 réplicas o un subconjunto.
- Integración con controladores de tren superior independientes: permite combinar esta política de piernas con gestores de brazos, cuello y cintura que generen sus propios objetivos de posición.
- Validación de pipelines de exportación ONNX/TorchScript: el modelo incluye metadatos de despliegue (orden de articulaciones, escalas, offsets, clips y ganancias PD) que permiten verificar la coherencia entre entrenamiento y runtime.
- Reproducibilidad de experimentos: los ficheros `agent.yaml`, `env.yaml` y `code_state.yaml` documentan commit, versiones de paquetes, hash del código de red y sha256 de los YAML, lo que facilita replicar el entrenamiento con `menloresearch/cyclotron`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y no se publican parámetros de la red, por lo que no se puede estimar con rigor. Al ser una política de control de pequeña dimensión (observación de 45 valores, salida de 12), es probable que quepa en GPU de gama baja, pero no hay dato confirmado.
- GPU recomendadas: no disponible. Para el entrenamiento se usaron 4 GPUs con 4096 entornos en Isaac Lab, pero no se especifica el modelo de GPU.
- Cabeza en GPU de consumo: no confirmado; por el tamaño reducido de la observación y la acción es plausible, pero no se dispone de medición.
- Opciones de despliegue: ONNX Runtime (`policy.onnx`) o PyTorch (`policy.pt`), dentro de un runtime de Asimov 1 que soporte 12 acciones de piernas, objetivos de posición del tren superior independientes, IMU en el torso y la receta de observación de 45 valores de `env.yaml`.
- Latencia y throughput: la política se ejecuta a 50 Hz; no se publican latencias por inferencia ni throughput medido.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de locomoción para el humanoide Asimov 1 en la documentación proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- La política solo controla las 12 articulaciones de las piernas; no genera objetivos para cintura, brazos, muñecas ni cuello, que deben ser suministrados por un controlador separado.
- La IMU debe leerse en el torso (`waist_yaw_link`); alimentar lecturas en el marco de la pelvis sin transformarlas mediante el ángulo de yaw de la cintura provoca un desajuste respecto al entrenamiento siempre que la cintura esté girada.
- El actor no observa las articulaciones del tren superior; solo percibe su efecto a través de la velocidad angular y la gravedad proyectada del torso.
- Los grippers están bloqueados en su pose cero y no se controlan.
- El recorte del tobillo-roll a `[-0.09, 0.09]` rad y su escala de acción reducida (`0.08`) limitan el rango de movimiento de esa articulación; ignorarlo en el runtime rompe la coherencia con el entrenamiento.
- No hay información publicada sobre sesgos, alucinación o rendimiento en entornos reales fuera de Isaac Lab; la validación se realizó en simulación (PhysX).
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin garantías; conviene revisar los términos exactos antes de desplegar en producción.
- El repositorio tiene 43 descargas y 1 like, lo que indica una validación comunitaria muy limitada; no se debe asumir robustez en hardware real sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Menlo/asimov1-locomotion-26-10-26-lower-body-27dof
- Código de entrenamiento y evaluación (Cyclotron): https://github.com/menloresearch/cyclotron
