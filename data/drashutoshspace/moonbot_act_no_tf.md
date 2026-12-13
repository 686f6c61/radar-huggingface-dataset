# drashutoshspace/moonbot_act_no_tf

## Resumen

moonbot_act_no_tf es una politica de control robotico basada en ACT (Action Chunking with Transformers) entrenada desde cero por el usuario drashutoshspace para una tarea de apilado de bloques (three blocks stack) con un brazo MoonBot de 7 grados de libertad. El modelo forma parte de un estudio comparativo de seis politicas (pi0, SmolVLA y ACT, cada una con y sin senal de fuerza/par) que comparten episodios, frames y semilla, lo que permite aislar el efecto de la informacion de fuerza/par en el rendimiento del apilado. Esta variante concreta es la version sin fuerza/par, es decir, recibe unicamente estado de articulaciones y pose del efector final junto con tres camaras RGB.

A diferencia de los modelos de lenguaje, ACT no procesa instrucciones en lenguaje natural: es una politica visuomotora que mapea observaciones (imagenes y estado propioceptivo) a una secuencia de acciones de 8 dimensiones. El modelo tiene 52 millones de parametros, todos entrenables, y utiliza un backbone ResNet-18 preentrenado en ImageNet como extractor visual. Su relevancia es la de servir como linea base sin lenguaje ni fuerza/par dentro de un benchmark reproducible de manipulacion robotica, con curvas de entrenamiento y checkpoints publicos.

