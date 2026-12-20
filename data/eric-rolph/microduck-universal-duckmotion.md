# eric-rolph/microduck-universal-duckmotion

## Resumen

Microduck Universal DuckMotion es un conjunto de artefactos de inferencia en formato ONNX publicados por eric-rolph para el robot bipedo Microduck de Pollen Robotics (configuracion `15-DOF mouth-v1` de diciembre de 2026, con pico actuado, y la variante heredada `14-DOF`). El paquete reune politicas de control entrenadas mediante aprendizaje por refuerzo (PPO con DAgger en una secuencia de warm-start) para seguimiento de movimiento y locomocion bípeda, ademas de un detector visual de camara de cabeza y un banco de evaluacion retenido. El objetivo es dotar al robot de control de cuerpo completo y percepcion basica ejecutable en el ordenador de a bordo (RK3566), con pesos congelados y verificados por SHA-256.

Tecnicamente, los dos checkpoints principales de DuckMotion v7 son redes ligeras (819,1 KiB y 820,9 KiB) que mapean una ventana de historial de 5 ticks y una observacion de 330 dimensiones a 15 salidas de articulacion, evaluadas a 50 Hz en simulacion MuJoCo. El paquete incluye tambien una politica visuomotor jerarquica de futbol (1,64 MiB) que emite comandos de alto nivel `[vx, vy, vyaw, kick_prob]` sobre politicas de velocidad y patada congeladas, y un detector tipo YOLO en ONNX FP32/INT8 y RKNN INT8 para seis clases de objetos.

Su relevancia es acotada pero clara para la comunidad de robotica open source: es un ejemplo reproducible de pipeline completo (entrenamiento RL, evaluacion con gates de auditoria, exportacion ONNX/RKNN y despliegue en edge) para un bipedo de bajo coste. Cabe advertir que todos los resultados son de simulacion: no hay mediciones en hardware fisico ni en la NPU del RK3566.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de control (entrada 330-D con historial de 5 ticks, salida 15-DOF); no se especifica la topologia interna de la red. Politica visuomotor de alto nivel de 4 salidas y detector de objetos tipo CNN |
| Parametros totales | No disponible (tamanos de fichero: 819,1 KiB y 820,9 KiB para DuckMotion v7; 1,64 MiB para la politica visuomotor; 2,70 MiB ONNX INT8 y 3,72 MiB RKNN INT8 para el detector) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica; ventana de historial de 5 ticks a 50 Hz |
| Tipos de cuantizacion | FP32 y INT8 (detector); pesos de control distribuidos en ONNX sin cuantizar segun la informacion disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | `apache-2.0-code-cc-by-nc-4.0-weights`: codigo Apache 2.0, pesos CC BY-NC 4.0 |
| Formato de pesos | ONNX (runtime `onnxruntime`), RKNN para el detector en RK3566, bancos de evaluacion en NPZ |

## Arquitectura y entrenamiento

Los checkpoints de DuckMotion v7 (`v7_pi_fast/universal_duckmotion_v7_pi_fast.onnx`, linaje `v7_r16_unified`, y `universal_duckmotion_v7_r39_slew_safe.onnx`, linaje `v7_r39_direct_anneal`) provienen de una secuencia multi-etapa de PPO con DAgger y warm-start (`v7_r9_full_dr -> v7_r16_unified -> v7_r39_direct_anneal`), no de un entrenamiento desde cero. La observacion de 330 dimensiones incluye historial de 5 ticks y el modelo se evalua en simulacion MuJoCo BAM M6 a 50 Hz. Los checkpoints heredados `v3_5k` (14-DOF), `v4_mouth_v1` y `v5_expressive` se conservan en subdirectorios para paridad de ablacion; los modelos sin estado `v4`/`v5` fallan la auditoria `motion_audit.py` con `rip=True` y `sndr` de 0,06 a 0,08.

La politica visuomotor de futbol (`visuomotor_v5/headcam_act_soccer_policy_v5.onnx`) es jerarquica: emite comandos visuales de alto nivel de 4 dimensiones sobre las politicas congeladas `velocity_mouth_v1.onnx` y `ball_kick_left_mouth_v1.onnx`, en lugar de controlar directamente el equilibrio de 15-DOF. El detector de camara de cabeza (`rk3566_detector_v2/`) se entreno y calibro en INT8 exclusivamente con renderizados sinteticos de MuJoCo sobre seis clases (`ball`, `person`, `goalpost`, `block_tower`, `cone`, `obstacle`).

## Capacidades

- Seguimiento de movimiento de cuerpo completo en bipedo de 15-DOF (y variante heredada de 14-DOF) a 50 Hz en simulacion MuJoCo.
- Locomocion bípeda y clips expresivos (el banco retenido incluye 24 clips de locomocion y 27 expresivos, 51 en total).
- Politica visuomotor de futbol con comandos de alto nivel `[vx, vy, vyaw, kick_prob]` sobre politicas congeladas de velocidad y patada.
- Deteccion de objetos en camara de cabeza para seis clases, con exportacion a ONNX FP32, ONNX INT8 y RKNN INT8.
- Ejecucion en CPU de escritorio via `onnxruntime` (C++20 `robotd` y Python) y preparacion para despliegue en RK3566.
- No dispone de capacidades de generacion de texto, razonamiento linguistico, codigo ni vision generalista.

