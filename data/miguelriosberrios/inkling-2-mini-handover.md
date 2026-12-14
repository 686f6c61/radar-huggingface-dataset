# miguelriosberrios/inkling-2-mini-handover

## Resumen

Inkling-2-Mini workflow adapter es un adaptador LoRA de rango 16 publicado por el usuario miguelriosberrios sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo completo, sino de un ajuste fino orientado a tareas de compilación de flujos de trabajo y ejecución de código en QuickJS, desarrollado en el contexto de la competición White Circle Halo (track ft-inkling). El adaptador se entrena sobre las capas 6 a 17 en las proyecciones q/k/v/o y se sirve mediante vLLM con soporte LoRA.

El repositorio tiene un tamano de 0.0 GB, lo que confirma que solo contiene los pesos del adaptador y su configuracion, no los pesos del modelo base. La model card describe un ajuste con semilla 44, dos epocas y tasa de aprendizaje 0.0003, con calculo de perdida unicamente sobre la respuesta final del asistente. El autor reporta mejoras medidas en dos tareas concretas (compilador de workflows y ejecutor de codigo QuickJS) mediante una evaluacion pareada en frio sobre las semillas 12 a 17.

La relevancia de esta ficha es limitada fuera del contexto de la competicion: se trata de un artefacto experimental con cero descargas y cero likes en el momento de la consulta, sin datos publicos sobre el modelo base mas alla de su identificador. La informacion disponible no permite caracterizar el modelo base en cuanto a arquitectura, parametros o contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de atencion) sobre modelo base no especificado; rango 16, alpha 32 en el ajuste nativo, exportado a rango y alpha 16 |
| Parametros totales | no disponible (solo se publica el adaptador, no los pesos base) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el despliegue indicado es vLLM con LoRA) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones q/k/v/o de las capas 6 a 17 del modelo base. Segun la model card, la exportacion del adaptador de la PR #407 de Halo absorbe la escala en la matriz B y escribe 96 tensores de motor a rango y alpha 16. El ajuste nativo cubre q/k/v/o en esas capas; el evaluador sirve el adaptador como `ink-adapter` con `--enable-lora --max-loras 2 --max-lora-rank 16 --lora-target-modules qkvr wo_ud`.

El entrenamiento uso semilla 44, dos epocas y tasa de aprendizaje 0.0003, con calculo de perdida solo sobre la respuesta final del asistente. El conjunto de entrenamiento es `miguelriosberrios/inkling-2-mini-handover-train` en la revision `70b732060044eea324d44e7b617631ab80b98254`, y el de evaluacion `miguelriosberrios/inkling-2-mini-handover-eval` en la revision `fd9439c84dba8c06186275ce15b1855802bdd52b`. El autor indica que el ajuste se realizo "improved using Qwen", sin mas detalle sobre el papel de Qwen en el proceso. El entrenamiento uso el header de esfuerzo por defecto 0.9, mientras que la evaluacion uso esfuerzo none (header 0).

## Capacidades

- Generacion de texto condicionada al adaptador sobre el modelo base Inkling-2-Mini.
- Compilacion de flujos de trabajo (workflow compiler): segun la model card, el adaptador mejora la tasa de runs aprobados por cada 300 de 238.00 a 267.50 en esta tarea.
- Ejecucion de codigo en QuickJS: mejora de 221.00 a 279.67 runs aprobados por cada 300.
- Recuperacion de escritor nativo: el adaptador elimina los turnos de recuperacion del escritor nativo que el modelo base necesitaba ante respuestas iniciales vacias (609 y 604 turnos en modo workflow y codigo respectivamente para el modelo base, cero para el adaptador).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el contexto de competicion sugiere tareas de multiples pasos, pero no se documenta.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Evaluacion de adaptadores LoRA en competiciones de agentes: el adaptador sirve como referencia reproducible para comparar tecnicas de ajuste fino en tareas de compilacion de workflows, con intervalos de confianza pareados publicados.
- Compilacion automatica de flujos de trabajo: el adaptador esta ajustado para que scripts de entrenamiento compilen al primer intento, pasen diez mundos de entrenamiento y se ejecuten en QuickJS; puede usarse como componente en pipelines que generan y validan scripts.
- Ejecucion de codigo en sandbox QuickJS: la mejora reportada en el ejecutor de codigo QuickJS (+58.67 runs por 300) lo hace adecuado para entornos que necesitan generar y ejecutar codigo JavaScript en un runtime embebido.
- Investigacion sobre recuperacion de escritor nativo: el adaptador elimina los turnos de recuperacion del escritor nativo, lo que resulta util para estudiar el comportamiento del modelo base ante respuestas vacias.
- Reproducibilidad de evaluaciones pareadas: el autor publica el comando de evaluacion con semillas 12 a 17 y hashes SHA-256 de los ficheros, lo que permite replicar la comparacion en entornos de investigacion.
- Despliegue con vLLM y LoRA multiple: el adaptador se sirve con `--max-loras 2 --max-lora-rank 16`, lo que permite mantener el adaptador junto al modelo base en un mismo servidor vLLM para comparaciones A/B.
- Verificacion de integridad de artefactos: los hashes SHA-256 publicados permiten validar la cadena de custodia del adaptador en pipelines de evaluacion automatizada.

