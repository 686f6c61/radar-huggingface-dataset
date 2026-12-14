# mcbelotti/inkling2-mini-eager-edit-lora

## Resumen

Inkling-2-Mini eager-edit LoRA es un adaptador de bajo rango (LoRA) entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo orientado a tareas de agente de programacion. Lo desarrolla el usuario mcbelotti en el marco de la White Circle Halo Competition, en la pista `ft-inkling`, y su proposito es modificar el comportamiento del agente para que edite los ficheros antes durante una sesion de depuracion, en lugar de pasar muchas rondas razonando y leyendo contexto antes de aplicar un cambio.

El problema que aborda es concreto: segun la model card, el modelo base tiende a redactar el arreglo dentro de su razonamiento y a seguir leyendo durante muchas interacciones antes de editar el fichero. Este adaptador reduce el numero de turnos hasta la primera edicion y el numero de borradores de la funcion previos al cambio, a costa de una ligera perdida de tasa de exito en las tareas de evaluacion.

El adaptador es de rango 16 con alpha 32, se aplica sobre las proyecciones de atencion y se ha entrenado con SFT de tipo step-only sobre 435 filas y 2 epocas en una GPU B200. Se distribuye en formato PEFT y en un export compatible con vLLM, bajo licencia Apache 2.0. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre el modelo base thinkingmachines/Inkling-2-Mini; rango 16, alpha 32, aplicado a las proyecciones de atencion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato PEFT (`peft/`) y export para vLLM (`vllm/`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 insertado en las proyecciones de atencion del modelo base Inkling-2-Mini. No se especifica en la informacion disponible la arquitectura interna del modelo base (transformer, MoE u otra), su numero de parametros ni la composicion de su dataset de preentrenamiento. El adaptador en si no introduce cambios estructurales en el modelo: modifica los pesos de atencion mediante las matrices de bajo rango habituales en PEFT.

El entrenamiento se realizo con SFT de tipo step-only en el framework Halo: cada fila del dataset consiste en un historial de agente que el modelo lee sin gradientes mas la unica respuesta que se entrena. Se usaron 435 filas durante 2 epocas en una unica GPU B200. El dataset de entrenamiento es mcbelotti/inkling2-mini-step-only-sft. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas adicionales de alineamiento.

## Capacidades

- Edicion temprana de ficheros en flujos de agente de programacion: reduce el turno de la primera edicion de 28.7 a 21.3 y los borradores de la funcion previos a la primera edicion de 10.6 a 5.5.
- Reduccion del consumo de tokens: los tokens escritos por ejecucion bajan de 28.5k a 12.5k, y los turnos de 43.0 a 33.1.
- Razonamiento y generacion de codigo heredados del modelo base Inkling-2-Mini (no se detallan capacidades especificas del base en la informacion disponible).
- Compatibilidad con tool calling y agentes multi-paso: el adaptador se ha entrenado sobre historiales de agente, por lo que opera en ese paradigma, aunque la model card no detalla el esquema exacto de herramientas.
- Despliegue en vLLM con `--enable-lora` y `--lora-modules`, sirviendo el adaptador junto al modelo base.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Depuracion automatizada de repositorios: el agente recibe un fallo, localiza el fichero afectado y aplica el parche en menos turnos que el modelo base, lo que reduce el coste por tarea en pipelines de CI que invocan al agente.
- Reduccion de coste en agentes de codigo en produccion: al bajar de 28.5k a 12.5k tokens escritos por ejecucion, el gasto en tokens de salida y la latencia por tarea disminuyen de forma medible.
- Integracion en entornos con presupuesto de contexto limitado: al necesitar menos turnos (33.1 frente a 43.0), el historial de conversacion crece mas despacio y se aprovecha mejor la ventana de contexto del modelo base.
- Correccion de errores en tareas de mantenimiento: util en escenarios donde el agente debe leer varios ficheros y aplicar un cambio puntual; el adaptador prioriza la edicion sobre la lectura prolongada.
- Servicio de inferencia con vLLM: se puede desplegar el adaptador junto al base mediante `--enable-lora` y exponerlo como un modulo LoRA adicional, permitiendo comparar el comportamiento base y el adaptado en el mismo servidor.
- Evaluacion comparativa de estrategias de agente: el adaptador sirve como referencia para medir el compromiso entre velocidad de edicion y tasa de exito en tareas de programacion, con un conjunto de evaluacion publico.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre 53 tareas de evaluacion y 3 repeticiones por ejecucion:

| Metrica (por ejecucion, 53 tareas, 3 repeticiones) | Base | Adaptador |
|---|---|---|
| Tareas superadas, de 53 | 26.7 | 24.0 |
| Turno de la primera edicion | 28.7 | 21.3 |
| Borradores de la funcion antes de la primera edicion | 10.6 | 5.5 |
| Turnos | 43.0 | 33.1 |
| Tokens escritos | 28.5k | 12.5k |

El coste del adaptador es de aproximadamente 2.7 tareas de 53 en tasa de exito, segun la propia model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponible para el modelo base; el entrenamiento del adaptador se realizo en una unica NVIDIA B200.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con `--enable-lora --lora-modules eager-edit=<path>/vllm` y la revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`, sobre la imagen de Inkling 2 para vLLM de Halo. Tambien se distribuye en formato PEFT para cargar con la libreria `peft`.
- Latencia y throughput estimados: no disponibles; la reduccion de turnos y tokens sugiere un menor coste por tarea, pero no se publican cifras de latencia.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador se puede comparar con el propio modelo base Inkling-2-Mini sin adaptador, cuyos resultados en la evaluacion de 53 tareas se recogen en la tabla de benchmarks: el adaptador reduce turnos y tokens a costa de una menor tasa de exito. No hay datos de otros adaptadores de la misma competicion ni de modelos de agente de codigo alternativos.

## Limitaciones y advertencias

- Perdida de tasa de exito: el adaptador supera 24.0 de 53 tareas frente a 26.7 del base, una caida de aproximadamente 2.7 tareas por ejecucion.
- Sesgo hacia la edicion temprana: al forzar ediciones antes, puede aplicar cambios con menos contexto leido, lo que en tareas complejas puede producir parches incompletos o incorrectos.
- Ambito limitado: entrenado con solo 435 filas y 2 epocas sobre un unico dataset; su comportamiento fuera de la distribucion de entrenamiento no esta caracterizado.
- Dependencia del modelo base: hereda las limitaciones, sesgos y riesgos de alucinacion de thinkingmachines/Inkling-2-Mini, no documentados en la informacion disponible.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base antes de desplegarlo en produccion.
- Madurez: el repositorio no registra descargas ni likes y no se indica pipeline; debe considerarse un adaptador experimental de competicion.
- El despliegue en vLLM exige una revision concreta del modelo base y la imagen especifica de Halo, lo que limita la portabilidad a otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcbelotti/inkling2-mini-eager-edit-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/mcbelotti/inkling2-mini-step-only-sft
- Dataset de evaluacion: https://huggingface.co/datasets/mcbelotti/inkling2-mini-eager-edit-eval
- Framework Halo: https://github.com/whitecircle/halo
