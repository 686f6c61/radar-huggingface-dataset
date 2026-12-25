# CursedRock17/cartpole_policies

## Resumen

`cartpole_policies` es una coleccion de redes neuronales de politica (policies) entrenadas para controlar un pendulo invertido sobre carro (cart-pole) de un grado de libertad con motor paso a paso. El repositorio, publicado por el usuario CursedRock17 en Hugging Face, agrupa ocho variantes de politica en carpetas independientes, cada una con sus pesos en formato `.npz` (matrices `W1`, `b1`, `W2`, `b2`, `W3`, `b3` y factor `obs_scale`). No es un modelo de lenguaje: es un conjunto de controladores de reinforcement learning de 2 capas ocultas de 32 unidades con activacion tanh y salida lineal recortada a -1..1, que se interpreta como aceleracion objetivo del carro multiplicada por 15 m/s² a 200 Hz.

Las redes se entrenaron en MuJoCo (`balance_v3` y `swing_I`) y posteriormente se ajustaron con PPO en el entorno VORTEX (Isaac Lab + Newton) para escenarios de cubierta de barco con movimiento (sea state 4) y una plataforma con leva que inclina el motor. Algunas variantes anaden como septima entrada una lectura de inclinacion `tilt` procedente de un acelerometro MPU-6050, y otras estan adaptadas al hardware real eliminando esa entrada. El repo incluye cabeceras C (`nn_policy.h`, `policy_test_vectors.h`) listas para flashear en un ESP32, con un tiempo de inferencia medido de 206 µs por paso de 5 ms.

El interes practico radica en que cubre el ciclo completo simulacion-a-hardware para un problema de control clasico, con metricas de exito cuantificadas (por ejemplo, 191/200 y 193/200 en cubierta estatica y sea state 4 para `balance_imu_ship_v2`) y validacion en el cart-pole fisico con firmware 1.4.1. Es un recurso util para quien quiera evaluar politicas RL pequenas desplegables en microcontroladores (edge control) sin depender de frameworks pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 3 capas (2 ocultas de 32 unidades tanh + salida lineal recortada a -1..1) |
| Parametros totales | No disponible de forma explicita; por dimensiones y entradas (6 o 7 segun variante) se estima en torno a 2.000-2.400 parametros por red |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; ventana de observacion fija de 6 o 7 entradas) |
| Tipos de cuantizacion | No disponible; pesos almacenados como arrays `.npz` en precision de entrenamiento y exportados a cabeceras C para el ESP32 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `.npz` (NumPy), mas cabeceras C `nn_policy.h` y `policy_test_vectors.h` para firmware ESP32 |

## Arquitectura y entrenamiento

Cada politica es un perceptron multicapa de tres capas: dos capas ocultas de 32 neuronas con activacion tanh y una capa de salida lineal cuya salida se recorta a -1..1. Ese valor escalado por 15 m/s² corresponde al comando de aceleracion del carro, ejecutado a 200 Hz. La entrada depende de la variante: las redes base de 6 entradas usan `[x, v, theta, omega, a_prev, int_x]`, la de swing-up usa `[x, v, sin_theta, cos_theta, omega, a_prev]` y las de cubierta con IMU usan `[x, v, theta, omega, a_prev, int_x, tilt]`, donde `tilt` es `atan2(f_x, f_z)` del MPU-6050 con escala 10. `x` y `v` derivan del conteo de pasos, `theta` proviene de un encoder de 12 bits, `omega` es la tasa filtrada, `a_prev` la ultima accion e `int_x` la integral de x.

El entrenamiento es en dos fases: `balance_v3` y `swing_I` se entrenaron en MuJoCo; las variantes de barco (`balance_imu_ship`, `balance_imu_ship_v2`, `balance_imu_cam`, `balance_imu_ship_v3_youtube`) se ajustaron con PPO en VORTEX (Isaac Lab + Newton) durante 300 a 600 iteraciones sobre 1.000 cartpoles, mezclando cubierta estatica y sea state 4. Las variantes `balance_imu_ship_6in` y `balance_still_6in` eliminan la entrada `tilt` para el hardware real, con fine-tuning a tasas de aprendizaje entre 1e-5 y 3e-5. `balance_imu_ship_6in` conserva los mismos pesos con el peso del `tilt` (0,075) eliminado. No se documenta uso de RLHF/DPO ni datos textuales: es un pipeline puramente de reinforcement learning continuo.