## Casos de uso

- Control de locomocion en simulacion para desarrollo de firmware: usar los checkpoints v7 con el banco retenido de 51 clips para validar cambios en el controlador antes de tocar hardware fisico, aprovechando que `motion_audit.py` actua como gate de regresion.
- Retargeting de mocap a robot bípedo: el checkpoint `v7_r16_unified` pasa la auditoria de locomocion y sirve para reproducir clips capturados sobre el Microduck en MuJoCo, con RMSE de locomocion de 18,26 grados en el panel completo.
- Despliegue de control en edge: exportar la politica ONNX al ordenador de a bordo RK3566 una vez medida la latencia real; en CPU de escritorio Zen 5 de un hilo ronda 11,56 microsegundos en C++20 y 20,1 microsegundos p50 en Python.
- Demo de futbol autonomo en simulacion: la politica visuomotor v5 logra un 83,3 % (25/30) de goles en linea nominal y un 70,0 % de media OOD en nueve modos, con supervivencia del 100 %, adecuada para validar el pipeline de percepcion-accion completo.
- Percepcion de camara de cabeza en robot de bajo coste: el detector INT8 (`2,70 MiB` ONNX, `3,72 MiB` RKNN) detecta balon, persona, porteria, torre de bloques, cono y obstaculo con mAP50 de 0,935 en 400 frames sinteticos, pensado para ejecutarse en la NPU del RK3566.
- Investigacion reproducible en RL para robotica: el repositorio incluye el kit de dia 1, el codigo de entrenamiento y los bancos de evaluacion, lo que permite reproducir el linaje PPO + DAgger y comparar checkpoints Pareto (rapido frente a seguro en slew).
- Evaluacion de robustez con perturbaciones: los bancos miden supervivencia ante pendiente de ±5 grados, retardo de 40 y 60 ms y caida de corriente, util para priorizar mejoras antes de la transferencia a hardware.

## Benchmarks y rendimiento

Resultados de DuckMotion v7 sobre el banco retenido de 51 clips (24 de locomocion, 27 expresivos; 24×3 = 72 rollouts por checkpoint):

| Checkpoint | Tamano | Auditoria `motion_audit.py` | RMSE loco / expr | NDR loco / `sndr` | F1 de swing (H / GRF) | p95 `\|da\|` / violacion de par | Supervivencia slew 0,24 (todo / loco) | Pendiente ±5° / 1A+2°+40ms / lag 60ms |
|---|---|---|---|---|---|---|---|---|
| `v7_pi_fast` (`v7_r16_unified`) | 819,1 KiB | PASS (`rip=False`) | 21,41° / 8,21° | 1,098 / 0,815 | 0,647 / 0,567 | 1,850 / 1,82 % | 61,1 % / 37,8 % | 20,8 % / 38,9 % / 37,5 % |
| `v7_r39_slew_safe` | 820,9 KiB | FAIL (`rip=True`) | 17,07° / 9,90° | 0,606 / 0,564 | 0,240 / 0,592 | 0,220 / 0,00 % | 98,6 % / 97,8 % | 84,7 % / 90,3 % / 83,3 % |

Evaluacion completa de `v7_r16_unified` (153 rollouts, sin recorte): 98,0 % de supervivencia global (95,8 % locomocion / 100,0 % expresivo), NDR de locomocion 1,055 [0,932; 1,170], NDR con signo 0,756 [0,544; 0,946], elevacion de pie 1,460×, RMSE de locomocion 18,26° (20,17° pierna / 11,94° cabeza) frente a 6,42° expresivo, deriva de yaw solo con IMU de 31,06° de media (179,81° maxima) y coste mecanico de transporte 5,83.

Politica visuomotor v5 (linea base local, Windows 11, MuJoCo 3.13.0, OpenGL, ORT 1.30.0): 83,3 % (25/30) de goles nominales frente al 73,3 % (22/30) del profesor privilegiado, 70,0 % de media OOD en 9 modos (40 % en oscuro/brillante), 100 % de supervivencia, 0 % / 0 % de goles a ciegas, separacion lateral de direccion 0,407 m y 0,294 ms p50 en CPU Zen 5 de un hilo. En Colab Linux (MuJoCo 4.2.0 / EGL) el mismo ONNX puntua 93,3 % nominal y 78,9 % OOD, atribuido a diferencias de fisica y de iluminacion.

Detector RK3566 v2: ONNX INT8 con mAP50 de 0,935 y mAP50-95 de 0,771 en 400 frames ONNX (5,45 ms en CPU Zen 5 de un hilo). La comprobacion inicial RKNN en simulador x86_64 con 64 frames dio mAP50 de 0,986, pero cubriendo solo 3 de las 6 clases.

