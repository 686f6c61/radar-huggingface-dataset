# jain98aayush/AgenticSearch-Looped-Control-Qwen3-4B

## Resumen

AgenticSearch-Looped-Control-Qwen3-4B es un adaptador LoRA (checkpoint de control no loopado) desarrollado por Aayush Jain en el marco del Experiment 2 del trabajo "Thinking Twice Inside Four Billion Parameters". Se construye sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 y esta especializado en busqueda agentica y recuperacion de pasajes (passage retrieval) para tareas de question answering multi-hop.

El modelo sirve como brazo de control emparejado frente a AgenticSearch-Looped-Qwen3-4B: ambos parten del mismo checkpoint inicial del Experimento 1 (denominado R2b) y se entrenan sobre exactamente la misma secuencia ordenada de datos (SFT sobre MuSiQue-Ans v1.0 seguido de 100 pasos de GRPO). La unica diferencia es que este checkpoint no emplea looping interno de capas: usa las 36 capas estandar del transformer con un unico pase.

Su relevancia es metodologica: permite aislar el efecto del looping de capas frente al entrenamiento por refuerzo en tareas de busqueda agentica, aportando una linea base reproducible con evaluacion held-out sobre MuSiQue y un conjunto fuera de distribucion sobre 2Wiki. El repositorio ocupa 0,3 GB y contiene unicamente los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA; 36 capas estandar, 1 pase (sin looping) |
| Parametros totales | No disponible (adaptador LoRA sobre Qwen3-4B-Instruct-2507, ~4B en el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parametros. A diferencia de la variante loopada, este checkpoint de control mantiene las 36 capas estandar con un unico pase hacia delante, sin reutilizacion interna de capas. El entrenamiento parte del checkpoint R2b del Experimento 1 y sigue un pipeline en dos fases: un ajuste supervisado (SFT) sobre MuSiQue-Ans v1.0 y despues 100 pasos de GRPO (Group Relative Policy Optimization) sobre el mismo flujo ordenado de preguntas que la variante loopada, garantizando un emparejamiento estricto de datos.

La innovacion metodologica no reside en el adaptador en si, sino en su papel como control experimental: al compartir checkpoint de partida, datos y presupuesto de RL con la variante loopada, las diferencias de rendimiento pueden atribuirse al mecanismo de looping de capas. La tarea entrenada es de recuperacion de pasajes multi-hop, donde el modelo genera consultas de busqueda de forma iterativa antes de responder.

## Capacidades

- Recuperacion de pasajes (passage retrieval) para question answering multi-hop, con generacion de consultas de busqueda agenticas.
- Razonamiento multi-paso orientado a busqueda: descomposicion de preguntas y recuperacion iterativa de evidencia.
- Generacion de texto conversacional (pipeline text-generation) heredada del modelo base Qwen3-4B-Instruct-2507.
- Entrenamiento con GRPO para optimizar directamente metricas de recuperacion (Recall@10, nDCG@10).
- Capacidades del modelo base Qwen3 (razonamiento, codigo, matematicas, tool calling) potencialmente preservadas, aunque no verificadas en la informacion disponible para este adaptador.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Recuperacion de evidencia multi-hop en pipelines RAG: el modelo genera consultas sucesivas para localizar pasajes que responden preguntas que requieren combinar varias fuentes, con un Recall@10 medido del 69,99% en MuSiQue.
- Linea base reproducible para investigacion en busqueda agentica: sirve como control no loopado en experimentos que comparan arquitecturas con reutilizacion de capas, al compartir datos y presupuesto de RL.
- Evaluacion de generalizacion fuera de distribucion: su rendimiento en 2Wiki (83,94% Recall@10, 29,27% EM) permite medir la transferencia del entrenamiento en MuSiQue a otros dominios de QA multi-hop.
- Sistemas de pregunta-respuesta sobre corpus documentales: integrado en un orquestador que llame al adaptador para emitir consultas de recuperacion contra un indice (p. ej. FAISS, BM25 hibrido).
- Investigacion sobre RL para recuperacion: el checkpoint permite reproducir el efecto de 100 pasos de GRPO sobre un SFT dado y comparar con variantes loopadas.
- Prototipado de agentes de busqueda en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 4B, el coste de almacenamiento (0,3 GB) y de despliegue es bajo frente a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| MuSiQue (n = 2.061) | Recall@10 | 69,99% (+2,67 [+1,77, +3,57] vs Arm 1 Base R2b) |
| MuSiQue (n = 2.061) | nDCG@10 | 66,42% (+1,65 [+0,94, +2,37] vs Arm 1 Base R2b) |
| MuSiQue (n = 2.061) | Tokens medios | 66.076 |
| 2Wiki OOD (n = 123) | Recall@10 | 83,94% |
| 2Wiki OOD (n = 123) | nDCG@10 | 72,60% |
| 2Wiki OOD (n = 123) | EM | 29,27% |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre un modelo de ~4B, en precision completa (fp16/bf16) se requieren aproximadamente 8-10 GB de VRAM; en cuantizacion de 4 bits del modelo base, del orden de 3-4 GB. Estas cifras son estimaciones basadas en el tamano del modelo base, no datos publicados.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX A6000 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza el modelo base.
- Opciones de despliegue: PEFT con transformers, vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertirlo a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste por consulta es elevado en terminos de tokens (66.076 tokens medios por pregunta en MuSiQue), lo que condiciona el throughput en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgenticSearch-Looped-Control-Qwen3-4B | ~4B (LoRA) | No disponible | Busqueda agentica, control no loopado, GRPO | Apache 2.0 | Hugging Face |
| AgenticSearch-Looped-Qwen3-4B | ~4B (LoRA) | No disponible | Busqueda agentica con looping de capas, GRPO | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | No disponible en la informacion | Modelo base generalista | Apache 2.0 | Hugging Face |

La comparacion directa con otros recuperadores especializados (p. ej. modelos de retrieval denso) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Especializado en recuperacion de pasajes multi-hop; su uso como modelo generativo general puede degradar las capacidades originales del modelo base.
- El elevado consumo de tokens (66.076 de media por pregunta en MuSiQue) implica costes de inferencia y latencia altos en produccion.
- El conjunto de evaluacion fuera de distribucion (2Wiki) es pequeno (n = 123), por lo que las metricas OOD tienen alta varianza.
- Riesgo de alucinacion y de consultas de busqueda irrelevantes fuera del dominio de entrenamiento (MuSiQue-Ans v1.0).
- Es un adaptador, no un modelo autonomo: requiere cargar Qwen/Qwen3-4B-Instruct-2507 y aplicar los pesos PEFT; no funciona de forma aislada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base debe cumplir su propia licencia (Apache 2.0 en Qwen3-4B-Instruct-2507).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jain98aayush/AgenticSearch-Looped-Control-Qwen3-4B
- Variante loopada: https://huggingface.co/jain98aayush/AgenticSearch-Looped-Qwen3-4B
- Articulo interactivo (Space): https://huggingface.co/spaces/jain98aayush/AgenticSearch-Looped
- Codigo en GitHub: https://github.com/Aayush-Jain/AgenticSearch
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
