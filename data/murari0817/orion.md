# Murari0817/Orion

## Resumen
Orion es un modelo de lenguaje base de 113,3 millones de parámetros, desarrollado por Murari0817 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo decoder-only entrenado desde inicialización aleatoria con un pipeline propio, sin reutilizar pesos preentrenados ni hacer fine-tuning de otro LLM, según indica su model card. La arquitectura es compatible con Qwen3 y emplea RMSNorm, GQA, QK-Norm, RoPE con theta 500.000 y SwiGLU, con un vocabulario de 32.768 tokens y una ventana de contexto de 4.096 tokens.

Resuelve una necesidad experimental concreta: ofrecer un pequeño modelo de lenguaje base reproducible, con el código de entrenamiento y el checkpoint crudo disponibles en el repositorio. El último checkpoint ha acumulado aproximadamente 5.600 millones de tokens de exposición durante el entrenamiento. Es relevante ahora como referencia para investigar entrenamiento desde cero a pequeña escala y para evaluar el comportamiento de arquitecturas tipo Qwen3 en modelos de ~100 M de parámetros.

No obstante, sus resultados en benchmarks son bajos: varios conjuntos están en torno al azar y el propio autor advierte de que no debe confiarse en la precisión factual de las salidas. No es un modelo instruido, sino un modelo base que continúa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only tipo transformer, compatible con Qwen3ForCausalLM; pre-norm RMSNorm, GQA, QK-Norm, RoPE (theta 500.000), SwiGLU, sin sesgos |
| Parametros totales | 113.270.272 (~113,3 M), embeddings atados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (checkpoint en FP32; el repositorio incluye safetensors y ONNX) |
| Idiomas soportados | No disponibles oficialmente; el entrenamiento menciona inglés y datos de idiomas indicos (hindi, bengalí, tamil, odia) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors FP32 y ONNX |

## Arquitectura y entrenamiento
Orion es un transformer decoder-only con 14 capas, dimensión oculta de 768, 12 cabezas de consulta y 4 cabezas KV (GQA), normalización RMSNorm previa, QK-Norm, RoPE con theta 500.000 y activación SwiGLU. No utiliza sesgos y comparte los embeddings de entrada y salida. Su vocabulario es de 32.768 tokens y la ventana de contexto es de 4.096 tokens.

El entrenamiento se divide en dos fases. La fase inicial acumuló 2.000 millones de tokens y utilizó el optimizador Muon para matrices junto con AdamW y un schedule WSD; se entrenó con contexto de 1.024 tokens y el último 15 % de los tokens con 4.096. La fase de preentrenamiento continuado partió del checkpoint inicial del propio Orion y acumuló 3.599.761.408 tokens en 13.732 pasos de optimizador, añadiendo shards de FineWeb-Edu y FineMath en inglés a la mezcla inicial. El total acumulado es de 5.599.761.408 exposiciones a tokens, que el autor aclara que son acumulativas y no tokens únicos. No se menciona RLHF ni DPO.

## Capacidades
- Generación de texto autoregresiva como modelo base: continúa texto, no sigue instrucciones.
- Razonamiento y conocimiento limitados: MMLU en torno al 25,9 % y varias tareas de sentido común cerca del azar.
- Aritmética básica y multistep limitada: ArithMark 3.0 con 34,40 % de precisión bruta.
- Capacidades multilingües limitadas, con datos y evaluaciones en hindi, bengalí, tamil y odia.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de modo de razonamiento explícito ni etiquetas think.
- Sin capacidades de visión ni audio.
- Evaluación de generación de código no realizada según la model card.

## Casos de uso
- Investigación en entrenamiento desde cero: usar el modelo y el código de `training/` como baseline reproducible para estudiar arquitecturas tipo Qwen3 a escala de ~100 M de parámetros.
- Experimentos de tokenización y preentrenamiento: evaluar el impacto de un vocabulario de 32.768 tokens y de contextos de 1.024 y 4.096 tokens en modelos pequeños.
- Estudio de optimizadores: comparar Muon + AdamW con WSD frente a alternativas en un presupuesto de ~5,6 B de tokens.
- Evaluación de modelos pequeños: emplear los resultados de lm-evaluation-harness 0.4.13 y ArithMark 3.0 como punto de referencia para otros modelos de tamaño similar.
- Pruebas de continuación de texto en inglés: generar continuaciones controladas con `temperature` y `max_new_tokens` para estudiar perplejidad y coherencia local.
- Experimentos de lenguas indicas: analizar el comportamiento en hindi, bengalí, tamil y odia mediante bits per byte y tareas como Belebele o XNLI, sabiendo que las puntuaciones están cerca del azar.
- Prototipado educativo de despliegue: probar pipelines de transformers, ONNX y text-generation-inference con un modelo de 113 M de parámetros que cabe en hardware modesto.

## Benchmarks y rendimiento
Evaluación con lm-evaluation-harness 0.4.13, 0-shot, FP32 y contexto de 4.096, según la model card.

