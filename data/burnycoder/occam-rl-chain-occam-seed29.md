# BurnyCoder/occam-rl-chain-occam-seed29

## Resumen

`BurnyCoder/occam-rl-chain-occam-seed29` es un adaptador LoRA de aprendizaje por refuerzo (RL) experimental construido sobre el modelo base `Qwen/Qwen3.5-0.8B` (0,8 mil millones de parametros). Lo publica el usuario BurnyCoder dentro de su proyecto «Occam's Razor Reinforcement Learning / LLM-as-a-Judge», una serie de experimentos sobre razonamiento aritmetico en cadena con jueces LLM. El adaptador se entrenó durante 64 actualizaciones (47,1 minutos) mediante PEFT con un protocolo documentado en el repositorio del proyecto.

El modelo resuelve un problema concreto y acotado: sumas y restas encadenadas de cuatro terminos, donde debe mostrar los pasos intermedios y emitir el resultado en una etiqueta de respuesta (`<answer>`). Sobre 256 respuestas de entrenamiento obtuvo 244 correctas con un diagnostico laxo y 201/256 en exactitud estricta de cuatro terminos. El adaptador ocupa aproximadamente 0,1 GB y presento 192 tensores modificados.

Es relevante como caso practico de investigación reproducible en RL con jueces LLM: no es un modelo de produccion, sino un «seed» exploratorio (semilla 29) de una serie de experimentos, publicado con todos los registros, protocolo y revisiones independientes para auditar el metodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B) con adaptador LoRA (PEFT) entrenado por RL |
| Parametros totales | Modelo base Qwen3.5-0.8B (tamano exacto no disponible en la informacion; indicado como 0.8B) |
| Parametros activos | No aplica (no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; el adaptador puede combinarse con cuantizaciones del modelo base, no documentadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA, repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3.5-0.8B`, un transformer denso de 0,8B parametros. Sobre el se entrena un adaptador LoRA (libreria PEFT) cuyo proceso de entrenamiento es de aprendizaje por refuerzo guiado por un juez LLM (LLM-as-a-judge). Segun la model card, «Occam 29» completo 64 actualizaciones en 47,1 minutos de entrenamiento y se modificaron 192 tensores. El pico minimo de memoria GPU libre muestreada fue de 4122 MiB, con 0 respuestas que agotasen el contexto. El juez recibio 68 llamadas, 8 de las cuales fueron invalidas, afectando a 27 de 243 muestras candidatas elegibles tras reutilizar juicios identicos dentro de una misma pregunta.

Los resultados de entrenamiento son: 244/256 respuestas correctas con diagnostico laxo, 216/256 con bonus pagado, 8/64 grupos con recompensa variable y 6/64 grupos con bonus variable; en exactitud estricta de cuatro terminos 201/256. La model card es explicita al afirmar que «el juez de entrenamiento no cualifico» (the training judge did not qualify), lo que señala una debilidad en el mecanismo de recompensa que afecta a la fiabilidad del adaptador.

## Capacidades

- Razonamiento aritmetico encadenado: resuelve sumas y restas de cuatro terminos mostrando los pasos intermedios en formato `$a + b = c$`.
- Salida estructurada: emite la respuesta final dentro de etiquetas `<answer>` y delimitadores `<|im_end|>`.
- Multi-turno basico con contexto del prompt; no hay datos sobre tool calling ni function calling.
- Soporte de agentes y razonamiento multi-paso: limitado al formato de cadena de calculo, sin evidencia de uso agentico general.
- Capacidades multilingues: no disponible.
- Modos especiales (thinking mode, vision, audio): no disponible; el adaptador esta especializado en un solo dominio aritmetico.

## Casos de uso

- Validacion de experimentos de RL con jueces LLM: reproduccion de la semilla 29 del proyecto Occam's Razor para comparar recompensas y tasas de exito con otras semillas.
- Investigación de alineacion y recompensas ruidosas: analisis de como los juicios invalidos del juez afectan a 27/243 muestras candidatas y si el adaptador amplifica o corrige esos errores.
- Benchmark de aritmetica de cadena: uso del adaptador como baseline para medir exactitud estricta (201/256) frente al modelo base sin ajuste.
- Prototipado de formatos de salida estructurada: el adaptador demuestra que un modelo de 0,8B puede mantener consistentemente el formato `$paso$` y `<answer>` tras RL.
- Estudio de coste computacional de LoRA+RL: sus 47,1 minutos y 4122 MiB de memoria libre minima serven como referencia para disenar experimentos asequibles en GPUs de consumo.
- Auditoria de protocolo: las revisiones independientes y registros publicados permiten verificar afirmaciones de rendimiento antes de reutilizar el metodo en otro proyecto.
- Enseñanza de RLHF/RLVR: ejemplo practico de un pipeline completo (datos, juez, LoRA, evaluacion) con trazabilidad completa.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Correctas (diagnostico laxo) | 244/256 |
| Exactitud estricta de 4 terminos | 201/256 |
| Bonus pagado | 216/256 |
| Respuestas con envio valido | 255/256 |
| Ultimo entero correcto (loose diagnostic) | 245/256 |
| Grupos con recompensa variable | 8/64 |
| Grupos con bonus variable | 6/64 |
| Grupos con variacion entre respuestas correctas | 2/64 |
| Grupos con gradiente > 0 | 64/64 |
| Tensores modificados | 192 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,8B cabe sobradamente en GPUs de consumo; el adaptador es de 0,1 GB. Durante el entrenamiento, la memoria GPU libre minima fue de 4122 MiB, por lo que 6-8 GB de VRAM son suficientes para inferencia y entrenamiento.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores; tambien A100/H100 para lotes grandes.
- Cabe en consumer GPU: si, en cualquier GPU con al menos 6 GB de VRAM usando cuantizacion de 4 bits y el adaptador PEFT.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM (fusionando el adaptador en el modelo base), llama.cpp/Ollama solo si el adaptador se fusiona y convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| occam-rl-chain-occam-seed29 (este) | 0,8B + LoRA | no disponible | 201/256 exactitud estricta en tarea propia | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros adaptadores Occam del mismo proyecto | 0,8B + LoRA | no disponible | comparaciones en el repositorio del proyecto | Apache 2.0 | GitHub del proyecto |

No hay mas datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El juez de entrenamiento «no cualifico» segun la propia model card, lo que introduce ruido en la recompensa: 8/68 llamadas invalidas y 5 de 6 grupos con exito y fallo estricto contuvieron un entero etiquetado erroneo junto a uno correcto.
- Exactitud estricta de solo 201/256 (78,5 %): no es adecuado para produccion sin validacion adicional.
- Dominio muy restringido: sumas y restas de cuatro terminos; no hay evidencia de generalizacion a otras tareas.
- Idiomas y longitud de contexto no documentados.
- Alucinacion: riesgo relevante porque el formato de salida se aprende por recompensa, no por verificacion semantica.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y la posible contaminacion del protocolo (reutilizacion de juicios identicos dentro de una pregunta, 2/64 grupos con variacion entre respuestas correctas) exigen cautela.
- Es una semilla exploratoria (seed 29), no una version final; los pesos pueden no ser reproducibles sin el protocolo exacto del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-occam-seed29
- Protocolo del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparaciones del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/occam_29
- Revisiones independientes y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
