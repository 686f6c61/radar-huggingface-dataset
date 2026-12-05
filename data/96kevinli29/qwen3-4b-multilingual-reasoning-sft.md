# 96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT

## Resumen

Qwen3-4B-Multilingual-Reasoning-SFT es un ajuste fino supervisado (SFT) de Qwen3-4B, desarrollado por el investigador 96kevinli29, cuyo objetivo es corregir un sesgo lingüístico concreto del modelo base: Qwen3-4B resuelve problemas matemáticos planteados en español, francés o árabe, pero tiende a razonar internamente en inglés. Este ajuste entrena al modelo para que el razonamiento visible (chain-of-thought) se produzca en el idioma de la instrucción.

El modelo parte de Qwen3-4B, un transformer causal decoder-only de 4.411.424.256 parámetros, y se entrena con ajuste completo de parámetros sobre el dataset OpenR1-Math-Multilingual-43k, compuesto por 43.218 soluciones matemáticas con cadenas de razonamiento largas en seis idiomas. El checkpoint publicado corresponde a la época 2 del entrenamiento.

Su relevancia es doble: por un lado, mejora la métrica de "razonamiento en el idioma solicitado" del 39,8 % al 99,4 % en la media de idiomas no ingleses; por otro, sirve como punto de partida (warm start) para posteriores etapas de aprendizaje por refuerzo, ya que los autores publican variantes RL que corrigen el principal defecto del SFT: los bucles de repetición. La licencia Apache 2.0 y su tamaño contenido lo hacen adecuado para despliegue en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3) |
| Parámetros totales | 4.411.424.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen3-4B soporta contexto largo; el entrenamiento usa un presupuesto de generación de 24.576 tokens) |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | en, zh, es, fr, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con la arquitectura Qwen3 de 4B parámetros, ajustado mediante fine-tuning supervisado de parámetros completos (full-parameter SFT) sobre Qwen3-4B. El dataset de entrenamiento, OpenR1-Math-Multilingual-43k, contiene 43.218 soluciones matemáticas con cadenas de razonamiento largas en seis idiomas (inglés, chino, español, francés, árabe y ruso), derivadas del corpus OpenR1-Math-220k. El checkpoint publicado es el de la época 2.

La innovación principal no es arquitectónica sino de comportamiento: el entrenamiento fuerza que el razonamiento visible se redacte en el idioma de la instrucción, en lugar de en inglés. No se menciona el uso de RLHF o DPO en esta etapa; se trata exclusivamente de SFT, y el autor indica explícitamente que el modelo está pensado como punto de partida para etapas posteriores de RL (variantes RL-Mul y RL-Sum). No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de su origen.

## Capacidades

- Generación de texto y razonamiento matemático con cadenas de pensamiento largas (chain-of-thought), con una mediana de respuesta de 7.673 tokens.
- Razonamiento en el idioma de la instrucción: el 99,4 % de las respuestas no inglesas razonan en el idioma solicitado.
- Capacidades multilingües en inglés, chino, español, francés, árabe y ruso.
- Resolución de problemas de competición matemática (AIME, AMC) con presupuesto de generación de hasta 24.576 tokens.
- Conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: la model card y los tags mencionan chain-of-thought y etiquetas think, pero no se detalla su comportamiento exacto.
- Visión y audio: no soportados.

## Casos de uso

- Tutoría matemática en español: el modelo puede resolver problemas de álgebra, geometría o cálculo planteados en castellano y mostrar el desarrollo completo en español, lo que resulta adecuado para estudiantes que necesitan seguir el razonamiento en su idioma. La métrica del 99,6 % de razonamiento en español lo respalda.
- Atención al cliente técnica multilingüe: con soporte para seis idiomas y conversaciones multi-turno, puede gestionar consultas en español, francés, árabe o ruso manteniendo la coherencia lingüística a lo largo del diálogo.
- Generación de material didáctico en francés o árabe: producción de explicaciones paso a paso de ejercicios matemáticos para plataformas educativas, aprovechando que el razonamiento se mantiene en el idioma de destino.
- Punto de partida para pipelines de RL: investigadores que quieran entrenar modelos de razonamiento multilingüe pueden usar este checkpoint como warm start, ya que el autor documenta que las variantes RL eliminan los bucles de repetición del SFT.
- Evaluación comparativa de modelos multilingües: útil como baseline en experimentos sobre sesgo lingüístico en modelos de razonamiento, dado que corrige el sesgo hacia el inglés del modelo base.
- Procesamiento de problemas matemáticos en ruso o chino para investigación: el modelo permite analizar cadenas de razonamiento largas en estos idiomas con una tasa de finalización razonable (72,5 % en ruso, 79,2 % en chino).
- Despliegue en hardware de consumo: con 4,4B parámetros y licencia Apache 2.0, puede ejecutarse en una GPU de gama alta para prototipos y demos educativas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Evaluación sobre 70 problemas de competición (30 de AIME-2026 y 40 de AMC-2023) por idioma, con 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens. La métrica "Delivered (J@1)" exige respuesta correcta, razonamiento en el idioma solicitado y terminación.

