# diasAiMaster/unitree-go2-walk-flat-isaaclab

## Resumen

`unitree-go2-walk-flat-isaaclab` es una política de control (policy) para la locomoción del cuadrúpedo Unitree Go2, entrenada mediante aprendizaje por refuerzo (PPO) en Isaac Lab 3.0 sobre el motor físico Newton (MuJoCo-Warp). No es un modelo de lenguaje: es un controlador neuronal que traduce observaciones propioceptivas y comandos de velocidad en consignas de posición articular para las 12 articulaciones del robot. Lo publica el usuario diasAiMaster como versión mejorada de su política previa entrenada en MuJoCo.

El modelo resuelve el problema de seguimiento de comandos de velocidad en terreno plano: recibe una orden de velocidad lineal (adelante/atrás) y angular (giro), y genera una marcha estable. Alcanza un error medio de seguimiento de 0,10 m/s al final del entrenamiento y supera el 100 % de los episodios en pruebas de terreno plano a 1,0 m/s en simulación.

Es relevante para quienes trabajan en robótica con refuerzo porque ofrece pesos listos para desplegar en formato ONNX y TorchScript, junto con los ficheros de configuración de entorno, agente y despliegue (`deploy.yaml`) que un controlador estilo Unitree necesita. Su licencia BSD-3-Clause permite uso comercial. Limitación clave: solo se ha validado en simulación, nunca en un Go2 real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP actor-crítico (512-256-128, activación ELU) entrenado con PPO |
| Parametros totales | no disponible (checkpoint `model_1999.pt`, tamaño de repo 0,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de un paso) |
| Tipos de cuantizacion | no disponible (exportación a ONNX y TorchScript) |
| Idiomas soportados | no aplica |
| Licencia | BSD-3-Clause |
| Formato de pesos | `.pt` (checkpoint rsl_rl), `exported/policy.onnx` (+ `.data`), `exported/policy.pt` |

Otros datos técnicos: 45 entradas (velocidad angular de la base 3, gravedad proyectada 3, comando de velocidad 3, posiciones articulares 12, velocidades articulares 12, última acción 12) y 12 salidas (objetivos de posición articular con escala 0,25 respecto a la pose por defecto, ganancias PD 25/0,5, control a 50 Hz).

## Arquitectura y entrenamiento

La política es una red MLP con capas 512-256-128 y activación ELU, con actor y crítico separados, entrenada con PPO. La tarea es `Unitree-Go2-Velocity-Flat` del repositorio `unitree_rl_lab`, portada a Isaac Lab 3.0 y al motor Newton (MuJoCo-Warp). El entrenamiento usó 4096 robots en paralelo durante 2000 iteraciones sobre una única GPU NVIDIA GB10 (clase DGX Spark). El checkpoint publicado corresponde a la iteración 1999.

El espacio de comandos cubre velocidad hacia delante/atrás de −1,0 a 1,0 m/s, lateral de ±0,4 m/s y giro de ±1,0 rad/s. El entrenamiento se realizó exclusivamente en terreno plano, sin escalones ni terreno irregular. La salida se expresa como objetivos de posición articular relativos a la pose por defecto, con escala 0,25 y control PD a 50 Hz, siguiendo la convención de controladores estilo Unitree.

## Capacidades

- Seguimiento de comandos de velocidad: lineal (adelante/atrás), lateral y de giro, con error medio de 0,10 m/s al final del entrenamiento.
- Locomoción estable en terreno plano a velocidades de hasta 1,0 m/s en las pruebas realizadas.
- Robustez parcial ante descensos de escalón: 37/40 en bajadas de 4 cm y 20/40 en bajadas de 6 cm.
- Salida directamente desplegable: exportación del actor a ONNX y TorchScript para inferencia en tiempo real.
- Configuración de despliegue incluida (`deploy.yaml`): orden de articulaciones, ganancias PD, pose por defecto y escalas.
- No soporta subida de escalones (0/40 en subidas de 4 cm o más).
- No incluye visión, audio, lenguaje ni tool calling: es una política propioceptiva pura.

## Casos de uso

