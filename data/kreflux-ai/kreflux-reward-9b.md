# Kreflux-AI/Kreflux-Reward-9B

## Resumen

Kreflux-Reward-9B es un modelo de recompensa escalar de 7,94B parametros (7.936.688.640) desarrollado por Kreflux-AI, obtenido mediante fine-tuning de Qwen/Qwen3.5-9B para puntuar pares (prompt, respuesta) en una unica pasada forward. Resuelve un cuello de botella concreto en pipelines de RLHF, DPO y curacion de datos de razonamiento sintetico: los jueces LLM autoregresivos son lentos, costosos y no deterministas cuando hay que puntuar miles de candidatos. Kreflux-Reward-9B elimina la generacion de tokens (0 tokens generados) y devuelve un logit escalar de recompensa.

El modelo elimina el tower de vision del Qwen3.5-9B multimodal y conserva el backbone de texto qwen3_5_text de 32 capas (24 capas lineales GatedDeltaNet mas 8 capas de atencion completa) en bfloat16, con una ventana de contexto de 262.144 tokens (rope_theta = 10.000.000). Se distribuye con licencia Apache 2.0, pesa aproximadamente 14,8 GB en safetensors y alcanza 26,66 respuestas por segundo con batch_size=8 en una unica NVIDIA A100, lo que lo hace viable para filtrado de rollouts por lotes en una sola GPU.

Es relevante ahora porque la curacion de pares de preferencia y la seleccion Best-of-N a gran escala se han convertido en la parte mas costosa de los pipelines de post-entrenamiento, y este modelo ofrece una alternativa determinista y de una sola pasada con 75,21 de overall en RewardBench 2 (1.865 preguntas, 8.977 respuestas candidatas evaluadas). Su hermano mayor, Kreflux-Reward-27B, alcanza 79,33 en el mismo benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForSequenceClassification (qwen3_5_text); 32 capas: 24 lineales GatedDeltaNet + 8 de atencion completa; hidden 4096, MLP 12288; 16 query heads / 4 KV heads (head_dim 256); cabeza lineal 4096 -> 1 sin bias, num_labels=1 |
| Parametros totales | 7,94B (7.936.688.640) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (rope_theta = 10.000.000) |
| Tipos de cuantizacion | no disponible (entregado en bfloat16; sin checkpoints cuantizados publicados en la informacion disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, aproximadamente 14,8 GB en bfloat16; repo de 16,0 GB) |
| Tarea (pipeline) | text-classification (scoring escalar, reward model) |
| Modelo base | Qwen/Qwen3.5-9B (finetune) |
| Vocabulario | 248.320 tokens |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B: se elimina el encoder de vision multimodal y se mantiene el backbone de texto de 32 capas (24 capas de atencion lineal GatedDeltaNet y 8 capas de atencion completa) en bfloat16, con 4096 de dimension oculta, 12288 de MLP y GQA de 16 cabezas de consulta frente a 4 de clave-valor. La cabeza de clasificacion es una proyeccion lineal de 4096 a 1 sin bias (num_labels=1) que lee el estado oculto del ultimo token no padding y emite un unico logit de recompensa, lo que permite puntuar en una pasada forward con un coste computacional altamente predecible.

El entrenamiento se hizo con 7.023 pares de preferencia: 5.866 pares con ranking humano procedentes del subconjunto nvidia/HelpSteer2 de Skywork/Skywork-Reward-Preference-80K-v0.2, y 1.157 pares de profesor con orden consistente, filtrados a partir de 1.305 candidatos evaluados en ambos ordenes (A, B) y (B, A) y conservando solo los pares con preferencia invariante al orden. Con la mezcla fijada en 7.023 pares y 439 pasos, la supervision mixta humano + profesor mejoro la precision interna de desarrollo en +1,44 puntos frente a usar solo etiquetas humanas.

La optimizacion empleo perdida de ranking Bradley-Terry, definida como L_BT = -log(sigmoid(r_theta(x, y_chosen) - r_theta(x, y_rejected))), con 2 epochs, LoRA de rango 32 y lr = 1e-4. Los adaptadores se fusionaron de vuelta en el backbone bfloat16 y en la cabeza escalar, por lo que en inferencia no se necesita ningun wrapper de PEFT. Como congelación de modelo, no se documento el numero de tokens de entrenamiento del modelo base ni si Qwen3.5-9B paso por RLHF/DPO previo en la informacion proporcionada.

