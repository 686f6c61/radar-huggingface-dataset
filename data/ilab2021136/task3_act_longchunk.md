# ilab2021136/task3_act_longchunk

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion que predice fragmentos cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulacion en tareas de manipulacion robotica. Este repositorio concreto, `ilab2021136/task3_act_longchunk`, es una politica entrenada con LeRobot sobre el dataset `pick-cube_20261209_154111` para la tarea "Move all cubes from the basket to the paper" con un robot `so_follower` y dos camaras (vista superior y muneca).

El modelo cuenta con 61.835.398 parametros (unos 61,8 millones) y se distribuye en formato safetensors dentro de un repositorio de 0,2 GB. Es una politica de robotica, no un modelo de lenguaje: consume el estado del robot (vector de 6 dimensiones) y dos imagenes RGB de 480x640, y produce un vector de accion de 6 dimensiones.

Su relevancia es la de un artefacto reproducible de investigacion: entrenado con 150.000 pasos, batch 16, optimizador AdamW y learning rate 2e-05, sobre 50 episodios y 54.682 frames a 30 FPS. No dispone de resultados de evaluacion publicados ni de descargas, por lo que debe considerarse una politica experimental de un unico autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), aprendizaje por imitacion |
| Parametros totales | 61.835.398 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observacion definida por la configuracion de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se pasa como cadena de texto en la CLI) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` |
| Camaras | `top`, `wrist` (3x480x640 cada una) |
| Entrada de estado | `observation.state` (6,) |
| Salida de accion | `action` (6,) |
| Dataset de entrenamiento | `ilab2021136/pick-cube_20261209_154111` |
| Episodios / frames | 50 episodios / 54.682 frames a 30 FPS |
| Pasos de entrenamiento | 150.000 |
| Batch size | 16 |
| Optimizador / LR | AdamW / 2e-05 |
| Version de LeRobot | 0.6.0 |

## Arquitectura y entrenamiento

ACT es un transformer disenado para imitacion en robotica que predice un chunk de acciones futuras en cada paso de inferencia, en lugar de una sola accion. Esto mitiga el problema de compounding error tipico de las politicas paso a paso y permite movimientos mas suaves y coherentes. La politica combina un codificador visual (las dos camaras `top` y `wrist` a 480x640) con el estado propioceptivo del robot (vector de 6) y un decodificador de acciones que emite vectores de 6 dimensiones. El nombre del repositorio, `longchunk`, sugiere el uso de chunks de accion mas largos de lo habitual, aunque la model card no detalla el tamano exacto del chunk.

El entrenamiento se realizo con LeRobot 0.6.0 durante 150.000 pasos con batch 16, AdamW y learning rate 2e-05, semilla 1000, sobre 50 episodios teleoperados (54.682 frames a 30 FPS) de la tarea "Move all cubes from the basket to the paper". No se documenta el uso de RLHF, DPO ni tecnicas de refuerzo: es aprendizaje por imitacion supervisado puro. Tampoco se especifican aumentos de datos, composicion exacta del dataset ni innovaciones adicionales mas alla del chunking de acciones.

## Capacidades

- Manipulacion robotica por imitacion: mueve cubos de una cesta a un papel con un robot `so_follower`.
- Percepcion visual multimodal: procesa simultaneamente dos flujos de imagen (`top` y `wrist`) de 480x640.
- Fusion de vision y propiocepcion: combina imagenes con el estado articular de 6 dimensiones.
- Prediccion de chunks de acciones: emite secuencias cortas de acciones de 6 dimensiones para suavizar el control.
- Ejecucion en tiempo real: inferencia a 30 FPS segun la frecuencia del dataset de entrenamiento.
- Integracion con el ecosistema LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingues: es una politica de control, no un modelo generativo de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera de la tarea entrenada.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: la politica ejecuta la tarea de trasladar cubos de una cesta a un papel sobre un robot `so_follower`, adecuada para prototipos de manipulacion con camaras cenital y de muneca.
- Reproduccion de experimentos de imitation learning: sirve como referencia reproducible de ACT entrenada con LeRobot 0.6.0, con hiperparametros y dataset publicos.
- Base para fine-tuning en tareas similares: al estar en Apache 2.0 y en safetensors, puede reentrenarse con `lerobot-train` sobre nuevos datasets de pick-and-place.
- Evaluacion de pipelines de robotica en simulacion o laboratorio: util para medir latencia y robustez de una politica ACT con dos camaras a 30 FPS.
- Docencia y formacion en robotica: ejemplo completo del flujo grabar datos, entrenar y desplegar con `lerobot-rollout`.
- Benchmark interno de hardware: permite medir throughput de inferencia de una politica de 61,8 M de parametros en GPUs consumer o de datacenter.
- Pruebas de robustez visual: al depender de dos camaras, sirve para estudiar sensibilidad a cambios de iluminacion, posicion de objetos o distracciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia con la nota "No evaluation results have been provided for this policy yet", por lo que no existen tasas de exito, MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 61,8 M de parametros en FP32 los pesos ocupan aproximadamente 0,25 GB, y en FP16 unos 0,12 GB, a lo que hay que sumar el coste de los dos codificadores visuales y las activaciones.
- GPU recomendadas: cualquier GPU con CUDA compatible con PyTorch y LeRobot; una RTX 4090, A100 o H100 son sobredimensionadas para este tamano, pero validas.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna con al menos 4-8 GB de VRAM, aunque el dato exacto no esta documentado.
- Opciones de despliegue: `lerobot-rollout` con `--policy.path=ilab2021136/task3_act_longchunk`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a politicas de robotica.
- Latencia y throughput estimados: no disponibles; la unica referencia es la frecuencia de 30 FPS del dataset de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ilab2021136/task3_act_longchunk` (este) | 61,8 M | estado (6,) + 2 imagenes 480x640 | Pick-and-place con `so_follower` | Apache 2.0 | Hugging Face, 0 descargas |
| ACT original (paper 2304.13705) | no disponible | no disponible | Imitacion robotica general | no disponible | Paper y codigo de referencia |
| Otras politicas LeRobot ACT | variable | variable | Tareas diversas | habitualmente Apache 2.0 | Hub de Hugging Face |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin evaluacion publicada: no hay tasas de exito ni pruebas en robot real, por lo que se desconoce su fiabilidad.
- Especifica de una tarea y un robot: entrenada solo para "Move all cubes from the basket to the paper" con `so_follower` y camaras `top` y `wrist`; no generaliza a otras tareas, robots ni configuraciones de camara.
- Dependencia del dataset: 50 episodios y 54.682 frames son un volumen limitado, lo que aumenta el riesgo de sobreajuste y de baja robustez ante cambios de iluminacion, posicion de objetos o distracciones.
- Riesgo de alucinacion en el sentido de acciones erroneas: al ser una politica de imitacion, puede producir trayectorias incorrectas o inseguras fuera de la distribucion de entrenamiento.
- Sin soporte multilingue ni de texto: la cadena de tarea solo se usa como condicionamiento; no hay comprension del lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar el cumplimiento en produccion.
- Cero descargas y cero likes: artefacto experimental sin validacion por la comunidad.
- Requiere hardware fisico y calibracion: el despliegue exige un robot `so_follower`, puertos y camaras correctamente configurados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilab2021136/task3_act_longchunk
- Dataset de entrenamiento: https://huggingface.co/datasets/ilab2021136/pick-cube_20261209_154111
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ilab2021136/pick-cube_20261209_154111
