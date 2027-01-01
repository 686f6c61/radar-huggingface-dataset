# BurnyCoder/occam-rl-chain-occam-seed17

## Resumen

`BurnyCoder/occam-rl-chain-occam-seed17` es un adaptador LoRA de tipo PEFT entrenado con aprendizaje por refuerzo sobre el modelo base `Qwen/Qwen3.5-0.8B`. Lo desarrolla el usuario BurnyCoder como parte de un estudio exploratorio denominado Occam, cuyo objetivo es evaluar si una senal de recompensa basada en un juez LLM puede penalizar la verbosidad en cadenas de razonamiento aritmetico sin degradar la exactitud de la respuesta final.

La tarea concreta es "chain sum": resolver sumas y restas encadenadas de cuatro terminos (por ejemplo, `51 - 11 + 37 + 14`) mostrando los pasos intermedios y emitiendo la respuesta final dentro de una etiqueta `<answer>`. El adaptador ocupa 0,1 GB en el repositorio, se distribuye en formato safetensors y bajo licencia Apache 2.0.

Es relevante como ejercicio reproducible de RLHF/RLVR con presupuesto muy reducido: el entrenamiento completo de esta semilla consumio 60,2 minutos y un minimo de 4124 MiB de VRAM libre. No obstante, la propia model card documenta que el juez de entrenamiento "no cualifico", por lo que debe tratarse como un artefacto de investigacion y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 0,8B; el adaptador modifica 192 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre `Qwen/Qwen3.5-0.8B`, un transformer decoder-only de 0,8 mil millones de parametros. El entrenamiento se realizo con aprendizaje por refuerzo guiado por un juez LLM (esquema LLM-as-a-judge), en el que la recompensa combina la correccion de la respuesta final con una bonificacion por concision en los pasos intermedios. En esta semilla (seed 17), Occam completo 64 actualizaciones en 60,2 minutos de entrenamiento, con un minimo de 4124 MiB de memoria libre de GPU muestreada y 0 respuestas que agotasen el contexto. Se actualizaron 192 tensores del adaptador y la recompensa fue variable en 12 de 64 grupos y la bonificacion vario en 10 de 64.

Los resultados del entrenamiento fueron 229/256 respuestas correctas, con bonificacion pagada en 174/256 casos y gradiente no nulo en 64/64 actualizaciones. Sin embargo, la model card advierte de que 15 de 63 llamadas al juez fueron invalidas, afectando a 52 de 226 muestras candidatas elegibles tras reutilizar juicios identicos dentro de una misma pregunta; en 9 de los 11 grupos con exito y fallo estricto coexistian un entero etiquetado erroneo y uno correcto. Ademas, el juez solo pudo parsearse para una de las dos versiones en 4 de 30 pares que diferian por una linea en blanco, lo que permitia alterar el credito de entrenamiento en aritmetica identica. La conclusion explicita del autor es que el juez de entrenamiento no cualifico.

## Capacidades

- Generacion de texto con cadena de razonamiento aritmetico paso a paso para sumas y restas encadenadas de cuatro terminos.
- Emision de respuesta final etiquetada en el formato `<answer>N</answer>`.
- Escritura de pasos intermedios en notacion matematica simple (por ejemplo, `$51 - 11 = 40$`).
- Capacidad multilingue: no disponible (no declarada en la model card ni en los metadatos).
- Tool calling y function calling: no disponible (no se menciona soporte).
- Soporte de agentes o razonamiento multi-paso general: no disponible; el adaptador esta orientado a una unica tarea acotada.
- Modo thinking o vision/audio: no disponible.

## Casos de uso

- Evaluacion de tecnicas de RL con juez LLM: el adaptador sirve como punto de comparacion reproducible frente a entrenamiento solo por correccion, dado que el estudio publica comparativas entre ambas variantes y metricas de concordancia del juez.
- Investigacion sobre penalizacion de verbosidad: permite estudiar si una bonificacion por pasos concisos reduce la longitud de la cadena de razonamiento sin degradar la exactitud final, con 252/256 de exactitud estricta en cuatro terminos y 1979/2048 con una muestra por expresion nueva.
- Validacion de protocolos de evaluacion de jueces LLM: los informes de sensibilidad de formato (4/30 pares afectados por una linea en blanco) hacen de este adaptador un caso de estudio para disenar parsers robustos en pipelines de RLHF.
- Banco de pruebas de infraestructura de entrenamiento de bajo coste: con 60,2 minutos de entrenamiento y 4124 MiB minimos de VRAM libre, sirve para reproducir un ciclo completo de RL-LoRA en una unica GPU de consumo.
- Generacion de datos sinteticos de aritmetica etiquetada: las 256 respuestas de entrenamiento y las 2048 de la evaluacion muestran una tasa alta de sumisiones validas (253/256), util para construir conjuntos de entrenamiento supervisado de sumas encadenadas.
- Auditoria de riesgos de filtracion de recompensa: el desajuste entre el diagnostico laxo (231/256 con el ultimo entero correcto) y la exactitud estricta (252/256 con etiqueta) permite analizar modos de fallo en verificacion de respuestas.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas internas del estudio, no benchmarks estandar:

