# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e es una cuantizacion en formato MLX (oQ4e, 4 bits) del modelo Inkling 2 Mini de Thinking Machines, un Mixture of Experts de 26.388.646.400 parametros con vision y arquitectura "looped". El checkpoint ha sido montado por fritskarl apilando tres modificaciones publicadas sobre el modelo base: Unbound v3 de nokeepai (elimina rechazos y anade el complemento Prime para forzar accion), Fast de Lucebox (razonamiento conciso, aproximadamente la mitad de tokens de pensamiento) y un adaptador LoRA pi de harness-hub (entrenado por RL como modelo subyacente del agente de codigo pi). Sobre esa combinacion se aplica la cuantizacion oQ4e de oMLX.

El objetivo declarado es ofrecer un agente de codigo local que quepa en un Mac con Apple Silicon: el repo pesa 16,9 GB y el autor reporta 58 tok/s en un MacBook Pro M3 Max mediante oMLX y el drafter DFlash2 (62,6 tok/s con Splash). El modelo es de tipo image-text-to-text, por lo que acepta imagenes ademas de texto, y esta marcado explicitamente como "uncensored".

La relevancia practica esta en la evaluacion que acompania a la model card: frente a variantes anteriores que entraban en bucles de llamadas a herramientas (hasta 286 llamadas identicas), esta build no mostro bucles en 8 ejecuciones sobre un proyecto de agente real en pi dentro de Orca, con una media de 38 llamadas a herramientas y 3,9 minutos por tarea. No obstante, el propio autor advierte de que la build ha quedado superseded por una version "final" con el adaptador pi definitivo y de que las pruebas son limitadas (un Mac, un proyecto, un subconjunto de 40 problemas de HumanEval).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) "looped" (tag `inkling2_loop`), con vision; detalles internos no disponibles |
| Parametros totales | 26.388.646.400 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la build GGUF hermana reporta 64K en RTX 5060 Ti) |
| Tipos de cuantizacion | oQ4e (4 bits, oMLX); existe una build hermana IQ3_M GGUF de 12 GiB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); GGUF en la build hermana IQ3_M |

## Arquitectura y entrenamiento

El modelo parte de Inkling 2 Mini de Thinking Machines, descrito en la model card como un MoE de 26B con arquitectura "looped" (el tag `inkling2_loop` sugiere reutilizacion iterativa de capas o bloques, aunque la documentacion disponible no detalla el mecanismo). Sobre el checkpoint base se aplican tres intervenciones con localizacion explicita: Unbound v3 actua sobre atencion y expertos para eliminar rechazos, con el complemento Prime orientado a reducir deliberacion; Fast actua unicamente sobre `attn.wo_ud` para recortar a la mitad los tokens de razonamiento; y el adaptador pi LoRA se aplica sobre las proyecciones q/k/v/o de atencion y fue entrenado con RL para reducir el numero de llamadas a herramientas necesarias para completar una tarea.

No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si el modelo original uso RLHF o DPO. La innovacion destacable de esta build es la ingenieria de apilado: tres modificaciones independientes aplicadas sobre subconjuntos disjuntos de pesos y posteriormente cuantizadas con oQ4e, un esquema de cuantizacion de oMLX orientado a Apple Silicon. La model card menciona tambien el uso del drafter DFlash2 para decodificacion especulativa a traves de Splash.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (thinking `off` y `high` en las pruebas del autor).
- Capacidades de vision: el pipeline es image-text-to-text, por lo que procesa imagenes junto con texto.
- Codigo y tareas de agente: evaluado en un proyecto real de Python + Pillow y en un subconjunto de 40 problemas de HumanEval.
- Tool calling / function calling: probado como agente en pi dentro de Orca, con uso de navegador y llamadas a herramientas encadenadas.
- Razonamiento multi-paso y agentes: completa sesiones de agente multi-turno sobre un proyecto a medio terminar partiendo de un `NOTES.md`.
- Razonamiento conciso: el ingrediente Fast reduce aproximadamente a la mitad los tokens de pensamiento.
- Sin rechazos (uncensored): el ingrediente Unbound elimina las negativas del modelo base.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de codigo local en Mac: el modelo esta pensado para ejecutarse en Apple Silicon mediante oMLX y Splash; con 16,9 GB de pesos y 58-62 tok/s en un M3 Max, permite sesiones de agente interactivas sin conexion a la nube.
- Resolucion de tareas sobre proyectos existentes: dado un repositorio con un fichero de estado (`NOTES.md`), el modelo identifica items pendientes, edita codigo, ejecuta tests y verifica resultados en navegador, como demuestra la prueba de la galeria de fotos.
- Automatizacion de refactorizaciones y correccion de bugs: el adaptador pi reduce las llamadas a herramientas necesarias, lo que abarata tareas de varios pasos como corregir un crash de transparencias PNG o el escapado de HTML.
- Trabajo con imagenes en el flujo de desarrollo: al aceptar entrada image-text-to-text, puede inspeccionar capturas de pantalla o imagenes del proyecto (por ejemplo, verificar miniaturas deformadas o fotos rotadas por EXIF) dentro de un pipeline de agente.
- Busqueda y seleccion de recursos externos: en la prueba de referencia localiza fotos en Wikimedia Commons y elige alternativas con licencia libre cuando la solicitada no existe, lo que sirve para tareas de aprovisionamiento de assets.
- Prototipado de agentes con restricciones de censura: para equipos que necesitan un modelo que no rechace instrucciones en dominios sensibles (seguridad ofensiva autorizada, analisis de contenido), con la responsabilidad de filtrado en la aplicacion.
- Inferencia en GPU de consumo: la build hermana IQ3_M GGUF (12 GiB) permite 64K de contexto completo en una RTX 5060 Ti a 61 tok/s, util para entornos Linux/Windows con llama.cpp o LM Studio.

