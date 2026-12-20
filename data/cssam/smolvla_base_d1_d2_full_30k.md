# cssam/smolvla_base_d1_d2_full_30k

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots a partir de observaciones visuales e instrucciones en lenguaje natural. Este repositorio concreto (`cssam/smolvla_base_d1_d2_full_30k`) es un ajuste fino (fine-tuning) del modelo base `lerobot/smolvla_base` sobre el dataset `cssam/toy_blocks_d1_d2_full`, orientado a una tarea especifica de manipulacion de bloques de juguete.

El modelo cuenta con aproximadamente 450 millones de parametros (450.046.176 segun los metadatos del Hub) y un tamano de repositorio de 0,9 GB en formato safetensors. Su relevancia radica en que demuestra que un VLA de tamano reducido puede ejecutarse en hardware de consumo, algo poco habitual en el ambito de la robotica basada en modelos fundacionales, donde predominan modelos de miles de millones de parametros.

La arquitectura subyacente (SmolVLA, descrita en el paper arXiv:2506.01844) combina un codificador visual, un modelo de lenguaje compacto y un modulo de accion que produce comandos motores. La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en proyectos de robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA |
| Parametros totales | 450.046.176 (~450 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tamano del repositorio | 0,9 GB |
| Modelo base | lerobot/smolvla_base |
| Dataset de entrenamiento | cssam/toy_blocks_d1_d2_full |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que integra percepcion visual, comprension del lenguaje y generacion de acciones motoras en un unico modelo. La arquitectura, descrita en el paper arXiv:2506.01844, esta disenada para ser compacta y eficiente, con el objetivo de reducir el coste computacional frente a VLA de mayor tamano y permitir su despliegue en hardware de consumo. El modelo procesa observaciones visuales (imagenes de camaras del robot) junto con instrucciones en lenguaje natural y produce acciones de control para el robot.

Este checkpoint concreto ha sido entrenado mediante LeRobot, la libreria de Hugging Face para aprendizaje por imitacion en robotica. El ajuste fino se realizo sobre el dataset `cssam/toy_blocks_d1_d2_full`, que segun el nombre corresponde a una tarea de manipulacion de bloques de juguete con configuraciones d1 y d2. El nombre del repositorio indica 30.000 pasos de entrenamiento (`30k`). No se dispone de informacion detallada sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; en el contexto de LeRobot, el entrenamiento tipico es de aprendizaje por imitacion supervisado sobre demostraciones.

## Capacidades

- Control robotico basado en vision: genera acciones motoras a partir de imagenes de camara e instrucciones en lenguaje natural.
- Aprendizaje por imitacion: entrenado para reproducir demostraciones de una tarea especifica de manipulacion de bloques.
- Integracion con LeRobot: compatible con los flujos de entrenamiento, evaluacion y despliegue de la libreria LeRobot.
- Despliegue en hardware de consumo: su tamano reducido (~450 M de parametros) permite ejecucion en GPUs de gama consumer.
- Soporte para robots SO-100: la model card muestra ejemplos de evaluacion con el robot `so100_follower`.
- No se dispone de informacion sobre soporte de tool calling, agentes multi-paso, capacidades multilingues o modos de razonamiento extendido; estas capacidades no son propias de un modelo VLA de robotica.

## Casos de uso

- Manipulacion de bloques en robotica educativa: el modelo puede controlar un brazo robotico para apilar o mover bloques de juguete siguiendo instrucciones, gracias a su entrenamiento especifico sobre el dataset `toy_blocks_d1_d2_full`.
- Prototipado rapido de politicas roboticas: investigadores pueden usar este checkpoint como punto de partida para experimentar con aprendizaje por imitacion en LeRobot sin necesidad de GPUs de datacenter.
- Evaluacion de VLA compactos en entornos de laboratorio: sirve para comparar el rendimiento de modelos de ~450 M de parametros frente a VLA de mayor tamano en tareas acotadas.
- Despliegue en robots de bajo coste: al caber en hardware de consumo, puede ejecutarse en estaciones de trabajo con GPU consumer conectadas a robots como el SO-100.
- Generacion de datos sinteticos o aumento de datasets: el modelo puede ejecutar rollouts en simulacion o en robot real para recoger nuevas trayectorias y ampliar datasets de entrenamiento.
- Educacion y formacion en robotica: permite a estudiantes entender el flujo completo de entrenamiento y despliegue de un VLA con herramientas open source (LeRobot, Hugging Face Hub).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en precision completa (fp32) para un modelo de ~450 M de parametros; menos de 1 GB en fp16/bf16. La estimacion es orientativa y no procede de datos publicados en la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM deberia ser suficiente; el modelo esta disenado explicitamente para hardware de consumo.
- Compatibilidad con GPU consumer: si, el paper y la model card destacan su despliegue en hardware de consumo; se espera compatibilidad con RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: LeRobot (`lerobot-record` para evaluacion/inferencia), con soporte de checkpoints locales o del Hub. No se dispone de informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI, que no son el objetivo de un modelo VLA.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| cssam/smolvla_base_d1_d2_full_30k | ~450 M | VLA (fine-tune de SmolVLA) | Apache 2.0 | Hugging Face Hub |
| lerobot/smolvla_base | ~450 M (estimado, mismo base) | VLA base | Apache 2.0 | Hugging Face Hub |
| OpenVLA | ~7 B | VLA | Apache 2.0 (segun version) | Hugging Face Hub |
| Pi0 (Physical Intelligence) | no disponible | VLA | no disponible | no disponible |

SmolVLA se posiciona como alternativa compacta frente a VLA de mayor tamano como OpenVLA (~7 B de parametros), con un coste computacional mucho menor. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: el ajuste fino esta entrenado para una tarea concreta (manipulacion de bloques de juguete del dataset `toy_blocks_d1_d2_full`); no se espera generalizacion a otras tareas sin reentrenamiento.
- Sesgos y alucinacion: al ser un modelo de accion robotica, el riesgo principal no es la alucinacion textual sino la generacion de acciones incorrectas o inseguras; debe supervisarse en entornos reales.
- Limitaciones de contexto o idioma: no disponible; no se especifican capacidades linguisticas generales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones; conviene revisar la licencia de `lerobot/smolvla_base` y del dataset.
- Caveats para produccion: el modelo tiene solo 2 descargas y 0 likes en el Hub, lo que sugiere un uso experimental; no se han publicado evaluaciones formales ni benchmarks. Para produccion se recomienda validar en el entorno robotico objetivo antes de desplegar.
- Dependencia de LeRobot: el despliegue requiere la libreria LeRobot y compatibilidad con el formato de politica y el robot (por ejemplo, SO-100).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cssam/smolvla_base_d1_d2_full_30k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de entrenamiento de politicas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot en GitHub: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/cssam/toy_blocks_d1_d2_full
