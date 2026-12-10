# lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Distance-Luna

## Resumen

El modelo `lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Distance-Luna` es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario lugman. Se trata de una variante especializada derivada de la familia Qwen2.5 de Alibaba, concretamente de la versión Instruct de 1.500 millones de parámetros. El modelo se distribuye bajo licencia Apache 2.0 y está orientado a generación de texto conversacional en inglés.

El entrenamiento se realizó con la librería Unsloth, que permite acelerar el proceso de fine-tuning aproximadamente 2x respecto a los flujos estándar, combinada con la librería TRL de Hugging Face. El nombre del modelo sugiere una personalización de estilo o comportamiento (posiblemente un personaje o rol concreto, dado el sufijo "Fable-No-Distance-Luna"), aunque la model card no detalla la composición del dataset de ajuste ni los objetivos específicos del entrenamiento.

Por su tamaño compacto (1.543.714.304 parámetros reales según los pesos en safetensors) y su arquitectura transformer densa, el modelo es adecuado para despliegues con recursos limitados, incluyendo GPUs de consumo. No obstante, la información pública disponible es muy escasa: no se documentan benchmarks, composición del dataset ni detalles del proceso de alineación, lo que limita la evaluación rigurosa de su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma para este fine-tuning) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estandar de transformers (GGUF, AWQ, GPTQ via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención causal estándar y normalización RMSNorm. El modelo base `Qwen2.5-1.5B-Instruct` emplea atención con query-key value bias, activación SwiGLU y embeddings ligados (tied embeddings) entre la capa de entrada y la de salida. El fine-tuning se realizó sobre esta base Instruct, que ya incorpora alineación previa mediante instrucciones y preferencias humanas.

El entrenamiento se llevó a cabo con Unsloth y TRL, lo que indica el uso de técnicas de ajuste eficiente en memoria (probablemente LoRA o QLoRA, aunque no se especifica). La model card no proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo una fase de RLHF o DPO adicional. Tampoco se documentan innovaciones técnicas específicas más allá del uso de las herramientas mencionadas.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, con posible especialización de estilo derivada del fine-tuning.
- Generación de código y matemáticas a nivel de modelo pequeño (capacidad limitada por el tamaño de 1.5B parámetros).
- Soporte de tool calling y function calling heredado del formato de chat de Qwen2.5 (no confirmado explícitamente para este fine-tuning).
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Prototipado rápido de asistentes conversacionales: el tamaño de 1.5B permite iterar en local con una sola GPU de consumo, útil para validar flujos de diálogo antes de escalar a modelos mayores.
- Experimentación con personalización de estilo: el sufijo del nombre sugiere un ajuste de tono o personaje; puede emplearse para estudiar cómo el fine-tuning modifica el comportamiento del modelo base en tareas de rol.
- Generación de texto en entornos con recursos limitados: cabe en GPUs de 8 GB en cuantización de 4 bits, adecuado para demos y entornos de desarrollo.
- Fine-tuning adicional como base: al ser Apache 2.0 y derivar de Qwen2.5, puede servir como punto de partida para nuevos ajustes con Unsloth.
- Evaluación comparativa de fine-tunes: útil en investigación para medir el impacto de ajustes pequeños sobre el modelo Instruct original.
- Chatbots de bajo coste para inglés: para aplicaciones donde la latencia y el coste por token importan más que la calidad puntera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (estimación práctica de 4-6 GB).
- VRAM estimada en cuantización de 4 bits: aproximadamente 1 GB para pesos, con un total práctico de 2-3 GB.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 para FP16 con contexto largo; A100/H100 no necesarias pero válidas para despliegues por lotes.
- Cabe en GPUs de consumo: sí, en modelos con 6-8 GB o más de VRAM.
- Opciones de despliegue: transformers, vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Distance-Luna | 1,54B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para este fine-tuning concreto; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta dataset, hiperparámetros ni evaluación, lo que impide validar la calidad del ajuste.
- Riesgo de alucinación inherente a modelos de 1.5B parámetros, especialmente en tareas de conocimiento factual.
- Sesgos potenciales heredados del modelo base y del dataset de fine-tuning no documentado.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está garantizado.
- Longitud de contexto no confirmada para este fine-tuning; podría diferir del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero al ser un fine-tuning de autor individual sin evaluación pública, se recomienda validación exhaustiva antes de producción.
- Sin descargas ni validación comunitaria (0 descargas, 1 like en el momento de la consulta), lo que reduce la confianza en su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Distance-Luna
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
