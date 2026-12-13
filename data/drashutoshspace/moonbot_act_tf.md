# drashutoshspace/moonbot_act_tf

## Resumen

moonbot_act_tf es una política de robótica basada en ACT (Action Chunking with Transformers) entrenada desde cero para la tarea de apilado de bloques con un brazo MoonBot de 7 grados de libertad. Lo desarrolla el usuario drashutoshspace dentro de un estudio comparativo de seis políticas (pi0, SmolVLA y ACT, con y sin señal de fuerza/par) sobre el mismo conjunto de episodios, y se publica como referencia reproducible en LeRobot 0.6.1.

El modelo resuelve el problema de control visuomotor de manipulación fina: recibe tres cámaras RGB, el estado articular, la pose del efector final y seis dimensiones de fuerza/par, y emite acciones de 8 dimensiones (7 posiciones articulares más pinza). Su relevancia radica en que sirve como línea base sin lenguaje dentro de una comparativa controlada, y en que incorpora la señal de fuerza/par en la entrada, un dato poco habitual en políticas ACT estándar.

Con 52 millones de parámetros, un horizonte de acción de 100 pasos y entrenamiento sobre 296 episodios (519.684 fotogramas a 30 Hz), es un modelo pequeño y ligero pensado para despliegue en el propio robot, no para inferencia en la nube. La licencia Apache 2.0 facilita su reutilización y adaptación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone ResNet-18 |
| Parámetros totales | 52 M (todos entrenables) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; horizonte de acción de 100 pasos (se ejecutan los 100) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el modelo no recibe instrucciones en lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer que predice trozos de acción (*action chunks*) a partir de observaciones visuales y propioceptivas. En esta variante el backbone es una ResNet-18 inicializada con pesos ImageNet y entrenada de nuevo; la entrada de estado tiene 21 dimensiones (8 de `joint_read`: 7 articulaciones más pinza; 7 de `tip_pos`: pose del efector final; 6 de `F_ee`: fuerza/par) y se combinan tres cámaras RGB (frontal, en el efector y lateral). La salida es un vector de acción de 8 dimensiones. El modelo no recibe instrucción en lenguaje, por lo que actúa como línea base sin condicionamiento lingüístico.

El entrenamiento se hizo desde cero con AdamW (lr 1e-5, betas 0,9/0,999, weight decay 1e-4, recorte de gradiente 10), schedule de tasa constante, batch de 16 y 20.000 pasos (aproximadamente 0,62 épocas) sobre el dataset `gdiazsrl/three_blocks_stack_sep22` (296 episodios, 519.684 fotogramas a 30 Hz, 9 instrucciones de lenguaje que el modelo no usa). Se ejecutó en una NVIDIA RTX PRO 6000 Blackwell de 96 GB durante 1,3 horas con semilla 1000 y sin split de validación. La pérdida final de entrenamiento fue 0,086, definida según el objetivo propio de la política y no comparable entre algoritmos.

## Capacidades

- Generación de acciones de manipulación para apilado de bloques con brazo de 7 grados de libertad y pinza.
- Fusión multimodal de tres cámaras RGB con estado propioceptivo (articulaciones, pose del efector) y fuerza/par.
- Predicción de trozos de acción de 100 pasos ejecutados completos, lo que reduce la frecuencia de replanificación.
- Condicionamiento por fuerza/par: la variante con `F_ee` permite reaccionar a contactos y esfuerzos durante el apilado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni planificación simbólica; es una política reactiva de imitación.
- No tiene capacidades multilingües ni comprensión de instrucciones en lenguaje.
- No dispone de modo de pensamiento, visión general, audio ni generación de texto.

## Casos de uso