## Benchmarks y rendimiento

La model card reporta resultados pareados sobre las semillas 12 a 17 (evaluacion en frio):

| Tarea | Modelo base (runs por 300) | Adaptador limpio | Ganancia pareada | Intervalo 95% pareado |
|---|---:|---:|---:|---|
| Compilador de workflows | 238.00 | 267.50 | +29.50 | +20.83 a +38.17 |
| Ejecutor de codigo QuickJS | 221.00 | 279.67 | +58.67 | +46.50 a +71.00 |

El autor advierte que las puntuaciones de confirmacion usadas para elegir el checkpoint sobreestiman la puntuacion esperada, y que la puntuacion reportada es una evaluacion pareada en frio separada sobre las semillas 12 a 17, con las seis semillas replicando el mismo bloque. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; el adaptador LoRA en si ocupa un espacio minimo (repositorio de 0.0 GB), pero requiere cargar el modelo base completo.
- GPU recomendadas: no disponible para el modelo base; la model card exige la imagen dedicada Halo vLLM 1.3.0 (`sha256:32b9c4ef43570bf342f979e51d1117df16c634713e8d3021097e896911c9c542`) con soporte LoRA.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-loras 2 --max-lora-rank 16 --lora-target-modules qkvr wo_ud`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini workflow adapter | no disponible (adaptador LoRA) | no disponible | +29.50 y +58.67 runs por 300 en compilador y QuickJS | apache-2.0 | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 238.00 y 221.00 runs por 300 en compilador y QuickJS | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se evalua unicamente en dos tareas especificas (compilador de workflows y ejecutor QuickJS) y sobre las semillas 12 a 17; la generalizacion a otros dominios no esta documentada.
- El autor advierte explicitamente que las puntuaciones de confirmacion usadas para seleccionar el checkpoint sobreestiman la puntuacion esperada; solo la evaluacion pareada en frio es valida como medida.
- El adaptador requiere una imagen Docker concreta de Halo vLLM 1.3.0 y un fork publico del repositorio, lo que limita la portabilidad a entornos estandar.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- No se publican datos sobre el modelo base (arquitectura, parametros, contexto, idiomas), lo que impide evaluar su idoneidad para produccion.
- El repositorio tiene cero descargas y cero likes, y fue creado el 2026-12-14, por lo que no existe validacion independiente de los resultados reportados.
- La licencia apache-2.0 aplica al adaptador; las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` no se detallan en la informacion disponible.
- El uso de la etiqueta `halo` y la dependencia de una competicion concreta sugieren que el artefacto esta pensado para evaluacion experimental, no para despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/miguelriosberrios/inkling-2-mini-handover
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/miguelriosberrios/inkling-2-mini-handover-train
- Dataset de evaluacion: https://huggingface.co/datasets/miguelriosberrios/inkling-2-mini-handover-eval
- Repositorio Halo (receta de entrenamiento y serving): https://github.com/miguelrios/halo/tree/ft-inkling-handover/recipe/inkling
- Divulgaciones de seleccion y compilacion: https://github.com/miguelrios/halo/blob/ft-inkling-handover/competition/SUBMISSION.md#limits
