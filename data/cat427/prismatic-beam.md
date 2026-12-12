# Cat427/prismatic-beam

## Resumen
Prismatic Beam (v0.3.0) es un modelo de lenguaje de 110,1 millones de parámetros desarrollado por el usuario independiente Cat427 dentro de la familia Prismatic. Se trata de un transformer pre-norm entrenado desde cero sobre un único GPU de consumo (una NVIDIA RTX 5070 Ti con 16 GB de VRAM), lo que lo convierte en un caso de estudio de entrenamiento eficiente de modelos pequeños. Esta versión concreta es un checkpoint de preentrenamiento puro: continúa texto y no ha recibido ajuste conversacional.

El modelo resuelve el problema de disponer de una base lingüística pequeña, reproducible y totalmente abierta (pesos y código bajo Apache-2.0) que puede ejecutarse en hardware muy modesto. Su relevancia actual radica en que demuestra que es posible entrenar desde cero un modelo de ~110M de parámetros con ~7,6B de tokens en unas 26 horas de GPU en una sola tarjeta consumer, un presupuesto muy inferior al habitual.

La arquitectura es un transformer pre-norm con RMSNorm, embeddings posicionales rotatorios (RoPE), MLP SwiGLU y embeddings atados, con 12 capas, anchura 768, 12 cabezas de atención y una ventana de contexto de 1024 tokens. El vocabulario es de 32.768 tokens mediante BPE a nivel de byte entrenado sobre los propios datos de preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm (RMSNorm, RoPE, SwiGLU, embeddings atados) |
| Parametros totales | 135.285.504 (según safetensors); 110,1M según la model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), código PyTorch en prismatic.py y prismatic_chat.py |

## Arquitectura y entrenamiento
El modelo es un transformer denso de tipo decoder-only con normalización previa (pre-norm), RMSNorm en lugar de LayerNorm, embeddings posicionales rotatorios (RoPE) para codificar la posición, MLP con activación SwiGLU y embeddings de entrada y salida atados. La configuración es de 12 capas, anchura 768 y 12 cabezas de atención, con un vocabulario de 32.768 tokens generado mediante BPE a nivel de byte sobre los datos de preentrenamiento.

El entrenamiento se realizó en dos rondas partiendo de cero sobre una muestra de FineWeb-Edu (sample-10BT). La ronda 1 (v0.2) usó los ficheros 000–003, unos 3,0B de tokens, 48.000 pasos y un pico de learning rate de 6e-4. La ronda 2 (v0.3) usó los ficheros 004–009 (unos 4,5B de tokens nuevos no vistos en la ronda 1), 68.000 pasos adicionales partiendo de los pesos de la ronda 1 con un optimizador nuevo y un LR recalentado hasta 3e-4 durante 1.000 pasos y luego decaído en coseno hasta 3e-5. En ambas rondas se empleó AdamW (β=0.9/0.95, weight decay 0.1), recorte de gradiente de 1.0, autocast en bf16, torch.compile y lotes de 64 secuencias de 1.024 tokens por paso. En total, unos 7,6B de tokens y aproximadamente 26 horas de GPU. No se ha aplicado todavía ajuste conversacional (RLHF/DPO) en esta versión; la v0.3.1 prevista mezclará smol-smoltalk con unas 3.000 respuestas conversacionales cortas generadas localmente con Qwen4-35B-A3B.

## Capacidades
- Generación y continuación de texto en inglés (modo de continuación de texto plano, sin formato de chat en esta versión).
- Razonamiento básico y respuesta a preguntas simples sobre temas presentes en FineWeb-Edu.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso estructurado.
- Capacidad multilingüe limitada al inglés; no se documentan otros idiomas.
- No incluye modo de razonamiento explícito (thinking mode), visión ni audio.
- Las versiones anteriores (v0.1.x) estaban especializadas en generar historias infantiles sencillas sobre TinyStories.

