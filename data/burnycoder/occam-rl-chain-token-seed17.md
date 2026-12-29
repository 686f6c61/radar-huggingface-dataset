# BurnyCoder/occam-rl-chain-token-seed17

## Resumen
BurnyCoder/occam-rl-chain-token-seed17 es un adaptador LoRA de refuerzo (seed 17) entrenado sobre Qwen/Qwen3.5-0.8B, publicado por el autor BurnyCoder dentro de la linea experimental "occam's razor reinforcement learning" con evaluacion LLM-as-a-judge. Se trata de un experimento de investigacion (pipeline reinforcement-learning) pensado para estudiar la longitud de la cadena de razonamiento ("token length") en tareas de suma aritmetica encadenada de cuatro terminos.
El modelo hereda la arquitectura y el contexto del Qwen/Qwen3.5-0.8B base; el adaptador ocupa 0,1 GB y no incorpora pesos completos, solo deltas LoRA sobre 192 tensores. El entrenamiento completo del adaptador requirio 64 actualizaciones (updates) y 61,3 minutos, con un minimo de 4084 MiB de VRAM libre muestreada.
Es relevante para investigadores que analizan RL con veredictos LLM-as-a-judge: la model card documenta detalladamente sesgos del juez (16/70 llamadas invalidas, 50/227 muestras elegibles afectadas), el desacuerdo entre respuestas correctas (8/64 grupos con bonus variable) y la calidad del entrenamiento. No es un modelo para produccion ni para tareas abiertas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-0.8B |
| Parametros totales | no disponible (el adaptador ocupa 0,1 GB; el base Qwen3.5-0.8B tiene ~0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors/LoRA) |
| Idiomas soportados | no disponible (el modelo base Qwen3.5-0.8B soporta multilingue, pero el adaptador no lo documenta) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,8B parametros, mediante PEFT/LoRA. El adaptador modifica 192 tensores. El entrenamiento es de tipo RL (reinforcement learning) guiado por un juez LLM sobre la tarea "chain sum": se pide al modelo sumar cadenas de cuatro terminos (por ejemplo, 51 - 11 + 37 + 14) mostrando la cadena intermedia y una respuesta etiquetada con etiquetas answer; el juez LLM puntua las respuestas y se aplica recompensa con bonus condicional.
En la variante "token length" el entrenamiento completo 64 actualizaciones en 61,3 minutos, con un minimo de 4084 MiB de VRAM libre muestreada y 0 respuestas que agotaran el contexto. De 256 respuestas, 255 tuvieron sumision valida y 238/256 terminaron con el entero correcto en la diagnosticacion "loose"; la exactitud "four-term strict accuracy" fue 255/256 (237/256 segun la columna "Correct"). El bonus se pago en 177/256 respuestas; la recompensa vario en 20/64 grupos, el bonus vario en 16/64 grupos y entre respuestas correctas el bonus difirio en 8/64 grupos (puntuaciones pagadas distintas en 3/64 grupos). El entrenamiento se documenta como no cualificado: 16/70 llamadas al juez fueron invalidas y, tras reutilizar juicios identicos dentro de una pregunta, afectaron a 50/227 muestras candidatas elegibles. En 11 de los 12 grupos con un exito y un fallo estricto habia un entero etiquetado erroneo junto a uno correcto.

## Capacidades
- Generacion de texto y resolucion de sumas aritmeticas encadenadas de cuatro terminos con notacion `<answer>N</answer>`.
- Razonamiento paso a paso en formato textual (una linea por operacion, p. ej. `$51 - 11 = 40$`).
- Adherencia al formato de respuesta esperado por el juez LLM (etiquetas answer).
- Comportamiento ajustado para la tarea "chain sum" bajo recompensa RL; las capacidades generales del base Qwen3.5-0.8B pueden verse alteradas por el adaptador.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multistep fuera del dominio de la tarea.
- Capacidades multilingues: no disponible.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso
- Investigacion en RL con LLM-as-a-judge: reproducir el experimento "chain sum" de la seed 17 con 64 actualizaciones para comparar variantes de recompensa (token length frente a otras) usando los registros y protocolo del repositorio del autor.
- Estudio de ruido del juez: analizar el conjunto de 16/70 llamadas invalidas y su propagacion a 50/227 muestras candidatas para calibrar sistemas de evaluacion automatica con juez LLM.
- Diagnostico de formatos de respuesta: medir la tasa de sumisiones validas (255/256) y de enteros finales correctos (238/256 en modo loose) para diseñar prompts y criterios de aceptacion robustos.
- Comparacion de seeds: cargar el adaptador (0,1 GB) junto al base Qwen3.5-0.8B y contrastar con otras seeds del mismo repositorio sobre el mismo conjunto de grupos (64) de cuatro terminos.
- Auditoria de recompensas: usar las columnas "Bonus paid" (177/256), "Varying reward" (20/64) e "Among correct" (11/64) para evaluar si la señal de recompensa esta sesgada dentro del grupo.
- Docencia de PEFT/LoRA: demostrar el flujo completo de cargar un adaptador PEFT safetensors y evaluar su efecto (192 tensores modificados) sobre un base de 0,8B en un equipo con 4 GB de VRAM disponible.