| Benchmark | Precisión | Precisión normalizada | Azar aproximado |
|---|---|---|---|
| PIQA | 63,06 % | 61,43 % | 50 % |
| HellaSwag | 29,33 % | 32,07 % | 25 % |
| ARC-Easy | 47,85 % | 43,18 % | ~25 % |
| ARC-Challenge | 21,50 % | 25,85 % | ~25 % |
| WinoGrande | 49,96 % | – | 50 % |
| COPA | 65,00 % | – | 50 % |
| WSC273 | 54,21 % | – | 50 % |
| OpenBookQA | 18,00 % | 30,40 % | 25 % |
| SciQ | 74,80 % | 64,70 % | 25 % |
| BoolQ | 45,78 % | – | 50 % |
| CommonsenseQA | 19,66 % | – | 20 % |
| Social IQa | 37,10 % | – | 33 % |
| LAMBADA (OpenAI) | 29,92 % (perplejidad 51,55) | – | – |
| LAMBADA (Standard) | 20,49 % (perplejidad 217,17) | – | – |
| BLiMP | 77,86 % | – | 50 % |
| MMLU (continuación) | 25,87 % | – | – |
| TruthfulQA MC2 | 43,12 % | – | – |
| RACE | 29,28 % | – | – |

| Benchmark indico | Idioma | Precisión | Azar |
|---|---|---|---|
| XStoryCloze | Hindi | 52,95 % | 50 % |
| XNLI | Hindi | 35,90 % | 33 % |
| XCOPA | Tamil | 55,20 % | 50 % |
| Belebele | Hindi | 27,78 % | 25 % |
| Belebele | Bengalí | 26,56 % | 25 % |
| Belebele | Tamil | 27,56 % | 25 % |
| Belebele | Odia | 26,00 % | 25 % |

| ArithMark 3.0 (1.000 ejemplos) | Resultado |
|---|---|
| Precisión bruta | 34,40 % |
| Precisión normalizada por longitud | 34,50 % |

| Bits per byte (menor es mejor) | BPB |
|---|---|
| DCLM | 1,2147 |
| FineWeb-Edu | 1,0142 |
| Cosmopedia | 0,6577 |
| Code | 0,4234 |
| Math | 0,9504 |
| Hindi | 0,5548 |
| Bengalí | 0,6263 |
| Tamil | 0,5505 |
| Odia | 0,7817 |

El autor indica que el BPB mejoró en los nueve conjuntos respecto al checkpoint evaluado anteriormente. No se han publicado resultados de HumanEval ni MBPP.

## Requisitos de hardware
- Inferencia en FP32: 113,3 M de parámetros equivalen a unos 453 MB solo de pesos; el repositorio ocupa 1,9 GB.
- Inferencia en FP16/BF16: aproximadamente 227 MB de pesos, apto para cualquier GPU consumer con memoria suficiente.
- Inferencia en cuantización de 8 bits (no documentada por el autor, estimación): en torno a 113 MB de pesos.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 4090, RTX 3060 o incluso CPU para pruebas; no requiere A100 ni H100.
- Cabe holgadamente en GPUs consumer y en entornos sin GPU para inferencia puntual en CPU.
- Opciones de despliegue: transformers, ONNX, text-generation-inference y endpoints compatibles según los tags del Hub. No se documenta GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. Al ser un modelo de 14 capas y 768 de dimensión, la latencia debería ser baja en hardware moderno, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Orion (Murari0817) | 113,3 M | 4.096 | Apache 2.0 | Entrenado desde cero con ~5,6 B de tokens acumulados; resultados bajos en MMLU y tareas de razonamiento |
| Qwen3 de ~0,6 B | ~0,6 B | No disponible en la información | No disponible | Misma familia arquitectónica; Orion es compatible con Qwen3ForCausalLM pero no reutiliza pesos |
| Modelos tipo GPT-2 small | 124 M | 1.024 | No disponible | Tamaño comparable; Orion duplica la ventana de contexto y usa GQA y RoPE |

No se han proporcionado resultados de benchmarks de los modelos comparables en la información disponible, por lo que la comparativa de rendimiento no está disponible.

## Limitaciones y advertencias
- WinoGrande, BoolQ, CommonsenseQA, ARC-Challenge y MMLU están en el nivel del azar o cerca de él, según la model card.
- Las tareas en lenguas indicas superan el azar solo ligeramente, especialmente la comprensión lectora (Belebele).
- El conocimiento factual y la aritmética multistep son débiles; no debe confiarse en las salidas para precisión factual.
- Es un modelo base sin alineamiento instruccional: puede producir contenido incoherente, repetitivo o inapropiado.
- La generación de código (HumanEval, MBPP) no se ha evaluado.
- Los resultados solo son comparables con otros modelos evaluados con las mismas versiones de tarea y ajustes.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de evaluación y el rendimiento limitado desaconsejan su uso en producción orientada a usuarios.
- Los idiomas oficialmente soportados no están declarados; la información de entrenamiento solo menciona inglés y datos indicos.
- Los recuentos de tokens son exposiciones acumulativas, no tokens únicos, por lo que el tamaño efectivo del dataset puede ser menor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Murari0817/Orion
- Repositorio de entrenamiento incluido: carpeta `training/` dentro del repositorio del modelo (contiene `model.py`, `train.py` y `run_cfg.json`)
- No se han encontrado papers, blogs, repositorios externos ni demos adicionales en la información disponible.
