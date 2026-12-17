# kimsan1120/qwen25-nlp-lecture-qa

## Resumen

`kimsan1120/qwen25-nlp-lecture-qa` es un ajuste fino (SFT) del modelo `Qwen/Qwen2.5-1.5B-Instruct` de Alibaba, orientado a responder preguntas conceptuales sobre un curso de procesamiento de lenguaje natural (semanas 1 a 13). El autor, kimsan1120, lo publica como modelo de generación de texto conversacional en coreano, con licencia Apache 2.0 y pesos completos en formato safetensors (bf16).

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5 con 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), y se ha especializado mediante LoRA fine-tuning para producir respuestas concisas de una o dos frases fundamentadas en el contenido de las clases. Su relevancia es acotada: se trata de un modelo educativo de nicho, con 0 descargas y 0 likes en el momento de la consulta, pensado para tareas de evaluación académica y demostraciones de ajuste fino, no para despliegue general en producción.

Al estar basado en Qwen2.5-1.5B-Instruct, conserva las capacidades conversacionales del modelo original, pero su entrenamiento específico lo hace adecuado únicamente para el dominio de preguntas y respuestas sobre conceptos de NLP en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, pesos completos fusionados) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only con atención causal estándar y mecanismos de RoPE y normalización RMSNorm propios de la familia Qwen2. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con LoRA, con los siguientes hiperparámetros declarados en la model card: learning rate 0,0002, 3 épocas (mejor época: 3), batch size 32 y cálculo de pérdida únicamente sobre los tokens de respuesta. Los pesos LoRA se fusionaron en los pesos completos en bf16 y se publicaron en safetensors, sin necesidad de `trust_remote_code`.

El conjunto de datos de entrenamiento corresponde a preguntas y respuestas conceptuales extraídas de un curso de NLP de 13 semanas, con el objetivo explícito de que el modelo responda en una o dos frases de forma concisa. La configuración de generación recomendada es greedy (`do_sample=False`), `max_new_tokens=128` y `repetition_penalty=1.0`. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO tras el SFT.

## Capacidades

- Generación de texto conversacional en coreano, orientada a preguntas y respuestas conceptuales sobre NLP.
- Respuestas concisas (1-2 frases) gracias al ajuste específico con pérdida sobre tokens de respuesta.
- Soporte de plantilla de chat (`apply_chat_template`) con roles system y user, heredado de Qwen2.5-Instruct.
- Capacidad de seguir instrucciones de sistema para fijar el rol (por ejemplo, "asistente de cátedra de NLP").
- Razonamiento básico y conocimiento general limitado al dominio del curso y a lo aprendido en el modelo base.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente de preguntas y respuestas para un curso de NLP: el modelo responde en una o dos frases a preguntas conceptuales de las semanas 1 a 13, usando el prompt de sistema para fijar el rol de asistente de cátedra.
- Evaluación de estudiantes mediante preguntas de concepto: se puede integrar en un cuaderno de evaluación que genere respuestas de referencia concisas para comparar con las respuestas del alumnado.
- Demostración didáctica de SFT con LoRA: sirve como ejemplo reproducible de ajuste fino de un modelo de 1,5B con pérdida enmascarada sobre tokens de respuesta.
- Prototipado de chatbots de dominio acotado: su tamaño reducido permite ejecutarlo en GPU de consumo para experimentar con prompts de sistema y plantillas de chat.
- Generación de resúmenes breves de conceptos técnicos en coreano: útil para fichas de repaso o tarjetas de estudio generadas automáticamente.
- Banco de pruebas para comparar estrategias de decodificación (greedy frente a muestreo) en un modelo pequeño especializado en respuestas cortas.
- Base para un segundo ajuste fino en un subdominio más específico de NLP (por ejemplo, atención o tokenización), partiendo de un modelo ya alineado con el estilo de respuesta del curso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache; en torno a 4-5 GB en la práctica.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB de pesos; en 4 bits, alrededor de 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para bf16 (RTX 3060, RTX 4060, RTX 4070); A100, H100 o L4 para despliegue en servidor.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (método documentado en la model card), vLLM, TGI, llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kimsan1120/qwen25-nlp-lecture-qa | 1,5B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | No disponible en esta ficha | Benchmarks publicados por Qwen (no incluidos aquí) | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos de 1-2B ajustados a dominio (por ejemplo, fine-tunes de Qwen2.5 o Llama 3.2 1B) | 1-2B | Variable | Sin benchmarks comparables publicados | Variable | Hugging Face |

La comparación directa con alternativas no está disponible en la información proporcionada; el modelo base Qwen2.5-1.5B-Instruct es la referencia natural, pero no se han incluido sus cifras de benchmarks en esta ficha.

## Limitaciones y advertencias

- Entrenado exclusivamente en coreano y sobre un dominio muy acotado (conceptos de un curso de NLP); el rendimiento fuera de ese dominio no está evaluado.
- Riesgo de alucinación en preguntas fuera del temario o que requieran conocimiento actualizado.
- Las respuestas están limitadas a 1-2 frases por diseño; no es adecuado para explicaciones extensas o razonamiento multi-paso.
- No se han publicado benchmarks ni evaluaciones cuantitativas, por lo que no hay evidencia objetiva de calidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Modelo con 0 descargas y 0 likes: no hay validación comunitaria ni mantenimiento documentado.
- La configuración de generación recomendada es greedy; el muestreo puede degradar la concisión aprendida.
- No se documenta soporte de tool calling, agentes ni multimodalidad; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/kimsan1120/qwen25-nlp-lecture-qa
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
