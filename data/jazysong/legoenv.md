# JazySong/LegoEnv

## Resumen

LegoEnv es una familia de tres checkpoints de ajuste fino construidos sobre la serie Qwen3 de 27B (Qwen3.5-27B, Qwen3.6-27B y Qwen3.8-27B), desarrollados por JazySong en el marco del trabajo *LegoEnv: Self-Evolving Agentic Environments via Modular Recombination* (arXiv:2611.01834). El objetivo no es un modelo de proposito general, sino especializar modelos densos de 27B en el uso de herramientas y la operacion de entornos agénticos: llamadas a funciones, razonamiento multi-paso y ejecucion de tareas con verificacion programatica.

La relevancia del artefacto esta en la receta: entornos generados de forma auto-evolutiva mediante recombinacion modular, sobre los que se entrena con SFT (hasta 6.110 trayectorias) y GRPO con recompensa binaria de un verificador del propio entorno, sin modelo de recompensa ni juez externo. Los tres checkpoints son de parametros completos en safetensors, conservan el tokenizer y la plantilla de chat del modelo base y heredan su licencia Apache-2.0.

El checkpoint mas capaz es `qwen3.8-27b-grpo`, que sube AutomationBench de 37,6 a 40,3, MCP-Mark de 73,2 a 77,6 y BFCL v4 de 71,0 a 72,0 respecto a su base. El salto mas espectacular, sin embargo, es el de `qwen3.5-27b-sft` en AutomationBench: de 3,2 a 23,2. El repositorio ocupa 273,6 GB, coherente con tres checkpoints completos de 27B en precision de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3.5/3.6/3.8-27B); detalles internos no disponibles |
| Parametros totales | 27B por checkpoint (3 checkpoints en el repositorio) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 64K tokens (longitud de secuencia de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos completos en safetensors) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (heredada de los modelos base Qwen3) |
| Formato de pesos | safetensors (parametros completos, con tokenizer y plantilla de chat del base) |

## Arquitectura y entrenamiento

Los checkpoints parten de tres modelos densos Qwen3 de 27B y se entrenan con parametros completos. La receta SFT usa batch global 32, learning rate pico 1e-5 con decaimiento coseno, secuencias de 64K tokens y tres epocas. Un detalle poco habitual: se conserva el razonamiento del profesor a lo largo de los turnos y se excluyen de la loss los turnos del asistente que recibieron una respuesta de herramienta 4xx, de modo que el modelo no aprende de interacciones fallidas. `qwen3.5-27b-sft` se entrena sobre el corpus de la ronda 1 mas una muestra de 3.000 (5.229 trayectorias, paso 489); `qwen3.6-27b-sft` sobre el corpus de la ronda 2 (6.110 trayectorias, paso 570).

El tercer checkpoint, `qwen3.8-27b-grpo`, se obtiene por GRPO desde el base sin modificar: tamano de grupo 8, temperatura 1.0, dos epocas sobre 1.516 prompts y recompensa puramente programatica del verificador del entorno (sin reward model ni LLM juez), hasta el paso 200. La innovacion metodologica esta en los entornos: LegoEnv los genera de forma auto-evolutiva mediante recombinacion modular, lo que permite escalar el numero de tareas verificables sin anotacion humana. No se documentan en la informacion disponible innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Uso de herramientas en formato OpenAI function calling, con la plantilla de chat incluida.
- Razonamiento multi-paso y ejecucion de tareas agénticas de hasta 50 pasos (protocolo de evaluacion AutomationBench).
- Interaccion con servidores MCP (evaluado en MCP-Mark, 127 tareas).
- Llamadas a funciones y seleccion de herramientas (BFCL v4).
- Replay del razonamiento de turnos anteriores: el modelo espera `reasoning_content` en los mensajes del asistente, tal como durante el entrenamiento.
- Entrenamiento especifico para no imitar trayectorias con errores 4xx de herramientas.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Agentes de automatizacion de flujos de trabajo: `qwen3.8-27b-grpo` esta entrenado contra verificadores programaticos y obtiene 40,3 en AutomationBench, por lo que encaja en pipelines donde cada accion se valida automaticamente antes de continuar.
- Integracion con servidores MCP: con 77,6 en MCP-Mark, el checkpoint GRPO es adecuado para asistentes que descubren y ejecutan herramientas expuestas por servidores MCP en produccion.
- Orquestacion de APIs empresariales: el formato OpenAI function calling y la ventana de 64K permiten mantener historiales largos de llamadas y resultados sin truncar el contexto.
- Generacion de trayectorias sinteticas para entrenamiento: los checkpoints SFT, entrenados sobre corpus de entornos auto-evolutivos, pueden usarse como generadores de datos agénticos para destilar modelos menores.
- Evaluacion de entornos y verificadores: sirven como referencia para medir la calidad de un entorno agéntico nuevo comparando la tasa de exito del modelo contra los numeros publicados.
- Investigacion en RL para agentes: la receta GRPO con recompensa binaria de verificador y sin juez es reproducible y sirve de linea base para experimentos de refuerzo sobre uso de herramientas.
- Asistentes de operaciones con herramientas internas: el ajuste para excluir respuestas 4xx de la loss reduce la tendencia a imitar errores de API, util en entornos con APIs inestables.

