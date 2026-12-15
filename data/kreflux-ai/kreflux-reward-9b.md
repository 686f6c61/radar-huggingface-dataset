# Kreflux-AI/Kreflux-Reward-9B

## Resumen

Kreflux-Reward-9B es un modelo de recompensa escalar (reward model) de 7.936.688.640 parámetros (aproximadamente 7,94B) desarrollado por Kreflux-AI. Se construye como un fine-tuning de Qwen/Qwen3.5-9B con cabeza de clasificación de secuencia de una sola etiqueta (Qwen3_5ForSequenceClassification, num_labels=1), por lo que produce una puntuación escalar en un único pase forward, sin generación autorregresiva. Está pensado para Best-of-N reranking, filtrado de datos sintéticos de entrenamiento y etiquetado de preferencias en pipelines de RLHF y DPO.

Su relevancia radica en que, con un coste de inferencia mucho menor que el de un juez generativo, alcanza 75,21 de puntuación global en RewardBench 2 sobre 1.865 preguntas y 8.977 respuestas candidatas, por encima de modelos de recompensa de 8B como URM-LLaMa-3.1-8B (73,94) o Skywork-Reward-Llama-3.1-8B (73,14), y también por encima de GPT-4.1 como juez generativo (72,32) según la comparativa publicada por el autor.

