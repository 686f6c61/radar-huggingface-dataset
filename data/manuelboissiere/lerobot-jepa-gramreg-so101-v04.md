# ManuelBoissiere/lerobot-jepa-gramreg-so101-v04

## Resumen

`lerobot-jepa-gramreg-so101-v04` es un checkpoint de política visuomotora para brazos robóticos SO-101 (cuerpo `so100_follower`) con doble cámara web, desarrollado por ManuelBoissiere dentro del ecosistema LeRobot. Implementa la clase `JEPAGramRegPolicy` (versión 0.4.0 del plugin `lerobot_policy_jepa_gramreg`, sobre el regularizador `jepa-gramreg` 1.4.0, seed 11) y se entrenó con 40 episodios reales disjuntos del dataset `lerobot/svla_so101_pickplace`, que contiene 11.939 fotogramas AV1 de doble cámara repartidos en 50 episodios.

El modelo resuelve un problema concreto de robótica de manipulación: mantener el control visuomotor cuando una o ambas cámaras web fallan, se oscurecen o cambian las condiciones de iluminación. Para ello combina una base estéreo 3D complementaria (`U_world = U_0 ⊕ U_{1\0}`), normalización local de contraste retiniano 7x7, y un filtro de creencias de Kalman con precisión anisotrópica por eje latente que asigna precisión exactamente 0,00 a cámaras caídas y continúa con la transición causal de un paso.

Es relevante porque demuestra, con una comparativa de 5 semillas frente a ACTPolicy y DiffusionPolicy de LeRobot, que es posible degradar de forma controlada (20,09 % de perturbación en doble apagón frente al 100 % de ACTPolicy) en lugar de fallar catastróficamente cuando se pierde la señal visual. El checkpoint ocupa 0,0 GB y tiene 400.715 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuomotora JEPAGramRegPolicy (world model JEPA + Gramian/observabilidad) con fusión estéreo multi-vista |
| Parametros totales | 400.715 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de observación por chunk: `chunk_size = 8`, `n_action_steps = 4`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

La política se basa en un modelo del mundo JEPA con regularización por gramianos de controlabilidad (`W_H`) y observabilidad de Kalman (`O_H`) limpiada por ego-holonomía. La entrada son dos vistas RGB de 64x64 (`observation.images.up` cenital y `observation.images.side` lateral) más un token `observation.state` de una dimensión constante, de modo que la política no puede copiar la identidad proprioceptiva y debe apoyarse en la visión. Cada vista pasa por una normalización local de contraste retiniano 7x7 (`LocalRetinaContrastNorm`) que cancela gradientes de iluminación y cambios de balance de blancos antes de la extracción de keypoints con `SpatialSoftmax` 32x32.

La fusión multi-vista construye una base estéreo 3D complementaria: retiene las articulaciones actuadas y los objetos pasivos transitivos de contacto visibles en la cámara cenital y rescata los ejes ortogonales de profundidad y elevación desde la cámara lateral, podando reflexiones de brillo acopladas a la pose. El filtro de creencias aplica una compuerta de precisión anisotrópica `[C, D]` por eje latente, de forma que una cámara muerta, desconectada, con `NaN` o en negro recibe precisión 0,00 y el sistema continúa con el prior de transición causal de un paso. El checkpoint incluye `action_stats.json` con la media y la desviación típica de las 6 articulaciones en grados, y reporta paridad de recarga de safetensors de 0,00e+00. La innovación teórica está respaldada por el Teorema 16 verificado en Lean 4.36.0 (0 `sorry`, 0 axiomas personalizados). No se ha publicado información sobre el número de tokens de entrenamiento ni sobre fases de RLHF o DPO.

## Capacidades

