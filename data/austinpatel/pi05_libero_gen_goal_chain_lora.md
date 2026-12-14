# austinpatel/pi05_libero_gen_goal_chain_lora

## Resumen

`pi05_libero_gen_goal_chain_lora` es un checkpoint de ajuste fino mediante LoRA del modelo de robotica `pi05_base` de Physical Intelligence, desarrollado por el usuario austinpatel y publicado en Hugging Face. El modelo forma parte del trabajo de investigacion "What Enables In-Context Behavior Prompting for Manipulation?" y esta orientado a tareas de manipulacion robotica en el benchmark LIBERO-Gen, concretamente a la variante Goal Chain.

El modelo no es un modelo de lenguaje generalista, sino una politica visomotora (vision-language-action) entrenada para generar secuencias de acciones a partir de observaciones visuales e instrucciones en lenguaje natural. Se distribuye como checkpoint nativo de openpi en formato Orbax, no como safetensors ni GGUF, y requiere el fork de openpi con la rama `liberogen` para su servicio y evaluacion.

Su relevancia radica en que demuestra el paradigma de "behavior prompting": la capacidad de un modelo de robotica de adaptarse a nuevas tareas mediante ejemplos en contexto, en lugar de reentrenamiento completo. El checkpoint corresponde al paso 99999 de entrenamiento y se publica bajo licencia Apache-2.0, aunque hereda las restricciones de los Gemma Terms of Use por su base PaliGemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0.5, construida sobre PaliGemma |
| Parametros totales | no disponible (el repo pesa 9,6 GB e incluye `train_state/` y `assets/`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint nativo Orbax en precision de entrenamiento) |
| Idiomas soportados | no disponible (las instrucciones de tarea son en lenguaje natural, presumiblemente ingles) |
| Licencia | Apache-2.0, sujeta adicionalmente a Gemma Terms of Use |
| Formato de pesos | Orbax (checkpoint openpi: `params/`, `train_state/`, `assets/`, `_CHECKPOINT_METADATA`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre `physical-intelligence/pi05_base`, un modelo visomotor de tipo VLA que combina un backbone de vision-lenguaje PaliGemma con un cabezal de generacion de acciones. La adaptacion LoRA reduce el numero de parametros entrenables y permite especializar el modelo base en un dominio concreto sin modificar los pesos originales. El checkpoint corresponde al paso 99999 del experimento `pi05_libero_gen_goal_chain_lora_seed0_v1`.

El entrenamiento se realizo sobre el dataset `austinpatel/libero_gen_goal_chain_train_openpi`, derivado del benchmark LIBERO-Gen en su variante Goal Chain, que evalua la capacidad del modelo de encadenar objetivos de manipulacion. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal del trabajo es el "behavior prompting" en contexto: el modelo aprende a condicionar su comportamiento en funcion de demostraciones o ejemplos proporcionados en el propio prompt, en lugar de requerir un ajuste por tarea.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones visuales e instrucciones de tarea en lenguaje natural.
- Encadenamiento de objetivos (goal chain) en tareas de manipulacion de multiples pasos.
- Behavior prompting en contexto: adaptacion del comportamiento a partir de ejemplos incluidos en el prompt.
- Procesamiento conjunto de vision y lenguaje (arquitectura VLA sobre PaliGemma).
- Ejecucion en el ecosistema openpi para servicio y evaluacion en simulacion LIBERO.
- No se documentan capacidades de tool calling, function calling, agentes genericos, audio ni thinking mode.

## Casos de uso

- Evaluacion de investigacion en LIBERO-Gen: servir el checkpoint con el fork de openpi y medir su rendimiento en las tareas Goal Chain del benchmark, comparando con el modelo base.
- Estudio de behavior prompting: usar el modelo para analizar como influyen las demostraciones en contexto en el comportamiento de un VLA, replicando los experimentos del paper.
- Punto de partida para ajustes LoRA adicionales: el checkpoint y su `train_state/` permiten reanudar entrenamiento y adaptar el modelo a nuevos dominios de manipulacion.
- Reproducibilidad de resultados: el checkpoint en el paso 99999 permite reproducir exactamente las cifras publicadas en el paper asociado.
- Prototipado de politicas de manipulacion en simulacion: integrar el modelo en pipelines de simulacion robotica para generar trayectorias de accion ante instrucciones de tarea.
- Investigacion sobre adaptacion eficiente: servir como referencia de cuanto puede especializarse un VLA grande mediante LoRA de bajo rango en un dominio acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (tasa de exito en LIBERO-Gen u otras), aunque remite al paper "What Enables In-Context Behavior Prompting for Manipulation?" para los resultados del trabajo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo completo pesa 9,6 GB, pero incluye `train_state/` (prescindible para inferencia con `--exclude "train_state/*"`), por lo que el peso real de los parametros es inferior.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base (PaliGemma) se requiere una GPU con memoria suficiente para el backbone VLA, tipicamente A100 o H100 en entornos de investigacion.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamano efectivo de pi05_base y de si se aplica cuantizacion, dato no disponible.
- Opciones de despliegue: servidor de openpi (fork con rama `liberogen`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un checkpoint Orbax de robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_libero_gen_goal_chain_lora | no disponible (LoRA sobre pi05_base) | no disponible | VLA / manipulacion LIBERO-Gen | Apache-2.0 + Gemma Terms | Hugging Face (openpi) |
| physical-intelligence/pi05_base | no disponible | no disponible | VLA generalista | segun model card del base | Hugging Face |
| Otros VLA de manipulacion (p. ej. OpenVLA, RT-2) | no disponible en la informacion | no disponible | manipulacion robotica | varian por modelo | varian por modelo |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo especializado en manipulacion robotica en simulacion (LIBERO-Gen); no es un modelo de proposito general ni un chatbot.
- El checkpoint es un artefacto de investigacion en formato Orbax; requiere el fork especifico de openpi (`liberogen`) y no es directamente compatible con herramientas estandar de inferencia de LLM.
- Licencia dual: Apache-2.0 para los pesos LoRA, pero el uso queda sujeto a los Gemma Terms of Use por derivar de PaliGemma; es necesario revisar ambas antes de uso comercial.
- Riesgo de sobreajuste al dominio LIBERO-Gen Goal Chain; el rendimiento fuera de ese benchmark no esta documentado.
- No hay informacion sobre sesgos, robustez ante distribuciones fuera de dominio ni tasas de alucinacion en la generacion de acciones.
- El modelo tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No se documentan idiomas soportados ni limitaciones de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/austinpatel/pi05_libero_gen_goal_chain_lora
- Modelo base: https://huggingface.co/physical-intelligence/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/austinpatel/libero_gen_goal_chain_train_openpi
- Paper: https://huggingface.co/papers/2606.30457
- Codigo del proyecto: https://github.com/real-stanford/behavior_prompting
- Documentacion de evaluacion LIBERO: https://github.com/real-stanford/behavior_prompting/blob/main/docs/libero_openpi.md
- Fork de openpi: https://github.com/austinapatel/openpi
- Repositorio openpi original: https://github.com/Physical-Intelligence/openpi