| Métrica (media no inglesa) | Qwen3-4B released | SFT (este modelo) | RL additive | RL gated |
|---|---|---|---|---|
| Respuesta correcta | 76,2 % | 61,4 % | 60,1 % | 61,7 % |
| Razonamiento en el idioma solicitado | 39,8 % | 99,4 % | 99,6 % | 99,7 % |
| No finaliza | 4,7 % | 21,1 % | 1,2 % | 1,8 % |
| Delivered (J@1) | 28,6 % | 60,2 % | 59,8 % | 61,4 % |
| Delivered, best of 16 (J@16) | 35,7 % | 84,6 % | 83,1 % | 83,7 % |
| Mediana de tokens por respuesta | 5.824 | 7.673 | 4.072 | 4.463 |

Desglose por idioma (checkpoint SFT):

| Idioma | Correcto | En idioma | No finaliza | J@1 | J@16 | Mediana tokens |
|---|---|---|---|---|---|---|
| Inglés | 71,8 % | 100,0 % | 3,2 % | 71,7 % | 94,3 % | 5.369 |
| Chino | 57,5 % | 99,9 % | 20,8 % | 57,3 % | 85,7 % | 5.946 |
| Español | 64,8 % | 99,6 % | 12,3 % | 64,6 % | 87,1 % | 7.044 |
| Francés | 64,9 % | 99,0 % | 12,9 % | 64,6 % | 87,1 % | 7.512 |
| Árabe | 56,1 % | 98,4 % | 31,7 % | 53,6 % | 80,0 % | 9.103 |
| Ruso | 63,9 % | 99,9 % | 27,5 % | 61,2 % | 82,9 % | 8.760 |

Otros benchmarks (media no inglesa, métrica Delivered):

| Benchmark | Released | SFT | RL additive | RL gated |
|---|---|---|---|---|
| PolyMath (444 problemas) | 16,8 % | 34,1 % | 35,4 % | 36,8 % |
| MMLU-ProX-Lite (588 preguntas) | 24,0 % | 49,0 % | 56,2 % | 55,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 10-12 GB para contexto moderado.
- En cuantización de 8 bits: aproximadamente 4,5-5 GB de VRAM; en 4 bits, unos 2,5-3 GB (estimaciones a partir del tamaño de pesos, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 sin problemas; RTX 4080/4070 Ti (16 GB) para fp16 con contexto limitado o cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y en tarjetas de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (soporte nativo, tag text-generation-inference y endpoints_compatible), TGI, vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas en el repo).
- Latencia y throughput: no disponibles en la información proporcionada. El presupuesto de generación recomendado es de 24.576 tokens, lo que implica respuestas largas y coste computacional elevado en tareas de razonamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento multilingüe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,4B | no disponible | 99,4 % en idioma solicitado (media no inglesa) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4,4B | no disponible | 39,8 % en idioma solicitado | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-RL-Mul | 4,4B | no disponible | 99,6 % en idioma solicitado; 1,2 % sin finalizar | Apache 2.0 (según repo del autor) | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-RL-Sum | 4,4B | no disponible | 99,7 % en idioma solicitado; 1,8 % sin finalizar | Apache 2.0 (según repo del autor) | Hugging Face |

No se dispone de datos de benchmarks de modelos de otros desarrolladores en la información proporcionada para una comparación más amplia.

## Limitaciones y advertencias

- Bucles de repetición: el 21,1 % de las respuestas no inglesas no finalizan, principalmente por bucles de repetición. Es el defecto principal del checkpoint SFT y el motivo por el que el autor recomienda las variantes RL para uso en producción.
- Precisión inferior al modelo base en la media no inglesa: la tasa de respuesta correcta baja del 76,2 % al 61,4 %; el SFT prioriza el idioma del razonamiento a costa de precisión.
- Rendimiento desigual por idioma: el árabe es el más afectado (31,7 % sin finalizar, J@1 del 53,6 %), seguido del ruso (27,5 % sin finalizar).
- Respuestas largas: mediana de 7.673 tokens, un 32 % más que el modelo base, lo que incrementa coste y latencia.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de razonamiento matemático, puede producir desarrollos plausibles pero incorrectos.
- Sesgos: no documentados en la información proporcionada.
- Idiomas: solo seis idiomas (en, zh, es, fr, ar, ru); no se garantiza comportamiento en otros.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B tiene sus propios términos que deben respetarse.
- Benchmarks no verificados: los resultados del model-index están marcados como no verificados y proceden del propio autor.
- Contexto: la longitud de contexto efectiva no se especifica; el entrenamiento usa un presupuesto de generación de 24.576 tokens, pero no se confirma la ventana de contexto del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/OpenR1-Math-Multilingual-43k
- Dataset original: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Variante RL-Mul: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Mul
- Variante RL-Sum: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Sum
- Paper (arXiv): https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