## Benchmarks y rendimiento
| Metrica (tarea chain sum, 4 terminos) | Valor |
|---|---|
| Correct | 237/256 |
| Bonus paid | 177/256 |
| Varying reward | 20/64 |
| Bonus varies | 16/64 |
| Among correct | 11/64 |
| Grad > 0 | 64/64 |
| Changed tensors | 192 |
| Four-term strict accuracy | 255/256 |
| Respuestas con sumision valida | 255/256 |
| Entero final correcto (diagnosticacion loose) | 238/256 |
| Respuestas que agotaron contexto | 0 |
| Llamadas al juez invalidas | 16/70 |
| Muestras afectadas por juicios invalidos | 50/227 |
| Grupos con exito y fallo estricto con entero etiquetado erroneo junto a uno correcto | 11/12 |
| Grupos con bonus variable entre respuestas correctas | 8/64 |
| Grupos con puntuaciones pagadas distintas entre elegibles | 3/64 |
| Minimo de memoria GPU libre muestreada | 4084 MiB |
| Duracion del entrenamiento (64 updates) | 61,3 minutos |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros estandares; los datos anteriores son el resultado del protocolo interno del experimento y no son comparables a benchmarks publicos.

## Requisitos de hardware
- VRAM estimada para inferencia: el base Qwen3.5-0.8B (~0,8B) cabe en cuantizacion FP16 en torno a 2 GB (no especificado); el adaptador ocupa 0,1 GB adicionales.
- GPU recomendadas: cualquier GPU consumer con >=4 GB de VRAM (el entrenamiento reporta 4084 MiB libres como minimo, sin especificar la GPU); en servidor, GPUs tipo A100/H100 sobran aunque el modelo no las aprovecha.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060/4060/4090 en FP16 o cuantizacion; no se especifica la cuantizacion recomendada.
- Opciones de despliegue: con libreria PEFT (cargar base + adaptador); despliegue como GGUF mediante cuantizacion no documentada; vLLM, llama.cpp, Ollama y TGI no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de entrenamiento (61,3 minutos para 64 updates).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-token-seed17 | ~0,8B base + LoRA 0,1 GB | no disponible | strict 255/256, loose 238/256 en chain sum | apache-2.0 | Hugging Face, 43 descargas |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| Otras seeds del proyecto (no disponibles en la informacion) | igual al base + LoRA | no disponible | no disponible | apache-2.0 (segun tags) | repositorio del autor |
| Modelos comparables externos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es un adaptador experimental de investigacion (seed 17), no un modelo listo para produccion; el autor documenta que el entrenamiento con juez LLM "no cualifico" por 16/70 llamadas invalidas.
- El juez LLM introdujo ruido en 50/227 muestras candidatas elegibles, por lo que las capacidades reflejan parcialmente la calidad del juez, no solo el modelo.
- Sesgo de recompensa: el bonus se pago en 177/256 respuestas y vario en 8/64 grupos entre respuestas correctas, lo que sugiere recompensa mal calibrada.
- Domain-specific: solo se documenta la tarea de suma encadenada de cuatro terminos; no hay evaluacion de generalizacion, codigo, razonamiento abierto ni multilingue.
- Riesgo de alucinacion no evaluado fuera de la tarea; en la tarea, 238/256 respuestas terminaron con el entero correcto en modo loose, pero las "correct" fueron 237/256, con posibles errores de formato.
- No se documenta la longitud de contexto ni los idiomas soportados del adaptador.
- Licencia apache-2.0 parece permisiva para uso comercial, pero al depender de Qwen/Qwen3.5-0.8B hay que verificar los terminos del modelo base; no disponible en la informacion.
- No hay benchmarks publicos comparables; la cifra strict 255/256 corresponde a un conjunto propio de 256 respuestas, no a benchmarks estandarizados.

## Enlaces
- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-token-seed17
- Protocolo (amendment-005-chain-sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparaciones del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/token
- Revisiones y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Repositorio principal: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
