# liucathy24/Qwen3-8B-HelpSteer2-Debiased-RM

## Resumen

Qwen3-8B-HelpSteer2-Debiased-RM es un modelo de recompensa (reward model) escalar para clasificación de secuencias, derivado de Qwen/Qwen3-8B y entrenado por el usuario liucathy24 sobre 4.800 comparaciones por pares del dataset nvidia/HelpSteer2. Su salida es un único logit (`num_labels=1`) que puntúa la calidad de una respuesta `(prompt, response)`, pensado para ser usado directamente en pipelines de RLHF, GRPO o reranking Best-of-N sin clases envoltorio personalizadas.

Su rasgo diferencial es el objetivo Bradley-Terry con eliminación de sesgo de longitud (length-debiased): el modelo reduce en un 97,2% la correlación entre la recompensa predicha y la longitud del texto respecto a un control Standard BT entrenado con los mismos datos, manteniendo un 73,53% de precisión por pares en HelpSteer2 Val con margen >= 1,0. Está empaquetado como checkpoint fusionado en BF16 con sharded safetensors, listo para `AutoModelForSequenceClassification`.

Es relevante ahora porque el sesgo por verbosidad es una causa principal de recompensa-hacking en RLHF y reranking; este modelo ofrece una alternativa lista para usar con licencia Apache 2.0 y soporte para endpoints de text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen3, cabeza de clasificación secuencial escalar (`num_labels=1`) |
| Parametros totales | 7.568.409.600 (~7,57B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1280 tokens recomendados en entrenamiento/evaluación (contexto base Qwen3 no indicado en la ficha) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; el repositorio no publica versiones GGUF ni INT8/INT4 oficiales |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (sharded, BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B y se adapta a una tarea de clasificación seq2seq con `num_labels=1` mediante una cabeza escalar sobre el token final sin bias. El ajuste se realizó con LoRA (`r=16`) durante 1 época, `lr=4e-5`, y los pesos se publicaron fusionados en BF16 con safetensors. El tokenizador mantiene `pad_token_id=151643` (`<|endoftext|>`) y recomienda `padding_side="right"` y la plantilla de chat con `add_generation_prompt=False` y `enable_thinking=False` para paridad de calibración.

El objetivo de entrenamiento es Bradley-Terry sobre 4.800 pares humanos de HelpSteer2, con dos términos de debiasing de longitud: ponderación anti-verbosidad de 1,6x en pares donde la respuesta preferida es más corta que la rechazada (`L_w < L_l`) y una penalización diferenciable de correlación log-longitud `0,30 * corr(r, log L)^2` dentro de cada batch. No se especifica el número de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF/DPO. El autor menciona además una evaluación downstream en un esquema de GRPO híbrido con safety gate.

## Capacidades

- Puntuación escalar de calidad de respuestas `(prompt, response)` mediante `AutoModelForSequenceClassification` con `num_labels=1`
- Reranking Best-of-N: ordenar candidatos generados por el modelo de política según su puntuación
- Reward shaping para RLHF / GRPO con reducción de sesgo por verbosidad y longitud
- Preferencia por concisión y claridad: en el conjunto zero-shot de soporte al cliente con pares factualmente correctos, la precisión anti-verbosidad es 100,0% (claridad 78,0%)
- Calibración moderada (ECE 0,0233 en HelpSteer2 Val con margen >= 1,0)
- Integración directa con transformers, text-embeddings-inference y endpoints compatibles
- No se describe soporte de tool calling, capacidades de agente, visión ni audio; es un modelo de clasificación, no generativo

## Casos de uso

- Reranking Best-of-N en servicios de generación: generar N respuestas y seleccionar la de mayor logit del modelo recompensa, priorizando respuestas correctas y concisas.
- RLHF y GRPO en pipelines de alineamiento: usar el logit como término `r_total` combinado con verificadores deterministas de corrección y seguridad (como el safety-gate descrito por el autor).
- Investigación sobre reward-hacking y sesgo de verbosidad: usar el modelo y su control Standard BT para medir correlaciones recompensa-longitud y efectos de calibración.
- Evaluación automática de respuestas en soporte al cliente: en pares con respuestas factualmente correctas, el modelo discrimina claridad frente a relleno; el autor reporta 100,0% de precisión anti-verbosidad en zero-shot.
- Destilación de estilos concisos en datos sintéticos: puntuar candidatos generados largos y cortos y filtrar los que obtienen menor recompensa.
- Control de calidad en datasets de chat: aplicar `score_pair` para detectar respuestas excesivamente extensas o con relleno antes de publicar o entrenar.
- Experimentación offline con transformadores: inferencia directa con `AutoModelForSequenceClassification` para prototipos reproducibles con `enable_thinking=False`.

## Benchmarks y rendimiento

| Split de evaluación | Modelo | Pairwise Acc | Anti-Verbosity Acc (`L_w < L_l`) | ECE 10-bin | `corr(r, tok_len)` | Length-Bias Cut |
|---|---:|---:|---:|---:|---:|---:|
| HelpSteer2 Val (`n=204`, margen >= 1,0, 1280 ctx) | Standard BT RM | 75,00% | 67,09% | 0,0345 | +0,2060 | baseline |
| HelpSteer2 Val (`n=204`, margen >= 1,0, 1280 ctx) | Este modelo | 73,53% | 77,22% (+10,13 pp) | 0,0233 | -0,0058 | -97,2% |
| HelpSteer2 Val (`n=359`, margen >= 0,25, 1280 ctx) | Standard BT RM | 69,92% | 60,43% | 0,0490 | +0,2142 | baseline |
| HelpSteer2 Val (`n=359`, margen >= 0,25, 1280 ctx) | Este modelo | 68,52% | 69,78% (+9,35 pp) | 0,0284 | -0,0174 | -91,9% |
| Zero-shot: pares de soporte al cliente válidos (`n=200`) | Este modelo | 89,00% | 100,0% (claridad 78,0%) | 0,2002 | -0,8395 | zero-shot |

Impacto downstream reportado por el autor en GRPO híbrido con safety gate: 99,50% `pass^1` (98,00% `pass^4`, consistencia all-4/4), 0,00% acciones ilegales y respuestas un 34% más cortas que Offline SimPO.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15 GB en BF16 para pesos (7,57B parámetros), más overhead de activaciones según batch y longitud; con cuantización no oficial no hay cifras publicadas.
- GPU recomendadas: A100/H100 para evaluación por lotes o contexto completo; RTX 4090 (24 GB) y GPU consumer de 24 GB pueden ejecutar éste en BF16 con batch reducido.
- GPU consumer: cabe en una RTX 4090/RTX 3090 de 24 GB en BF16; en tarjetas de 16 GB requeriría cuantización no publicada por el autor.
- Despliegue: `transformers` con `device_map="auto"`, `text-embeddings-inference` y endpoints compatibles; no se indica soporte específico de vLLM, llama.cpp, Ollama o TGI más allá de la etiqueta `text-embeddings-inference`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque / rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3-8B-HelpSteer2-Debiased-RM (este modelo) | 7,57B | 1280 recomendado | RM Bradley-Terry length-debiased; anti-verbosity 77,22% en HelpSteer2 Val (n=204, margen >= 1,0) | Apache 2.0 | Hugging Face, 0 descargas |
| Control Standard BT RM sobre HelpSteer2 (misma base) | 7,57B | 1280 contexto de eval | RM Bradley-Terry estándar; pairwise 75,00%, anti-verbosity 67,09%, corr longitud +0,2060 | No disponible | Entrenado por el autor como referencia, no publicado por separado |
| Qwen/Qwen3-8B base | 8,19B | Contexto no disponible en la ficha | Modelo generativo general, no reward model | Apache 2.0 | Hugging Face |
| Otros reward models de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo de dataset y dominio: entrenado solo con 4.800 pares de nvidia/HelpSteer2 y evaluado principalmente en HelpSteer2 Val y un conjunto zero-shot de soporte al cliente; el comportamiento en otros dominios no está validado.
- Riesgo de Goodharting: el autor advierte explícitamente de no usar el modelo como sustituto único de verificadores deterministas de corrección o seguridad en flujos de alto riesgo.
- Idioma: solo inglés (`language: en`); no se garantiza rendimiento en castellano u otros idiomas.
- Contexto: la evaluación se realizó a 1.280 tokens; el comportamiento con prompts más largos no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado de Qwen/Qwen3-8B conviene revisar la licencia del modelo base y las obligaciones de atribución.
- Calibración zero-shot: ECE 0,2002 en el conjunto de soporte al cliente, considerablemente peor que en HelpSteer2 Val; no interpretar los logits como probabilidades sin recalibrar.
- Tamaño y evaluación: repo de 15,1 GB; 0 descargas y 0 likes en el momento de la consulta, sin pruebas de terceros publicadas.
- Formato de entrada: requiere `apply_chat_template(..., add_generation_prompt=False, enable_thinking=False)` y `padding_side="right"` para la paridad de calibración; otros formatos pueden degradar las puntuaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liucathy24/Qwen3-8B-HelpSteer2-Debiased-RM
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/HelpSteer2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Página del pipeline `text-classification`: https://huggingface.co/tasks/text-classification