## Casos de uso
- Experimentación e investigación sobre entrenamiento desde cero: sirve como base reproducible para estudiar dinámicas de preentrenamiento en una sola GPU consumer, dado que el código y los pesos están publicados.
- Prototipado de continuación de texto en entornos con recursos muy limitados: su tamaño de ~110M de parámetros permite ejecutarlo en CPU o en GPU de gama baja para pruebas de pipelines de generación.
- Docencia y formación: útil para ilustrar arquitecturas transformer modernas (RMSNorm, RoPE, SwiGLU) con un modelo pequeño y con código legible en prismatic.py.
- Generación de texto genérico de baja exigencia: puede producir borradores o texto de relleno sobre temas educativos, aunque con errores factuales frecuentes.
- Base para ajuste fino posterior: al ser un checkpoint de preentrenamiento con licencia Apache-2.0, puede servir de punto de partida para tareas específicas de dominio con presupuestos reducidos.
- Evaluación comparativa de modelos pequeños: útil como referencia de línea base en experimentos que midan pérdida de validación o calidad de continuación frente a otros modelos de tamaño similar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta pérdidas de validación sobre conjuntos retenidos:

| Version | Etapa | Tokens de preentrenamiento | Base val loss | Chat val loss |
|---|---|---|---|---|
| v0.2.0 | base | 1,57B | 3,351 | 2,812 |
| v0.2.1 | chat | 3,15B | 3,599 | 1,353 |
| v0.3.0 | base | 7,60B | 3,084 | 2,563 |

Las versiones v0.1.x (modelo de historias) reportan pérdidas sobre TinyStories no comparables con las anteriores: v0.1.0 (328M tokens, 1,181), v0.1.1 (696M tokens, 1,070) y v0.1.2 (983M tokens, 1,029).

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un modelo de ~110M de parámetros, los pesos en bf16 ocupan aproximadamente 0,22 GB; en fp32, unos 0,44 GB. La memoria adicional depende del tamaño de lote y de la caché KV, pero es muy reducida.
- GPU recomendadas: cualquier GPU moderna con al menos 2–4 GB de VRAM es suficiente; el propio autor entrenó el modelo en una RTX 5070 Ti de 16 GB.
- Cabe en GPU consumer: sí, en tarjetas de gama baja como RTX 3050, RTX 4060 o incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el repositorio proporciona código PyTorch propio (prismatic.py) y un bucle de muestreo en prismatic_chat.py; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de benchmarks que permitan una comparación rigurosa con alternativas. A modo orientativo, se compara con modelos pequeños de la misma categoría en parámetros y contexto:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Prismatic Beam v0.3.0 | ~110M (135M en safetensors) | 1024 | Apache-2.0 | Preentrenamiento desde cero, solo inglés, sin chat |
| SmolLM-135M (HuggingFaceTB) | 135M | 2048 | Apache-2.0 | Modelo pequeño de referencia de Hugging Face, con variantes chat |
| GPT-2 small (OpenAI) | 124M | 1024 | MIT | Referencia histórica de modelo pequeño en inglés |

La comparación de rendimiento con estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Modelo muy pequeño con un presupuesto de entrenamiento corto: se esperan errores factuales, detalles inventados, repeticiones y pérdida de foco en respuestas largas.
- No es apto para ningún uso real más allá de la experimentación, según advierte el propio autor.
- Esta versión (v0.3.0) es solo de preentrenamiento: no está ajustada para conversación, por lo que no sigue instrucciones ni mantiene diálogos estructurados.
- Ventana de contexto muy corta (1024 tokens), lo que limita tareas que requieran contexto extenso.
- Solo soporta inglés; no se documenta cobertura multilingüe.
- Riesgo de sesgos heredados de FineWeb-Edu, aunque no se detallan sesgos específicos conocidos.
- Licencia Apache-2.0: permite uso comercial, pero dada la calidad del modelo no se recomienda para producción.
- No se documentan variantes cuantizadas ni integración con frameworks de despliegue estándar, lo que complica su uso fuera del código PyTorch del repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Cat427/prismatic-beam
- Dataset de preentrenamiento FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de ajuste fino smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset TinyStories (versiones v0.1.x): https://huggingface.co/datasets/roneneldan/TinyStories
