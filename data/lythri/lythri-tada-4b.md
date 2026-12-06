# Lythri/Lythri-Tada-4B

## Resumen

Lythri-Tada-4B es un modelo de lenguaje de la familia Lythri 2.0, desarrollado por Lythri, especializado en conversación, apoyo emocional y acompañamiento. Con 4.628.569.379 parámetros totales y aproximadamente 2.300 millones de parámetros activos, se construye como un ajuste fino (finetune) del modelo base google/gemma-4-E2B, lo que sugiere una arquitectura de mezcla de expertos (MoE) heredada del modelo original de Google. El modelo responde directamente sin fase de razonamiento explícita (sin etiquetas think), priorizando la naturalidad conversacional y la comprensión emocional.

La propuesta del modelo es doble: por un lado, mejorar la calidad de las conversaciones multiturno y la capacidad de seguir instrucciones (con una puntuación de 39,19 en IFEval, superior a la de su predecesor Lythri-4B-A2B y al modelo de mayor tamaño Lythri-7B-A4B); por otro, reducir la dependencia de fórmulas típicas de IA, obteniendo 39,0 en el EQ-Bench Slop Score, mejor que GPT-4o (47,7), DeepSeek-R1 (67,9), Qwen3-4B (62,2) y Gemma-3-4B (85,2). Está pensado para despliegue en dispositivo (on-device) y aplicaciones de acompañamiento emocional, con soporte de system prompt para definir persona y tono.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con la librería transformers. Su tamaño de repositorio es de 19,4 GB, coherente con pesos en precisión de 16 bits. La relevancia actual radica en su enfoque en la naturalidad de escritura y el seguimiento de instrucciones en un rango de tamaño compacto, orientado a aplicaciones conversacionales sensibles al tono y al contexto emocional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), heredada de google/gemma-4-E2B |
| Parámetros totales | 4.628.569.379 (4,63B) |
| Parámetros activos | Aproximadamente 2,3B |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; el quickstart usa bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-E2B, un transformer de mezcla de expertos (MoE) con 4,63B parámetros totales y aproximadamente 2,3B activos por token. Esta configuración permite un coste de cómputo por inferencia inferior al de un modelo denso de tamaño equivalente, manteniendo una capacidad de representación mayor que la de un denso de 2,3B. El modelo se presenta como un ajuste fino del base, orientado a conversación y apoyo emocional, y responde de forma directa sin fase de razonamiento explícita, a diferencia de su predecesor Lythri-4B-A2B, que se evaluaba con razonamiento.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que se refuerza la comprensión emocional del modelo y que se mejora el seguimiento de instrucciones y de conversaciones multiturno, pero no especifica los métodos concretos empleados. Tampoco se detalla si se usaron técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional con respuestas directas, sin fase de razonamiento explícita.
- Comprensión y seguimiento del hilo emocional en conversaciones multiturno.
- Seguimiento de instrucciones a nivel de prompt (IFEval de 39,19 en modo estricto).
- Soporte de system prompt para definir persona, tono o reglas de la aplicación.
- Escritura natural con baja dependencia de fórmulas típicas de IA (Slop Score de 39,0).
- Razonamiento social y comprensión de situaciones interpersonales (SocialIQA de 51,43).
- Capacidades básicas de conocimiento general (MMLU de 55,41) y razonamiento (HellaSwag de 74,23).
- Capacidades limitadas de matemáticas (GSM8K de 27,45) y código (HumanEval de 24,39).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión: la etiqueta image-text-to-text aparece en los tags de Hugging Face, aunque la model card no detalla su uso; no disponible como capacidad confirmada.

## Casos de uso

- Aplicaciones de acompañamiento emocional: el modelo está entrenado para mantener el hilo emocional entre turnos y responder con naturalidad, lo que lo hace adecuado para chats de apoyo en los que el tono y la continuidad importan más que el conocimiento factual.
- Asistentes conversacionales con persona definida: gracias al soporte de system prompt, se puede configurar un personaje, un tono o un conjunto de reglas para una app de chat, manteniendo coherencia a lo largo de la conversación.
- Despliegue en dispositivo (on-device): con 2,3B parámetros activos y pesos de 4,63B, es viable en entornos con recursos limitados, como aplicaciones móviles o de escritorio con aceleración local, según la cuantización disponible.
- Atención al cliente sensible: para conversaciones multiturno en las que se requiere recordar peticiones previas del usuario y mantener un tono empático, el modelo mejora el seguimiento de contexto respecto a su predecesor.
- Generación de contenido conversacional natural: útil para redactar diálogos, respuestas de personajes o textos que deban evitar fórmulas repetitivas de IA, dado su bajo Slop Score.
- Prototipado rápido de chatbots: la integración con transformers y el formato safetensors permiten cargar el modelo con AutoModelForCausalLM y desplegarlo en pipelines de investigación sin conversión adicional.
- Evaluación de sistemas de diálogo: puede servir como modelo de referencia en experimentos sobre naturalidad, seguimiento de instrucciones y consistencia emocional en conversaciones multiturno.

