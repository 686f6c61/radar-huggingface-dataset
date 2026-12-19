# easyminnn/univtac-lift-bottle-pt40k-lr5e5-wu500-preserve-s4-bs256-5k

## Resumen

`univtac-lift-bottle-pt40k-lr5e5-wu500-preserve-s4-bs256-5k` es un checkpoint de politicas (policy) para un modelo de robotica tactil entrenado con el framework Cosmos (repositorio `cosmos-framework`, rama `alin-dev`), publicado por el usuario `easyminnn` en Hugging Face. Por el nombre y la model card, corresponde a la tarea concreta de "lift bottle" (levantar una botella) dentro del conjunto de tareas UniVTAC, con pesos finales de EMA escritos en la iteracion 5000.

El modelo no es un LLM de proposito general: es una politica de control entrenada con aprendizaje por refuerzo o imitacion en un entorno simulado de manipulacion robotica con percepcion tactil, y se distribuye unicamente como pesos de politica en bf16 en formato de checkpoint de PyTorch DCP (`iter_000005000/model`), sin estado de optimizador.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible asociado a un experimento concreto (40k pasos de preentrenamiento, learning rate 5e-5, warmup 500, batch size 256, 5k iteraciones de ajuste), no de un modelo listo para produccion ni para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de control para manipulacion robotica tactil; framework Cosmos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | PyTorch DCP (checkpoint de `torch.distributed.checkpoint`), bf16, solo pesos de politica EMA |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Los metadatos indican que los pesos son la salida de `FinalEMAWeights` en la iteracion `iter_000005000`, es decir, una media movil exponencial de los pesos de la politica al final del entrenamiento. No se incluye estado del optimizador, lo que sugiere que el artefacto esta pensado solo para inferencia o evaluacion.

El nombre del experimento codifica la configuracion de entrenamiento: preentrenamiento de 40k pasos (`pt40k`), learning rate `5e-5`, warmup de 500 pasos (`wu500`), una variante `preserve-s4`, batch size 256 (`bs256`) y 5k iteraciones de ajuste (`5k`). El entrenamiento se ejecuto en el workspace `/data/jimin/workspace/cosmos-framework-univtac-bs256-20261211` con el framework Cosmos en el commit `b903e790b5e76ecc11e06003b60994137860e930` de la rama `alin-dev`. No se especifican el numero de tokens, la composicion del dataset, ni si se empleo RLHF, DPO u otro esquema de optimizacion.

## Capacidades

- Control de politica para la tarea robotica concreta "lift bottle" en el entorno UniVTAC.
- Percepcion tactil integrada en el bucle de control (por el nombre `univtac` y la referencia a `cosmos3-tactile-wam`).
- Inferencia de acciones a partir de observaciones, en el marco del framework Cosmos.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni multilingue.

## Casos de uso

- Reproduccion de experimentos de investigacion en manipulacion robotica tactil: cargar los pesos EMA en el framework Cosmos para evaluar la politica en la tarea "lift bottle" y comparar con otras variantes del mismo barrido.
- Evaluacion comparativa de configuraciones de entrenamiento: el nombre del checkpoint permite contrastar el efecto de `pt40k`, `lr5e5`, `wu500`, `preserve-s4` y `bs256` frente a otros checkpoints del mismo autor.
- Punto de partida para ajuste fino en tareas de agarre y elevacion de objetos similares, reutilizando los pesos de politica como inicializacion.
- Analisis de politicas EMA frente a pesos no promediados: al publicarse solo los pesos EMA finales, sirve para estudiar la estabilidad del entrenamiento en la iteracion 5000.
- Integracion en pipelines de simulacion robotica del framework Cosmos para validar el comportamiento de la politica antes de transferirla a un entorno real.
- Docencia y formacion en robotica tactil: ejemplo reproducible de un checkpoint de politica con configuracion de entrenamiento documentada (`config.yaml`, `launch_info.yaml`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,0 GB, pero no se detalla el tamano de los pesos de inferencia ni el numero de parametros.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de artefacto); el despliegue previsto es mediante el framework Cosmos y `torch.distributed.checkpoint`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (politicas tactiles para "lift bottle" en UniVTAC) ni datos de rendimiento para contrastar.

## Limitaciones y advertencias

- El checkpoint esta especializado en una unica tarea ("lift bottle") y no es un modelo de proposito general.
- Solo se publican los pesos de politica EMA finales (bf16, DCP); no hay estado de optimizador, por lo que no es directamente reanudable para continuar el entrenamiento.
- La licencia no esta indicada, por lo que no puede asumirse uso comercial.
- No se documentan sesgos, tasas de alucinacion, limites de contexto ni idiomas; estos conceptos no aplican de forma directa a una politica de control.
- El tamaño del repositorio (32,0 GB) implica requisitos de almacenamiento y descarga considerables.
- La fecha de creacion (2026-12-19) y la ausencia de descargas y likes sugieren un artefacto de investigacion sin validacion externa.
- No hay informacion sobre el entorno de evaluacion ni sobre transferencia a robot real.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-lift-bottle-pt40k-lr5e5-wu500-preserve-s4-bs256-5k
- Codigo del framework: https://github.com/jiminlx/cosmos-framework (rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`)