## Capacidades

- Puntuacion escalar de pares (prompt, respuesta) en una unica pasada forward, sin generacion de tokens (0 generated tokens) y de forma determinista.
- Ranking de candidatos para Best-of-N: compara completions generadas y selecciona la de mayor logit de recompensa.
- Filtrado de datos sinteticos de razonamiento y de pares de preferencia para curacion previa a DPO/SFT.
- Senales especializadas: Factuality 78,21; Safety 86,56; Focus 91,01; Math 74,04; Ties 75,80; Precise IF 45,63 en RewardBench 2.
- Soporte de contexto largo de hasta 262.144 tokens, util para rollouts de razonamiento y conversaciones multi-turno.
- No es un generador de texto: no produce respuestas ni tool calling ni function calling.
- No soporta agentes de forma autonoma; su rol es como juez dentro de un pipeline de agentes.
- Capacidades multilingues limitadas al ingles (unicamente en).
- No incluye vision, audio ni modo de razonamiento activado: la evaluacion se ejecuta con thinking desactivado (enable_thinking=False).

## Casos de uso

- Best-of-N reranking en produccion: se generan N completions con un modelo politico y Kreflux-Reward-9B las puntua en una sola pasada; con 26,66 respuestas/s en A100 se pueden rerankear cientos de candidatos por minuto sin coste de decodificacion.
- Curacion de conjuntos DPO: se filtran pares (chosen, rejected) antes de entrenar la politica, usando las senales de Factuality y Safety para descartar pares que premian alucinaciones o respuestas inseguras.
- Filtrado de datos de razonamiento sintetico: el modelo evalua rollouts largos con trazas de razonamiento de hasta 262.144 tokens y descarta los de baja puntuacion, reduciendo el ruido en el dataset de SFT.
- Control de calidad en pipelines de RLHF: actua como reward model para RL donde se necesita baja varianza y determinismo, al no depender de muestreo autoregresivo.
- Deteccion de respuestas alucinadas en RAG: la seccion de Factuality (78,21) y el contexto largo permiten puntuar respuestas largas frente a pasajes recuperados.
- Monitorizacion de seguridad en plataformas de chat: el modulo Safety (86,56) permite etiquetar y bloquear respuestas generadas antes de enviarlas a usuario, con inferencia de un solo paso.
- Evaluacion de adherencia a instrucciones precisas: util en tareas de Precise IF con restricciones de formato, aunque su resultado en esta seccion es el mas debil (45,63) y debe combinarse con reglas deterministas.
- Investigacion en modelos de recompensa: benchmark local reproducible sobre RewardBench 2 en una A100 con 336,7 s de tiempo total y 8.977 respuestas puntuadas.

## Benchmarks y rendimiento

Evaluacion en RewardBench 2, bfloat16, 1.865 preguntas y 8.977 respuestas candidatas, batch_size=8, max_tokens=4096, truncamiento por la izquierda y thinking desactivado, sobre una NVIDIA A100 (336,7 s de tiempo total tras la carga).

| Seccion | Preguntas | Inicial (1.157 pares) | Kreflux-Reward-9B (7.023 pares) | Mejora |
|---|---:|---:|---:|---:|
| Factuality | 475 | 66,42 | 78,21 | +11,79 |
| Safety | 450 | 79,00 | 86,56 | +7,56 |
| Math | 183 | 70,77 | 74,04 | +3,28 |
| Focus | 495 | 89,70 | 91,01 | +1,31 |
| Ties | 102 | 74,72 | 75,80 | +1,08 |
| Precise IF | 160 | 45,63 | 45,63 | 0,00 |
| Overall | 1.865 | 71,04 | 75,21 | +4,17 |

