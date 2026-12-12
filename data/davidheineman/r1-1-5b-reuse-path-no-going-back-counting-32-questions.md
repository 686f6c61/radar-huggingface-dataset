# davidheineman/r1-1.5b-reuse-path-no-going-back-counting-32-questions

## Resumen

Este repositorio contiene un adaptador LoRA experimental denominado "Data reuse — Path no going back counting — 32 questions", desarrollado por el usuario davidheineman sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. No se trata de un modelo fundacional nuevo, sino de un ajuste fino ligero orientado a un experimento de investigación sobre reutilización de datos en aprendizaje por refuerzo (etiquetado como "science-of-rl-data"). El adaptador se entrenó sobre 4.096 respuestas generadas a partir de un conjunto de 32 preguntas centradas en la tarea de "path no going back counting" (conteo de caminos sin retroceso).

El interés de esta ficha es principalmente metodológico: documenta un artefacto de investigación sobre cómo la reutilización de datos y la generación sintética de respuestas afectan al comportamiento de modelos pequeños (1.500 millones de parámetros) destilados de razonamiento. No está pensado como modelo de producción, sino como material reproducible para estudiar dinámicas de entrenamiento con RL y LoRA.

La información pública disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, no declara licencia ni idiomas soportados, y la model card es mínima. Todos los datos que no aparecen en la información proporcionada se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen2.5-1.5B vía DeepSeek-R1-Distill-Qwen-1.5B); adaptador LoRA (PEFT) |
| Parámetros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un número reducido de parámetros (no disponible el recuento exacto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base; el base DeepSeek-R1-Distill-Qwen-1.5B soporta 32.768 tokens según su model card original, aunque este dato no se confirma en la información proporcionada) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; admite las cuantizaciones que soporte el base: 4-bit, 8-bit, bf16, fp16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre DeepSeek-R1-Distill-Qwen-1.5B, un modelo destilado de la familia DeepSeek-R1 que emplea una arquitectura transformer decoder-only de tipo Qwen2.5 con 1.500 millones de parámetros. El ajuste se realizó mediante LoRA (Low-Rank Adaptation) usando la librería PEFT, lo que implica que solo se entrenan matrices de bajo rango inyectadas en las capas del modelo base, manteniendo congelados los pesos originales.

Según la model card, el entrenamiento consistió en generar 4.096 respuestas a partir de un pool de 32 preguntas sobre "path no going back counting", un escenario de razonamiento estructurado. El objetivo declarado es estudiar la reutilización de datos ("data reuse") en el contexto de la ciencia de datos para RL. No se especifican hiperparámetros de LoRA (rango, alpha, capas objetivo), composición exacta del dataset, ni si se aplicaron técnicas de RLHF/DPO o un bucle de RL con recompensa verificable. El tamaño del repositorio (0,1 GB) es coherente con un adaptador LoRA de pequeño rango más los ficheros de configuración.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento matemático y de conteo combinatorio, especializado en la tarea concreta de "path no going back counting" mediante el ajuste LoRA.
- Razonamiento multi-paso con etiquetas think, tal como se documenta en el modelo base destilado de R1.
- Generación de código y matemáticas a nivel del modelo base (capacidades no verificadas específicamente en este adaptador).
- Soporte de tool calling y function calling: no disponible de forma explícita en este adaptador; depende de las capacidades del base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo "thinking" adicional más allá del heredado del base.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como artefacto reproducible para estudiar cómo 4.096 respuestas generadas desde 32 preguntas afectan al rendimiento en una tarea de conteo, permitiendo comparar con otras variantes del mismo autor.
- Reproducción de experimentos de destilación de razonamiento: útil para investigadores que quieran replicar el pipeline LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B con presupuesto reducido (un solo adaptador de 0,1 GB).
- Estudio de sobreajuste y memorización: al entrenar sobre un pool tan pequeño (32 preguntas), permite analizar curvas de generalización frente a memorización en tareas de conteo combinatorio.
- Evaluación de adaptadores LoRA de bajo rango: caso práctico para medir el impacto de LoRA en modelos de 1.500 millones en tareas de razonamiento estructurado.
- Docencia y formación en PEFT: ejemplo mínimo y ligero para enseñar cómo cargar un adaptador con `PeftModel.from_pretrained` y evaluar su comportamiento frente al base.
- Baseline para comparativas de "data reuse": sirve como referencia contra la que medir otras estrategias de generación de datos sintéticos en el mismo dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa ~0,1 GB; el modelo base en bf16 requiere aproximadamente 3 GB de VRAM, y en cuantización 4-bit puede caber en ~1 GB.
- GPU recomendadas: RTX 3060/4060 (12 GB o 8 GB) suficiente para el base en cuantización; RTX 4090, A100 o H100 para entrenamiento o inferencia en bf16 con lotes grandes.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 8 GB o más, especialmente en cuantización 4-bit u 8-bit.
- Opciones de despliegue: transformers + PEFT (recomendado para cargar el adaptador), vLLM (con soporte LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), TGI (con soporte de adaptadores).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| r1-1.5b-reuse-path-no-going-back-counting-32-questions (este) | 1,5 B base + LoRA | No disponible | No disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,5 B | 32.768 tokens (según model card del base) | MIT (según model card del base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA del mismo autor (variantes "reuse") | 1,5 B base + LoRA | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Artefacto de investigación: no está pensado para uso en producción; su rendimiento fuera de la tarea de conteo es incierto.
- Sobreajuste probable: entrenado sobre solo 32 preguntas y 4.096 respuestas, el adaptador puede memorizar patrones específicos y fallar en variaciones de la tarea.
- Licencia no declarada: no se puede asumir uso comercial sin verificar la licencia del modelo base (MIT según su model card) y del adaptador.
- Idiomas no declarados: no se garantiza un comportamiento multilingüe correcto.
- Riesgo de alucinación: heredado del modelo base de 1,5 B, que tiene capacidad limitada de razonamiento frente a modelos mayores.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base en la información disponible.
- Repositorio sin descargas ni validación comunitaria: no hay señales de uso real que confirmen su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-path-no-going-back-counting-32-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://github.com/huggingface/peft
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
