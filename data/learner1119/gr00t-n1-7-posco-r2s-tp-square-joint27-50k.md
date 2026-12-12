# learner1119/gr00t-n1.7-posco-r2s-tp-square-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-tp-square-joint27-50k` es un ajuste fino de la politica robotica GR00T N1.7 (NVIDIA GR00T-N1.7-3B) publicado por el usuario `learner1119` en Hugging Face. Se trata de un modelo de una sola tarea (one-task policy) orientado al control de un brazo robotico con mano antropomorfa: el objetivo concreto es colocar una bandeja cuadrada (square saggar) sobre la bandeja derecha (right tray) usando el brazo y la mano derechos. No es un modelo de lenguaje general, sino una politica visomotora entrenada sobre datos de teleoperacion real y su replicacion en simulacion (real2sim).

El modelo parte de la arquitectura GR00T N1.7 de NVIDIA, un modelo vision-language-action (VLA) de aproximadamente 3.000 millones de parametros que combina un backbone VLM con un cabezal de acciones. En este ajuste el backbone VLM se mantiene congelado y solo se entrena el modulo de accion, con un horizonte de accion de 30 pasos, tasa de aprendizaje 1e-4 y batch 32, durante 50.000 pasos con semilla 42 sobre una unica GPU NVIDIA B200. El espacio de acciones es `joint27`: 7 articulaciones del brazo de trabajo mas 20 articulaciones de la mano, con objetivos articulares absolutos.

Su relevancia es acotada pero tecnica: sirve como ejemplo reproducible de como adaptar un VLA fundacional a una tarea industrial concreta (manipulacion en entorno POSCO) usando datos real2sim, y documenta un pipeline completo de configuracion (`gr00t_ffw_sh5_posco_task_joint27_h30_config.py` mas `modality.json`) para entrenamiento de politicas de una sola tarea. El repositorio ocupa 12,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo vision-language-action, VLM + cabezal de acciones) |
| Parametros totales | aproximadamente 3.000 millones (modelo base GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado/accion | joint27: 7 articulaciones del brazo + 20 de la mano, objetivos absolutos |
| Horizonte de accion | 30 pasos |
| Tamano del repositorio | 12,6 GB |
| Checkpoints | cada 10.000 pasos, hasta 50.000 |

## Arquitectura y entrenamiento

El modelo se basa en GR00T N1.7 de NVIDIA, un VLA que acopla un backbone vision-language con un modulo generador de acciones. En este ajuste fino el backbone VLM permanece congelado y el entrenamiento se concentra en el cabezal de accion, lo que reduce el coste computacional y preserva las representaciones visuales y linguisticas preentrenadas. La politica opera sobre observaciones de camara (camara de cabeza mas la muneca de trabajo, renderizadas en MuJoCo) y produce objetivos articulares absolutos de 27 dimensiones con un horizonte de 30 pasos.

Los datos de entrenamiento combinan episodios de teleoperacion real del 9 de diciembre de 2025 replicados en el modelo MuJoCo `posco_square_round_tray_tp_real2sim_mujoco` (real2sim) y los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`). Se reservan 10 layouts reales por tarea como conjunto de validacion. El entrenamiento usa semilla 42, 50.000 pasos, learning rate 1e-4, batch 32 y una unica GPU NVIDIA B200, con la configuracion `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y el `modality.json` ubicado en `meta/` del dataset.

## Capacidades

- Manipulacion robotica de una sola tarea: colocar una bandeja cuadrada sobre la bandeja derecha con brazo y mano derechos.
- Control articular de 27 grados de libertad (7 del brazo mas 20 de la mano) mediante objetivos absolutos.
- Prediccion de secuencias de accion con horizonte de 30 pasos.
- Percepcion visual a partir de camara de cabeza y camara de muneca (render MuJoCo).
- Aprendizaje a partir de datos real2sim (teleoperacion real replicada en simulacion).
- No dispone de capacidades de lenguaje general, tool calling, agentes ni razonamiento multi-paso mas alla de lo que aporta el VLM congelado como representacion interna.

## Casos de uso

- Manipulacion industrial de bandejas: el modelo ejecuta la colocacion de una bandeja cuadrada sobre una bandeja de destino con el brazo derecho, adecuado para tareas repetitivas de pick-and-place en linea de produccion.
- Validacion de pipelines real2sim: sirve para comprobar que una politica entrenada en simulacion (MuJoCo) transfiere a configuracion real, gracias a que los datos de entrenamiento provienen de teleoperacion real replicada.
- Prototipado de politicas de una sola tarea con GR00T N1.7: el repositorio documenta la configuracion exacta (`gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json`), lo que permite reutilizarla como plantilla para nuevas tareas.
- Control de mano antropomorfa de 20 articulaciones: util para estudiar el control fino de dedos en tareas de agarre y colocacion.
- Benchmark interno de ajuste fino de VLAs: al fijar semilla, pasos y hardware (B200), permite reproducir experimentos y comparar variantes de configuracion.
- Investigacion en robotica con horizonte de accion corto: el horizonte de 30 pasos facilita analizar el compromiso entre reactividad y planificacion en tareas de contacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base es GR00T-N1.7-3B, por lo que la inferencia en precision completa requiere del orden de 6 a 12 GB de VRAM solo para pesos, mas memoria para activaciones y observaciones visuales; la cifra exacta no esta disponible.
- Entrenamiento documentado en una unica NVIDIA B200; no se indica si cabe en GPU de consumo para entrenamiento.
- Para inferencia es probable que quepa en GPU de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) en cuantizacion, aunque el autor no publica requisitos ni cuantizaciones.
- Opciones de despliegue: no disponibles en la informacion proporcionada; al ser un VLA de robotica, el despliegue tipico seria mediante el stack de GR00T/Isaac de NVIDIA, no mediante vLLM o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-tp-square-joint27-50k | aprox. 3.000 M (base) | no disponible | Colocacion de bandeja cuadrada (una tarea) | no disponible | Hugging Face |
| GR00T-N1.7-3B (NVIDIA) | aprox. 3.000 M | no disponible | VLA fundacional multi-tarea | no disponible en esta ficha | Hugging Face (nvidia/GR00T-N1.7-3B) |
| Otras politicas de una tarea basadas en GR00T | variable | no disponible | Tareas especificas | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulacion distintas de la colocacion de la bandeja cuadrada.
- Entrenado sobre datos real2sim y layouts concretos; puede fallar ante variaciones de iluminacion, posicion de camara o geometria no vistas.
- Riesgo de sobreajuste a los 10 layouts reservados y a la configuracion MuJoCo especifica.
- Licencia no especificada: no se puede confirmar el uso comercial; debe verificarse con el autor y con la licencia del modelo base GR00T N1.7 de NVIDIA.
- Sin informacion sobre sesgos, idiomas ni evaluacion de robustez.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.
- El backbone VLM esta congelado, por lo que las capacidades linguisticas y de razonamiento quedan limitadas a las del modelo base y no se ajustan a la tarea.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-tp-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
