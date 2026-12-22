# lucazanett/pi05_plug_insertion_adaptive_01_no_tactile_no_force_swap20

## Resumen

`lucazanett/pi05_plug_insertion_adaptive_01_no_tactile_no_force_swap20` es un ajuste fino (fine-tune) de π₀.₅ (Pi05), el modelo Vision-Language-Action (VLA) de Physical Intelligence, adaptado a LeRobot y entrenado para una tarea robotica concreta: coger un cargador e insertarlo en la toma central. El autor del repositorio es `lucazanett`, y el modelo parte de `lerobot/pi05_base`.

El modelo consume observaciones multimodales (tres imagenes RGB de 224x224 y un vector de estado de 32 dimensiones) y produce un vector de accion de 11 dimensiones, lo que lo situa en el ambito de la imitacion robotica (imitation learning) y el control continuo de un brazo `hrii_panda` con camaras `behind_rgb` y `wrist_rgb`. El nombre del repositorio indica que se trata de una variante sin entrada tactil ni de fuerza (`no_tactile_no_force`) y con un intercambio o permutacion de datos (`swap20`), aunque la model card no detalla en que consiste ese ultimo termino.

Es relevante ahora porque π₀.₅ se presenta como una evolucion de π₀ orientada a la generalizacion en entornos abiertos, y este repositorio muestra el flujo completo de LeRobot para llevar ese modelo base a una tarea industrial de insercion de conectores, un caso clasico de manipulacion de precision. El modelo tiene 4.143.404.816 parametros segun los metadatos del Hub y un tamano de repositorio de 9,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π₀.₅, implementacion de LeRobot adaptada del repositorio OpenPI de Physical Intelligence |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Biblioteca | lerobot |
| Tipo de robot | hrii_panda |
| Camaras | behind_rgb, wrist_rgb |
| Entradas | observation.images.base_0_rgb (3, 224, 224); observation.images.left_wrist_0_rgb (3, 224, 224); observation.images.right_wrist_0_rgb (3, 224, 224); observation.state (32,) |
| Salidas | action (11,) |
| Tamano del repositorio | 9,4 GB |
| Dataset de entrenamiento | lucazanett/plug_insertion_adaptive_01_clean (100 episodios, 72.428 frames, 50 FPS) |
| Tarea | "Pick up the charger and insert it in the middle socket." |

## Arquitectura y entrenamiento

El modelo es un VLA basado en π₀.₅, la version evolucionada de π₀ de Physical Intelligence disenada para generalizar a entornos y situaciones no vistas durante el entrenamiento. La implementacion utilizada es la de LeRobot, adaptada del repositorio open source OpenPI. La model card no detalla la arquitectura interna (backbone visual, codificador de lenguaje, cabeza de acciones), por lo que no se dispone de informacion sobre el numero de capas, el mecanismo de atencion ni el esquema de fusion multimodal.

El ajuste fino se realizo sobre `lerobot/pi05_base` con el dataset `lucazanett/plug_insertion_adaptive_01_clean`, compuesto por 100 episodios y 72.428 frames a 50 FPS, todos ellos de la tarea de insercion del cargador en la toma central. La configuracion de entrenamiento registrada es: 30.000 pasos, batch size 8, optimizador AdamW, learning rate 2,5e-05, semilla 1000 y LeRobot 0.7.0. No se indica en la informacion disponible si hubo tecnicas de RLHF, DPO o decodificacion especulativa.

## Capacidades

- Control robotico de manipulacion: genera acciones continuas de 11 dimensiones a partir de observaciones visuales y de estado.
- Percepcion visual multimodal: procesa tres vistas RGB simultaneas (base y dos munecas) de 224x224.
- Imitacion de tareas de precision: entrenado especificamente para coger un cargador e insertarlo en la toma central.
- Politica de vision-lenguaje-accion: al estar basado en π₀.₅, hereda el enfoque VLA del modelo base, aunque la model card no detalla capacidades adicionales de razonamiento o lenguaje.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): vision si (entrada visual RGB); no se documentan otras.

