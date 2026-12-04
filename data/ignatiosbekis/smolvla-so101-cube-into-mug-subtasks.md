# IgnatiosBekis/smolvla-so101-cube-into-mug-subtasks

## Resumen

SmolVLA-so101-cube-into-mug-subtasks es un modelo de politica robotica (vision-language-action, VLA) obtenido mediante fine-tuning de `lerobot/smolvla_base` sobre un conjunto de 300 episodios de un solo paso extraidos de 50 demostraciones de la tarea "meter un cubo en una taza" con un brazo robotico SO-ARM101. Lo desarrolla IgnatiosBekis como parte del proyecto smolvla-so-arm, un framework de control por voz que encadena estos pasos en planes de ejecucion.

El modelo no es un LLM conversacional: es una politica que, dada una instruccion corta en lenguaje natural y la observacion visual y propioceptiva del robot, genera acciones motoras. Cada instruccion corresponde a una habilidad de un solo paso ("reach the cube", "grasp the cube", "lift it up", "move above the mug", "release the cube", "return home"), y el framework externo se encarga de verificar que paso puede seguir a cual y de detectar, a partir de las articulaciones, si un paso se ha completado o ha fallado.

Con 450.046.176 parametros (unos 450 M) y un repositorio de 0,9 GB en safetensors, es un modelo pequeno y desplegable en hardware modesto, pensado para experimentacion en robotica de escritorio con licencia Apache 2.0. Su relevancia actual radica en la tendencia a llevar modelos VLA compactos a brazos de bajo coste y a integrarlos en interfaces de control por voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en SmolVLA; transformer multimodal con cabeza de acciones, libreria LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (instrucciones de entrenamiento en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, un VLA compacto de la familia SmolVLA integrado en la libreria LeRobot. La politica combina un codificador visual, un codificador de lenguaje para la instruccion y un decodificador de acciones que produce comandos motores para el brazo SO-ARM101. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO.

El fine-tuning se realizo sobre 300 episodios de un solo paso recortados de 50 demostraciones de la tarea completa, con una instruccion distinta por habilidad. El entrenamiento uso batch de 32 y 20.000 pasos. La innovacion practica no esta en la arquitectura sino en la descomposicion de la tarea en sub-habilidades reutilizables y en el protocolo externo de encadenamiento y deteccion de exito o fallo a partir de las articulaciones del robot.

## Capacidades

- Generacion de acciones motoras para el brazo SO-ARM101 a partir de instrucciones cortas en lenguaje natural.
- Ejecucion de seis habilidades de un solo paso: alcanzar el cubo, agarrarlo, levantarlo, situarlo sobre la taza, soltarlo y volver a la posicion inicial.
- Percepcion visual: procesa la imagen de la camara del robot como parte de la observacion.
- Integracion en un framework de control por voz que encadena pasos en planes y valida transiciones.
- Deteccion de finalizacion o fallo de cada paso mediante la lectura de las articulaciones (logica externa al modelo).
- No soporta tool calling, function calling, razonamiento multi-paso autonomo ni capacidades multilingues documentadas.

## Casos de uso

- Control por voz de un brazo SO-ARM101: el modelo ejecuta la habilidad dictada por el usuario y el framework encadena los pasos hasta completar la tarea, adecuado para prototipos de robotica asistida.
- Investigacion en descomposicion de tareas: permite estudiar politicas de sub-habilidades frente a politicas de tarea completa con el mismo dataset de origen.
- Docencia y laboratorios de robotica: con 450 M de parametros y licencia Apache 2.0, es viable en equipos de estudiantes con GPU de gama media.
- Benchmark de generalizacion: sirve como referencia para medir el exito por paso en tareas de pick-and-place sobre SO-ARM101.
- Base para ampliar habilidades: el mismo esquema de fine-tuning por instruccion puede extenderse a nuevas sub-tareas con pocos episodios.
- Validacion de pipelines LeRobot: util para probar el flujo de descarga, carga de checkpoints y ejecucion en robot real descrito en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parametros en safetensors (0,9 GB) la huella es reducida y cabe en GPUs de consumo, aunque la memoria adicional para el codificador visual y el bucle de inferencia no esta documentada.
- GPU recomendadas: no disponible; por tamano, una RTX 3060 o superior deberia ser suficiente, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo.
- Opciones de despliegue: libreria LeRobot y scripts del repositorio `real_robot/scripts/voice/run_voice_control.sh`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una politica robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| IgnatiosBekis/smolvla-so101-cube-into-mug-subtasks | 450 M | no disponible | Apache 2.0 | Fine-tuning por sub-habilidades sobre SO-ARM101 |
| lerobot/smolvla_base | no disponible en esta ficha | no disponible | no disponible en esta ficha | Modelo base del que deriva; politica VLA general |
| Otras politicas LeRobot para SO-ARM101 | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Entrenado exclusivamente para una tarea concreta (cubo a taza) y seis instrucciones fijas; no generaliza a otras tareas ni objetos.
- Las instrucciones de entrenamiento estan en ingles; el soporte de otros idiomas no esta documentado.
- La deteccion de exito o fallo depende de logica externa del framework, no del modelo.
- Riesgo de fallo en condiciones de iluminacion, posicion de camara o configuracion del robot distintas a las del dataset.
- Solo 300 episodios de entrenamiento, lo que limita la robustez frente a variaciones.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones cuantitativas de exito.
- Licencia Apache 2.0 permite uso comercial, pero la idoneidad para produccion no esta avalada por evaluaciones publicadas.
- Requiere el hardware especifico SO-ARM101 y la version de LeRobot compatible con el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IgnatiosBekis/smolvla-so101-cube-into-mug-subtasks
- Repositorio del proyecto: https://github.com/IgnatiosDalampekis/smolvla-soarm
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/IgnatiosBekis/so101-cube-into-mug-subtasks
