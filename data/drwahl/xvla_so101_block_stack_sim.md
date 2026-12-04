# drwahl/xvla_so101_block_stack_sim

## Resumen

xvla_so101_block_stack_sim es un fine-tuning del modelo de visión-lenguaje-acción X-VLA (lerobot/xvla-base) para una tarea robótica concreta: apilar un bloque de 30 mm sobre otro con un brazo SO-101 en simulación. Lo desarrolla el usuario drwahl como adaptador LoRA sobre el checkpoint base, entrenado dentro del proyecto vla-test y sobre el dataset propio drwahl/so101_block_stack_sim. No es un modelo de propósito general, sino una política de control entrenada para un único protocolo de manipulación.

La relevancia es acotada pero instructiva: muestra el flujo completo de adaptación de un VLA open source a una tarea de manipulación con hardware de bajo coste (SO-101), usando LoRA sobre el codificador de lenguaje Florence-2 y manteniendo congelada la torre de visión. El repo ocupa 0,6 GB e incluye el adaptador y los procesadores que aplican la normalización y el renombrado de cámaras, de modo que LeRobot lo carga directamente sobre los pesos base.

No hay información sobre arquitectura interna detallada, número de parámetros ni idiomas en la información disponible; lo que se conoce proviene de la model card y de los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en lerobot/xvla-base con adaptador LoRA sobre el codificador de lenguaje Florence-2; transformer de política denso y torre de visión congelada |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bfloat16 durante el entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA en `adapter/`, junto con los procesadores) |

## Arquitectura y entrenamiento

El modelo parte de lerobot/xvla-base, un VLA que combina un codificador de visión congelado con un codificador de lenguaje Florence-2 y un transformer de política denso. El fine-tuning aplica LoRA con r=32 y alpha=64 únicamente sobre el codificador de lenguaje; el resto de la política se mantiene denso y la visión permanece congelada. Se entrenó durante 20k pasos con batch 4 en bfloat16, manteniendo la normalización, el optimizador y la longitud de chunk del checkpoint base, pero acortando el decaimiento coseno de 30k a 20k pasos para alinearse con el protocolo de drwahl/pi05_so101_block_stack_sim.

El optimizador entrena el LoRA a una décima parte del learning rate, igual que hace con cada parámetro del modelo de lenguaje. De las 20 columnas de salida del base, las seis primeras corresponden a las articulaciones objetivo y la función de pérdida solo lee esas columnas. El dataset es drwahl/so101_block_stack_sim y el entrenamiento se define en `train/xvla_so101.yaml` del repositorio vla-test. Los procesadores incluidos en `adapter/` aplican la normalización y el renombrado de cámaras necesarios para cargar el adaptador sobre los pesos base en LeRobot.

## Capacidades

- Control robótico de manipulación: genera comandos de articulación para un brazo SO-101 con el objetivo de apilar un bloque de 30 mm sobre otro.
- Política de imitación entrenada por comportamiento (no se documenta RLHF ni DPO).
- Ejecución por chunks: produce secuencias de 30 pasos de acción, de los cuales se ejecutan los primeros 15 en la evaluación.
- Integración con LeRobot: el adaptador y los procesadores se cargan directamente sobre lerobot/xvla-base.
- Entrada multimodal: imágenes de cámara y estado del robot, con renombrado de cámaras gestionado por los procesadores.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modos de razonamiento.

## Casos de uso

- Investigación en aprendizaje por imitación: reproducir el pipeline completo de fine-tuning LoRA de un VLA sobre una tarea de manipulación con hardware de bajo coste, usando el YAML y el dataset publicados.
- Benchmark de referencia para apilado de bloques: servir como línea base reproducible (28,7 de 150 apilados y 75,3 levantados) contra la que comparar nuevas políticas en el mismo protocolo.
- Prototipado con SO-101 en simulación: validar políticas antes de transferirlas al brazo físico, dado que el entrenamiento y la evaluación se hacen en simulador.
- Estudio de eficiencia de adaptación: analizar el efecto de LoRA r=32 sobre el codificador de lenguaje con la visión congelada frente a fine-tuning completo.
- Docencia y divulgación: ejemplo didáctico de cómo un VLA open source se especializa en una tarea concreta con un repo de 0,6 GB y licencia permisiva.
- Comparación de protocolos de evaluación: reutilizar los gates y el horizonte de 15 pasos para medir de forma consistente distintas variantes del modelo.

## Benchmarks y rendimiento

Resultados de evaluación sobre 150 layouts reservados, ejecutando 15 pasos de cada chunk de 30, promediados sobre tres semillas adicionales:

| Métrica | Resultado |
|---|---|
| Bloques apilados (de 150) | 28,7 |
| Bloques levantados (de 150) | 75,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 0,6 GB y el adaptador se carga sobre los pesos base, por lo que el requisito real depende de lerobot/xvla-base.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño reducido del adaptador sugiere que el cuello de botella es el modelo base, no el LoRA.
- Opciones de despliegue: LeRobot, con la orden `uv run python sim/scripts/eval.py xvla_so101_block_stack_sim/adapter --horizon 15 --no-smooth`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| drwahl/xvla_so101_block_stack_sim | lerobot/xvla-base + LoRA | Apilado de bloques con SO-101 en simulación | Apache 2.0 | Hugging Face |
| drwahl/pi05_so101_block_stack_sim | Política pi05 | Mismo protocolo de apilado con SO-101 | no disponible | Hugging Face |
| lerobot/xvla-base | X-VLA | VLA generalista de propósito abierto | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa más allá del protocolo compartido.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo está entrenado para apilar un bloque de 30 mm sobre otro con un SO-101 en simulación; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Rendimiento limitado: apila 28,7 de 150 layouts, lo que indica una tasa de éxito baja incluso en el entorno de entrenamiento.
- Entrenado en simulación: no hay evidencia de transferencia al robot físico ni datos de robustez ante variaciones de iluminación, textura o calibración.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución más allá de los resultados de evaluación.
- Idiomas y contexto no documentados; no debe asumirse soporte multilingüe ni conversacional.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base lerobot/xvla-base puede tener condiciones propias que conviene verificar.
- Repo con 0 descargas y 0 likes: no hay validación comunitaria ni reportes independientes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drwahl/xvla_so101_block_stack_sim
- Modelo base: https://huggingface.co/lerobot/xvla-base
- Dataset de entrenamiento: https://huggingface.co/datasets/drwahl/so101_block_stack_sim
- Protocolo de referencia: https://huggingface.co/drwahl/pi05_so101_block_stack_sim
- Repositorio de entrenamiento: https://github.com/danwahl/vla-test
- Hardware SO-101: https://github.com/TheRobotStudio/SO-ARM100