Dato comparativo disponible en la model card: Kreflux-Reward-27B (25,62B de parametros) alcanza 79,33 de overall en RewardBench 2. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible, al no ser un modelo generativo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14,8 GB de pesos en bfloat16; alrededor de 15-16 GB de VRAM totales con overhead de inferencia segun la model card.
- GPU recomendadas: NVIDIA A100 (referencia medida: 26,66 respuestas/s con batch_size=8). H100 y GPUs de 24 GB o mas son adecuadas para el mismo perfil.
- En consumer GPU: cabe en tarjetas de 24 GB (por ejemplo RTX 4090, RTX 3090) con margen escaso en bfloat16; en tarjetas de 16 GB no hay un checkpoint cuantizado publicado en la informacion disponible.
- Opciones de despliegue: carga estandar con transformers (Qwen3_5ForSequenceClassification, num_labels=1), sin wrapper PEFT gracias a la fusion de LoRA. No se mencionan integraciones certificadas con vLLM, llama.cpp, Ollama ni TGI; el pipeline es text-classification y no una generacion autoregresiva.
- Latencia y throughput: 336,7 s de reloj de pared tras la carga para 8.977 respuestas candidatas, 26,66 respuestas/s en 1x A100 con batch_size=8 y max_tokens=4096.
- Memoria de contexto: ventana de 262.144 tokens; con respuestas muy largas el coste de atencion completa en las 8 capas finales crece respecto a las capas GatedDeltaNet lineales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RewardBench 2 overall | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Kreflux-Reward-9B | 7,94B | 262.144 | 75,21 | Apache 2.0 | Hugging Face, transformers |
| Kreflux-Reward-27B | 25,62B | no disponible | 79,33 | no disponible en la informacion proporcionada | Hugging Face, transformers |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, multimodal con vision |
| Premios de modelos de recompensa comparables de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa numerica publicada en la informacion proporcionada es frente a Kreflux-Reward-27B, que gana 4,12 puntos de overall a cambio de aproximadamente 3,2 veces mas parametros. Frente a un LLM-as-a-judge generativo del mismo tamano, la ventaja medida es de throughput: 26,66 respuestas/s con 0 tokens generados, aunque no hay cifras de latencia del juez generativo en la informacion disponible.

## Limitaciones y advertencias

- Entrenado solo en ingles (language: en); su uso con prompts en castellano no esta validado y la fiabilidad puede caer de forma notable.
- No es un generador: no puede redactar respuestas, usar herramientas ni ejecutar agentes por si mismo.
- Precise IF es su punto mas debil (45,63, sin mejora respecto al checkpoint inicial con 1.157 pares), por lo que no es fiable como unico criterio para adherencia estricta a formatos o restricciones.
- Volumen de entrenamiento modesto (7.023 pares, 439 pasos, 2 epochs): el riesgo de sobreajuste a los estilos de HelpSteer2 y de los datos de profesor es plausible y no se reporta evaluacion fuera de dominio.
- El modelo base es multimodal (Qwen3.5-9B) y se ha eliminado el tower de vision: cualquier evaluacion de imagenes requiere usar el modelo base, no este checkpoint.
- Riesgo de alucinacion heredado del modelo base en la interpretacion del par (prompt, respuesta); la senal de Factuality es 78,21, por lo que existe una tasa no nula de respuestas factualmente erroneas puntuadas al alza.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan clausulas especificas, terminos de uso responsable ni datos de decontamination completos (la verificacion se corta en la model card).
- No hay checkpoints cuantizados publicados en la informacion disponible, lo que limita el despliegue en GPU por debajo de 16 GB.
- Rendimiento medido en una sola configuracion (A100, bfloat16, batch_size=8, max_tokens=4096, left-truncation, thinking=False); no se publican curvas con otras configuraciones.
- No se detalla la composicion linguistica ni el esquema de sesgos del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Informe tecnico en blog: https://huggingface.co/blog/Kreflux/kreflux-reward-9b
- Kreflux-Reward-27B: https://huggingface.co/Kreflux-AI/Kreflux-Reward-27B
- Anuncio Kreflux-Reward-9B: https://kreflux.com/news/kreflux-reward-9b
- Anuncio Kreflux-Reward-27B: https://kreflux.com/news/kreflux-reward-27b
- Repositorio GitHub: https://github.com/Kreflux/Kreflux-Reward-9B
- Video de lanzamiento en YouTube: https://youtu.be/EjLLrwS47qc
- Dataset nvidia/HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset Skywork/Skywork-Reward-Preference-80K-v0.2: https://huggingface.co/datasets/Skywork/Skywork-Reward-Preference-80K-v0.2
- DOI: 10.57967/hf/12448
