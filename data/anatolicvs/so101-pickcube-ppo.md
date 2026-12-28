# anatolicvs/so101-pickcube-ppo

## Resumen

`so101-pickcube-ppo` es un repositorio de politicas de control entrenadas con aprendizaje por refuerzo para el brazo robotico SO-101 en simulacion. Lo publica el usuario `anatolicvs` bajo licencia Apache-2.0 y contiene dos politicas PPO distintas para la misma tarea de manipulacion (recoger un cubo y llevarlo a una posicion objetivo): una politica basada en estado, que lee 24 numeros de observacion, y una politica basada en vision, que lee 33 numeros y una imagen de camara.

El interes del repositorio es metodologico: ambas politicas se entrenaron con el mismo presupuesto de pasos de entorno (196.608.000) y el mismo algoritmo (PPO de `rsl-rl-lib` 5.4.2) sobre MuJoCo Playground, de modo que la comparacion aísla el coste de usar pixeles frente a usar posiciones exactas. La politica de estado alcanza 0,9965 de exito en entrenamiento y 99 de 100 episodios en MuJoCo CPU, mientras que la de vision baja a 0,9533 y 87 de 100 respectivamente, con un coste de entrenamiento casi diez veces mayor en tiempo de GPU.

No es un modelo de lenguaje: es un artefacto de reinforcement learning para robotica, con checkpoints de 4,3 MB y 5,1 MB en formato `.pt` de PyTorch, sin modelo base ni conjunto de datos supervisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica actor-critica PPO con MLP (estado) o CNN + MLP (vision); critic compartido que lee solo el estado |
| Parametros totales | No disponible (checkpoints de 4,3 MB y 5,1 MB que incluyen actor, critic, estado del optimizador y estadisticas de observacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (observacion de 24 numeros por paso en la politica de estado; 33 numeros e imagen en la de vision) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (politica de control robotico; el campo de idiomas no esta disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (archivo pickle de PyTorch; cargar con `weights_only=True`) |

## Arquitectura y entrenamiento

La politica de estado usa un actor MLP con capas 24, 512, 256, 128 y 6 y activacion ELU, mas un critic MLP con capas 24, 512, 256, 128 y 1. La politica de vision sustituye la entrada por dos capas convolucionales seguidas de un MLP de 545, 256, 256, 128 y 6 con ELU; su critic es el mismo que el de la politica de estado y lee unicamente observaciones de estado. El algoritmo es PPO de `rsl-rl-lib` 5.4.2, entrenado con MuJoCo Warp sobre una unica GPU NVIDIA H200 a traves de MuJoCo Playground (Apache-2.0).

Los hiperparametros documentados son: 8.192 mundos paralelos para la politica de estado y 4.096 para la de vision; 24 pasos por mundo por iteracion frente a 16; 1.000 iteraciones frente a 3.000; y 196.608.000 pasos de entorno en ambos casos. El entrenamiento de la politica de estado tardo 15 minutos y 58 segundos, y el de vision 2 horas, 34 minutos y 4 segundos. Ambas ejecuciones usaron semilla 0 y fecha 2026-11-12. No hubo datos externos ni modelo base: el aprendizaje fue integramente en simulacion. No se documenta el commit exacto de MuJoCo Playground, aunque el checkout era de noviembre de 2026.

## Capacidades

- Control de manipulacion: recoger un cubo y llevarlo a menos de 0,05 m de una posicion objetivo en el entorno SO101PickCube y SO101PickCubeVision.
- Politica de estado pura: produce acciones de 6 dimensiones a partir de 24 valores numericos de observacion.
- Politica de vision: combina 33 valores numericos con una imagen de camara mediante un codificador convolucional de dos capas.
- Generalizacion con backend fisico distinto: las politicas entrenadas con MuJoCo Warp en GPU se evaluan en el motor C de MuJoCo sobre CPU (evaluacion sim-to-sim).
- Robustez a perturbaciones fisicas: resiste cambios de masa del cubo, de friccion y ruido en la accion (medido en la politica de estado).
- Inferencia sin dependencias de `rsl_rl` para la politica de estado: el MLP y el normalizador de observaciones se reconstruyen con PyTorch puro.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues.

## Casos de uso

- Estudio comparativo del coste de los pixeles: el repositorio permite reproducir con dos checkpoints la diferencia entre entrada de estado y entrada de vision con el mismo presupuesto de 196,6 millones de pasos de entorno, util para justificar decisiones de diseno de sensores en proyectos de robotica.
- Linea base para investigacion en simulacion: sirve como referencia de reimplementacion de PPO sobre MuJoCo Playground con entornos SO-101, ya que incluye el comando exacto de entrenamiento y las metricas registradas en `training_metrics.csv`.
- Validacion sim-to-sim: uso de los scripts de evaluacion en MuJoCo CPU para comprobar que una politica entrenada con MuJoCo Warp no depende del backend de GPU antes de portarla a otro simulador o a hardware.
- Pruebas de robustez ante variaciones fisicas: las tablas de masa (de 0,5 a 16 veces), friccion (de 0,5 a 3 veces) y ruido de accion (de 1 a 4 grados) sirven para definir criterios de aceptacion de una politica de agarre antes de tocar un brazo real.
- Integracion como politica de referencia en un pipeline de manipulacion: el checkpoint de estado se carga en un script de PyTorch de unas pocas lineas y permite obtener la accion media por observacion, lo que facilita usarlo como controlador de juguete en pruebas de integracion.
- Docencia y formacion en RL aplicado: el repositorio documenta arquitectura, numero de pasos, tiempos de entrenamiento, semilla y comandos reproducibles, lo que lo hace util como material de practicas sobre PPO y simulacion de robots.
- Evaluacion de entornos de MuJoCo Playground: permite comprobar el comportamiento de los entornos SO101PickCube y SO101PickCubeVision en versiones concretas de la libreria, dado que la model card reporta una parada en el primer reset por `AttributeError` en los commits `e8fd2fb` y `380e5bd`.

## Benchmarks y rendimiento

Las metricas publicadas son de exito en tarea (cubo fuera de la mesa y a menos de 0,05 m del objetivo, campo `Metrics/success`).

| Test | Politica de estado | Politica de vision | Fuente |
|---|---|---|---|
| Exito en entrenamiento, ultima iteracion | 0,9965 | 0,9533 | `training_metrics.csv`, columna `Metrics/success` |
| Exito en MuJoCo CPU sin alteraciones | 99 de 100 episodios | 87 de 100 episodios | `sim2sim_cpu_mujoco.json` |
| Masa del cubo 0,5x | 0,98 (50 episodios) | 0,94 (50 episodios) | carpeta `robustness/` |
| Masa del cubo 2x | 0,98 | 0,94 | carpeta `robustness/` |
| Masa del cubo 4x | 0,98 | 0,90 | carpeta `robustness/` |
| Masa del cubo 8x | 1,00 | 0,92 | carpeta `robustness/` |
| Masa del cubo 16x | 0,96 | 0,82 | carpeta `robustness/` |
| Friccion 0,5x | 0,92 | 0,90 | carpeta `robustness/` |
| Friccion 2x | 1,00 | 0,90 | carpeta `robustness/` |
| Friccion 3x | 0,98 | 0,88 | carpeta `robustness/` |
| Ruido de accion 1 grado | 0,96 | no medido | carpeta `robustness/` |
| Ruido de accion 2 grados | 0,96 | no medido | carpeta `robustness/` |
| Ruido de accion 4 grados | 0,98 | no medido | carpeta `robustness/` |

Coste de entrenamiento comparado en la misma GPU (NVIDIA H200, semilla 0): 15 min 58 s y 196.608.000 pasos para la politica de estado frente a 2 h 34 min 4 s y los mismos 196.608.000 pasos para la de vision, con 1.000 iteraciones frente a 3.000.

## Requisitos de hardware

- Inferencia de la politica de estado: MLP de 24 a 6 con capas de 512, 256 y 128; el checkpoint ocupa 4,3 MB y puede ejecutarse en CPU exclusivamente con PyTorch (el ejemplo de carga de la model card usa `map_location="cpu"`).
- Inferencia de la politica de vision: checkpoint de 5,1 MB con dos capas convolucionales y MLP; requiere el runner de MuJoCo Playground para construir el codificador de imagen.
- GPU para ejecutar la simulacion: la model card no publica requisitos minimos de VRAM para inferencia; documenta 8.192 mundos paralelos en una H200 para entrenamiento de estado y 4.096 para vision. No se especifica si cabe en GPU de consumo.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplica a politicas de RL). Las vias documentadas son PyTorch directo para la politica de estado y los scripts `mujoco_playground.rl.rsl_rl.train` y `mujoco_playground.rl.rsl_rl.play` para ambas.
- Latencia y throughput: no disponibles. No se publican medidas de paso de inferencia ni de frecuencia de control.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Observacion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `anatolicvs/so101-pickcube-ppo` (politica de estado) | PPO, MLP | No disponible (checkpoint de 4,3 MB) | 24 numeros de estado | 0,9965 en entrenamiento; 99/100 en MuJoCo CPU | Apache-2.0 | Hugging Face y Kaggle |
| `anatolicvs/so101-pickcube-ppo` (politica de vision) | PPO, CNN + MLP | No disponible (checkpoint de 5,1 MB) | 33 numeros mas imagen | 0,9533 en entrenamiento; 87/100 en MuJoCo CPU | Apache-2.0 | Hugging Face y Kaggle |
| Politicas de referencia de MuJoCo Playground para SO-101 | Entornos y configuraciones de RL | No disponible | Segun entorno | No disponible en la informacion proporcionada | Apache-2.0 (libreria) | Repositorio de MuJoCo Playground |
| Modelo comparable de otro autor para SO-101 pick-cube | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada otras politicas publicadas especificas para la tarea SO-101 pick cube con las que comparar cifras.

## Limitaciones y advertencias

- Semilla unica: cada politica proviene de una sola semilla (0), por lo que no se dispone de dispersion entre ejecuciones ni de intervalos de confianza.
- Sin validacion en robot real: no existe ninguna prueba sobre un brazo SO-101 fisico; todas las cifras proceden de simulacion.
- Caida de rendimiento de la politica de vision: su exito baja de 0,9533 en entrenamiento a 0,87 en MuJoCo CPU, un descenso de mas de 8 puntos.
- Dependencia del diseno de observacion: los 24 numeros de observacion los define el codigo de la tarea de MuJoCo Playground; otra version de la libreria puede cambiar su significado y romper la politica.
- Versionado no fijado: la ejecucion no registro el commit de MuJoCo Playground (checkout de noviembre de 2026). En los commits `e8fd2fb` y `380e5bd` la tarea se detiene en el primer reset en una instalacion limpia con el error `AttributeError: site_xmat is not a supported field accessor for mjData/mjWarpData.`
- Formato de pesos inseguro por defecto: los `.pt` son archivos pickle; deben cargarse con `weights_only=True`.
- No se incluye el modelo del robot: el repositorio no contiene el modelo SO-101, que debe obtenerse de MuJoCo Playground.
- Robustez no medida en vision: las pruebas de ruido de accion (1, 2 y 4 grados) solo se realizaron sobre la politica de estado.
- Licencia: Apache-2.0 permite uso comercial y modificacion, pero no se ofrece ninguna garantia sobre el comportamiento en entornos distintos de los evaluados.
- Ambito muy reducido: una unica tarea de recoger un cubo y colocarlo; no hay capacidades de lenguaje, vision general, planificacion ni generalizacion a otros objetos.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/so101-pickcube-ppo
- Mismos archivos en Kaggle: https://www.kaggle.com/models/aytacozkan/so101-pickcube-ppo
- MuJoCo Playground (libreria de entrenamiento y evaluacion, Apache-2.0): no se proporciona URL en la informacion disponible
- `rsl-rl-lib` 5.4.2 (algoritmo PPO): no se proporciona URL en la informacion disponible
- Articulo de comparacion de seguimiento objetivo: no se proporciona URL completa en la informacion disponible
