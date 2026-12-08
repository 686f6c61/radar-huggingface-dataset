# anatolicvs/so101-pickcube-ppo

## Resumen

SO-101 pick cube es un repositorio de politicas de aprendizaje por refuerzo para el brazo robotico SO-101 en simulacion, desarrollado por el usuario anatolicvs. Contiene dos politicas PPO entrenadas con MuJoCo Playground y la libreria rsl-rl-lib 5.4.2: una politica de estado que lee 24 numeros de observacion y una politica de vision que combina 33 numeros de estado con una imagen de camara. Ambas resuelven la misma tarea: coger un cubo y llevarlo a una posicion objetivo dentro de una tolerancia de 0,05 m.

El interes del repositorio es experimental y metodologico: cuantifica el coste de incorporar pixeles a una politica de manipulacion. La politica de vision necesita 3000 iteraciones frente a las 1000 de la politica de estado, tarda 2 h 34 min frente a 16 min de entrenamiento en la misma GPU H200, y obtiene una tasa de exito menor (0,9533 en entrenamiento frente a 0,9965). No es un modelo de lenguaje ni un modelo fundacional: son checkpoints de politica compactos (4,3 MB y 5,1 MB) con actor, critico, estado del optimizador y estadisticas de normalizacion.

La relevancia actual reside en que sirve como referencia reproducible de sim-to-sim: las politicas entrenadas en MuJoCo Warp sobre GPU se evaluan en el motor C de MuJoCo sobre CPU, mostrando la transferencia entre backends fisicos. No hay validacion en robot real ni resultados de benchmarks estandar de robotica mas alla de las metricas de exito reportadas por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PPO con actor MLP (politica de estado) o CNN + MLP (politica de vision); critico MLP compartido conceptualmente |
| Parametros totales | No disponible (checkpoints de 4,3 MB y 5,1 MB, no se reporta numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es modelo de lenguaje; observacion de 24 numeros o 33 numeros + 1 imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (archivo pickle de PyTorch; cargar con `weights_only=True`) |

## Arquitectura y entrenamiento

La politica de estado usa un actor MLP con capas 24, 512, 256, 128, 6 y activacion ELU, y un critico MLP 24, 512, 256, 128, 1. La politica de vision usa dos capas de convolucion seguidas de un MLP 545, 256, 256, 128, 6 con ELU; el critico es el mismo que en la politica de estado y solo lee el estado, no la imagen. El algoritmo es PPO de `rsl-rl-lib` 5.4.2, entrenado con MuJoCo Warp sobre una unica GPU NVIDIA H200 mediante MuJoCo Playground (Apache-2.0).

La politica de estado se entreno con 8192 mundos paralelos, 24 pasos por mundo e iteracion, 1000 iteraciones, lo que suma 196.608.000 pasos de entorno en 15 min 58 s. La politica de vision uso 4096 mundos, 16 pasos por mundo e iteracion, 3000 iteraciones, tambien 196.608.000 pasos de entorno, en 2 h 34 min 4 s. Ambas usan semilla 0 y la configuracion por defecto de su entorno. No se uso dataset ni modelo base: el aprendizaje es puramente desde simulacion. El checkpoint incluye actor, critico, estado del optimizador y estadisticas de observacion (media y desviacion tipica para normalizacion empirica).

## Capacidades

- Manipulacion robotica simulada: coger un cubo y situarlo a menos de 0,05 m de una posicion objetivo.
- Politica de estado: inferencia pura con PyTorch a partir de 24 numeros de observacion, sin dependencia del simulador para la accion media.
- Politica de vision: procesamiento de una imagen de camara junto con 33 numeros de estado mediante dos capas convolucionales.
- Robustez a variaciones fisicas: mantiene tasas de exito altas con masa del cubo entre 0,5x y 16x, friccion entre 0,5x y 3x, y ruido de accion de hasta 4 grados (solo medida en la politica de estado).
- Transferencia sim-to-sim: funciona en el motor C de MuJoCo sobre CPU tras entrenar en MuJoCo Warp sobre GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Referencia reproducible de PPO para manipulacion: el repositorio documenta comando de entrenamiento, hiperparametros y semilla, lo que permite replicar el experimento en MuJoCo Playground y comparar variantes del algoritmo.
- Estudio del coste de vision en robotica: comparar directamente una politica de estado y una de vision sobre la misma tarea y mismo presupuesto de pasos de entorno (196.608.000) para decidir si merece la pena incorporar camaras en un pipeline concreto.
- Evaluacion de robustez fisica: los archivos de la carpeta `robustness/` permiten reproducir barridos de masa, friccion y ruido de accion para caracterizar margenes de seguridad antes de un despliegue.
- Validacion sim-to-sim: usar el motor C de MuJoCo en CPU como segunda plataforma de verificacion para detectar politicas que dependen en exceso del backend de entrenamiento (MuJoCo Warp).
- Baseline para experimentos de sim-to-real: al no existir prueba en robot real, el checkpoint sirve como punto de partida para estudiar tecnicas de domain randomization o adaptacion antes de transferir al SO-101 fisico.
- Docencia y prototipado rapido: la politica de estado se carga con PyTorch puro en pocas lineas, lo que facilita usarla en ejercicios de RL o como componente de un pipeline de control simulado sin instalar el stack completo de entrenamiento.
- Integracion en entornos de evaluacion de MuJoCo Playground: la politica de vision se ejecuta con el runner oficial mediante `--resume_path`, util para pruebas de regresion del propio simulador.

## Benchmarks y rendimiento

| Prueba | Politica de estado | Politica de vision |
|---|---|---|
| Exito en entrenamiento, ultima iteracion | 0,9965 | 0,9533 |
| Exito en MuJoCo CPU, 100 episodios | 99/100 | 87/100 |
| Masa del cubo 0,5x (50 episodios) | 0,98 | 0,94 |
| Masa del cubo 2x (50 episodios) | 0,98 | 0,94 |
| Masa del cubo 4x (50 episodios) | 0,98 | 0,90 |
| Masa del cubo 8x (50 episodios) | 1,00 | 0,92 |
| Masa del cubo 16x (50 episodios) | 0,96 | 0,82 |
| Friccion 0,5x (50 episodios) | 0,92 | 0,90 |
| Friccion 2x (50 episodios) | 1,00 | 0,90 |
| Friccion 3x (50 episodios) | 0,98 | 0,88 |
| Ruido de accion 1 grado (50 episodios) | 0,96 | No medido |
| Ruido de accion 2 grados (50 episodios) | 0,96 | No medido |
| Ruido de accion 4 grados (50 episodios) | 0,98 | No medido |

No se han publicado resultados en benchmarks estandar de robotica (por ejemplo, suites de manipulacion tipo RLBench o Meta-World) en la informacion disponible.

## Requisitos de hardware

- Inferencia de la politica de estado: cabe en CPU; el checkpoint es de 4,3 MB y la red es un MLP de 24 a 6 salidas, por lo que la huella de memoria es minima (del orden de decenas de MB incluyendo el runtime de PyTorch).
- Inferencia de la politica de vision: requiere construir el codificador de imagen con el runner de MuJoCo Playground; el checkpoint es de 5,1 MB, pero el coste real esta en el simulador y el renderizado de la camara.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para inferencia; el entrenamiento reportado uso una NVIDIA H200 unica.
- Despliegue: PyTorch puro para la politica de estado; MuJoCo Playground con `--resume_path` para la politica de vision; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. El autor reporta tiempos de entrenamiento (15 min 58 s y 2 h 34 min 4 s en H200) pero no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| anatolicvs/so101-pickcube-ppo (estado) | PPO MLP para SO-101 | No disponible (checkpoint 4,3 MB) | No aplica | 0,9965 exito en entrenamiento; 99/100 en MuJoCo CPU | Apache-2.0 | Hugging Face |
| anatolicvs/so101-pickcube-ppo (vision) | PPO CNN + MLP para SO-101 | No disponible (checkpoint 5,1 MB) | No aplica | 0,9533 exito en entrenamiento; 87/100 en MuJoCo CPU | Apache-2.0 | Hugging Face |
| Politicas de referencia de MuJoCo Playground | Varias (PPO, etc.) | No disponible | No aplica | No disponible en la informacion proporcionada | Apache-2.0 | Repositorio de MuJoCo Playground |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada; la comparativa se limita a las dos politicas del propio repositorio y al ecosistema de MuJoCo Playground.

## Limitaciones y advertencias

- Una sola semilla por politica: no se puede estimar la varianza entre ejecuciones ni la significancia de las diferencias observadas.
- Sin validacion en robot real: todas las cifras provienen de simulacion; no hay evidencia de transferencia al SO-101 fisico.
- La politica de vision degrada su exito de 0,9533 en entrenamiento a 0,87 en MuJoCo CPU, una caida de mas de ocho puntos porcentuales.
- El layout de las 24 observaciones lo define el codigo de la tarea de MuJoCo Playground; una version distinta puede cambiarlo y romper la politica de estado.
- No se registro el commit exacto de MuJoCo Playground usado; el checkout era de noviembre de 2026. En los commits `e8fd2fb` y `380e5bd` la tarea falla en el primer reset en una instalacion limpia con `AttributeError: site_xmat is not a supported field accessor for mjData/mjWarpData`.
- El formato `.pt` es un archivo pickle: cargarlo siempre con `weights_only=True` para evitar ejecucion de codigo arbitrario.
- El repositorio no incluye el modelo del robot; el SO-101 lo aporta MuJoCo Playground.
- No hay datos sobre sesgos (no aplica a un modelo linguistico), pero si un riesgo de sobreajuste a la fisica y distribucion del simulador de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la ausencia de validacion real desaconseja desplegar estas politicas en produccion sin una evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/so101-pickcube-ppo
- MuJoCo Playground (repositorio y documentacion): https://github.com/google-deepmind/mujoco_playground
- rsl-rl-lib (libreria PPO usada): https://github.com/leggedrobotics/rsl_rl
- MuJoCo Warp: https://github.com/google-deepmind/mujoco_warp
- MuJoCo: https://github.com/google-deepmind/mujoco
