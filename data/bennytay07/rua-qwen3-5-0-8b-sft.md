# bennytay07/rua-qwen3.5-0.8b-sft

## Resumen

rua-qwen3.5-0.8b-sft es un modelo de lenguaje de 0,85 mil millones de parametros desarrollado por bennytay07 como un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-0.8B. Su proposito es controlar un brazo robotico SO-101 mediante llamadas a herramientas (tool calling): el modelo recibe la escena como texto (posiciones de objetos en centimetros) y emite llamadas a tres herramientas concretas: `move_to(x, y, z)`, `open_gripper()` y `close_gripper()`.

El modelo esta pensado para ejecutarse en local en hardware de consumo, con un tiempo de respuesta mediano de 0,32 segundos por turno en una GPU RTX 5070 de portatil usando vLLM. Se entreno con una epoca de SFT sobre demostraciones generadas por scripts (1.600 episodios SO-101 y 2.000 episodios LIBERO-Spatial y LIBERO-Object) usando verl sobre una A100, sin refuerzo por retroalimentacion.

Es relevante porque demuestra que un modelo de menos de mil millones de parametros, tras SFT, puede resolver tareas de manipulacion robotica en simulacion con tasas de exito altas (100/100 en reach y lift, 99/100 en place), partiendo de un modelo base que resolvia 0 de 90 episodios antes del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; detalles completos no disponibles) |
| Parametros totales | 852.985.920 (~0,85B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (configurado en el ejemplo de despliegue con `--max-model-len 8192`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un modelo base multimodal segun la model card, aunque este ajuste se entreno y evaluo exclusivamente en texto. La arquitectura concreta (atencion, capas, dimensiones) no se detalla en la informacion disponible; se conoce unicamente el numero de parametros (852.985.920) y que el modelo base es de la familia Qwen3.5.

El entrenamiento consistio en una epoca de SFT (103 pasos, tamano de lote 32, tasa de aprendizaje 1e-5) sobre demostraciones expertas generadas por scripts: 1.600 episodios SO-101 y 2.000 episodios LIBERO-Spatial y LIBERO-Object. Se utilizo el framework verl sobre una unica GPU A100. No hubo fase de aprendizaje por refuerzo (RL) ni RLHF/DPO. Una innovacion tecnica destacable es que los pesos de vision fueron renombrados para que vLLM pudiera cargar el modelo, y los pesos publicados conservan ese renombrado. El modo de pensamiento (etiquetas think) debe desactivarse (`enable_thinking: false`) para coincidir con el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles.
- Llamada a herramientas (tool calling) con tres funciones especificas: `move_to(x, y, z)`, `open_gripper()` y `close_gripper()`.
- Control de un brazo robotico SO-101 en simulacion a partir de descripciones textuales de la escena (posiciones de objetos en centimetros).
- Razonamiento multi-paso para secuencias de manipulacion (alcanzar, levantar, colocar objetos).
- Capacidad de operar en entornos con bloques distractores.
- Soporte de despliegue con vLLM y `--enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- No dispone de capacidad de vision en este ajuste: no procesa imagenes, aunque el modelo base sea multimodal.

## Casos de uso

- Control de brazo robotico SO-101 en simulacion: el modelo recibe posiciones de objetos en texto y emite llamadas a `move_to`, `open_gripper` y `close_gripper` para ejecutar tareas de reach, lift y place. Es adecuado porque fue entrenado especificamente con el prompt de sistema y las definiciones de herramientas de `prompts.py`, y alcanza 100/100 en reach y lift.
- Automatizacion de tareas de pick-and-place en entornos LIBERO: con 448/500 (89,6%) en LIBERO-Spatial y 493/500 (98,6%) en LIBERO-Object, puede integrarse en pipelines de evaluacion de agentes roboticos en simulacion.
- Prototipado de agentes roboticos en local: al caber en una GPU de consumo (RTX 5070 de portatil) y responder en 0,32 s por turno, sirve para iterar rapidamente en politicas de control sin depender de la nube.
- Investigacion en generalizacion de politicas: los resultados en LIBERO-PRO Position (60,2% en Spatial, 88,8% en Object) permiten estudiar el deterioro cuando los objetos no estan donde se vieron en entrenamiento.
- Integracion en pipelines con tool calling via vLLM: el ejemplo de despliegue con `--enable-auto-tool-choice` y el parser `qwen3_coder` facilita conectar el modelo a un bucle de ejecucion de herramientas en produccion o laboratorio.
- Evaluacion comparativa de modelos pequenos para robotica: el arnes de evaluacion en `rua/` y los registros de episodios en la rama `evals/sft-5070` permiten reproducir y comparar resultados frente a otros modelos de menos de mil millones de parametros.

## Benchmarks y rendimiento

Todos los resultados son en simulacion, con decodificacion voraz (greedy) y posiciones exactas de objetos proporcionadas como texto.

| Tarea | Exito |
|---|---|
| SO-101 reach | 100/100 |
| SO-101 lift | 100/100 |
| SO-101 place | 99/100 |
| SO-101 place con bloques distractores | 48/50 |
| LIBERO-Spatial | 448/500 (89,6%) |
| LIBERO-Object | 493/500 (98,6%) |
| LIBERO-PRO Position, Spatial | 301/500 (60,2%) |
| LIBERO-PRO Position, Object | 444/500 (88,8%) |

Notas: el modelo base resolvio 0 de 90 episodios de reach, lift y place antes del ajuste fino. El tiempo por turno fue de 0,32 s mediano en una RTX 5070 de portatil, una peticion a la vez, en las tareas SO-101 con vLLM. Las tareas SO-101 y LIBERO-Spatial/Object fueron las usadas en entrenamiento (con disenos iniciales distintos); LIBERO-PRO Position intercambia posiciones de objetos y no estaba en los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 852.985.920 parametros en safetensors y un tamano de repositorio de 6,8 GB, la inferencia en precision completa o media precision requiere varios GB de VRAM, pero no se publican cifras concretas.
- GPU recomendadas: RTX 5070 de portatil (medido por el autor con vLLM, 0,32 s por turno); A100 (usada para el entrenamiento); no se especifican otras GPU.
- Cabe en GPU de consumo: si, segun la medicion del autor en una RTX 5070 de portatil.
- Opciones de despliegue: vLLM (comando de ejemplo con `--max-model-len 8192 --enable-auto-tool-choice --tool-call-parser qwen3_coder --language-model-only`); libreria transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 0,32 s mediano por turno en RTX 5070 de portatil, una peticion a la vez, en tareas SO-101 con vLLM.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El unico punto de referencia es el modelo base Qwen/Qwen3.5-0.8B, que resolvio 0 de 90 episodios de reach, lift y place antes del ajuste fino, frente a los 100/100, 100/100 y 99/100 del modelo ajustado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rua-qwen3.5-0.8b-sft | 852.985.920 | 8.192 tokens | Apache 2.0 | Hugging Face (4 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B (base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Menor fiabilidad cuando los objetos no estan donde se vieron en entrenamiento: LIBERO-PRO Position cae al 60,2% en Spatial frente al 89,6% de LIBERO-Spatial.
- No tiene capa de seguridad: en hardware real deben usarse limites de espacio de trabajo y de velocidad, y mantener una persona junto al boton de parada.
- El modelo base es multimodal, pero este ajuste se entreno y evaluo solo con texto; no procesa imagenes y requiere un paso de percepcion separado que proporcione las posiciones.
- Debe desactivarse el modo de pensamiento (`enable_thinking: false`) para coincidir con el entrenamiento.
- Los pesos de vision fueron renombrados para que vLLM pudiera cargar el modelo; los pesos publicados conservan ese renombrado.
- Solo soporta ingles.
- Entrenado unicamente con SFT, sin RL ni RLHF/DPO.
- Licencia Apache 2.0, igual que el modelo base, permite uso comercial; consultar el archivo LICENSE del repositorio.
- Los resultados se midieron en simulacion con posiciones exactas de objetos como texto y decodificacion voraz; el rendimiento en hardware real y con percepcion imperfecta no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bennytay07/rua-qwen3.5-0.8b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion rua_local_llms: https://huggingface.co/collections/bennytay07/rua-local-llms-6b23e0dbb0b5b510fa301d52
- Repositorio de codigo: https://github.com/bennytay/rua_local_llms
- Definiciones de prompt y herramientas: https://github.com/bennytay/rua_local_llms/blob/main/code/rl_training_so101/src/so101_rl/prompts.py
- Arnes de evaluacion: https://github.com/bennytay/rua_local_llms/tree/main/rua
- Registros de episodios (rama evals/sft-5070): https://github.com/bennytay/rua_local_llms/tree/evals/sft-5070/results