## Benchmarks y rendimiento

| Benchmark | Lythri-4B-A2B | Lythri-Tada-4B |
|---|---|---|
| MMLU | 55,23 | 55,41 |
| ARC-C | 52,99 | 56,57 |
| HellaSwag | 72,80 | 74,23 |
| SocialIQA | 49,80 | 51,43 |
| GPQA Diamond | 28,79 | 21,21 |
| GSM8K | 28,81 | 27,45 |
| HumanEval | 28,66 | 24,39 |
| IFEval | 26,43 | 39,19 |
| IFStruct | — | 19,30 |

Además, en el EQ-Bench Slop Score (menor es mejor), Lythri-Tada-4B obtiene 39,0, frente a GPT-4o (47,7), DeepSeek-R1 (67,9), Qwen3-4B (62,2) y Gemma-3-4B (85,2). Todas las evaluaciones se realizaron con la configuración estándar oficial y la plantilla de chat aplicada; Lythri-4B-A2B se evaluó con razonamiento y Lythri-Tada-4B sin él.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,3 GB solo para los pesos (4,63B parámetros × 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 12-16 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 4,6-5 GB para pesos, más overhead; viable en GPUs de 8 GB con contexto limitado.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,3-3 GB para pesos; viable en GPUs consumer de 6-8 GB, aunque la cuantización no está documentada oficialmente.
- GPU recomendadas: A100 (40/80 GB), H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) para inferencia en bfloat16 con contexto amplio; RTX 3090/4080 (16-24 GB) para bfloat16 o 8 bits; RTX 4060 Ti (16 GB) o GPUs de 8 GB para cuantización.
- Cabe en GPU consumer: sí, en modelos con 12 GB o más en bfloat16, y en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (soporte oficial), y previsiblemente vLLM, llama.cpp, Ollama o TGI si se generan conversiones GGUF/quantized, aunque no se documentan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | IFEval | Slop Score | Licencia |
|---|---|---|---|---|---|---|
| Lythri-Tada-4B | 4,63B | ~2,3B | No disponible | 39,19 | 39,0 | Apache 2.0 |
| Lythri-4B-A2B | No disponible | No disponible | No disponible | 26,43 | No disponible | No disponible |
| Qwen3-4B | 4B (denso) | 4B | No disponible | No disponible | 62,2 | No disponible |
| Gemma-3-4B | 4B (denso) | 4B | No disponible | No disponible | 85,2 | No disponible |

La comparativa se limita a los datos publicados en la model card. Lythri-Tada-4B destaca frente a Qwen3-4B y Gemma-3-4B en naturalidad de escritura (Slop Score) y supera a su predecesor en IFEval, aunque pierde rendimiento en GPQA Diamond, GSM8K y HumanEval respecto a Lythri-4B-A2B.

## Limitaciones y advertencias

- El conocimiento de cola larga, como preguntas de ciencia de nivel de posgrado, es ligeramente inferior al de Lythri-4B-A2B (GPQA Diamond cae de 28,79 a 21,21).
- Rendimiento limitado en matemáticas (GSM8K de 27,45) y código (HumanEval de 24,39), por lo que no es adecuado para tareas técnicas exigentes.
- No se documentan los idiomas soportados; no se puede garantizar un rendimiento multilingüe más allá del inglés.
- No se especifica la longitud de contexto, lo que dificulta planificar despliegues con ventanas largas.
- No se detallan sesgos conocidos ni evaluaciones de seguridad; al ser un modelo orientado a apoyo emocional, existe riesgo de respuestas inadecuadas en situaciones sensibles si no se aplican salvaguardas.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en conocimiento factual y científico.
- Aunque la licencia es Apache 2.0, se debe verificar la licencia del modelo base google/gemma-4-E2B para uso comercial, ya que los términos de Gemma pueden imponer restricciones adicionales.
- No se documentan métodos de cuantización oficiales ni conversiones a GGUF, lo que puede limitar el despliegue en herramientas como llama.cpp u Ollama sin trabajo adicional.
- La capacidad image-text-to-text aparece en los tags pero no se describe en la model card; no debe asumirse su funcionamiento sin validación.

## Enlaces

- Hugging Face: https://huggingface.co/Lythri/Lythri-Tada-4B
- Perfil del autor en Hugging Face: https://huggingface.co/Lythri
- Perfil en ModelScope: https://www.modelscope.cn/profile/Spike8086
- Informe técnico (Zenodo): https://zenodo.org/records/23179312
- DOI: 10.5281/zenodo.23179311
- Banner: https://huggingface.co/spaces/Lythri/README/resolve/main/Banner_flat.png
- EQ-Bench Slop Score: https://eqbench.com/slop-score.html
- Modelo base: https://huggingface.co/google/gemma-4-E2B
