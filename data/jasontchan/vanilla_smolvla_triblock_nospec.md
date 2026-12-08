# jasontchan/vanilla_smolvla_triblock_nospec

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para control roboticos de bajo coste computacional y desplegable en hardware de consumo. Este repositorio concreto, `jasontchan/vanilla_smolvla_triblock_nospec`, es un fine-tuning del modelo base `lerobot/smolvla_base` realizado por el usuario jasontchan sobre un dataset propio de 108 episodios (69.060 frames a 30 FPS) para la tarea concreta de recoger cubos y colocarlos en una caja.

El modelo sigue la arquitectura VLA de SmolVLA, que combina un backbone de vision-lenguaje con un experto de accion, y en este caso consume tres camaras de 256x256 píxeles junto con el estado del robot de 6 dimensiones para producir acciones de 6 dimensiones. Con 450 millones de parametros y un repo de 0,9 GB, esta pensado para ejecutarse en GPUs de consumo y en robots tipo `so_follower` (SO-100/SO-101 de bajo coste).

La relevancia de esta ficha es doble: por un lado documenta el modelo base SmolVLA (paper arXiv 2506.01844), y por otro ilustra el flujo tipico de fine-tuning de politicas de imitacion con LeRobot sobre un dataset de demostraciones teleoperadas. El sufijo `nospec` indica que esta variante no emplea decodificacion especulativa en la generacion de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA, transformer multimodal con experto de accion |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de politica robotica, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Entrada | `observation.state` (6,), 3 imagenes (3, 256, 256) |
| Salida | `action` (6,) |
| Tipo de robot | `so_follower` (SO-100/SO-101) |
| Camaras | `gripper`, `front` (3 vistas de 256x256) |
| Libreria | lerobot 0.6.2 |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que acopla un codificador de vision-lenguaje (VLM) preentrenado con un modulo de generacion de acciones (flow matching / action expert) para producir comandos motores continuos a partir de observaciones visuales y del estado del robot. El modelo base `lerobot/smolvla_base` se preentrena sobre grandes volumenes de datos roboticos y de video, y luego se especializa mediante fine-tuning supervisado sobre un dataset de demostraciones de la tarea objetivo.

Este fine-tuning concreto se entreno durante 20.000 pasos con batch size 64, optimizador AdamW, learning rate 1e-4 y semilla 1000, sobre el dataset `jasontchan/lttt-triblock-pp_20261207_173144` (108 episodios, 69.060 frames, 30 FPS, tarea "Pickup the cubes and place them in the box"). El entrenamiento se realizo con LeRobot 0.6.2. No se documenta en la model card el uso de RLHF/DPO ni tecnicas adicionales de alineacion; el proceso es imitacion pura supervisada. El sufijo `nospec` sugiere que no se emplea decodificacion especulativa en la inferencia de acciones.

## Capacidades

- Control roboticos de manipulacion: genera acciones de 6 dimensiones (tipicamente posicion y orientacion de efector final mas pinza) a partir de observaciones.
- Percepcion visual multi-camara: procesa tres vistas RGB de 256x256 (gripper y front, entre otras).
- Fusion de estado propioceptivo: integra el estado del robot de 6 dimensiones junto con las imagenes.
- Ejecucion de tareas de pick-and-place: especializado en la tarea "Pickup the cubes and place them in the box".
- Politica de imitacion end-to-end: no requiere planificacion simbolica ni mapa del entorno.
- Despliegue en hardware de consumo: disenado para GPUs consumer y robots SO-100/SO-101.
- Integracion con LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, agentes multi-paso, razonamiento textual ni capacidades multilingues: es una politica robotica, no un LLM conversacional.

## Casos de uso

- Manipulacion pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger cubos y depositarlos en una caja sobre un robot SO-100/SO-101, usando las tres camaras para localizar objetos y la pinza. Adecuado porque fue fine-tuneado especificamente sobre esa tarea con 108 episodios.
- Prototipado rapido de politicas de imitacion: sirve como punto de partida para equipos que quieran validar el flujo LeRobot (grabacion, entrenamiento, rollout) antes de escalar a tareas mas complejas.
- Investigacion en VLA de bajo coste: al tener 450 M de parametros y 0,9 GB, permite iterar experimentos en una sola GPU consumer, comparando variantes (con/sin decodificacion especulativa) sobre la misma base.
- Benchmark de generalizacion visual: util para medir como se comporta una politica entrenada con pocos episodios ante cambios de iluminacion, posiciones de objetos o distractores.
- Educacion y docencia en robotica: la simplicidad del pipeline (`lerobot-rollout` con un comando) lo hace idoneo para cursos practicos de aprendizaje por imitacion.
- Base para fine-tuning en tareas de ensamblaje: el modelo puede reentrenarse sobre nuevos datasets de demostraciones para tareas de encaje o apilado, reutilizando el backbone preentrenado.
- Evaluacion de robustez en produccion: permite medir tasas de exito reales en bucle cerrado antes de desplegar politicas mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de exito en robot real ni de metricas de simulacion para este fine-tuning concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2-4 GB en precision completa (fp32/fp16) para 450 M de parametros, mas el coste de procesar tres imagenes de 256x256; no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060/4060 o superior) deberia ser suficiente; para entrenamiento se recomienda RTX 4090, A100 o H100 por el batch size 64.
- Cabe en GPU consumer: si, el diseno de SmolVLA apunta explicitamente a hardware de consumo.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a una politica robotica).
- Latencia y throughput: no disponibles; dependen del robot, de la GPU y de la frecuencia de control (el dataset se grabo a 30 FPS, lo que sugiere un bucle de control en ese orden).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jasontchan/vanilla_smolvla_triblock_nospec | 450 M | VLA (fine-tune) | no aplica | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | VLA (base) | no aplica | apache-2.0 | Hugging Face |
| OpenVLA | no disponible en la informacion | VLA | no aplica | no disponible | Hugging Face |
| pi0 (Physical Intelligence) | no disponible en la informacion | VLA | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo solo se ha entrenado para la tarea "Pickup the cubes and place them in the box"; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluacion publicada: no hay tasas de exito en robot real, por lo que se desconoce su robustez fuera del dataset de entrenamiento.
- Dataset pequeno: 108 episodios y 69.060 frames son un volumen limitado, lo que incrementa el riesgo de sobreajuste a posiciones, iluminacion y configuracion concretas del montaje.
- Dependencia de la configuracion de camaras: los nombres e indices de camara deben coincidir con las claves de observacion del entrenamiento (`gripper`, `front`), lo que limita la portabilidad entre montajes.
- Riesgo de fallo silencioso: al ser una politica de imitacion sin mecanismos explicitos de seguridad, puede ejecutar acciones incorrectas ante objetos fuera de distribucion; se recomienda supervision humana y limites de par.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base `lerobot/smolvla_base`.
- Sin soporte conversacional ni multilingue: no es un LLM; no debe usarse para generacion de texto, razonamiento o tool calling.
- Sin datos de sesgo: no se documentan sesgos conocidos, pero al entrenarse sobre un unico entorno fisico puede heredar sesgos de ese montaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasontchan/vanilla_smolvla_triblock_nospec
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/jasontchan/lttt-triblock-pp_20261207_173144
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guia LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=jasontchan/lttt-triblock-pp_20261207_173144