## Capacidades

- Control de balanceo de un pendulo invertido sobre carro paso a paso, con comando de aceleracion a 200 Hz.
- Control de swing-up (elevacion del pendulo desde posicion colgante) mediante la red `swing_I` y captura posterior por la red de balanceo.
- Rechazo de perturbaciones en cubierta movil (sea state 4) en las variantes con entrada `tilt` y en `balance_imu_ship_v2`.
- Robustez ante inclinaciones de plataforma tipo leva (0-4° cada 5 s) en `balance_imu_cam` y `balance_imu_ship_v2`.
- Exportacion directa a firmware ESP32 con cabeceras C y vectores de prueba; inferencia en 206 µs por paso.
- Pruebas de sombra (shadow) contra controlador PID para validacion en hardware.
- No soporta tool calling, function calling, agentes, generacion de texto, vision ni audio; no es un modelo de lenguaje.

## Casos de uso

- Control en tiempo real de un pendulo invertido fisico: la red `balance_imu_ship_6in` se flashea en un ESP32 y ejecuta a 200 Hz con 206 µs por paso, apta para lazos de control sobre microcontrolador.
- Demostracion de swing-up y captura: la combinacion `swing_I` (eleva el pendulo) y `balance_imu_ship_6in` (captura a ~1,45 rad/s) permite reproducir rutinas de swing-up y balanceo continuo en laboratorio o aula.
- Estabilizacion sobre cubierta movil en simulacion: redes con entrada `tilt` entrenadas en VORTEX para sea state 4 (`balance_imu_ship_v2`: 193/200 exitos) permiten estudiar control robusto con perturbaciones de plataforma.
- Banco de pruebas de algoritmos RL: el repositorio sirve como referencia reproducible para comparar PPO en MuJoCo frente a Isaac Lab/Newton con metricas de exito por semilla y estado de mar.
- Integracion en pipelines de simulacion a hardware: scripts `isaac_to_firmware.py` y `export_policy.py` generan cabeceras con NN_ID trazable para verificar correspondencia entre checkpoint y firmware.
- Validacion de sensores y filtros: las variantes con `tilt` del MPU-6050 permiten evaluar efecto del retardo de filtro (4,9 ms) y ruido de hoja de datos sobre estabilidad.
- Educacion en control y edge AI: el tamano reducido (unas 2.000-2.400 operaciones de peso) hace viable su ejecucion en microcontroladores y su inspeccion completa en aula.

## Benchmarks y rendimiento

Resultados en VORTEX con 200 cartpoles, 10 s, arranques dentro de 0,1 rad y en giro:

| Red | Cubierta estatica | Sea state 4 | Leva (placeholder) |
|---|---|---|---|
| `balance_v3` | 180/200 | falla en ~1,5 s | no disponible |
| `balance_imu_ship` | 193/200 (remedicion) | 155/200 | 15/200 |
| `balance_imu_ship_v2` | 191/200 | 193/200 | 193/200 |
| `balance_imu_cam` | 198/200 | 195/200 | 188/200 |
| `balance_imu_ship_v3_youtube` | 194/200 | 180/200 | 50/200 |

