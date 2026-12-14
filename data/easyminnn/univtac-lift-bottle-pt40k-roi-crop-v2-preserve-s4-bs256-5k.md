# easyminnn/univtac-lift-bottle-pt40k-roi-crop-v2-preserve-s4-bs256-5k

## Resumen

`univtac-lift-bottle-pt40k-roi-crop-v2-preserve-s4-bs256-5k` es un checkpoint de pesos finales (EMA, iteracion 5000) publicado por el usuario `easyminnn` en Hugging Face. Por la nomenclatura, el contenido del README y la ruta de entrenamiento (`cosmos3-tactile-wam/univtac/...`), se trata de una politica de aprendizaje por refuerzo o imitacion para robotica manipulativa con percepcion tactil, entrenada sobre el framework Cosmos (repositorio `cosmos-framework`, rama `alin-dev`, commit `b903e790`). El nombre sugiere una tarea concreta de manipulacion ("lift bottle", levantar una botella) con preprocesado ROI-crop y un esquema de preservacion de senal (`preserve`), entrenada con batch size 256 durante 5000 iteraciones sobre un checkpoint previo de 40k pasos.

No es un modelo de lenguaje: no hay tokenizer, ni ventana de contexto, ni capacidades de generacion de texto. Es un artefacto de investigacion (pesos de politica) de 32 GB en formato torch DCP (Distributed Checkpoint) en bf16, sin estado del optimizador. La model card es minima y no documenta arquitectura, datos, licencia ni idiomas. Cualquier evaluacion de sus capacidades requiere cargar el codigo del framework y el entorno de simulacion o robot correspondiente.

Su relevancia es acotada: sirve como referencia reproducible de un experimento de robotica con tacto dentro de la familia Cosmos, pero no es un modelo listo para produccion ni para uso general. La ausencia de licencia explicita y de documentacion limita seriamente su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de robotica dentro del framework Cosmos; presumiblemente transformer, no confirmado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos publicados en bf16 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | torch DCP (Distributed Checkpoint), bf16, solo pesos EMA de politica |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna. El checkpoint se genero con el componente `FinalEMAWeights` del framework Cosmos (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`), lo que implica un entrenamiento con media movil exponencial de los pesos y sin estado del optimizador en la exportacion. La ruta de ejecucion (`cosmos3-tactile-wam/univtac/...`) apunta a un modelo de accion mundial (world-action model) con entrada tactil, orientado a control de robot.

El nombre codifica la configuracion del run: tarea "lift bottle", checkpoint de partida de 40k pasos, preprocesado ROI-crop v2, esquema `preserve` con `s4`, batch size 256 y 5000 iteraciones adicionales. No se especifican el numero de tokens o transiciones, la composicion del dataset, ni si hubo RLHF, DPO o aprendizaje por imitacion. Los ficheros `config.yaml` y `launch_info.yaml` mencionados en la model card contenian presumiblemente esos detalles, pero no se han proporcionado.

## Capacidades

- Control de robot manipulativo para la tarea especifica de levantar una botella, segun la nomenclatura del checkpoint.
- Percepcion tactil integrada (familia "tactile-wam"), aunque no se detalla el tipo de sensor ni la modalidad exacta.
- No dispone de generacion de texto, razonamiento simbolico, codigo ni matematicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica.
- No se documentan modos especiales (thinking, vision general, audio).

## Casos de uso

- Reproduccion de experimentos de robotica: cargar el checkpoint con el framework Cosmos en el commit indicado para replicar el entrenamiento y evaluar la politica en el mismo entorno de simulacion.
- Baseline para comparativas internas: servir como punto de referencia (iteracion 5000 sobre un modelo de 40k pasos) frente a nuevos runs con distintas configuraciones de ROI-crop o `preserve`.
- Investigacion en manipulacion tactil: analizar como la senal tactil influye en la politica de agarre y elevacion de objetos deformables o de forma compleja como una botella.
- Estudio de estabilidad de entrenamiento: al ser pesos EMA finales, permite comparar la politica promediada frente a checkpoints intermedios y medir varianza en exito de la tarea.
- Fine-tuning sobre tareas similares: partir de estos pesos para adaptar la politica a otras tareas de pick-and-place, siempre que la licencia lo permita (actualmente no declarada).
- Docencia y divulgacion: ejemplo practico de pipeline completo (entrenamiento, EMA, exportacion DCP) en un curso de robotica o aprendizaje por refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 32 GB, por lo que la carga completa en bf16 requiere al menos ese orden de memoria, mas overhead del framework y del entorno de simulacion.
- GPU recomendadas: no documentadas. Por tamano, previsiblemente A100 80 GB o H100 para carga completa; no confirmado.
- Cabe en GPU de consumo: no confirmado; probablemente no en configuraciones de 24 GB sin cuantizacion o sharding, dado el tamano del checkpoint.
- Opciones de despliegue: el framework Cosmos (repositorio `jiminlx/cosmos-framework`, rama `alin-dev`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma familia, tamano o tarea con datos verificables.

## Limitaciones y advertencias

- Artefacto de investigacion: no es un modelo de proposito general ni esta pensado para produccion.
- Licencia no declarada: no se puede asumir uso comercial; la reutilizacion queda en un limbo legal hasta que el autor la especifique.
- Documentacion minima: sin arquitectura, datos, metricas ni instrucciones de uso mas alla de las rutas del framework.
- Dependencia fuerte del codigo: requiere el commit exacto del framework Cosmos y el entorno de entrenamiento original para funcionar correctamente.
- Tarea muy especifica ("lift bottle"): el rendimiento fuera de ese escenario es desconocido y probablemente pobre.
- Sin estado del optimizador: no permite reanudar el entrenamiento tal cual; solo sirve para inferencia o fine-tuning desde cero del optimizador.
- Riesgo de sobreajuste al simulador o al setup de laboratorio original, no evaluado.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-14) en los metadatos: posible inconsistencia del repositorio que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-lift-bottle-pt40k-roi-crop-v2-preserve-s4-bs256-5k
- Codigo del framework: https://github.com/jiminlx/cosmos-framework (rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`)
- Paper, blog o demo: no disponible
