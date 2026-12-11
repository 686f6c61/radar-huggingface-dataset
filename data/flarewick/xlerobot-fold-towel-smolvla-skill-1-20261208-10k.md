# flarewick/xlerobot-fold-towel-smolvla-skill-1-20261208-10k

## Resumen

flarewick/xlerobot-fold-towel-smolvla-skill-1-20261208-10k es un checkpoint de politica robotica (vision-language-action, VLA) obtenido por fine-tuning de lerobot/smolvla_base sobre 50 demostraciones bimanuales de una unica habilidad: doblar una toalla plana por la mitad una vez. Lo desarrolla el usuario flarewick y se publica en Hugging Face bajo la libreria LeRobot, con 450.046.176 parametros en formato safetensors y un repositorio de 0,9 GB.

El modelo recibe una instruccion de tarea (en las demostraciones, la frase en chino "将平铺的毛巾对折一次"), tres flujos RGB (camara superior y muñecas izquierda y derecha) y un estado articular de 12 dimensiones, y predice acciones de 12 dimensiones. Es, por tanto, una politica de imitacion de proposito muy concreto para el robot XLerobot, no un modelo de lenguaje general.

Su relevancia es la de los checkpoints de habilidad empaquetados para LeRobot: permiten reproducir un comportamiento motor concreto con el stack estandar de LeRobot y sirven como ejemplo de fine-tuning de SmolVLA sobre un dataset pequeno y muy especifico. El checkpoint corresponde al paso 10.000 de una ejecucion de 20.000 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) sobre backbone SmolVLM2-500M-Video-Instruct |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | no disponible; las demostraciones usan instruccion en chino |
| Licencia | no disponible en la model card; los pesos upstream (SmolVLA y SmolVLM2) son Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,9 GB, incluye tokenizer y processor) |

## Arquitectura y entrenamiento

La politica sigue la arquitectura SmolVLA: un backbone vision-language SmolVLM2-500M-Video-Instruct que procesa las imagenes y la instruccion, acoplado a una cabeza de accion que genera vectores de 12 dimensiones. La entrada combina tres camaras RGB (superior, muñeca izquierda, muñeca derecha) con el estado articular de 12 dimensiones; la salida es la accion de 12 dimensiones que se ejecuta en el robot XLerobot.

El entrenamiento es un fine-tuning de lerobot/smolvla_base sobre el dataset sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-1-20261208, compuesto por 50 demostraciones bimanuales de la habilidad "doblar la toalla por la mitad una vez". La ejecucion completa fue de 20.000 pasos y este checkpoint captura el paso 10.000. No se documentan en la informacion disponible detalles sobre composicion del dataset, aumentacion de datos, RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Control robotico de una habilidad concreta: doblar una toalla plana por la mitad una vez, con dos brazos.
- Percepcion multimodal: procesa tres vistas RGB (superior y dos muñecas) junto con el estado articular.
- Condicionamiento por instruccion de tarea en lenguaje natural (entrenado con la instruccion en chino "将平铺的毛巾对折一次").
- Prediccion de acciones de 12 dimensiones para el robot XLerobot.
- Integracion nativa con LeRobot para inferencia (checkpoint, tokenizer y processor incluidos).
- No se documentan capacidades de tool calling, agentes multi-paso, generacion de texto general, vision de proposito general ni audio.

## Casos de uso

- Reproduccion de la habilidad de doblado en XLerobot: cargar el checkpoint con LeRobot y ejecutar la politica con las tres camaras y el estado articular para replicar la tarea de doblar la toalla.
- Base para fine-tuning de variantes: partir de este checkpoint de 10.000 pasos y continuar el entrenamiento con mas demostraciones o variaciones de la tarea.
- Evaluacion comparativa de checkpoints: contrastar el paso 10.000 con el de 20.000 pasos de la misma ejecucion para estudiar la evolucion del comportamiento.
- Banco de pruebas de pipelines VLA: validar la integracion de SmolVLA con LeRobot en un caso de habilidad acotada antes de escalar a tareas mas complejas.
- Investigacion en imitacion bimanual: analizar como un dataset de 50 demostraciones condiciona el aprendizaje de una politica bimanual de 450 M de parametros.
- Docencia y demos de robotica: ejemplo reproducible de fine-tuning de un modelo VLA pequeno para una tarea manipulativa concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 450 M de parametros en safetensors, el peso de los pesos ronda los 0,9 GB, por lo que la VRAM adicional dependera del preprocesado de las tres camaras y del runtime.
- GPU recomendadas: no disponible; por tamano, una GPU consumer moderna es suficiente en teoria, pero no se documentan requisitos oficiales.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: LeRobot (libreria indicada en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flarewick/xlerobot-fold-towel-smolvla-skill-1-20261208-10k | 450.046.176 | no disponible | Doblar toalla (XLerobot) | no disponible (upstream Apache 2.0) | Hugging Face, LeRobot |
| lerobot/smolvla_base | no disponible | no disponible | VLA base generalista | Apache 2.0 | Hugging Face, LeRobot |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | ~500 M | no disponible | Vision-language general | Apache 2.0 | Hugging Face |

La comparacion con otros checkpoints de habilidad de la misma familia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: la politica esta entrenada para una unica habilidad (doblar una toalla por la mitad una vez) y no generaliza a otras tareas sin reentrenamiento.
- Dependencia de la instruccion de entrenamiento: las demostraciones usan una frase concreta en chino; el comportamiento con otras formulaciones no esta documentado.
- Dataset pequeno: 50 demostraciones limitan la robustez ante variaciones de iluminacion, posicion de la toalla o del robot.
- Licencia del checkpoint no declarada: la model card no especifica licencia propia; solo indica que los pesos upstream son Apache 2.0, por lo que el uso comercial del checkpoint fine-tuneado debe verificarse.
- Sin datos de benchmarks ni de evaluacion: no hay evidencia publicada de tasa de exito.
- Riesgo de sobreajuste al entorno de recogida de datos y a la configuracion concreta de camaras y robot.
- Sin soporte documentado de cuantizacion ni de despliegue fuera de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flarewick/xlerobot-fold-towel-smolvla-skill-1-20261208-10k
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Backbone SmolVLM2-500M-Video-Instruct: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-1-20261208
- Licencia upstream: LICENSE.upstream.txt (incluido en el repositorio del modelo)
