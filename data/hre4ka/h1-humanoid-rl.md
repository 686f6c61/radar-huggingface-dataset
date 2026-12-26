# Hre4ka/h1-humanoid-rl

## Resumen

Hre4ka/h1-humanoid-rl es un conjunto de políticas de locomoción entrenadas con aprendizaje por refuerzo (PPO) para el robot humanoide Unitree H1 en simulación. Lo publica el autor Andrew Hrechyn (usuario Hre4ka en Hugging Face) como complemento del repositorio github.com/AndrewHrechyn/h1-humanoid-rl, que contiene el código y los experimentos completos. El objetivo es conseguir que el humanoide simulado camine y siga comandos de velocidad sobre terreno llano.

El paquete contiene tres grupos de políticas con la misma red, recompensas e hiperparámetros de PPO, que se diferencian únicamente por la física de entrenamiento: baseline, domain randomization (DR) y DR con retardo de motor de 0 a 40 ms (recomendado). Cada grupo se entrenó con tres semillas (42, 1 y 2) usando 4096 robots en paralelo durante 500 iteraciones de PPO, lo que equivale a 49 millones de pasos de simulador en Isaac Lab.

Su relevancia práctica está en ser un ejemplo reproducible y ligero de sim-to-sim: la política exportada en ONNX se ejecuta en MuJoCo sobre CPU, sin necesidad de Isaac Lab, y presenta datos de robustez comparativos (caídas por episodio) frente a condiciones de fricción, empujes y retardos fuera del rango de entrenamiento. No es un modelo de lenguaje: es un controlador de 69 entradas y 19 salidas a 50 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (MLP) para control de locomoción, entrenada con PPO en Isaac Lab; entrada de 69 valores float32, salida de 19 acciones float32 a 50 Hz |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo secuencial; usa solo la observación actual de 69 valores) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`exported/policy.onnx`, solo actor) y checkpoint PyTorch de rsl_rl (`model_499.pt`, actor, crítico y optimizador) |

## Arquitectura y entrenamiento

La política recibe un vector de observación de 69 valores float32 compuesto por: velocidad lineal del centro de masas de la pelvis en el marco de la pelvis (3), velocidad angular en el marco de la pelvis (3), dirección de la gravedad como vector unitario en el marco de la pelvis (3), comando de velocidad (3: avance 0-1 m/s, desplazamiento lateral 0 en entrenamiento, giro ±1 rad/s), ángulos articulares menos la pose por defecto (19), velocidades articulares (19) y acción previa de la red (19). La salida son 19 objetivos articulares calculados como `default_pose + 0.5 * actions` y seguidos por un controlador PD. El orden articular cubre la pierna izquierda (hip yaw, hip roll, hip pitch, knee, ankle), los mismos cinco para la pierna derecha, torso y brazo izquierdo (shoulder pitch, shoulder roll, shoulder yaw, elbow), más los mismos cuatro para el brazo derecho.

El entrenamiento se realizó con PPO en Isaac Lab con 4096 robots en paralelo durante 500 iteraciones (49 millones de pasos de simulador) por semilla, con tres semillas (42 sin sufijo, 1 con `_s1` y 2 con `_s2`). Los tres grupos comparten red, recompensas e hiperparámetros y solo cambian por la física vista en entrenamiento: el baseline randomiza masa del torso ×0,8-1,25, ruido en observaciones y empujes de hasta 0,5 m/s; el grupo DR añade fricción del pie 0,3-1,25, centro de masas del torso, ganancias motrices ×0,8-1,2 y empujes de hasta 1,0 m/s; el grupo DR + delay añade además un retardo de comando motriz de 0 a 40 ms. Cada carpeta incluye `exported/policy.onnx` (solo actor), `model_499.pt` (checkpoint completo de rsl_rl) y `params/` con las configuraciones de entrenamiento.

## Capacidades

- Control de locomoción bípeda sobre terreno llano para el Unitree H1 simulado.
- Seguimiento de comandos de velocidad: avance entre 0 y 1 m/s y giro entre -1 y 1 rad/s; el desplazamiento lateral fue siempre 0 durante el entrenamiento.
- Robusteza a perturbaciones dentro del rango de entrenamiento: empujes, masa del torso variable, fricción reducida (hasta μ 0,3), ganancias motrices desviadas y, en el grupo DR + delay, retardos de motor de hasta 40 ms.
- Ejecución en MuJoCo sobre CPU mediante ONNX Runtime, sin dependencias de Isaac Lab.
- Compatible con inferencia en Isaac Lab con el script `play.py`.
- No dispone de visión, lenguaje, tool calling ni capacidades de razonamiento multi-paso: la política no percibe el terreno.

## Casos de uso

- Validación sim-to-sim de políticas de locomoción: exportar `exported/policy.onnx` y ejecutarlo en MuJoCo con otro modelo de H1 para comprobar transferencia antes de pasar al hardware real. Con 40 ms de retardo el baseline cae en el 68% de episodios, DR en el 72% y DR + delay en el 0% (60 episodios por grupo).
- Estudio de domain randomization: usar los tres grupos (baseline, DR y DR + delay) como línea base experimental para medir el efecto de randomizar fricción, ganancias motrices y retardo en la robustez frente a condiciones fuera de distribución (hielo con μ 0,15, empujes de 1,5 m/s, retardos de 60 ms).
- Formación y docencia en refuerzo aplicado a robótica: el repositorio incluye scripts de entrenamiento, `play.py` y `play_mujoco.py`, con configuraciones en `params/`, para reproducir el pipeline PPO + Isaac Lab con 4096 entornos paralelos.
- Evaluación de controladores PD en humanoides: probar sensibilidad al seguimiento de objetivos articulares y a ganancias motrices usando las métricas de caída documentadas por condición.
- Prototipado rápido de locomoción en CPU: ejecutar la política en MuJoCo sin GPU ni Isaac Lab, útil en máquinas de desarrollo o en entornos CI donde no se dispone de Isaac Sim.
- Generación de datos de referencia para comparar políticas de locomoción: las métricas de caídas (%) con media y desviación estándar sobre tres semillas, 512 robots por política y 20 s de episodio, sirven como benchmark reproducible para nuevas variantes.

