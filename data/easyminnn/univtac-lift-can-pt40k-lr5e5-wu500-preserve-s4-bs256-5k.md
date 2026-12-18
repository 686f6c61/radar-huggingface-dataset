# easyminnn/univtac-lift-can-pt40k-lr5e5-wu500-preserve-s4-bs256-5k

## Resumen

`univtac-lift-can-pt40k-lr5e5-wu500-preserve-s4-bs256-5k` es un checkpoint de pesos finales (EMA, iteracion 5.000) publicado por el usuario `easyminnn` en Hugging Face. Segun la model card, corresponde a un modelo de politica entrenado dentro del framework `cosmos-framework`, en el directorio de trabajo `cosmos-framework-univtac-bs256-20261211`, y esta asociado a una tarea de robotica tactil identificable por el identificador "univtac-lift-can" (levantar una lata con informacion tactil).

No es un modelo de lenguaje generativo: los pesos estan en formato `torch DCP` (Distributed Checkpoint de PyTorch) en bf16, sin estado del optimizador, y el repositorio ocupa 32,0 GB. La model card no incluye informacion sobre arquitectura, parametros, contexto, idiomas ni licencia, por lo que la mayor parte de las especificaciones habituales de una ficha de LLM no estan disponibles.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (incluye `config.yaml` y `launch_info.yaml`) para experimentos de aprendizaje por refuerzo o imitacion en manipulacion robotica con percepcion tactil, no de un modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de politica para el framework cosmos-framework) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (Distributed Checkpoint de PyTorch), bf16, solo pesos de politica EMA |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se indica unicamente que los pesos corresponden a la iteracion `iter_000005000` y que fueron escritos por el componente `FinalEMAWeights`, es decir, son los pesos finales de una media movil exponencial (EMA) de la politica, sin estado del optimizador.

El identificador del run sugiere hiperparametros de entrenamiento: `pt40k` (posible preentrenamiento de 40.000 pasos o tokens), `lr5e5` (learning rate 5e-5), `wu500` (500 pasos de warmup), `preserve-s4` (posible etapa de preservacion o schedule), `bs256` (batch size 256) y `5k` (5.000 iteraciones). Esta interpretacion es inferida del nombre y no esta confirmada en la informacion proporcionada. El codigo asociado es `github.com/jiminlx/cosmos-framework` en el commit `b903e790b5e76ecc11e06003b60994137860e930` (rama `alin-dev`).

## Capacidades

- Politica de control para manipulacion robotica (tarea "lift can", segun el identificador del modelo).
- Percepcion tactil integrada, segun el prefijo "univtac" y la ruta `cosmos3-tactile-wam` de la model card.
- Reproduccion de entrenamiento mediante `config.yaml` y `launch_info.yaml` incluidos en el repositorio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingue.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar los pesos EMA finales con `cosmos-framework` en el commit indicado para replicar la iteracion 5.000 del run.
- Evaluacion de politicas tactiles en simulacion: usar el checkpoint como punto de partida para medir exito en la tarea de levantar una lata.
- Comparacion de checkpoints: contrastar los pesos EMA finales frente a checkpoints intermedios del mismo run para estudiar la estabilidad del entrenamiento.
- Fine-tuning posterior: reanudar el entrenamiento desde estos pesos (sin optimizador) en tareas relacionadas de manipulacion.
- Analisis de hiperparametros: el nombre del run documenta lr, warmup, batch size y pasos, util para estudios ablativos sobre schedules de entrenamiento.
- Publicacion reproducible: el repositorio de 32 GB sirve como artefacto citable de un experimento concreto, con configuracion y comando de lanzamiento incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 32,0 GB, lo que da una cota inferior del espacio en disco necesario; la VRAM dependera del tamano real de la politica y del entorno de simulacion, no documentados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `cosmos-framework` (formato torch DCP); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (politicas tactiles de manipulacion) ni datos de rendimiento que permitan establecer una comparacion.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay datos de arquitectura, parametros, datos de entrenamiento ni evaluacion.
- Licencia no especificada: no puede asumirse uso comercial; contactar con el autor antes de cualquier uso fuera de investigacion.
- Formato de pesos no estandar (torch DCP): requiere el codigo y la version exacta de `cosmos-framework` (commit `b903e790...`, rama `alin-dev`) para cargarlos.
- Solo contiene pesos EMA de politica, sin optimizador: no permite reanudar el entrenamiento de forma identica.
- Especifico de una unica tarea ("lift can"): no es un modelo generalista y no debe evaluarse como LLM.
- Sin informacion sobre sesgos, alucinacion o limitaciones de idioma porque no aplican a un modelo de politica; no obstante, no hay evaluacion de robustez ni de seguridad.
- Repositorio de gran tamano (32 GB) con 0 descargas y 0 likes: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-lift-can-pt40k-lr5e5-wu500-preserve-s4-bs256-5k
- Codigo: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
