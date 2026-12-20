# kimsan1120/qwen25-nlp-lecture-qa

## Resumen

`kimsan1120/qwen25-nlp-lecture-qa` es un ajuste fino supervisado (SFT) del modelo base `Qwen/Qwen2.5-1.5B-Instruct`, publicado por el usuario kimsan1120. El modelo está especializado en responder preguntas conceptuales sobre un curso de procesamiento de lenguaje natural (NLP) que abarca de la semana 1 a la 13, con respuestas concisas de una o dos frases. El ajuste se realizó mediante full fine-tuning sobre el modelo instruct de Qwen2.5 con 1.543.714.304 parámetros en precisión bf16.

El modelo resuelve el problema de obtener respuestas breves y ancladas al contenido de una asignatura concreta, algo que el modelo base no garantiza de forma consistente. Es relevante como ejemplo de adaptación de un modelo pequeño (1.5B) a un dominio educativo específico con coste de entrenamiento bajo y despliegue sencillo. El idioma de trabajo es exclusivamente coreano (`ko`), y la licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, pesos completos fusionados) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.5B parámetros de la familia Qwen2.5. El ajuste consistió en full fine-tuning (no LoRA ni adaptadores) con learning rate 1e-05, 5 épocas (mejor época: la 5), batch size 32 y cálculo de pérdida únicamente sobre los tokens de respuesta, lo que evita que el modelo aprenda a reproducir las preguntas del usuario. Los pesos resultantes se publicaron fusionados en bf16 y en formato safetensors, sin necesidad de `trust_remote_code`.

El dataset de entrenamiento son pares pregunta-respuesta conceptuales extraídos de un curso de NLP de 13 semanas. La configuración de generación incluida es greedily decoding (`do_sample=False`), `max_new_tokens=128` y `repetition_penalty=1.0`, orientada a respuestas deterministas y cortas. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Generación de texto en coreano con estilo de respuesta breve (1-2 frases) orientado a preguntas conceptuales de NLP.
- Razonamiento básico y respuesta a preguntas de tipo conceptual sobre contenidos de un curso de NLP (semanas 1 a 13).
- Soporte de chat multi-turno mediante plantilla de conversación (`apply_chat_template`) con mensajes de sistema, usuario y asistente.
- Capacidad de seguir instrucciones de sistema para fijar rol (por ejemplo, "asistente de curso") y restricciones de longitud.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning en la información disponible.
- No se documenta capacidad multimodal (visión, audio) ni modo de razonamiento extendido.
- Capacidades multilingües limitadas al coreano según los metadatos del modelo.

## Casos de uso

- Asistente de preguntas frecuentes de una asignatura: el modelo responde en 1-2 frases a preguntas conceptuales de NLP, integrándose en un chatbot de curso con un mensaje de sistema que fija el rol de asistente docente.
- Tutoría automatizada en plataformas de e-learning: al estar ajustado sobre el temario de 13 semanas, puede resolver dudas puntuales de estudiantes con respuestas ancladas al contenido del curso.
- Generación de resúmenes breves de conceptos: útil para producir fichas de repaso de una o dos frases por concepto, con decodificación greedy para garantizar reproducibilidad.
- Evaluación de comprensión lectora en coreano: el modelo puede actuar como generador de respuestas de referencia para comparar con respuestas de estudiantes en un pipeline de corrección automática.
- Prototipado rápido de asistentes de dominio: al ser un modelo de 1.5B con licencia Apache 2.0, sirve como base para experimentos de SFT en otros dominios educativos con coste de cómputo bajo.
- Despliegue en entornos con recursos limitados: su tamaño permite ejecución en GPU de consumo o incluso CPU con cuantización, adecuado para demos docentes y entornos de laboratorio.
- Generación de material de estudio: producción de preguntas y respuestas de repaso a partir de conceptos del temario, con `max_new_tokens=128` para mantener respuestas concisas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3-4 GB para los pesos (1.5B parámetros × 2 bytes) más overhead de activaciones y KV cache; en torno a 4-6 GB en la práctica.
- VRAM estimada con cuantización de 4 bits: aproximadamente 1-2 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM en bf16 (RTX 3060, RTX 4060, RTX 4090); A100 y H100 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM o más; también es viable en CPU con cuantización.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (método documentado en la model card); compatible con vLLM, llama.cpp y Ollama si se generan pesos GGUF, aunque no se distribuyen oficialmente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kimsan1120/qwen25-nlp-lecture-qa | 1.5B | no disponible | ko | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | no disponible | multilingüe | Apache 2.0 | Hugging Face |
| Modelos SFT de 1.5B en coreano | no disponible | no disponible | ko | variable | no disponible |

La comparación directa más relevante es con el modelo base `Qwen/Qwen2.5-1.5B-Instruct`: el ajuste sacrifica cobertura multilingüe y generalidad a cambio de respuestas más concisas y ancladas al temario de NLP en coreano. No se dispone de datos de benchmarks que permitan comparar el rendimiento cuantitativo frente al modelo base ni frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado en un temario concreto de NLP; fuera de ese dominio su calidad de respuesta puede degradarse respecto al modelo base.
- Idioma limitado al coreano: no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinación en preguntas fuera del temario o que requieran conocimiento actualizado, dado el tamaño reducido (1.5B) y el ajuste específico.
- La configuración de generación recomendada es greedy con `max_new_tokens=128`, lo que limita la longitud de las respuestas; respuestas más largas pueden requerir ajustar estos parámetros.
- No se documentan sesgos específicos, pero al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base y de los datos de entrenamiento originales.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; no impone restricciones de uso comercial significativas.
- El repositorio incluye un ZIP (`qwen25_sft_model.zip`) con los mismos pesos, orientado a notebooks de evaluación; conviene verificar que no se dupliquen descargas innecesarias.
- No se documenta la longitud de contexto efectiva del modelo ajustado; debe asumirse la del modelo base Qwen2.5-1.5B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/kimsan1120/qwen25-nlp-lecture-qa
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
