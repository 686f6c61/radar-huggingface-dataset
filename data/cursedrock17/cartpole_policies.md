# CursedRock17/cartpole_policies

## Resumen

`cartpole_policies` es un conjunto de politicas de control por redes neuronales para un sistema cart-pole de un grado de libertad con motor paso a paso, publicado por el usuario CursedRock17 en Hugging Face. No es un modelo de lenguaje: es un repositorio de pesos de redes pequeñas (MLP de dos capas ocultas de 32 unidades con activacion tanh y salida lineal recortada a -1..1) entrenadas mediante aprendizaje por refuerzo para tareas de balanceo y swing-up de un pendulo invertido sobre un carro.

El repositorio agrupa cinco politicas: una red de balanceo entrenada en MuJoCo (`balance_v3`), una red de swing-up (`swing_I`), dos variantes ajustadas en el simulador VORTEX (Isaac Lab + Newton) para cubierta de barco en movimiento (`balance_imu_ship` y `balance_imu_ship_v2`) y una version de 6 entradas lista para flashear en el firmware ESP32 del cart-pole real (`balance_imu_ship_6in`). La salida de la red multiplicada por 15 m/s² se interpreta como consigna de aceleracion del carro, ejecutada a 200 Hz.

Su relevancia es practica y de nicho: documenta el ciclo completo de entrenamiento en simulacion, ajuste fino con dominio aleatorizado (estado de mar 4), exportacion a cabeceras C para microcontrolador y validacion en hardware real, con metricas concretas de exito y latencia (206 µs por paso de 5 ms en ESP32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP: dos capas ocultas de 32 unidades con tanh y salida lineal recortada a -1..1 |
| Parametros totales | no disponible (redes de tamano muy reducido; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.npz` (claves `W1, b1, W2, b2, W3, b3, obs_scale`) y cabeceras C (`nn_policy.h`, `policy_test_vectors.h`) |

## Arquitectura y entrenamiento

Cada politica es un perceptron multicapa de tres capas lineales con dos capas ocultas de 32 neuronas y activacion tanh; la salida se recorta al intervalo -1..1 y se escala por 15 m/s² para obtener la consigna de aceleracion del carro, ejecutada a 200 Hz. Las entradas son observaciones normalizadas por `obs_scale`: posicion y velocidad del carro derivadas del conteo de pasos, angulo del pendulo de un encoder de 12 bits (0 en vertical), velocidad angular filtrada, ultima accion y la integral de la posicion. Las variantes de cubierta de barco anaden una septima entrada `tilt` (atan2 de f_x y f_z de un acelerometro MPU-6050, escala 10).

El entrenamiento combina MuJoCo para las politicas base y VORTEX (Isaac Lab + Newton) para el ajuste fino: `balance_imu_ship` se obtiene con 300 iteraciones de PPO sobre 1000 cart-poles, la mitad en cubierta quieta y la mitad en estado de mar 4; `balance_imu_ship_v2` repite el proceso con semilla 43 hasta la iteracion 450. `balance_imu_ship_6in` reutiliza los pesos de `balance_imu_ship` eliminando la entrada `tilt` (cuyo mayor peso era 0.075) para el cart-pole fisico. La red de swing-up `swing_I` usa como entradas seno y coseno del angulo en lugar del angulo directo.

## Capacidades

- Control de balanceo de un pendulo invertido sobre carro mediante politica reactiva a 200 Hz.
- Swing-up del pendulo desde posicion colgante y captura posterior por la red de balanceo (`--mode nnswing --catch nn`).
- Rechazo de perturbaciones por inclinacion de cubierta: la variante con `tilt` mantiene el pendulo en cubierta con estado de mar 4.
- Exportacion directa a firmware de microcontrolador: cabeceras C con pesos y vectores de prueba para verificacion en PC.
- Inferencia en tiempo real en ESP32 con 206 µs por paso de 5 ms.
- Integracion con el simulador VORTEX mediante tarea `Vortex-Cartpole-v0` y carga de pesos desde Hugging Face.

## Casos de uso

- Control en tiempo real de un cart-pole fisico con ESP32: `balance_imu_ship_6in` se flashea en el firmware y ejecuta el bucle de control a 200 Hz con 206 µs de computo por paso, dejando margen sobrado dentro del periodo de 5 ms.
- Demostracion de swing-up y captura: combinando `swing_I` con `balance_imu_ship_6in` se lleva el pendulo desde colgante a vertical y se mantiene, util como practica de laboratorio de control.
- Validacion de politicas en simulacion antes de hardware: los pesos `.npz` se cargan en VORTEX con `cartpole_policy.py` sobre `Vortex-Cartpole-v0` para medir tasas de exito en cubierta quieta y mar 4 sin riesgo de danar el equipo.
- Benchmark de dominio aleatorizado: comparar `balance_v3` (180/200 en cubierta quieta, falla en ~1.5 s con mar 4) frente a `balance_imu_ship` (195/200 y 191/200) permite cuantificar el efecto del ajuste fino con perturbaciones.
- Test de sombra y verificacion de firmware: el test de sombra compara la salida del ESP32 con Python (diferencia 2.8e-6, correlacion 0.97 con el PID) y los vectores de prueba `policy_test_vectors.h` permiten compilar y ejecutar `test_policy` en PC antes de flashear.
- Docencia de aprendizaje por refuerzo aplicado: el repositorio ilustra el flujo PPO en simulador, exportacion de pesos a C y despliegue en microcontrolador con redes de apenas dos capas de 32 unidades.

## Benchmarks y rendimiento

Resultados en VORTEX con 200 cart-poles iniciados como en entrenamiento (dentro de 0.1 rad, girando) durante 10 s:

| Red | Cubierta quieta | Estado de mar 4 |
|---|---|---|
| `balance_v3` | 180 de 200 | falla en ~1.5 s |
| `balance_imu_ship` | 195 de 200 | 191 de 200 |
| `balance_imu_ship_v2` (1000 arranques) | 982 | 986 |

Resultados en el cart-pole real (firmware 1.4.1, 22 de diciembre de 2026) con `balance_imu_ship_6in`:

| Prueba | Resultado |
|---|---|
| Test de sombra (ESP32 vs Python) | diferencia 2.8e-6, correlacion 0.97 con PID, error en vertical -0.13° |
| `--mode nn`, 20 s, dos ejecuciones | ambas completas; oscilacion 0.90 y 0.97 mm; consigna de aceleracion 0.93 y 0.91 m/s² RMS |
| `--mode nnswing --catch nn` | swing-up y captura a 1.45 rad/s; oscilacion ~1.1 mm tras la captura |
| Coste de inferencia en ESP32 | 206 µs por paso de 5 ms |

Para comparacion, `balance_v3` en el cart real (16 de diciembre) dio aproximadamente 0.45 mm de oscilacion y 0.37 m/s² de consigna RMS.

## Requisitos de hardware

- Inferencia en microcontrolador: ESP32, 206 µs por paso de 5 ms a 200 Hz; las redes caben holgadamente en RAM y flash de un ESP32.
- Inferencia en PC o servidor: cualquier CPU es suficiente dado el tamano de las redes (dos capas de 32 unidades); no se requiere GPU.
- Simulacion y reentrenamiento: MuJoCo corre en CPU; el ajuste fino en VORTEX (Isaac Lab + Newton) requiere GPU, aunque la model card no especifica el modelo concreto.
- Despliegue: cabeceras C (`nn_policy.h`) para firmware Arduino/ESP32; `.npz` para Python y VORTEX; script `scripts/newton/cartpole_policy.py` para evaluacion en simulacion.
- Latencia: 206 µs por paso en ESP32; no se publican cifras de throughput en otros entornos.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (politicas de control para cart-pole) con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- `balance_imu_ship_v2` es la opcion por defecto para cubierta en movimiento en VORTEX, pero la model card advierte explicitamente de que no es para el cart real.
- `balance_imu_ship_6in` elimina la entrada `tilt`, por lo que no compensa inclinacion de cubierta; esta pensada para el cart-pole fisico en superficie nivelada.
- `balance_v3` falla en aproximadamente 1.5 s con estado de mar 4; no es adecuada para entornos con perturbaciones.
- Las politicas dependen de la calibracion de las observaciones (encoder de 12 bits, filtrado de omega, `obs_scale`); cambios en el hardware o en el firmware pueden invalidar los pesos.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial ni la redistribucion.
- El procedimiento de despliegue exige ejecutar el test de sombra y verificar `nn_id af9e6f14` antes de activar `--mode nn`; omitir estos pasos puede provocar comportamiento inseguro en el hardware.
- No se han publicado datos de sesgos, alucinacion ni cobertura idiomatica porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/CursedRock17/cartpole_policies
- Subcarpeta `balance_imu_ship_v2`: https://huggingface.co/CursedRock17/cartpole_policies/tree/main/balance_imu_ship_v2
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la busqueda web proporcionada.