- Control visuomotor de 6 grados de libertad para brazos SO-101 en tareas de pick-and-place.
- Fusión estéreo de dos cámaras web USB con base 3D complementaria por eje latente.
- Tolerancia a apagón, desconexión, `NaN` o negro en una o ambas cámaras, con precisión exactamente 0,00 y coasting sobre el prior causal.
- Normalización de contraste local 7x7 para robustez frente a gradientes de iluminación y cambios de balance de blancos.
- Salida de objetivos de posición articular en grados físicos normalizados mediante `action_stats.json`.
- Inferencia por chunks: `chunk_size = 8`, `n_action_steps = 4`.
- Autotest offline determinista de invariancia a apagón y `NaN` sin necesidad de OpenCV ni cámaras físicas.
- No dispone de capacidades de lenguaje, visión general, tool calling ni razonamiento multi-paso.

## Casos de uso

- Manipulación pick-and-place con SO-101: el modelo genera objetivos articulares de 6 DoF a partir de dos vistas de 64x64, adecuado para tareas de recogida y colocación en banco de trabajo.
- Producción con cámara web propensa a fallos: en una celda con webcams USB baratas, la precisión anisotrópica a 0,00 permite seguir operando con el prior causal cuando una cámara se desconecta, reduciendo el 100 % de perturbación de ACTPolicy al 20,09 %.
- Iluminación variable en laboratorio o aula: la normalización retiniana 7x7 cancela gradientes de luz y cambios de balance de blancos, manteniendo un 69,93 % de aciertos bajo `<8 deg` en la condición de luz de habitación más brillos y desorden.
- Validación previa al despliegue en hardware: el autotest offline `--self-test` permite verificar invariancia a apagón y `NaN` en CI sin OpenCV ni cámaras físicas.
- Investigación en world models para robótica: el checkpoint sirve como referencia reproducible (seed 11, 40 episodios de entrenamiento y 10 de validación) para estudiar fusión multi-vista con gramianos y observabilidad.
- Benchmarking de políticas LeRobot: la comparativa de 5 semillas frente a ACTPolicy y DiffusionPolicy permite evaluar el compromiso entre rendimiento limpio y robustez ante fallos de sensor.
- Docencia y prototipado con bajo coste de cómputo: 400.715 parámetros y entradas de 64x64 permiten ejecutar la política en CPU o en GPU de consumo para demostraciones de laboratorio.

## Benchmarks y rendimiento

Evaluación a 5 semillas (11, 23, 37, 53, 71; `ddof = 0`), 40 episodios de entrenamiento y 10 retenidos por semilla, con control visuomotor puro de doble cámara web y token `observation.state` de 1D constante. Se reporta porcentaje de aciertos con error `<8 grados` y MAE en grados.