Validacion en el cart-pole fisico (firmware 1.4.1, 22 de diciembre de 2026) con `balance_imu_ship_6in`: prueba de sombra con diferencia maxima de 2,8e-6 frente a Python, correlacion 0,97 con PID y error de cero vertical de -0,13°; en modo `--mode nn` dos ejecuciones de 20 s mantenidas, con oscilacion de 0,90 y 0,97 mm y comando de aceleracion de 0,93 y 0,91 m/s² RMS (frente a ~0,45 mm y 0,37 m/s² de v3 el 16 de diciembre). En `--mode nnswing --catch nn` la captura se logra a ~1,45 rad/s con ~1,1 mm de oscilacion posterior. Inferencia en ESP32: 206 µs por paso de 5 ms. No hay benchmarks tipo MMLU o HumanEval por no ser un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en microcontrolador ESP32 (Arduino IDE, placa "ESP32 Dev Module", 921600 baudios), con 206 µs por paso de 5 ms y cabeceras C pregeneradas.
- Inferencia en PC en Python o en VORTEX/Isaac Lab: no requiere GPU dedicada para las redes (tamano de parametros minimo); los requisitos de GPU dependen del simulador (VORTEX/Isaac Lab), no disponible en la informacion.
- No aplica cuantizacion ni VRAM especifica: los pesos son arrays `.npz` de tamano reducido (repo de 0,0 GB).
- Opciones de despliegue documentadas: firmware ESP32 (`cartpole_fw_solved.ino`), scripts `test_policy.c`/`policy_test_vectors.h` en C, y `scripts/newton/cartpole_policy.py` para VORTEX.
- No se documentan despliegues en vLLM, llama.cpp, Ollama o TGI por no ser un modelo de lenguaje.
- Latencia medida: 206 µs por inferencia en ESP32; throughput y latencia en VORTEX no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `balance_imu_ship_6in` | ~2.000-2.400 (estimado) | 6 entradas | 187-189,5/200 en VORTEX; ejecucion fisica validada | No disponible | Hugging Face |
| `balance_imu_ship_v2` | ~2.000-2.400 (estimado) | 7 entradas | 191-193/200 estatica y 193/200 sea state 4 | No disponible | Hugging Face |
| `balance_imu_cam` | ~2.000-2.400 (estimado) | 7 entradas | 198/200 estatica, 195/200 sea state 4 | No disponible | Hugging Face |
| `balance_v3` | ~2.000-2.400 (estimado) | 6 entradas | 180/200 estatica, falla en ~1,5 s en sea state 4 | No disponible | Hugging Face |
| `balance_still_6in` | ~2.000-2.400 (estimado) | 6 entradas | ~187/200 en VORTEX (a la par con `balance_imu_ship_6in`) | No disponible | Hugging Face |

No se dispone de modelos externos comparables en la informacion proporcionada; la comparativa se limita a las variantes del mismo repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser controladores RL, su comportamiento depende de la distribucion de entrenamiento (arranques dentro de 0,1 rad, giro, condiciones de cubierta definidas).
- Riesgo de fallo fuera de distribucion: `balance_v3` falla en ~1,5 s en sea state 4, y las redes con `tilt` pueden degradarse con inclinaciones no vistas o datos de IMU mal montados.
- Las redes de 7 entradas requieren el IMU y tareas `Vortex-Cartpole-IMU-*`; no ejecutan en el hardware real sin adaptacion.
- `balance_imu_ship_v2` no esta destinada al cart real; para hardware se indica `balance_imu_ship_6in` o `balance_still_6in`.
- `balance_still_6in` aun no se ha ejecutado en el cart real (estado 22 de diciembre de 2026).
- La licencia no esta disponible: no hay garantia de permiso para uso comercial; conviene confirmarla antes de produccion.
- Las redes tienen una salida unica de aceleracion (1-DOF); no cubren otras tareas de control ni lenguajes.
- Las metricas de exito tienen dispersion de ~±8 sobre 200 ejecuciones; cualquier comparacion debe considerar esa variabilidad.
- El model card no documenta datos de entrenamiento completos, ni hiperparametros de MuJoCo para `balance_v3`, ni composicion exacta de datasets.

## Enlaces

- Hugging Face: https://huggingface.co/CursedRock17/cartpole_policies
- Carpeta `balance_imu_ship_v2`: https://huggingface.co/CursedRock17/cartpole_policies/balance_imu_ship_v2
- Carpeta `balance_imu_cam`: https://huggingface.co/CursedRock17/cartpole_policies/balance_imu_cam
- Carpeta `balance_imu_ship_v3_youtube`: https://huggingface.co/CursedRock17/cartpole_policies/balance_imu_ship_v3_youtube
- Carpeta `balance_still_6in`: https://huggingface.co/CursedRock17/cartpole_policies/balance_still_6in
- Repositorio cart-pole (referenciado en el model card): no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
