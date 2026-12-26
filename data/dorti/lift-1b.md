# dorti/LIFT-1B

## Resumen

LIFT-1B es un modelo de lenguaje de 1.531 millones de parámetros desarrollado por dorti (Dor Tirosh, Ido Amos y Mor Geva) que implementa la arquitectura LIFT (Latent Information Feedback Transformer). Se trata de una variante de OLMo 2 de 16 capas en la que cada posición recibe un "estado" procedente de la distribución de siguiente token de la posición anterior, recortada a los 1.024 tokens más probables, suavizada con temperatura 1,5 y proyectada como suma ponderada de filas de la matriz de embeddings de entrada. Un pequeño módulo de fusión suma ese estado al embedding del token.

El modelo resuelve el problema de la realimentación de información entre pasos de generación en un transformer estándar: durante el preentrenamiento los estados provienen de un profesor de 1B parámetros entrenado con 222.000 millones de tokens (perplejidad 18,62), lo que mantiene el entrenamiento totalmente paralelo; en inferencia el modelo alimenta sus propios estados. Se entrenó con 107.400 millones de tokens (5x Chinchilla) del mix de la etapa 1 de OLMo 2.

Es relevante ahora porque el checkpoint publicado obtiene 18,81 de perplejidad en C4 frente a 19,79 de un transformer con los mismos tokens y 19,17 de un transformer con presupuesto de cómputo equivalente (152.400 millones de tokens), y supera también a una destilación del mismo profesor (19,40). El repositorio incluye revisiones intermedias del tronco, estados completos de entrenamiento y los checkpoints de otros modelos del paper.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador OLMo 2 con capa de fusión de estado (LIFT) |
| Parámetros totales | 1.531,1 M (1.073,7 M no-embedding en la pila Transformer, más la capa de fusión) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors; el modelo admite carga en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas / ancho / cabezas | 16 / 2048 / 16 |
| Embeddings | no atados (untied) |
| Tokenizer | dolma2 (OLMo 2), vocabulario de 100.278 tokens |
| Tokens de entrenamiento | 107.400 millones (5x Chinchilla) |
| Estado LIFT | top-1.024 tokens, temperatura 1,5 |

## Arquitectura y entrenamiento

LIFT-1B parte del decodificador OLMo 2 con 16 capas, ancho 2048, 16 cabezas y embeddings no atados, sobre el tokenizer dolma2 de OLMo 2 (100.278 tokens). La innovación es el canal de estado: en cada posición se construye un vector como suma ponderada de filas de la matriz de embeddings de entrada, usando las probabilidades de siguiente token de la posición anterior recortadas a los 1.024 tokens más probables y suavizadas con temperatura 1,5; una capa de fusión suma ese vector al embedding del token actual. Durante el preentrenamiento los estados los genera un profesor de 1B parámetros entrenado con 222.000 millones de tokens (perplejidad 18,62), decisión que permite mantener el paralelismo total del entrenamiento en lugar de ejecutar la realimentación secuencialmente.

Los datos son el mix de la etapa 1 de OLMo 2 (dataset `allenai/olmo-mix-1124`) y el total es de 107.400 millones de tokens. El plan de LR es WSD: tasa constante durante el 90% del entrenamiento y un 10% final de annealing que incluye la fase de adaptación autoalimentada (self-feeding), en la que el modelo pasa a usar sus propios estados. El checkpoint `main` corresponde al final del entrenamiento (semilla 6198, el modelo de 1B de la Tabla 1 del paper). Se publican además revisiones del tronco previas al annealing en 21,5B, 42,9B, 64,4B, 85,9B y 96,6B tokens.

En inferencia, el modo por defecto (`"self"`) alimenta al modelo su propio estado de la posición anterior, lo que obliga a procesar el prompt token a token con KV cache. Existen otros modos: `"none"`, que usa un estado placeholder aprendido y permite una pasada paralela; `"refine"`, que hace `lift_passes` pasadas paralelas refinando los estados; y el paso de estados externos (`lift_states=`), construidos desde los logits de otro modelo. No se soporta beam search porque cada haz necesitaría su propio estado.

## Capacidades

- Generación de texto autorregresiva en inglés con decodificación greedy y muestreo.
- Canal de realimentación de estado LIFT: el modelo condiciona cada token en la distribución de tokens del paso anterior, lo que puede explotarse en modos `"self"`, `"none"`, `"refine"` y con estados externos.
- Razonamiento y utilidades de lenguaje propias de un modelo de 1B tras 107,4B tokens; el paper reporta benchmarks downstream y pruebas de aritmética.
- Uso como estudiante en un esquema de destilación guiada por profesor: la función `lift_states_from_logits` construye estados a partir de los logits de otro modelo.
- No dispone de modo pensamiento explícito, visión, audio, tool calling nativo ni capacidades de agente documentadas.
- Multilingüismo no disponible: la model card declara únicamente inglés.

## Casos de uso