El repositorio ocupa 1,2 GB e incluye cuatro checkpoints (5.000, 10.000, 15.000 y 20.000 pasos) con pesos, configuracion, preprocesadores y un contrato de despliegue (rosetta_contract.yaml). El entrenamiento se realizo con LeRobot 0.6.1 durante 1,4 horas en una NVIDIA RTX PRO 6000 Blackwell de 96 GB, con un batch de 16 y 20.000 pasos, lo que equivale a aproximadamente 0,62 epocas sobre el dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone ResNet-18 |
| Parametros totales | 52 millones (todos entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica visuomotora, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa lenguaje; el autor indica explicitamente que ACT no toma instruccion de lenguaje como entrada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

ACT es una politica de imitacion basada en transformer que predice un chunk de acciones futuras en lugar de una unica accion, lo que reduce el error de compounding en tareas de manipulacion. En esta implementacion el backbone visual es una ResNet-18 inicializada con pesos de ImageNet y entrenada desde cero en la cabeza de politica. La entrada combina tres camaras RGB (frontal, efector final y derecha) con un vector de estado de 15 dimensiones: 8 correspondientes a joint_read (7 articulaciones mas pinza) y 7 a tip_pos (pose del efector final). No se incluye la senal F_ee de fuerza/par, que es precisamente la variable ablacionada respecto al modelo gemelo moonbot_act_tf. La salida es un vector de accion de 8 dimensiones (7 posiciones de articulacion mas pinza) con un chunk de 100 acciones, todas ellas ejecutadas.

El entrenamiento se realizo sobre el dataset gdiazsrl/lerobot_sep23_no_tf (296 episodios, 519.684 frames a 30 Hz, 9 instrucciones de lenguaje aunque no se usan como entrada) con optimizador AdamW (lr 1e-5, betas 0.9/0.999, weight decay 1e-4, grad clip 10), schedule de learning rate constante, batch de 16 y 20.000 pasos con semilla 1000. La perdida final de entrenamiento fue 0,085, un valor propio de la funcion objetivo de ACT y no comparable con la de otros algoritmos. No se uso split de validacion. El entrenamiento se completo en 1,4 horas en una RTX PRO 6000 Blackwell compartida con otra ejecucion.

## Capacidades

- Control visuomotor de un brazo robotico de 7 grados de libertad con pinza para la tarea de apilado de tres bloques.
- Prediccion de chunks de 100 acciones a partir de tres vistas RGB y estado propioceptivo de 15 dimensiones.
- Ejecucion de politicas de imitacion entrenadas por comportamiento clonado (sin refuerzo ni RLHF).
- Operacion sin senal de fuerza/par, lo que simplifica el hardware sensorial necesario en el robot.
- No soporta tool calling ni function calling: no es un modelo de lenguaje.
- No soporta razonamiento multi-paso simbolico ni agentes conversacionales.
- No tiene capacidades multilingues ni procesamiento de instrucciones en lenguaje natural.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Linea base de investigacion en manipulacion: sirve como referencia sin fuerza/par para comparar el impacto de anadir sensado de par en tareas de apilado, usando el mismo dataset, semilla y numero de pasos que las otras cinco politicas del estudio.
- Apilado de bloques en laboratorio: el modelo ejecuta directamente la tarea three blocks stack sobre el brazo MoonBot, con chunks de 100 acciones que reducen la frecuencia de inferencia necesaria.
- Prototipado rapido de politicas de imitacion: al entrenar en 1,4 horas en una sola GPU y con 52 M de parametros, permite iterar sobre variantes de estado, camaras o hiperparametros con coste bajo.
- Despliegue en robotica de bajo coste sensorial: al prescindir de sensor de fuerza/par, es adecuado para plataformas que solo disponen de camaras y encoders de articulacion.
- Evaluacion de robustez visuomotora: las tres camaras (frontal, efector y derecha) permiten estudiar la contribucion de cada vista a la tarea mediante ablaciones sobre el mismo checkpoint.
- Reproduccion de experimentos: los cuatro checkpoints intermedios y las curvas de W&B permiten analizar la evolucion del aprendizaje y reanudar entrenamientos desde checkpoint-020000 con el estado del optimizador.
- Docencia y formacion en LeRobot: el repositorio incluye config, preprocesadores y DEPLOY.md, lo que lo convierte en un ejemplo completo de pipeline de entrenamiento y despliegue de ACT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la perdida final de entrenamiento (0,085), que el propio autor advierte que no es comparable entre algoritmos. No se proporcionan tasas de exito de la tarea de apilado ni metricas de evaluacion en robot real o simulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 52 M de parametros en precision completa el peso de los pesos ronda los 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna.
- GPU de entrenamiento utilizada: 1x NVIDIA RTX PRO 6000 Blackwell (96 GB), compartida con otra ejecucion.
- GPU recomendadas para entrenamiento: cualquier GPU con al menos 16-24 GB de VRAM deberia ser suficiente para batch 16 con tres camaras, aunque no se documenta el consumo real de memoria.
- Cabe en GPU consumer: si, el tamano del modelo (52 M de parametros) es compatible con GPUs de gama media; no se especifican modelos concretos probados.
- Opciones de despliegue: LeRobot 0.6.1 siguiendo el DEPLOY.md incluido en cada checkpoint y el rosetta_contract.yaml de la carpeta correspondiente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica robotica.
- Latencia y throughput: no disponibles.
- Advertencia de despliegue: en la primera carga, ACT descarga los pesos de ResNet-18 de ImageNet via torchvision (aunque luego se sobrescriben). Es necesario dar internet al robot una vez, prellenar TORCH_HOME o poner pretrained_backbone_weights a null en config.json.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada de lenguaje | Fuerza/par | Licencia | Repositorio |
|---|---|---|---|---|---|
| moonbot_act_no_tf | 52 M | no | no | Apache 2.0 | drashutoshspace/moonbot_act_no_tf |
| moonbot_act_tf | no disponible (misma configuracion ACT) | no | si | Apache 2.0 | drashutoshspace/moonbot_act_tf |
| moonbot_smolvla_no_tf | no disponible | si (SmolVLA) | no | no disponible | drashutoshspace/moonbot_smolvla_no_tf |
| moonbot_pi0_no_tf | no disponible | si (pi0) | no | no disponible | drashutoshspace/moonbot_pi0_no_tf |

Los seis modelos del estudio comparten batch 16, 20.000 pasos, semilla 1000 y ausencia de split de validacion, aunque cada uno usa su propio preset de LeRobot. No se publican metricas comparativas de rendimiento entre ellos en la informacion disponible, por lo que la comparacion se limita a configuracion y disponibilidad.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para la tarea de apilado de tres bloques con el brazo MoonBot; no generaliza a otras tareas, objetos o morfologias sin reentrenamiento.
- No procesa instrucciones en lenguaje: es una linea base sin lenguaje, por lo que no puede seleccionar entre las 9 instrucciones del dataset.
- Entrenado solo 0,62 epocas (20.000 pasos), lo que puede implicar infraentrenamiento; el autor no reporta evaluacion de exito en robot real.
- No se uso split de validacion, por lo que no hay estimacion de generalizacion fuera de la distribucion de entrenamiento.
- La perdida de entrenamiento (0,085) no es comparable con la de otros algoritmos (pi0, SmolVLA) y no debe usarse para ranking.
- Riesgo de sobreajuste a las condiciones visuales del dataset (iluminacion, posiciones de camara y fondo concretos).
- No se documentan sesgos especificos, pero al ser una politica de imitacion hereda los sesgos y limitaciones de las demostraciones humanas del dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de pesos de ResNet-18 de ImageNet descargados via torchvision, cuyos terminos deben verificarse por separado.
- Requiere conexion a internet en la primera carga o configuracion manual de TORCH_HOME / pretrained_backbone_weights para despliegue offline.
- No hay datos publicados de latencia, throughput ni robustez ante perturbaciones, lo que limita la planificacion de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drashutoshspace/moonbot_act_no_tf
- Modelo gemelo con fuerza/par: https://huggingface.co/drashutoshspace/moonbot_act_tf
- Dataset de entrenamiento: https://huggingface.co/datasets/gdiazsrl/lerobot_sep23_no_tf
- Curvas de entrenamiento (W&B): https://wandb.ai/drmishra-space/lerobot/runs/a7hpuoto
- Contraparte pi0 con fuerza/par: https://huggingface.co/drashutoshspace/moonbot_pi0_three_blocks_stack
- Contraparte pi0 sin fuerza/par: https://huggingface.co/drashutoshspace/moonbot_pi0_no_tf
- Contraparte SmolVLA con fuerza/par: https://huggingface.co/drashutoshspace/moonbot_smolvla_tf
- Contraparte SmolVLA sin fuerza/par: https://huggingface.co/drashutoshspace/moonbot_smolvla_no_tf
- Run W&B de pi0 con fuerza/par: https://wandb.ai/drmishra-space/lerobot/runs/bkbszs91
- Run W&B de pi0 sin fuerza/par: https://wandb.ai/drmishra-space/lerobot/runs/ahb0i6l9
- Run W&B de SmolVLA con fuerza/par: https://wandb.ai/drmishra-space/lerobot/runs/rn1je6y9
- Run W&B de SmolVLA sin fuerza/par: https://wandb.ai/drmishra-space/lerobot/runs/9i3olvax
- Run W&B de ACT con fuerza/par: https://wandb.ai/drmishra-space/lerobot/runs/uw4alfzk