| Política (`n = 5` semillas) | Rango descubierto | Limpio doble cámara (`<8 deg` / MAE) | Luz + brillo + desorden (`<8 deg` / MAE) | Apagón cámara cenital (`<8 deg` / MAE) | Apagón cámara lateral (`<8 deg` / MAE) | Apagón doble cámara (`<8 deg` / MAE) | Perturbación por apagón |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ACTPolicy` oficial de LeRobot | N/A | 88,07 % +/- 3,33 % (4,41d) | 25,14 % +/- 7,66 % (17,15d) | 19,41 % +/- 8,59 % (16,08d) | 11,15 % +/- 4,64 % (22,42d) | 15,52 % +/- 4,70 % (20,48d) | 100,00 % |
| `DiffusionPolicy` oficial de LeRobot | N/A | 46,47 % +/- 4,41 % (9,44d) | 35,81 % +/- 4,80 % (10,91d) | 13,78 % +/- 6,39 % (18,32d) | 21,28 % +/- 7,30 % (16,66d) | 24,15 % +/- 3,82 % (16,25d) | 94,02 % |
| `JEPAGramRegPolicy v0.2.0` (`Concat`) | 6+8=14 | 75,75 % +/- 3,55 % (6,50d) | 16,91 % +/- 8,64 % (25,70d) | 15,55 % +/- 2,52 % (25,75d) | 21,91 % +/- 4,92 % (24,82d) | 15,21 % +/- 7,39 % (25,60d) | 100,00 % |
| `JEPAGramRegPolicy v0.3.0` (`Cam0 Belief`) | [6+6..6+8] | 68,08 % +/- 3,31 % (8,17d) | 29,79 % +/- 3,16 % (20,41d) | 39,13 % +/- 5,82 % (18,95d) | 21,94 % +/- 2,93 % (23,47d) | 27,23 % +/- 4,06 % (21,78d) | 58,32 % |
| **`JEPAGramRegPolicy v0.4.0` (`3D Stereo`)** | **(6up+1..4side)+8ctc** | 77,03 % +/- 3,72 % (6,40d) | **69,93 % +/- 3,95 %** (8,19d) | **56,48 % +/- 3,52 %** (12,50d) | **57,40 % +/- 6,06 %** (10,54d) | **65,06 % +/- 2,93 %** (9,24d) | **20,09 %** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 400.715 parámetros y entradas de 64x64 el modelo es muy ligero y cabe en cualquier GPU de consumo.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU de consumo (RTX 3060, RTX 4090) y también CPU son suficientes para la inferencia.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (400.715) y resolución de entrada (64x64).
- Opciones de despliegue: librería `lerobot` con `JEPAGramRegPolicy.from_pretrained(repo_id)`; plugin `lerobot_policy_jepa_gramreg>=0.4.0` y `jepa-gramreg>=1.4.0`; script `run_so101_live_usb_webcam_dropout_demo` con `--self-test` offline o `--usb-cams 0 1`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento limpio (`<8 deg`) | Apagón doble cámara (`<8 deg`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `lerobot-jepa-gramreg-so101-v04` | 400.715 | `chunk_size = 8`, `n_action_steps = 4` | 77,03 % +/- 3,72 % | 65,06 % +/- 2,93 % | MIT | Hugging Face (`ManuelBoissiere/...`) |
| `ACTPolicy` oficial de LeRobot | no disponible | no disponible | 88,07 % +/- 3,33 % | 15,52 % +/- 4,70 % | no disponible | LeRobot |
| `DiffusionPolicy` oficial de LeRobot | no disponible | no disponible | 46,47 % +/- 4,41 % | 24,15 % +/- 3,82 % | no disponible | LeRobot |
| `JEPAGramRegPolicy v0.3.0` (`Cam0 Belief`) | no disponible | no disponible | 68,08 % +/- 3,31 % | 27,23 % +/- 4,06 % | MIT (mismo autor) | Hugging Face |

## Limitaciones y advertencias

- El checkpoint está entrenado únicamente con 40 episodios reales de `lerobot/svla_so101_pickplace`; la generalización a otras tareas, objetos o configuraciones de cámara no está verificada.
- Las entradas son RGB de 64x64, lo que limita la precisión espacial en tareas que requieran detalle fino.
- Los checkpoints devuelven objetivos de posición articular en grados físicos normalizados por `action_stats.json`; antes de accionar servos reales hay que aplicar la desnormalización y validar los límites de seguridad del hardware.
- Bajo apagón doble de cámaras el rendimiento cae a 65,06 % +/- 2,93 % (MAE 9,24 grados), por debajo del 77,03 % en condiciones limpias; el coasting sobre el prior causal no sustituye a la señal visual.
- La comparativa se realizó con un token `observation.state` de 1D constante; el comportamiento con estado proprioceptivo completo puede diferir.
- Licencia MIT: permite uso comercial, pero no se especifican restricciones adicionales ni garantías de seguridad física.
- No se han publicado datos sobre sesgos, idiomas (no aplica) ni comportamiento fuera de la distribución del dataset.
- La verificación formal en Lean 4.36.0 cubre el Teorema 16 del marco teórico, no el comportamiento empírico del checkpoint en hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManuelBoissiere/lerobot-jepa-gramreg-so101-v04
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/svla_so101_pickplace
- Librería LeRobot: https://github.com/huggingface/lerobot
- Plugin `lerobot_policy_jepa_gramreg`: no disponible (no se encontró URL en la información proporcionada)
- Paquete `jepa-gramreg`: no disponible (no se encontró URL en la información proporcionada)