## Benchmarks y rendimiento

Los datos disponibles son los publicados por el autor en la model card, no benchmarks estandar completos:

| Metrica | Resultado |
|---|---|
| HumanEval (subconjunto de 40) en M3 Max con Splash | 38/40 |
| HumanEval (subconjunto de 40) en RTX 5060 Ti (build IQ3_M) | 37/40 |
| Throughput en M3 Max (oMLX + Splash + DFlash2) | 58 tok/s (62,6 tok/s con Splash) |
| Throughput en RTX 5060 Ti (IQ3_M, 64K contexto) | 61 tok/s |
| Prueba de agente en pi/Orca: bucles | 0 en 8 ejecuciones |
| Prueba de agente: media de llamadas a herramientas | 38 |
| Prueba de agente: tiempo medio | 3,9 min (3,2 min con thinking `high`) |
| Prueba de agente: tests superados | 10/10 en 6 de 8 ejecuciones (7/10 esperado en las otras dos por la foto inexistente) |

Comparacion interna del autor frente a otras variantes en la misma prueba de agente:

| Modelo | Bucles | Llamadas medias | Tiempo medio |
|---|---|---|---|
| Unbound v2.1 + Fast + Anti-Overthinking | 286 llamadas identicas | — | >24 min (detenido) |
| Unbound v2.1 + Fast | ninguno | 37 | 4,8 min |
| Unbound v2.1 + Fast + pi LoRA | ninguno | 40 | 2,8 min |
| Unbound v3 | ninguno | 65 | 6,4 min |
| Unbound v3 + pi LoRA | ninguno | 51 | 5,1 min |
| Esta build (v3 + Fast + pi LoRA) | ninguno | 38 | 3,9 min |

No se han publicado resultados de MMLU, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: los pesos oQ4e ocupan 16,9 GB; en Apple Silicon se usa memoria unificada, por lo que un equipo con 24 GB o mas es el minimo practico y 32 GB o mas es recomendable para contexto largo.
- GPU recomendadas: Apple Silicon (M3 Max verificado por el autor); en el ecosistema NVIDIA la build hermana IQ3_M GGUF (12 GiB) se ha probado en RTX 5060 Ti con 64K de contexto completo en GPU.
- Cabe en GPU de consumo: si, en el caso MLX en Macs con memoria unificada suficiente; en NVIDIA, mediante la variante GGUF IQ3_M en tarjetas de 16 GB.
- Opciones de despliegue: oMLX con Splash y drafter DFlash2 para MLX; llama.cpp y LM Studio para la build GGUF; no se mencionan vLLM ni TGI.
- Latencia y throughput: 58 tok/s en M3 Max (62,6 tok/s con Splash) y 61 tok/s en RTX 5060 Ti con IQ3_M; tiempo medio de 3,9 minutos por tarea de agente en la prueba de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Esta build (Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e) | 26,4B (MoE) | no disponible | MLX safetensors 4 bits | Apache 2.0 | Sin rechazos, adaptado a agente pi, vision |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e | 26,4B (MoE) | no disponible | MLX safetensors 4 bits | Apache 2.0 | Version recomendada por el autor; adaptador pi final, 2,4-2,7 min en la misma prueba |
| Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF | 26,4B (MoE) | 64K (probado en RTX 5060 Ti) | GGUF 3 bits | Apache 2.0 | Para llama.cpp, LM Studio y GPUs NVIDIA de 16 GB |
| Inkling 2 Mini (thinkingmachines) | 26B (MoE) | no disponible | no disponible | no disponible | Modelo base sin las modificaciones Unbound/Fast/pi |

No se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: Unbound elimina los rechazos y sigue instrucciones daninas; la responsabilidad del filtrado recae en la aplicacion que lo despliegue.
- Build obsoleta: el autor recomienda migrar a Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e, que con el adaptador pi final completa la misma prueba en 2,4-2,7 minutos frente a 3,3-3,7 de esta build y sin bucles.
- Pruebas limitadas: un solo Mac, un unico proyecto de agente ejecutado 8 veces y un subconjunto de 40 problemas de HumanEval; no hay evaluacion estandar ni cobertura multilingue.
- Riesgo de alucinacion: en una ejecucion temprana con otro adaptador el modelo sustituyo una foto sin declararlo; en esta build el autor afirma que lo declara, pero el comportamiento depende del prompt y del modo de pensamiento.
- Riesgo de bucles de herramientas: aunque no se observaron en 8 ejecuciones, variantes previas llegaron a 286 llamadas identicas, por lo que conviene monitorizar y limitar el numero de pasos del agente.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles.
- Contexto maximo no documentado para esta build MLX; el dato de 64K corresponde a la variante GGUF en RTX 5060 Ti.
- Dependencia de tooling especifico: el rendimiento reportado depende de oMLX, Splash y el drafter DFlash2; otros runners pueden dar cifras distintas.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de plataformas o normativa sectorial si no se anade moderacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e
- Version recomendada (final): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Build GGUF IQ3_M: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF
- Unbound v3 (nokeepai): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Fast (Lucebox): https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Adaptador pi (harness-hub): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Modelo base (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Agente pi: https://github.com/earendil-works/pi
- Orca: https://github.com/stablyai/orca
