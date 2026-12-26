# BurnyCoder/occam-rl-chain-token-seed17

## Resumen

`BurnyCoder/occam-rl-chain-token-seed17` es un adaptador LoRA de aprendizaje por refuerzo, denominado "seed 17", entrenado sobre el modelo base `Qwen/Qwen3.5-0.8B` por el usuario BurnyCoder. Se trata de un experimento de investigacion ("exploratory seed") que aplica RL con un juez LLM para mejorar la resolucion de problemas aritmeticos encadenados de cuatro terminos, un tipo de tarea en el que el modelo debe emitir pasos intermedios y una respuesta final etiquetada.

El adaptador completa 64 actualizaciones de entrenamiento en 61,3 minutos con un consumo minimo de memoria libre de GPU de 4084 MiB, lo que indica que el entrenamiento cabe en una GPU de consumo. El experimento reporta una precision estricta de 255/256 en problemas de cuatro terminos y 237/256 respuestas correctas, con 192 tensores modificados respecto al modelo base.

Su relevancia es metodologica mas que de producto: documenta de forma detallada (con protocolo publico y comparativas) el comportamiento de un esquema de RL guiado por un juez que no supero el control de cualificacion ("the training judge did not qualify") y que produjo senales de recompensa ruidosas, lo que resulta util para investigadores que disenan pipelines de RLHF/RLVR con recompensas programaticas o LLM-as-a-judge sobre modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador PEFT; el modelo base tiene 0,8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con PEFT sobre el checkpoint `Qwen/Qwen3.5-0.8B`. El entrenamiento uso aprendizaje por refuerzo con un juez LLM encargado de evaluar las respuestas a problemas de "chain sum" (sumas y restas encadenadas de cuatro terminos). El proceso completo consto de 64 actualizaciones, con 192 tensores modificados en el adaptador. El esquema de recompensa combino una evaluacion estricta de la respuesta final con un "bonus" opcional cuya elegibilidad variaba entre respuestas correctas: 177 de 256 respuestas recibieron el bonus, y en 16 de 64 grupos la recompensa variaba.

El autor documenta el protocolo y las comparativas en un repositorio publico (ligado a la model card). El propio informe reconoce problemas de calidad en el juez: 16 de 70 llamadas al juez fueron invalidas, afectando a 50 de 227 muestras candidatas elegibles tras reutilizar juicios identicos dentro de una misma pregunta; en 11 de 12 grupos que contenian exito y fallo estricto aparecia un entero etiquetado incorrecto junto a uno correcto; y el juez de entrenamiento no supero la verificacion de cualificacion. La precision estricta en cuatro terminos fue de 255/256, con 238/256 respuestas terminando en el ultimo entero correcto segun el diagnostico laxo.

## Capacidades

- Resolucion de sumas y restas encadenadas de cuatro terminos con pasos intermedios explicados y respuesta final en etiquetas `<answer>`.
- Generacion de texto y razonamiento aritmetico basico heredados del modelo base Qwen3.5-0.8B (capacidades del adaptador no evaluadas mas alla del experimento).
- No se reporta soporte documentado de tool calling, function calling ni agentes en la informacion disponible.
- Capacidades multilingues: no disponibles (el experimento se limita a problemas aritmeticos).
- Capacidades especiales: no disponibles; no se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion de метodos de RL con recompensas LLM-as-a-judge: el repositorio documenta el protocolo, los fallos de cualificacion del juez y las discrepancias de bonus, lo que sirve como caso de estudio para diseno de recompensas robustas.
- Experimentos de reproducibilidad en RL de bajo coste: el registro de 61,3 minutos de entrenamiento y 4084 MiB de memoria libre minima permite entrenar adaptadores similares en GPUs de consumo (p. ej., RTX 4090 o inferiores) para validar pipelines antes de escalar.
- Generacion de explicaciones paso a paso en educacion matematica elemental: el adaptador emite descomposiciones como `$51 - 11 = 40$`, `$40 + 37 = 77$`, etc., utiles como formato de salida para ejercicios de suma encadenada.
- Evaluacion de esquemas de bonus y recompensas ruidosas: las estadisticas del experimento (16/64 grupos con variacion de bonus, 11/64 grupos con discrepancias entre respuestas correctas) sirven para calibrar funciones de recompensa en tareas de verificacion aritmetica.
- Comparativa de variantes de adaptador (seed 17 frente a otros seeds): el repositorio enlaza a un informe comparativo de experimentos, util para estudiar la varianza entre semillas en RL.
- Prototipado de extraccion estructurada de respuestas: las etiquetas `<answer>` permiten interpretar numericamente la salida, aunque la tasa de fallos del juez (16/70 llamadas invalidas) advierte de la fragilidad del pipeline.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Precision estricta (4 terminos) | 255/256 |
| Respuestas correctas (Token length) | 237/256 |
| Bonus pagado | 177/256 |
| Recompensa variable | 20/64 |
| Bonus variable | 16/64 |
| Entre correctas | 11/64 |
| Grupo > 0 | 64/64 |
| Tensores modificados | 192 |
| Ultimo entero correcto (diagnostico laxo) | 238/256 |
| Envio valido | 255/256 |
| Llamadas al juez invalidas | 16/70 |
| Grupos con exito y fallo estricto | 12, de los cuales 11 con un entero incorrecto junto a uno correcto |

No se han publicado resultados comparativos frente a modelos de referencia (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: minimo de 4084 MiB de memoria libre de GPU reportado por el autor durante el proceso, viable en GPUs de consumo (p. ej., RTX 3060 12 GB, RTX 4070, RTX 4090). No se indican GPU concretas utilizadas.
- Inferencia: al ser un adaptador LoRA sobre un modelo de 0,8B, la huella es pequena; el tamano del repositorio es de 0,1 GB. La VRAM exacta de inferencia no esta disponible.
- Opciones de despliegue: PEFT con llama.cpp/Ollama/vLLM o TGI para el modelo base, cargando el adaptador; el experimento no documenta despliegue en produccion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han documentado modelos comparables en la informacion proporcionada. El autor enlaza a un informe de "all comparisons" en el repositorio del proyecto, pero no se incluyen cifras de modelos alternativos en la model card.

## Limitaciones y advertencias

- Es un adaptador experimental ("exploratory seed"), no un modelo de proposito general; su alcance se limita a la tarea de sumas encadenadas de cuatro terminos.
- El juez de entrenamiento no supero la cualificacion; 16 de 70 llamadas fueron invalidas, lo que introduce ruido en la senal de recompensa y limita la fiabilidad de las mejoras reportadas.
- En 11 de 12 grupos con exito y fallo estricto coexistieron un entero incorrecto y uno correcto, lo que sugiere fragilidad en la extraccion o evaluacion de respuestas.
- La elegibilidad al bonus vario en 8 de 64 grupos con respuestas correctas, y las puntuaciones pagadas variaron en 3 de 64: el esquema de recompensa no es completamente consistente.
- No hay datos sobre sesgos, idiomas soportados ni longitudes de contexto.
- Licencia Apache-2.0, pero el modelo base Qwen3.5-0.8B impose sus propios terminos; verificar la licencia del base antes de uso comercial.
- Descargas 0 y likes 0 en el momento de la consulta: no hay evidencia de adopcion comunitaria ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-token-seed17
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Protocolo (amendement 005, chain-sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas de experimentos: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