| Metrica | Resultado |
|---|---|
| Exactitud estricta (cuatro terminos, requiere etiqueta) | 252/256 |
| Exactitud estricta (una muestra por expresion nueva) | 1979/2048 |
| Respuestas con sumision valida | 253/256 |
| Ultimo entero correcto (diagnostico laxo) | 231/256 |
| Respuestas correctas en entrenamiento | 229/256 |
| Bonificacion pagada | 174/256 |
| Grupos con recompensa variable | 12/64 |
| Grupos con bonificacion variable | 10/64 |
| Grupos con variacion de bonificacion entre respuestas correctas | 1/64 |
| Grupos con gradiente distinto de cero | 64/64 |
| Llamadas al juez invalidas | 15/63 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el modelo base es de 0,8B parametros y el adaptador ocupa 0,1 GB, por lo que la inferencia en fp16/bf16 cabe holgadamente en GPU de consumo.
- VRAM durante el entrenamiento: minimo observado de 4124 MiB de memoria libre de GPU, lo que situa el requisito real de entrenamiento en el entorno de 4-8 GB segun la configuracion.
- GPU recomendadas: no disponibles en la documentacion; por tamano, el entrenamiento y la inferencia son viables en RTX 3090, RTX 4090 o cualquier GPU con 8 GB o mas, y tambien en A100/H100 con amplio margen.
- Cabe en GPU de consumo: si, dado el tamano de 0,8B del modelo base y el caracter ligero del adaptador.
- Opciones de despliegue: el repositorio usa la libreria `peft`, por lo que el despliegue natural es cargar `Qwen/Qwen3.5-0.8B` y aplicar el adaptador con PEFT sobre PyTorch. Opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-occam-seed17 | Base 0,8B + LoRA (192 tensores) | No disponible | 252/256 exactitud estricta en suma encadenada de 4 terminos | Apache 2.0 | Hugging Face, 65 descargas |
| BurnyCoder (otras semillas del estudio Occam) | Base 0,8B + LoRA | No disponible | No disponible | Apache 2.0 (presumible) | Referenciadas en el repositorio del estudio, sin datos en esta ficha |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | No disponible para esta tarea | No disponible en la informacion | Hugging Face |

No se han encontrado en la informacion proporcionada modelos comparables con metricas homologas para la tarea "chain sum".

## Limitaciones y advertencias

- El autor declara explicitamente que el juez de entrenamiento no cualifico: 15 de 63 llamadas fueron invalidas y afectaron a 52 de 226 muestras elegibles.
- Riesgo de recompensa espuria: en 9 de 11 grupos con exito y fallo estricto coexitian un entero etiquetado erroneo y uno correcto, lo que indica que el juez puede asignar credito a respuestas incorrectas.
- Sensibilidad al formato: el juez solo se parseo correctamente para una de las dos versiones en 4 de 30 pares que diferian por una linea en blanco, por lo que variaciones cosmeticas pueden cambiar el credito de entrenamiento.
- En 1 de 64 grupos la elegibilidad de la bonificacion difirio entre respuestas correctas, y en 0 de 64 las puntuaciones pagadas difirieron, lo que sugiere senal de recompensa debil.
- Los controles post hoc (aceptar dos formas adicionales exactas de escribir los pasos) reducen la ventaja de Occam frente al entrenamiento solo por correccion de 18,21 a 10,60 puntos porcentuales, lo que cuestiona parte del efecto atribuido al metodo.
- Ambito muy restringido: el adaptador esta entrenado para sumas encadenadas de cuatro terminos; no hay evidencia de generalizacion a otras tareas, dominios o longitudes de cadena.
- La exactitud estricta exige la etiqueta `<answer>`; el diagnostico laxo (ultimo entero) da 231/256 frente a 252/256, por lo que parte de la evaluacion depende del criterio de formato.
- Idiomas soportados no declarados: no hay garantia de comportamiento multilingue.
- Licencia Apache 2.0: permite uso comercial del adaptador, pero no se documentan las condiciones del modelo base ni de los datos de entrenamiento generados por el juez.
- No debe usarse en produccion sin evaluacion propia: el estudio lo presenta como una semilla exploratoria (seed 17) con 64 actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-occam-seed17
- Protocolo (amendment-005-chain-sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/occam
- Comprobaciones independientes y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Revision de limites (29-12-2026): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-29-review.md
- Sensibilidad de formato y puntuaciones originales: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-followup.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