- Locomoción base en simulación: usar la política como controlador de referencia del Go2 en Isaac Lab o MuJoCo-Warp para experimentos de navegación y planificación de trayectorias en terreno plano.
- Punto de partida para fine-tuning: reentrenar la política con PPO añadiendo terreno irregular o escalones, partiendo del checkpoint `model_1999.pt` y de las configuraciones `env.yaml`/`agent.yaml`.
- Despliegue en hardware con controlador estilo Unitree: exportar `policy.onnx` e integrarlo con `deploy.yaml` para pruebas en un Go2 real, asumiendo que no ha sido validado en hardware.
- Benchmarking de motores físicos: comparar el comportamiento de la política entre Newton, MuJoCo e Isaac Lab para estudiar la transferencia sim-a-sim.
- Docencia e investigación en RL aplicado: ejemplo reproducible de PPO con 4096 entornos paralelos y arquitectura MLP 512-256-128 en un cuadrúpedo estándar.
- Validación de pipelines de exportación: usar los ficheros ONNX/TorchScript como caso de prueba para cadenas de despliegue de políticas de control (ONNX Runtime, TensorRT) con 45 entradas y 12 salidas a 50 Hz.

## Benchmarks y rendimiento

Resultados publicados en la model card (simulación: Isaac Lab, Newton, 40 robots por prueba, comando 1,0 m/s, un intento de 20 s cada uno, escaleras de cinco escalones):

| Prueba | Superados |
|---|---|
| Terreno plano | 40 de 40 (1,02 m/s) |
| Bajada de escalones de 4 cm | 37 de 40 |
| Bajada de escalones de 6 cm | 20 de 40 |
| Subida de escalones de 4 cm o más | 0 de 40 |

Error medio de seguimiento de velocidad al final del entrenamiento: 0,10 m/s. No se han publicado resultados en hardware real ni comparativas con otras políticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; la red es un MLP de 512-256-128 con 45 entradas y 12 salidas, por lo que cabe en cualquier GPU consumer, en CPU e incluso en hardware embebido.
- GPU recomendadas: cualquiera para inferencia (RTX 4090, A100, H100, Jetson); para reentrenamiento se usó una NVIDIA GB10 (clase DGX Spark) con 4096 entornos en paralelo.
- Cabe en GPU consumer: sí, con holgura; el cuello de botella es la simulación, no la red.
- Opciones de despliegue: ONNX Runtime o TensorRT para `policy.onnx`, TorchScript para `exported/policy.pt`, y el framework `rsl-rl` para cargar el checkpoint completo.
- Latencia y throughput: no disponibles; el control opera a 50 Hz, lo que fija un presupuesto de 20 ms por paso de control.

## Comparativa con modelos similares

| Modelo | Tipo | Terreno | Formato | Licencia | Validación |
|---|---|---|---|---|---|
| unitree-go2-walk-flat-isaaclab | Política PPO (MLP 512-256-128) | Plano | ONNX, TorchScript, `.pt` | BSD-3-Clause | Simulación (Isaac Lab/Newton) |
| unitree-go2-velocity-flat (mismo autor) | Política PPO | Plano | no disponible | no disponible | Simulación (MuJoCo) |
| unitree-go2-walk-rough-isaaclab (mismo autor) | Política PPO | Irregular | no disponible | no disponible | Simulación (Isaac Lab/Newton) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las políticas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenada y validada solo en simulación: no se ha probado en un Unitree Go2 real, por lo que la transferencia sim-a-real no está demostrada.
- Solo terreno plano: falla sistemáticamente al subir escalones (0/40 en subidas de 4 cm o más) y degrada en bajadas de 6 cm (20/40).
- No dispone de percepción visual ni exteroceptiva: es una política propioceptiva ciega, limitada a comandos de velocidad.
- Sesgos de simulación: el comportamiento depende de las propiedades físicas de Newton (MuJoCo-Warp) y de los parámetros del entorno; diferencias de fricción, masa o latencia en hardware pueden degradar el rendimiento.
- Licencia BSD-3-Clause: permite uso comercial, pero exige conservar el aviso de copyright y la cláusula de exención de responsabilidad.
- Repositorio sin descargas ni likes y con tamaño de 0,0 GB reportado: verificar la integridad de los ficheros antes de usarlo en producción.
- Sin datos de benchmarks en hardware ni comparativas con otras políticas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diasAiMaster/unitree-go2-walk-flat-isaaclab
- Política previa en MuJoCo: https://huggingface.co/diasAiMaster/unitree-go2-velocity-flat
- Política para terreno irregular: https://huggingface.co/diasAiMaster/unitree-go2-walk-rough-isaaclab
- Repositorio de tareas de entrenamiento: https://github.com/unitreerobotics/unitree_rl_lab