## Requisitos de hardware

- VRAM para inferencia: no disponible; todos los modelos son pequenos (entre 0,8 y 3,7 MiB), por lo que la huella de memoria es despreciable y no requiere GPU.
- GPU recomendadas: no aplica; la inferencia se ejecuta en CPU. Los entrenamientos se hicieron en hosts x86_64 con CUDA, pero no se detallan las GPU empleadas.
- Cabe en GPU de consumo: si, aunque no es necesario; el modelo esta pensado para CPU y para la NPU de 0,8 TOPS del RK3566.
- Opciones de despliegue: `onnxruntime` (Python y C++20 `robotd`), RKNN para el detector en RK3566 y MuJoCo para la simulacion. No se mencionan vLLM, llama.cpp ni TGI, que no aplican.
- Latencia y throughput: en CPU de escritorio AMD Zen 5 de un hilo, 11,56 microsegundos (86,5 kHz) en C++20 y 20,1 microsegundos p50 (46,8 kHz, ORT 1.30.0) en Python para DuckMotion v7; 0,294 ms p50 para la politica visuomotor y 5,45 ms para el detector ONNX INT8. La latencia en ARM Cortex-A55 y en la NPU del RK3566 esta sin medir hasta la recepcion de la unidad.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos equivalentes en la informacion disponible. Como referencia interna, el propio autor ofrece alternativas dentro del mismo paquete:

| Modelo | Parametros / tamano | Contexto o ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuckMotion v7 `v7_r16_unified` | 819,1 KiB | Historial de 5 ticks a 50 Hz | Auditoria PASS; RMSE loco 21,41° / expr 8,21°; supervivencia 98,0 % | Codigo Apache 2.0, pesos CC BY-NC 4.0 | Hugging Face |
| DuckMotion v7 `v7_r39_slew_safe` | 820,9 KiB | Historial de 5 ticks a 50 Hz | Auditoria FAIL; RMSE loco 17,07° / expr 9,90°; slew 98,6 % | Codigo Apache 2.0, pesos CC BY-NC 4.0 | Hugging Face |
| `v3_5k` (14-DOF), `v4_mouth_v1`, `v5_expressive` | No disponible | No disponible | `v4`/`v5` fallan auditoria (`rip=True`, `sndr` 0,06-0,08) | Codigo Apache 2.0, pesos CC BY-NC 4.0 | Subdirectorios del repo |

## Limitaciones y advertencias

- Alcance exclusivamente de simulacion: todas las metricas y tiempos se midieron en MuJoCo a 50 Hz sobre x86_64 con CUDA; la transferencia al hardware fisico RK3566 y las latencias en ARM Cortex-A55 y NPU de 0,8 TOPS no estan medidas.
- Los pesos estan bajo CC BY-NC 4.0: se prohibe el uso comercial de los pesos; solo el codigo es Apache 2.0. Para productos comerciales habria que reentrenar o negociar licencia.
- El detector de objetos se entreno y calibro al 100 % con renderizados sinteticos de MuJoCo; se recomienda fine-tune con frames reales mediante `scripts/day1_real_camera_finetune.py` al llegar el hardware. La comprobacion RKNN inicial solo cubria 3 de 6 clases.
- Los dos checkpoints v7 son un compromiso Pareto: ninguno pasa simultaneamente la auditoria de locomocion y el estres de slew de 0,24 rad/tick. `v7_r16_unified` pasa la auditoria pero solo alcanza 61,1 % de supervivencia a slew; `v7_r39_slew_safe` alcanza 98,6 % pero falla la auditoria con `rip=True`.
- La politica visuomotor v5 no controla el equilibrio de forma end-to-end: emite comandos de alto nivel sobre politicas congeladas, lo que explica que la supervivencia sea del 100 % incluso a ciegas. Los resultados varian con la version de MuJoCo y el backend grafico (83,3 % en MuJoCo 3.13/OpenGL frente a 93,3 % en MuJoCo 4.2/EGL).
- Deriva de yaw con solo IMU de 31,06° de media y hasta 179,81° en el peor caso, lo que limita misiones de navegacion prolongada sin fusion sensorial adicional.
- Los modelos sin estado (`v4`, `v5`) fallan la auditoria de movimiento; no deben usarse como referencia de rendimiento.
- No hay datos de sesgos, idiomas ni alucinacion porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/eric-rolph/microduck-universal-duckmotion
- Showcase interactivo y benchmarks: https://huggingface.co/spaces/eric-rolph/microduck-universal-duckmotion-showcase
- Gemelo 3D en navegador: https://eric-rolph-microduck-universal-duckmotion-showcase.static.hf.space/twin.html
- Codigo fuente, Duck Brain v2 y kit de dia 1: https://github.com/eric-rolph/microduck-robot-brain
- Aviso de licencia: https://github.com/eric-rolph/microduck-robot-brain/blob/main/NOTICE