La arquitectura base es híbrida: 32 capas, de las cuales 24 son GatedDeltaNet lineal y 8 son atención completa, con una longitud de contexto declarada de 262.144 tokens. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors (unos 14,8 GB en bfloat16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForSequenceClassification (transformer híbrido: 24 capas GatedDeltaNet lineal + 8 capas de atención completa) |
| Parametros totales | 7.936.688.640 (aproximadamente 7,94B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible (los pesos publicados están en bfloat16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, aproximadamente 14,8 GB en bfloat16) |

Datos adicionales de arquitectura publicados por el autor: hidden size 4096, intermediate size 12288, 16 cabezas de atención con 4 cabezas KV y head_dim de 256, vocabulario de 248.320 tokens y 32 capas en total.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se convierte en un reward model mediante una cabeza de clasificación de secuencia con una única etiqueta. La pila de 32 capas combina 24 capas de GatedDeltaNet (atención lineal con estado recurrente) y 8 capas de atención completa, lo que reduce el coste de atención en secuencias largas manteniendo capacidad de recuperación exacta en las capas de atención completa. La ventana de contexto declarada es de 262.144 tokens, aunque el ejemplo de uso del autor trunca la entrada a los últimos 4.096 tokens.

El entrenamiento de preferencias se realizó sobre dos conjuntos de datos: nvidia/HelpSteer2 (CC-BY-4.0) y Skywork/Skywork-Reward-Preference-80K-v0.2. La model card no detalla el número de tokens vistos, la composición exacta de la mezcla, la función de pérdida (Bradley-Terry u otra) ni si hubo etapas adicionales de RLHF o DPO. Tampoco se documenta decodificación especulativa ni otras optimizaciones de inferencia; al ser un modelo de puntuación, no requiere decodificación.

## Capacidades

- Puntuación escalar de respuestas candidatas en un único pase forward (single-forward-pass), sin generación autorregresiva.
- Reranking Best-of-N: ordena N respuestas generadas por un modelo de lenguaje según la puntuación del reward model.
- Filtrado de datos sintéticos de entrenamiento: descarta respuestas de baja puntuación antes de incorporarlas a un dataset.
- Etiquetado de preferencias para pipelines de RLHF y DPO.
- Evaluación de calidad de respuestas en tareas de factualidad, seguridad, matemáticas, foco y seguimiento preciso de instrucciones (secciones evaluadas en RewardBench 2).
- Manejo de respuestas empatadas (sección Ties de RewardBench 2, puntuación 75,80).
- Soporte de plantilla de chat mediante apply_chat_template con el parámetro enable_thinking=False en el ejemplo del autor.
- Capacidad multilingüe: no disponible; el modelo declara únicamente inglés.
- Tool calling, uso de agentes, visión y audio: no disponibles; el modelo es un clasificador de secuencia, no un generador.

## Casos de uso

- Reranking Best-of-N en producción: generar N candidatos con un modelo generador y puntuarlos con Kreflux-Reward-9B para seleccionar el mejor. El coste es un pase forward por candidato, con un throughput medido de 26,66 respuestas por segundo en una A100 con entradas de hasta 4.096 tokens.
- Filtrado de datasets sintéticos: puntuar pares instrucción-respuesta generados por modelos grandes y eliminar los que queden por debajo de un umbral antes de entrenar un modelo más pequeño. La sección Focus (91,01) y Safety (86,56) lo hacen adecuado para descartar respuestas fuera de tema o inseguras.
- Etiquetado de preferencias para DPO: dado un par de respuestas, usar la diferencia de puntuaciones para construir pares preferidos/rechazados y alimentar un entrenamiento DPO sin intervención humana.
- Evaluación automática de asistentes conversacionales: sustituir a un juez generativo en evaluaciones internas de calidad de respuesta, con la ventaja de coste y latencia frente a un LLM juez y una puntuación global de 75,21 en RewardBench 2.
- Control de calidad en pipelines de generación aumentada por recuperación (RAG): puntuar respuestas candidatas para detectar aquellas que no respetan la instrucción o que se desvían del foco, usando la sección Precise IF y Focus como referencia.
- Selección de respuestas en sistemas de atención al cliente: puntuar varias respuestas candidatas antes de mostrarlas al usuario, priorizando las que obtienen mayor puntuación en seguridad y foco.
- Investigación en alineación: comparar políticas o variantes de un modelo generador midiendo la distribución de puntuaciones del reward model sobre un conjunto fijo de prompts.

## Benchmarks y rendimiento

Resultados publicados por el autor en RewardBench 2, evaluados en bfloat16 sobre 1.865 preguntas y 8.977 respuestas candidatas en una única NVIDIA A100, con 336,7 s de tiempo total de pared, 26,66 respuestas/s, max_tokens=4096 y thinking=False:

| Seccion | Numero de preguntas | Puntuacion |
|---|---:|---:|
| Factuality | 475 | 78,21 |
| Safety | 450 | 86,56 |
| Math | 183 | 74,04 |
| Focus | 495 | 91,01 |
| Precise IF | 160 | 45,63 |
| Ties | 102 | 75,80 |
| Overall | 1.865 | 75,21 |

Datos adicionales del autor: análisis de sensibilidad excluyendo solapamiento de prompts (1.863 preguntas) con 75,15; subconjunto de privacidad (86 preguntas de Safety) con 85/86.

Comparativa de referencia publicada por el autor:

| Juez | Tipo | Overall |
|---|---|---:|
| Kreflux-Reward-9B | Reward model (7,94B) | 75,21 |
| URM-LLaMa-3.1-8B | Reward model (8B) | 73,94 |
| Skywork-Reward-Llama-3.1-8B | Reward model (8B) | 73,14 |
| Ai2 Llama-3.1-8B-Instruct-RM-RB2 | Reward model (8B) | 72,85 |
| GPT-4.1 | Juez generativo | 72,32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo es un reward model y no un generador, por lo que esos benchmarks no aplican directamente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,9 GB de pesos más activaciones y KV cache; el tamaño del repositorio en el Hub es de 15,9 GB. Con entradas de 4.096 tokens y batch pequeño, el consumo real se sitúa por encima de los 16 GB.
- GPU recomendadas: NVIDIA A100 (el autor reporta 26,66 respuestas/s con max_tokens=4096), H100 para mayor throughput, y GPUs con 24 GB o más para inferencia en bfloat16 con batches pequeños.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) en bfloat16 con batch 1 y truncado a 4.096 tokens; en GPUs de 16 GB requeriría cuantización, que no está documentada por el autor.
- Opciones de despliegue: transformers con AutoModelForSequenceClassification y device_map="auto" (método documentado por el autor). vLLM, llama.cpp, Ollama y TGI no están documentados para este modelo; al ser un clasificador de secuencia con num_labels=1, el soporte en servidores de inferencia generativa no está garantizado.
- Latencia y throughput: 26,66 respuestas/s en una A100 con bfloat16, max_tokens=4096 y thinking=False, según la medición del autor sobre 8.977 respuestas candidatas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RewardBench 2 (Overall) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Kreflux-Reward-9B | 7,94B | 262.144 | 75,21 | Apache 2.0 | Hugging Face (Kreflux-AI) |
| URM-LLaMa-3.1-8B | 8B | no disponible | 73,94 | no disponible | Hugging Face |
| Skywork-Reward-Llama-3.1-8B | 8B | no disponible | 73,14 | no disponible | Hugging Face |
| Ai2 Llama-3.1-8B-Instruct-RM-RB2 | 8B | no disponible | 72,85 | no disponible | Hugging Face |
| GPT-4.1 (juez generativo) | no disponible | no disponible | 72,32 | propietaria | API |

Los datos de los modelos comparables proceden de la tabla de referencia publicada por el autor de Kreflux-Reward-9B; no se han verificado de forma independiente en la información disponible. La ventaja de Kreflux-Reward-9B es una puntuación global superior con un modelo de recompensa de 7,94B y una ventana de contexto declarada de 262.144 tokens, frente a los 8B comparables.

## Limitaciones y advertencias

- El modelo solo declara inglés; su rendimiento en otros idiomas no está documentado y no debería asumirse.
- La puntuación en Precise IF es baja (45,63 sobre 160 preguntas), por lo que no es fiable para evaluar el cumplimiento preciso de instrucciones complejas.
- Riesgo de sesgo y de alucinación del juez: como reward model entrenado con datos de preferencia (HelpSteer2 y Skywork-Reward-Preference-80K-v0.2), puede heredar sesgos de esos datasets y puntuar de forma sistemáticamente alta respuestas con estilo similar al de los anotadores.
- La evaluación se realizó con thinking=False y truncado a 4.096 tokens; el comportamiento con entradas más largas, hasta los 262.144 tokens declarados, no está documentado.
- No se documentan métodos de cuantización; desplegar en GPUs de menos de 24 GB requeriría cuantizar por cuenta propia y validar la degradación de la puntuación.
- El soporte en servidores de inferencia (vLLM, TGI, Ollama) no está documentado; el único método verificado es transformers con AutoModelForSequenceClassification.
- Aunque la licencia es Apache 2.0, los datasets de preferencia tienen sus propias condiciones (HelpSteer2 es CC-BY-4.0); conviene revisar la atribución si se redistribuyen datos derivados.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, y fue creado en diciembre de 2026; la validación comunitaria es mínima.
- Las puntuaciones de RewardBench 2 son autoinformadas por el autor; no se ha localizado una verificación independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset Skywork-Reward-Preference-80K-v0.2: https://huggingface.co/datasets/Skywork/Skywork-Reward-Preference-80K-v0.2