## Benchmarks y rendimiento

Porcentaje de robots que caen en 20 s (media ± desviación estándar sobre 3 semillas, 512 robots por política, en Isaac Lab):

| Condicion de prueba | Baseline | DR | DR + delay |
|---|---:|---:|---:|
| Nominal | 0,5 ± 0,1 | 0,0 ± 0,0 | 0,1 ± 0,1 |
| Suelo resbaladizo (μ 0,3) | 28,8 ± 5,6 | 5,1 ± 0,5 | 3,0 ± 0,8 |
| Hielo (μ 0,15)* | 99,4 ± 0,3 | 89,6 ± 3,6 | 87,8 ± 3,0 |
| Ganancias motrices ×0,7* | 5,6 ± 3,8 | 0,3 ± 0,1 | 7,3 ± 5,3 |
| Empujes 1,5 m/s* | 51,1 ± 5,2 | 0,8 ± 1,0 | 2,7 ± 2,1 |
| Retardo 40 ms | 98,5 ± 2,1 | 93,8 ± 6,4 | 0,1 ± 0,1 |
| Retardo 60 ms* | 100,0 ± 0,0 | 100,0 ± 0,0 | 0,7 ± 0,8 |

(*) Fuera del rango de entrenamiento de todos los grupos; solo DR + delay entrenó con retardos.

En MuJoCo con otro modelo de H1 y 40 ms de retardo, las caídas son del 68% para el baseline, 72% para DR y 0% para DR + delay, con 60 episodios por grupo.

## Requisitos de hardware

- Inferencia en MuJoCo sobre CPU con ONNX Runtime: no requiere GPU ni Isaac Lab.
- Para reentrenamiento: Isaac Lab con 4096 entornos paralelos durante 500 iteraciones de PPO; el repo no documenta la GPU usada.
- VRAM estimada para inferencia: no disponible (el tamaño del repo es de 0,0 GB y la red es pequeña, 69 entradas y 19 salidas, pero no se publica el número de parámetros).
- GPU recomendadas: no disponibles para entrenamiento; para inferencia basta una CPU moderna.
- Despliegue: scripts `play_mujoco.py` (MuJoCo + onnxruntime + numpy + huggingface_hub) y `play.py` (Isaac Lab).
- Latencia y throughput: la política corre a 50 Hz; no se publican medidas de latencia adicionales.

## Comparativa con modelos similares

No se han publicado comparativas con otras políticas en la información disponible. Los únicos elementos de comparación interna son los tres grupos de políticas (baseline, DR y DR + delay) del propio paquete, con los resultados de la tabla anterior.

| Modelo | Plataforma | Enfoque | Contexto / observación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hre4ka/h1-humanoid-rl (baseline) | Unitree H1 (simulado) | PPO en Isaac Lab, randomización mínima | Observación de 69 valores, 50 Hz | MIT | Hugging Face + GitHub |
| Hre4ka/h1-humanoid-rl (DR) | Unitree H1 (simulado) | PPO con domain randomization ampliado | Observación de 69 valores, 50 Hz | MIT | Hugging Face + GitHub |
| Hre4ka/h1-humanoid-rl (DR + delay) | Unitree H1 (simulado) | PPO con DR y retardo de motor 0-40 ms | Observación de 69 valores, 50 Hz | MIT | Hugging Face + GitHub |
| Otras políticas para H1 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Probado solo en simulación, nunca en un robot real. La velocidad lineal de entrada se toma del simulador; un H1 real necesitaría un estimador de estado.
- Solo terreno llano: la política no observa el terreno.
- Con hielo (μ 0,15) todas las políticas caen (87,8% a 99,4% de caídas).
- Con motores débiles (ganancias ×0,7), DR + delay cae más a menudo que DR simple (7,3% frente a 0,3%).
- El desplazamiento lateral no se entrenó (siempre 0), por lo que no cabe esperar seguimiento lateral fiable.
- Los ficheros `model_499.pt` son pickles de PyTorch; cargarlos con `weights_only=True`.
- Licencia MIT, sin restricciones de uso comercial documentadas en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en producción ni de mantenimiento externo.
- No se publican el número de parámetros ni el hardware de entrenamiento, lo que dificulta reproducir el coste de reentrenar.

## Enlaces

- Hugging Face: https://huggingface.co/Hre4ka/h1-humanoid-rl
- Repositorio de código y experimentos: https://github.com/AndrewHrechyn/h1-humanoid-rl
- Script de inferencia en MuJoCo: https://github.com/AndrewHrechyn/h1-humanoid-rl/blob/main/play_mujoco.py
- Demostración (GIF): https://huggingface.co/Hre4ka/h1-humanoid-rl/resolve/main/assets/demo.gif
- Gráfico de robustez frente a retardo: https://huggingface.co/Hre4ka/h1-humanoid-rl/resolve/main/assets/robustness_delay.png
- Diagrama de arquitectura: https://huggingface.co/Hre4ka/h1-humanoid-rl/resolve/main/assets/arch_policy.svg
- Descarga de checkpoints: `hf download Hre4ka/h1-humanoid-rl --include "run_*" --local-dir checkpoints`
