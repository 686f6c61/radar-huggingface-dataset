# BurnyCoder/occam-rl-chain-accuracy-seed43

## Resumen

Occam RL Chain Accuracy Seed 43 es un adaptador LoRA de aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario BurnyCoder en Hugging Face. Se trata de un experimento exploratorio centrado en una tarea concreta: la resolucion de sumas encadenadas de cuatro terminos con pasos intermedios etiquetados y una respuesta final marcada. El adaptador se entrena con tecnicas de reinforcement learning (segun los tags del repositorio) y se distribuye en formato PEFT/safetensors.

El interes del modelo es metodologico mas que de producto: forma parte de un estudio mas amplio sobre el uso de un LLM como juez (LLM-as-a-judge) y su efecto en el entrenamiento por refuerzo, comparando recompensas basadas en correccion estricta frente a recompensas que premian tambien la brevedad o la estructura de los pasos. El adaptador concreto corresponde a la semilla 43 de la rama de entrenamiento por "correctness" y completa 64 actualizaciones en 4,9 minutos de entrenamiento con un consumo minimo de memoria GPU de 5613 MiB.

Su relevancia radica en que documenta de forma transparente un protocolo reproducible de RL con LoRA sobre modelos pequenos, con artefactos de evaluacion publicos y resultados medidos: 245/256 respuestas correctas, 248/256 con el ultimo entero correcto en diagnostico laxo y 255/256 en precision estricta para sumas de cuatro terminos. No obstante, es un adaptador de investigacion, no un modelo generalista listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (el adaptador ocupa ~0,1 GB; el modelo base Qwen3.5-0.8B tiene 0,8B parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (safetensors del adaptador, sin cuantizacion publicada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Libreria | peft |
| Pipeline | reinforcement-learning |
| Etiquetas | peft, safetensors, reinforcement-learning, lora |
| Region | us |
| Fecha de creacion | 2026-12-26 |
| Ultima actualizacion | 2026-12-29 |
| Descargas | 55 |
| Likes | 0 |

## Arquitectura y entrenamiento

El adaptador aplica un ajuste LoRA sobre el modelo base Qwen/Qwen3.5-0.8B. El proceso de entrenamiento es de reinforcement learning: el adaptador "Correctness 43" completo 64 actualizaciones en 4,9 minutos de entrenamiento y modifico 192 tensores. La metrica de recompensa se basa en la correccion de la respuesta final etiquetada, sin bonus por pasos intermedios (bonus pagado 0/256, recompensa variable en 8/64 actualizaciones, bonus variable en 0/64).

El protocolo de entrenamiento incluye un juez LLM para evaluar las salidas, con verificaciones independientes y limitaciones documentadas. Entre los hallazgos del estudio: en 4 de 30 pares emparejados que diferian solo por una linea en blanco, el juez solo parseo la salida de una version, lo que podria alterar la asignacion de credito para aritmetica identica. Ademas, aceptar dos formas adicionales exactas de escribir los pasos reduce la ventaja de Occam frente al entrenamiento solo por correccion de 18,21 a 10,60 puntos porcentuales. Los resultados registrados no se modificaron tras estas comprobaciones post hoc.

## Capacidades

- Generacion de texto y resolucion de sumas encadenadas de cuatro terminos con pasos intermedios.
- Produccion de respuestas con formato estructurado: pasos en lineas `$...$` y etiqueta final `<answer>...</answer>`.
- Razonamiento aritmetico de corto alcance (cuatro sumas/restas encadenadas).
- Cumplimiento de formato estricto con etiqueta de respuesta y marca de fin `<|im_end|>`.
- Capacidad multilingue: no disponible.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible; el entrenamiento se limita a una tarea concreta.
- Modo "thinking" o vision/audio: no disponible.

## Casos de uso

- Evaluacion de tecnicas de RL con LLM-as-a-judge: el adaptador sirve como punto de comparacion reproducible para medir el efecto de recompensas basadas en correccion estricta frente a otras formulaciones, con artefactos publicos y resultados por semilla.
- Investigacion sobre LoRA en modelos pequenos: permite reproducir el entrenamiento en 4,9 minutos con 5.613 MiB de VRAM minima, lo que lo hace util para experimentos academicos de bajo coste.
- Generacion de datos sinteticos de aritmetica encadenada con pasos etiquetados: el formato de salida (pasos en `$...$` y `<answer>`) puede utilizarse para construir datasets de entrenamiento de otros modelos.
- Pruebas de robustez de parsers de respuestas: el estudio reporta que un parser puede fallar ante diferencias de una linea en blanco, lo que convierte al modelo en un caso de prueba para validar parsers de respuestas etiquetadas.
- Docencia y demostracion de aprendizaje por refuerzo: el adaptador ilustra de forma concreta el ciclo de recompensa, actualizacion y evaluacion en un modelo de 0,8B.
- Analisis de alineamiento y fidelidad de jueces LLM: los datos de 252/256 respuestas validas y 248/256 con ultimo entero correcto en diagnostico laxo sirven para estudiar la variabilidad de los jueces.
- Linea base para experimentos comparativos de semillas: la semilla 43 forma parte de una serie (con comparaciones publicadas) que permite estudiar varianza entre semillas de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Respuestas correctas (correctness 43) | 245/256 |
| Bonus pagado | 0/256 |
| Recompensa variable | 8/64 actualizaciones |
| Bonus variable | 0/64 actualizaciones |
| Entre respuestas correctas | 0/64 |
| Grad > 0 | 64/64 |
| Tensores modificados | 192 |
| Respuestas con envio valido | 252/256 |
| Ultimo entero correcto (diagnostico laxo) | 248/256 |
| Precision estricta en sumas de cuatro terminos | 255/256 |
| Actualizaciones de entrenamiento | 64 |
| Tiempo de entrenamiento | 4,9 minutos |
| Memoria GPU libre minima muestreada | 5613 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento reporto un minimo muestreado de 5613 MiB de memoria GPU libre, lo que sugiere que el ajuste cabe en GPUs de gama media.
- GPU recomendadas: no disponible; por el tamano del modelo base (0,8B) y la memoria observada, es viable en GPUs consumer como RTX 3060/4060 o superiores, aunque el dato no esta confirmado en la informacion proporcionada.
- Cabe en consumer GPU: si, segun la memoria muestreada durante entrenamiento (5613 MiB), aunque no se especifica el modelo de GPU empleado.
- Opciones de despliegue: el adaptador es PEFT sobre Qwen/Qwen3.5-0.8B; deberia cargarse con la libreria `peft` y el modelo base, y potencialmente convertirse a GGUF para llama.cpp/Ollama, aunque no se documentan instrucciones de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-accuracy-seed43 | Adaptador LoRA sobre 0,8B | No disponible | 245/256 en la tarea de sumas encadenadas | Apache 2.0 | Hugging Face (55 descargas) |
| Otras semillas del mismo estudio | Adaptadores LoRA sobre 0,8B | No disponible | Comparaciones publicadas en el repositorio del estudio | Apache 2.0 (segun el modelo) | Hugging Face / GitHub |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: es un adaptador de investigacion para una tarea muy concreta (sumas encadenadas de cuatro terminos), no un modelo generalista.
- Riesgo de alucinacion: aunque el 255/256 en precision estricta es alto, la metrica se limita a un dominio aritmetico acotado; fuera de el el comportamiento no esta evaluado.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: los idiomas soportados no estan documentados; el modelo base determina las capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe cumplir tambien la licencia del modelo base Qwen/Qwen3.5-0.8B, que no se detalla en la informacion disponible.
- Caveat de evaluacion: el propio estudio advierte de que el juez LLM solo parseo la salida de una version en 4/30 pares emparejados que diferian por una linea en blanco, lo que podria cambiar el credito de entrenamiento para aritmetica identica.
- Caveat post hoc: aceptar dos formas adicionales de escribir los pasos reduce la ventaja de Occam frente al entrenamiento solo por correccion de 18,21 a 10,60 puntos porcentuales; los resultados registrados no se modificaron.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; requiere cargar Qwen/Qwen3.5-0.8B con PEFT.
- Escasa adopcion: 55 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-accuracy-seed43
- Protocolo: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparaciones del estudio: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros de este adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/accuracy_43
- Comprobaciones independientes y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Revision adicional: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-29-review.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
