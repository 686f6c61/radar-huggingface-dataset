# aegean-ai/minivla-clawgrab-grpo-g4

## Resumen

MiniVLA clawgrab grpo g4 es un modelo de vision-lenguaje-accion (VLA) de escala minima desarrollado por aegean-ai, afinado mediante GRPO (Group Relative Policy Optimization) sobre una politica de clonacion de comportamiento previa. El modelo parte del checkpoint aegean-ai/minivla-clawgrab-bc@v1 y se entrena contra una recompensa dispersa de entrega ("sparse delivery reward") durante 400.000 pasos de entorno, con un tamano de grupo G = 4. El recuento real de parametros registrado en safetensors es de 915.853, es decir, menos de un millon de parametros, lo que lo situa en la categoria de modelos de investigacion y prototipado mas que en la de asistentes generalistas.

Su relevancia actual es metodologica: demuestra el uso de aprendizaje por refuerzo (RL) con GRPO aplicado a un VLA de juguete en un entorno de manipulacion tipo "clawgrab", documentando la evolucion de la tasa de entrega desde 0,66 en modo greedy en el paso 0 hasta 0,874 en el paso 404.326. No es un modelo de proposito general: no hay informacion publicada sobre idiomas, tokenizador de texto ni pipeline estandar de Hugging Face.

La ficha se basa unicamente en la model card y en los metadatos del repositorio. Cualquier dato no presente en esa informacion se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion); detalles internos no disponibles |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por el nombre y el contexto (VLA, recompensa de entrega, entorno con 128 entornos paralelos) se trata de una politica que mapea observaciones (presumiblemente visuales y de estado) a acciones motoras en un entorno de manipulacion. El checkpoint publicado es el resultado de un afinado por RL, no el modelo base.

El entrenamiento usa GRPO con los siguientes hiperparametros: grupo G = 4, clip 0,2, 4 epocas por actualizacion, minibatch 1024, learning rate 1e-05, temperatura 0,5, KL maximo 0,01, 128 entornos en paralelo, semilla 7 y 400.000 pasos maximos. El punto de partida es la politica de clonacion de comportamiento aegean-ai/minivla-clawgrab-bc@v1. La recompensa es dispersa (solo se otorga al completar la entrega), lo que hace que el RL sea el mecanismo principal para mejorar la politica mas alla del comportamiento imitado. La evaluacion se realiza cada 8 unidades de entrenamiento y el historial registra las metricas rollout_delivery, greedy_delivery, all_delivered_share y all_failed_share.

## Capacidades

- Control de un entorno de manipulacion tipo clawgrab: el modelo genera acciones para completar tareas de entrega ("delivery") en el simulador asociado.
- Aprendizaje por refuerzo con recompensa dispersa: la politica ha sido optimizada para maximizar la tasa de entrega, no solo para imitar demostraciones.
- Modo de evaluacion greedy y por rollout: el historial distingue el rendimiento de la politica determinista (greedy_delivery) y el de las rollouts estocasticas (rollout_delivery).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso en lenguaje natural: no disponible; el modelo opera en un bucle de entorno, no como agente conversacional.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en RL para VLA: reproducir el pipeline GRPO sobre el checkpoint BC y comparar curvas de aprendizaje con la configuracion documentada (G = 4, lr 1e-05, KL 0,01). Es adecuado porque el historial de entrenamiento es publico y verificable.
- Docencia y divulgacion: ilustrar como una recompensa dispersa mejora una politica de imitacion; el modelo sirve como ejemplo de juguete con menos de un millon de parametros.
- Baseline para experimentos de RL: usar minivla-clawgrab-grpo-g4 como referencia frente a variantes con distinto G, temperatura o clip en el mismo entorno clawgrab.
- Pruebas de infraestructura de entrenamiento: validar pipelines con 128 entornos paralelos y minibatch 1024 sin requerir GPUs de gran capacidad, dado el reducido tamano del modelo.
- Analisis de estabilidad del entrenamiento: estudiar la varianza entre rollout_delivery y greedy_delivery a lo largo de 400.000 pasos (por ejemplo, la caida de rollout_delivery en el paso 156.777 frente a la subida de greedy_delivery).
- Prototipado de entornos de simulacion: integrar el modelo en un simulador de manipulacion para comprobar el comportamiento de una politica entrenada con recompensa de entrega antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta el historial de entrenamiento del entorno clawgrab:

| steps | seconds | rollout_delivery | greedy_delivery | all_delivered_share | all_failed_share |
|---|---|---|---|---|---|
| 0 | 0 | n/a | 0,66 | n/a | n/a |
| 52.284 | 22,9 | 0,703 | 0,776 | 0,422 | 0,0508 |
| 104.504 | 46,7 | 0,812 | 0,796 | 0,465 | 0,0391 |
| 156.777 | 72,1 | 0,734 | 0,806 | 0,465 | 0,0547 |
| 209.649 | 97,3 | 0,766 | 0,824 | 0,457 | 0,043 |
| 261.006 | 122 | 0,703 | 0,828 | 0,539 | 0,043 |
| 313.552 | 147 | 0,781 | 0,86 | 0,512 | 0,0195 |
| 365.502 | 173 | 0,828 | 0,872 | 0,504 | 0,0156 |
| 404.326 | 192 | 0,883 | 0,874 | 0,484 | 0,026 |

El mejor valor de greedy_delivery registrado es 0,874 en el paso 404.326 (frente a 0,66 en el paso 0), y el mejor rollout_delivery es 0,883 en el mismo paso. all_failed_share baja de 0,0508 a 0,0156-0,026 en la fase final.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el recuento de 915.853 parametros; en la practica el cuello de botella sera el simulador, no el modelo.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente para inferencia; para entrenamiento con 128 entornos paralelos se recomienda una GPU con al menos 16-24 GB y CPU con suficiente paralelismo.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un VLA con safetensors, el despliegue previsible es mediante PyTorch y el codigo del entorno de entrenamiento del autor.
- Latencia y throughput: no disponibles. El historial indica 192 segundos para 404.326 pasos de entorno en el hardware del autor, pero no se especifica la configuracion.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (VLA de menos de un millon de parametros entrenados con GRPO sobre recompensa dispersa) ni se dispone de datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo de investigacion de escala minima (915.853 parametros): no es adecuado para tareas generales de lenguaje, codigo o vision fuera del entorno clawgrab.
- Entrenado para un unico entorno y una unica recompensa (entrega); la transferencia a otras tareas o simuladores no esta documentada.
- La recompensa dispersa puede producir politicas que exploten atajos del simulador; no se documentan analisis de robustez.
- No hay informacion sobre sesgos, datos de entrenamiento, composicion del dataset ni evaluacion de alucinacion.
- Idiomas soportados no disponibles; no debe asumirse soporte multilingue.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; conviene citar el repositorio original.
- El checkpoint depende del entorno y del codigo de entrenamiento del autor; sin ellos, la reproducibilidad es limitada.
- Los datos de fecha del repositorio (creado y actualizado en 2026) deben tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-grpo-g4
- Checkpoint de partida (BC): https://huggingface.co/aegean-ai/minivla-clawgrab-bc
- Pagina del autor sobre GRPO para VLA: https://aegean.ai/aiml-common/lectures/vla/grpo-vla