## Benchmarks y rendimiento

Protocolo: AutomationBench 1.0.6, toolset `api`, 50 pasos, un rollout por tarea con replay del razonamiento de turnos previos; MCP-Mark con 127 tareas; BFCL v4 media ponderada oficial. Medias de una a cuatro evaluaciones (600 tareas en AutomationBench) segun la Tabla 1 del paper.

| Checkpoint | AutomationBench | MCP-Mark | BFCL v4 |
|---|---|---|---|
| Qwen3.5-27B base | 3,2 | 44,9 | 67,6 |
| qwen3.5-27b-sft | 23,2 | 60,0 | 67,6 |
| Qwen3.6-27B base | 16,0 | 42,5 | 63,0 |
| qwen3.6-27b-sft | 32,0 | 68,5 | 72,4 |
| Qwen3.8-27B base | 37,6 | 73,2 | 71,0 |
| qwen3.8-27b-grpo | 40,3 | 77,6 | 72,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud para un denso de 27B: unos 54 GB en BF16, unos 27 GB en FP8 y unos 14-16 GB en cuantizacion de 4 bits, aunque no se han publicado pesos cuantizados para estos checkpoints.
- GPU recomendadas: A100 80 GB o H100 para BF16; L40S o RTX 6000 Ada para FP8; no disponible confirmacion del autor.
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantizacion de 4 bits, que no se distribuye en el repositorio; en BF16 no cabe.
- Despliegue: carga estandar con `transformers`; vLLM, TGI, llama.cpp u Ollama no estan documentados para estos checkpoints.
- Latencia y throughput: no disponibles.
- Almacenamiento: 273,6 GB para el repositorio completo con los tres checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AutomationBench | MCP-Mark | BFCL v4 | Licencia |
|---|---|---|---|---|---|---|
| qwen3.8-27b-grpo (LegoEnv) | 27B | 64K (entrenamiento) | 40,3 | 77,6 | 72,0 | Apache-2.0 |
| Qwen3.8-27B (base) | 27B | no disponible | 37,6 | 73,2 | 71,0 | Apache-2.0 |
| qwen3.6-27b-sft (LegoEnv) | 27B | 64K (entrenamiento) | 32,0 | 68,5 | 72,4 | Apache-2.0 |
| Qwen3.5-27B (base) | 27B | no disponible | 3,2 | 44,9 | 67,6 | Apache-2.0 |

La comparacion mas informativa es contra los propios bases: el ajuste aporta entre +2,7 y +20 puntos en AutomationBench y entre +4,4 y +26 puntos en MCP-Mark. No se dispone de datos de otros modelos agénticos de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara ingles; el rendimiento en castellano no esta evaluado y probablemente sea inferior al de los bases multilingues.
- Riesgo de alucinacion en llamadas a herramientas no visto en entrenamiento: los entornos LegoEnv son sinteticos y pueden no cubrir APIs reales.
- Requiere conservar `reasoning_content` de turnos anteriores; omitirlo degrada el comportamiento respecto al protocolo de evaluacion.
- El repositorio no incluye pesos cuantizados ni scripts de despliegue para vLLM, TGI o llama.cpp.
- La recompensa GRPO es un verificador programatico: el modelo puede sobreajustar a los patrones de verificacion de los 1.516 entornos usados.
- La licencia Apache-2.0 cubre los checkpoints, pero los datos de entrenamiento y el codigo tienen licencias separadas que deben revisarse antes de uso comercial.
- 273,6 GB de repositorio y 27B de parametros implican costes de inferencia y almacenamiento considerables.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/JazySong/LegoEnv
- Dataset: https://huggingface.co/datasets/JazySong/LegoEnv
- Codigo: https://github.com/JazyJiang/LegoEnv
- Paper: https://arxiv.org/abs/2611.01834
