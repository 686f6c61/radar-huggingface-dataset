# KBayoud/gemma-4-26B-A4B-it-know-your-limits-sft

## Resumen

KBayoud/gemma-4-26B-A4B-it-know-your-limits-sft es un ajuste fino supervisado (SFT) mediante LoRA sobre el modelo multimodal google/gemma-4-26B-A4B-it. Lo desarrolla el usuario KBayoud en el contexto de la competición Halo (tags `halo`, `halo-competition`, `white-circle`) y su objetivo declarado es la "abstención": enseñar al modelo a reconocer cuándo no sabe la respuesta y a declinar contestar en lugar de alucinar. Se apoya en un conjunto de datos propio (know-your-limits-sft, know-your-limits-raw, know-your-limits-eval) complementado con SQuAD v2, un dataset sintético de matemáticas no respondibles y When2Call de NVIDIA.

El modelo base es un Gemma 4 de 26B con arquitectura Mixture of Experts (el sufijo A4B indica aproximadamente 4B de parámetros activos), entrada image-text-to-text, y se distribuye con licencia Apache 2.0. El repositorio pesa 51,6 GB y contiene 25.805.936.206 parámetros totales según los safetensors. Es relevante porque aborda uno de los problemas prácticos más serios en producción: la calibración de la confianza y la capacidad de abstención fiable en asistentes conversacionales multimodales.

El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Gemma 4), multimodal image-text-to-text |
| Parámetros totales | 25.805.936.206 (~25,8B) |
| Parámetros activos | ~4B (según el sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en la información disponible) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es un transformer Mixture of Experts multimodal que procesa entradas de imagen y texto y genera texto, con aproximadamente 25,8B de parámetros totales y unos 4B activos por token. Sobre esta base, KBayoud aplica un ajuste fino supervisado mediante LoRA (tag `lora`) orientado a la abstención: el modelo aprende a identificar preguntas fuera de su conocimiento o sin respuesta verificable y a responder con una declinación explícita en lugar de fabricar contenido.

Los datos de entrenamiento combinan el dataset propio know-your-limits-sft con SQuAD v2 (preguntas sin respuesta), lime-nlp/Synthetic_Unanswerable_Math (problemas matemáticos no resolubles) y nvidia/When2Call (cuándo invocar herramientas). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripción de imágenes y respuesta a preguntas sobre ellas.
- Abstención calibrada: declinar responder cuando la pregunta es no respondible o queda fuera del conocimiento del modelo.
- Razonamiento matemático con detección de problemas no resolubles (entrenado con datos sintéticos de matemáticas no respondibles).
- Decisión de invocación de herramientas (tool calling) guiada por When2Call: reconocer cuándo es necesario llamar a una función externa.
- Manejo de preguntas sin respuesta en contextos de lectura (SQuAD v2).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de atención al cliente con política de abstención: el modelo puede declinar responder cuando la consulta excede su ámbito o la información disponible, reduciendo respuestas inventadas y derivando a un humano.
- Sistemas RAG con control de confianza: al recibir contexto recuperado, el modelo puede indicar que el contexto no contiene la respuesta en lugar de extrapolar, lo que mejora la trazabilidad.
- Agentes con tool calling selectivo: entrenado con When2Call, puede decidir cuándo invocar una API o función externa y cuándo responder directamente, útil en pipelines de automatización.
- Revisión documental con imágenes: al ser image-text-to-text, puede procesar capturas, formularios o diagramas y señalar cuándo la imagen no aporta información suficiente para responder.
- Tutoría educativa responsable: en ejercicios de matemáticas, detecta enunciados incompletos o no resolubles y lo comunica en lugar de generar una solución falsa.
- Evaluación de calidad de datos: puede usarse como clasificador de preguntas no respondibles en la curación de datasets de instrucciones.
- Moderación y triaje: en flujos de soporte, identifica consultas fuera de alcance antes de enrutarlas, ahorrando coste computacional en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 52 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU (2×RTX 4090 24 GB con tensor parallelism, aunque ajustado).
- En consumer GPU: no cabe en una sola RTX 4090 en precisión completa; requeriría cuantización agresiva (4 bits) para intentar encajar en 24 GB, con pérdida de calidad y sin cuantizaciones oficiales publicadas.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving en GPU; llama.cpp/Ollama solo si se generan cuantizaciones GGUF, no disponibles en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-know-your-limits-sft | ~25,8B totales / ~4B activos | no disponible | Multimodal + abstención (LoRA SFT) | Apache 2.0 | Gated en HF |
| google/gemma-4-26B-A4B-it (base) | ~25,8B totales / ~4B activos | no disponible | Multimodal generalista | Apache 2.0 (según base) | HF |
| Modelos de abstención tipo "I don't know" | no disponible | no disponible | Calibración de confianza | variable | variable |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo gated: requiere aceptar condiciones en Hugging Face; no es descarga directa.
- Ajuste LoRA sobre un base de 2026; puede heredar sesgos y alucinaciones del modelo base pese al entrenamiento en abstención.
- El entrenamiento en abstención puede provocar sobre-abstención: rechazar preguntas que sí sabe responder, degradando la utilidad en producción.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no especificada; no se puede garantizar el rendimiento en contextos largos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base.
- Repositorio de 51,6 GB: coste de almacenamiento y transferencia elevado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-26B-A4B-it, que pueden imponer términos adicionales.
- Proyecto de competición (Halo): madurez y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/KBayoud/gemma-4-26B-A4B-it-know-your-limits-sft
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset SFT: https://huggingface.co/datasets/KBayoud/know-your-limits-sft
- Dataset raw: https://huggingface.co/datasets/KBayoud/know-your-limits-raw
- Dataset de evaluación: https://huggingface.co/datasets/KBayoud/know-your-limits-eval
- SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- Synthetic Unanswerable Math: https://huggingface.co/datasets/lime-nlp/Synthetic_Unanswerable_Math
- When2Call: https://huggingface.co/datasets/nvidia/When2Call