- Continuación y generación de texto en inglés con presupuesto de cómputo reducido: el checkpoint de 1,5B parámetros rinde por debajo de un transformer de 152,4B tokens con presupuesto equivalente, útil como modelo base ligero en entornos con una sola GPU.
- Investigación sobre realimentación latente: los modos `"self"`, `"none"` y `"refine"` permiten ablacionar el efecto del canal de estado sin cambiar los pesos, lo que resulta adecuado para experimentos reproducibles sobre preentrenamiento.
- Destilación con profesor guiado por estados: usando `lift_states_from_logits` se pueden construir estados a partir de los logits de un modelo mayor y evaluar la construcción en pasada paralela.
- Evaluación comparativa de perplejidad: la métrica de perplejidad en C4 sobre las 971 secuencias de 1.024 tokens del conjunto de validación de OLMo 2 permite reproducir directamente la Tabla de resultados del paper.
- Análisis de escalado con checkpoints intermedios: las revisiones del tronco en 21,5B, 42,9B, 64,4B, 85,9B y 96,6B tokens, más los estados completos de entrenamiento en puntos de rama de 4,5x, permiten estudiar la dinámica de entrenamiento.
- Estudios sobre plan de LR y fases de annealing: la transición de estados del profesor a estados propios en el 10% final del plan WSD es un escenario concreto para analizar adaptación autoalimentada.

## Benchmarks y rendimiento

Resultados de perplejidad en C4 sobre el conjunto de evaluación del paper (971 secuencias de 1.024 tokens del conjunto de validación de OLMo 2 C4):

| Modelo | Tokens | C4 PPL |
|---|---|---|
| LIFT | 107,4B | 18,81 |
| LIFT w/o states | 107,4B | 19,62 |
| Transformer, token-matched | 107,4B | 19,79 |
| Transformer, compute-matched | 152,4B | 19,17 |
| Destilación del mismo profesor | 107,4B | 19,40 |

El paper reporta además benchmarks downstream, pruebas de aritmética y medias de tres semillas; esos valores concretos no están en la información disponible de la model card.

## Requisitos de hardware

- El repositorio pesa 12,2 GB en safetensors; la carga en bfloat16 exige aproximadamente 3,1 GB solo de pesos, más activaciones, KV cache y los tensores del estado LIFT.
- VRAM estimada para inferencia (sin cuantizar, lado del cálculo): 4-6 GB para contexto corto; crece con la longitud de contexto.
- Cabe en GPU de consumo, incluidas RTX 3090 y RTX 4090 (24 GB), y en tarjetas con 8-16 GB si se dispone de pesos cuantizados, aunque la model card no publica cuantizaciones específicas.
- El modo `"self"` procesa el prompt token a token con KV cache, por lo que la latencia del prefill es mayor que en el modo `"none"`, que hace una única pasada paralela.
- El modo `"refine"` ejecuta `lift_passes` pasadas paralelas, un compromiso entre latencia y uso activo del canal de estado.
- Opciones de despliegue: el soporte documentado es `transformers` con soporte de OLMo 2 y `trust_remote_code=True` (código en `modeling_lift.py`). La model card no documenta integración con vLLM, llama.cpp, Ollama ni TGI; la naturaleza secuencial del modo `"self"` complica dichos backends.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (C4 PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIFT-1B | 1.531,1 M | 4096 | 18,81 | Apache 2.0 | Hugging Face, `trust_remote_code` |
| OLMo 2 1B (referencia del paper "Transformer, token-matched") | 1B de la pila Transformer | no disponible | 19,79 | Apache 2.0 | no disponible en esta ficha |
| Destilación del mismo profesor (107,4B tokens) | no disponible | no disponible | 19,40 | no disponible | no disponible |
| Transformer compute-matched (152,4B tokens) | no disponible | no disponible | 19,17 | no disponible | no disponible |

El resto de modelos de la comparativa (otros profesores, semillas y ablaciones) se publican en `dorti/LIFT-paper-models`, pero sus especificaciones no están detalladas en la información disponible.

## Limitaciones y advertencias

- Solo inglés: la model card declara el idioma `en` y no hay capacidades multilingües documentadas.
- El modo `"self"` es intrínsicamente secuencial en el prefill (token a token con KV cache), lo que penaliza la latencia y limita el paralelismo frente a un transformer estándar.
- No hay soporte de beam search: cada haz requeriría su propio estado.
- Requiere `trust_remote_code=True` y carga código Python propio del repositorio (`modeling_lift.py`), un riesgo de seguridad y de reproducibilidad a tener en cuenta en producción.
- Cualquier cuantización debe validarse: la model card no documenta versiones GGUF ni compatibilidad con backends de inferencia optimizados.
- Riesgo de alucinación y sesgos esperables en un modelo de 1B entrenado con el mix de OLMo 2; no se documentan evaluaciones de seguridad ni de sesgo en la información disponible.
- Los resultados publicados se miden con estados propios (modo `"self"`); usar otro modo cambia las cifras y debe compararse contra la fila "LIFT w/o states" (19,62).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos de los datos de OLMo 2 si el despliegue es sensible a la procedencia del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dorti/LIFT-1B
- Paper (arXiv): https://arxiv.org/abs/2609.38149
- Código: https://github.com/dortirosh1/LIFT
- Checkpoints de entrenamiento: https://huggingface.co/dorti/LIFT-training-checkpoints
- Modelos del paper (profesores, semillas, ablaciones): https://huggingface.co/dorti/LIFT-paper-models
- Dataset de entrenamiento: allenai/olmo-mix-1124