- Apilado de bloques en laboratorio: el modelo ejecuta la tarea para la que fue entrenado sobre el brazo MoonBot, con las tres cámaras y la señal de fuerza/par como entrada, lo que permite validar el pipeline completo de LeRobot en un montaje real.
- Línea base en estudios comparativos de políticas: al carecer de entrada de lenguaje, sirve para aislar el efecto de la señal de fuerza/par frente a pi0 y SmolVLA en el mismo dataset y presupuesto de entrenamiento (20.000 pasos, batch 16, semilla 1000).
- Investigación sobre fusión de fuerza/par en imitación visuomotora: la comparación con `moonbot_act_no_tf` permite medir cuánto aportan las 6 dimensiones de `F_ee` en tareas de contacto como el apilado.
- Prototipado de despliegue en robot de borde: con 52 M de parámetros y pesos safetensors, es viable ejecutarlo en el ordenador del propio robot sin depender de GPU de centro de datos.
- Reentrenamiento para tareas de ensamblaje con contacto: la arquitectura admite sustituir el dataset por episodios propios que incluyan fuerza/par, útil en inserción de piezas o atornillado.
- Docencia y reproducción de experimentos: los checkpoints intermedios (5.000, 10.000, 15.000 y 20.000 pasos), las curvas de W&B y el contrato `rosetta_contract.yaml` permiten reproducir el entrenamiento y estudiar la evolución de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida final de entrenamiento (0,086), que el propio autor advierte que no es comparable entre algoritmos, y enlaza las curvas de W&B del run `uw4alfzk`. No hay tasas de éxito ni métricas de evaluación en robot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 52 M de parámetros en fp32 el peso ronda los 208 MB, por lo que la huella es pequeña y el cuello de botella es el backbone ResNet-18 y las tres cámaras.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se hizo en una RTX PRO 6000 Blackwell de 96 GB, pero esa capacidad no es necesaria para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con varios GB de VRAM (por ejemplo, RTX 3060 en adelante); no se especifica el mínimo exacto.
- Opciones de despliegue: LeRobot 0.6.1 siguiendo `DEPLOY.md` del checkpoint y usando el `rosetta_contract.yaml` de esa misma carpeta. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.
- Advertencia de despliegue: el modelo no es apto para uso offline en la primera carga, porque ACT descarga los pesos ImageNet de ResNet-18 vía torchvision (luego se sobrescriben con los entrenados). Hay que dar internet al robot una vez, precargar `TORCH_HOME` o poner `pretrained_backbone_weights` a `null` en `config.json`.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada de lenguaje | Fuerza/par | Contexto/horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| moonbot_act_tf | 52 M | no | sí (6 dims) | chunk de 100 acciones | Apache 2.0 | Hugging Face |
| moonbot_act_no_tf | 52 M | no | no | chunk de 100 acciones | Apache 2.0 | Hugging Face |
| moonbot_smolvla_tf | no disponible | sí | sí | no disponible | no disponible | Hugging Face |
| moonbot_pi0_three_blocks_stack | no disponible | sí | sí | no disponible | no disponible | Hugging Face |

Los cuatro modelos forman parte del mismo estudio comparativo, con idéntico dataset, batch 16, 20.000 pasos y semilla 1000. No se dispone de métricas de rendimiento comparadas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo para apilado de tres bloques con el brazo MoonBot; no generaliza a otras tareas, objetos ni morfologías sin reentrenamiento.
- No acepta instrucciones en lenguaje, por lo que no puede cambiar de tarea por prompt.
- Entrenamiento de solo 0,62 épocas, sin split de validación y con una única semilla; el riesgo de sobreajuste o de resultados poco estables no está caracterizado.
- La pérdida de 0,086 no es comparable con la de pi0 o SmolVLA y no indica calidad de la política en ejecución.
- No hay evaluación en robot publicada, así que se desconoce la tasa de éxito real.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de acciones fuera de distribución ante observaciones no vistas.
- Sesgos conocidos: no documentados; al entrenar con un único montaje y dataset, hereda sus sesgos de iluminación, posiciones y objetos.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de pesos ImageNet de torchvision en la primera carga debe resolverse para entornos sin red.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drashutoshspace/moonbot_act_tf
- Contraparte sin fuerza/par: https://huggingface.co/drashutoshspace/moonbot_act_no_tf
- Dataset: https://huggingface.co/datasets/gdiazsrl/three_blocks_stack_sep22
- Run de W&B de este modelo: https://wandb.ai/drmishra-space/lerobot/runs/uw4alfzk
- Run de W&B de ACT sin fuerza/par: https://wandb.ai/drmishra-space/lerobot/runs/a7hpuoto
- pi0 con fuerza/par: https://huggingface.co/drashutoshspace/moonbot_pi0_three_blocks_stack
- pi0 sin fuerza/par: https://huggingface.co/drashutoshspace/moonbot_pi0_no_tf
- SmolVLA con fuerza/par: https://huggingface.co/drashutoshspace/moonbot_smolvla_tf
- SmolVLA sin fuerza/par: https://huggingface.co/drashutoshspace/moonbot_smolvla_no_tf