## Casos de uso

- Insercion automatizada de conectores en linea de montaje: el modelo ejecuta la politica entrenada para coger un cargador e insertarlo en la toma central, usando las tres camaras como entrada y emitiendo acciones de 11 dimensiones a 50 FPS, lo que encaja en tareas de ensamblaje de precision.
- Prototipado rapido de politicas con LeRobot: el repositorio sirve como ejemplo reproducible de fine-tuning de π₀.₅ sobre un dataset propio, con comandos `lerobot-train` y `lerobot-rollout` documentados.
- Investigacion en imitation learning sin sensores tactiles: la variante `no_tactile_no_force` permite estudiar hasta que punto la vision y el estado son suficientes para una tarea de insercion que normalmente requiere informacion de fuerza.
- Evaluacion de generalizacion de VLA en entornos abiertos: al partir de π₀.₅, disenado para generalizar a situaciones no vistas, el modelo puede usarse para medir la transferencia del modelo base a una tarea industrial concreta.
- Banco de pruebas de estrategias de intercambio de datos: el sufijo `swap20` sugiere una permutacion o intercambio de datos de entrenamiento; el modelo puede servir para comparar el efecto de esa estrategia frente a otras variantes del mismo autor.
- Despliegue en robot fisico `hrii_panda`: mediante `lerobot-rollout` con `--robot.type=hrii_panda`, el modelo se ejecuta en el robot real con camaras OpenCV a 30 FPS, util para validar politicas antes de integrarlas en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 4.143.404.816 parametros y pesos safetensors de 9,4 GB en el repositorio, el peso en precision de entrenamiento ronda los 8,3 GB en fp16/bf16, pero no se documenta el consumo real de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en RTX 4090 u otras.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), con `--policy.device=cuda` para entrenamiento; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El dataset de entrenamiento se grabo a 50 FPS y las camaras de rollout se configuran a 30 FPS, pero no se reportan metricas de latencia de la politica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lucazanett/pi05_plug_insertion_adaptive_01_no_tactile_no_force_swap20 | 4.143.404.816 | no disponible | Insercion de cargador (hrii_panda) | gemma | Hugging Face, LeRobot |
| lerobot/pi05_base | no disponible | no disponible | VLA base π₀.₅ | gemma | Hugging Face, LeRobot |
| π₀ (Pi0) de Physical Intelligence | no disponible | no disponible | VLA de proposito general | no disponible | OpenPI (open source) |

El modelo comparativo mas directo es `lerobot/pi05_base`, del que deriva por fine-tuning; la diferencia principal es que este ajuste esta especializado en una unica tarea y robot. Frente a π₀, π₀.₅ se presenta como una evolucion orientada a la generalizacion en entornos abiertos. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica de forma directa al ser una politica de acciones, pero no se documenta el comportamiento ante entradas fuera de distribucion.
- Limitaciones de contexto o idioma: no se documentan; el modelo no es de lenguaje general, sino una politica robotica.
- Restricciones de licencia: la licencia es `gemma`, por lo que se aplican los terminos de la licencia Gemma para uso comercial y redistribucion; conviene revisarlos antes de produccion.
- Caveats para produccion: el modelo esta entrenado para una unica tarea ("Pick up the charger and insert it in the middle socket") y un robot concreto (`hrii_panda`); no hay resultados de evaluacion publicados, por lo que el exito real de la politica es desconocido. La variante `no_tactile_no_force` implica que no usa sensores tactiles ni de fuerza, lo que puede limitar la robustez en inserciones de precision. El termino `swap20` no se explica en la model card. Las camaras deben coincidir con las claves de observacion del entrenamiento (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`).

## Enlaces

- Hugging Face: https://huggingface.co/lucazanett/pi05_plug_insertion_adaptive_01_no_tactile_no_force_swap20
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/plug_insertion_adaptive_01_clean
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/plug_insertion_adaptive_01_clean
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Guia de LeRobot para pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
