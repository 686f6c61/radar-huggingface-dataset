# Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF es una cuantización GGUF afinada para japonés del modelo Huihui-Qwen4-35B-A3B-abliterated, que a su vez deriva del Qwen4-35B-A3B de Alibaba. El autor, Aikimi, ha ajustado los pesos de la capa 39 (expertos compartidos y su mezcla), el bloque de mezcla final de salida y una parte de la matriz de salida del vocabulario, y ha reempaquetado el resultado en seis cuantizaciones GGUF distintas. El objetivo declarado es mejorar la perplejidad y la comprensión lectora en japonés respecto al modelo Huihui original.

La relevancia de esta ficha es acotada: se trata de un fine-tune de nicho, con cero descargas y cero likes en el momento de la consulta, publicado en diciembre de 2026. El modelo base es de tipo Mixture-of-Experts con 35B de parámetros nominales (A3B indica aproximadamente 3B activos), aunque el recuento real de safetensors del repositorio asciende a 56.376.690.560 parámetros, dato que conviene tratar con cautela porque el repositorio solo contiene GGUF y el recuento puede incluir tablas auxiliares.

La model card documenta con detalle inusual las evaluaciones en japonés (perplejidad sobre JaQuAD y JSQuAD, coincidencia exacta en extracción de respuestas) y las decisiones de entrenamiento. No se publican benchmarks estándar tipo MMLU, HumanEval o GSM8K, ni comparaciones con modelos de la misma categoría. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (herencia de Qwen4-35B-A3B); detalles completos no disponibles |
| Parametros totales | 56.376.690.560 (según safetensors del repo); nominal 35B-A3B según nombre |
| Parametros activos | Aproximadamente 3B (según la nomenclatura A3B); no confirmado en la model card |
| Longitud de contexto | No disponible (el ejemplo de arranque usa `-c 4096`) |
| Tipos de cuantizacion | UD-IQ4_XS, UD-Q3_K_XL, UD-IQ2_M, UD-IQ2_S, UD-IQ2_XS, UD-IQ4_NL (formato Unsloth Dynamic) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos partes por cuantización |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) en el que el sufijo A3B indica del orden de 3.000 millones de parámetros activos por token. La model card menciona explícitamente una "tabla Engram" de 10,73 GiB compartida entre todas las cuantizaciones (contenida en la parte 2 de cada descarga) y una "capa 39" con expertos compartidos y mecanismos de mezcla, lo que sugiere una arquitectura con capas de atención y mecanismos auxiliares propios del diseño Qwen4; no se detalla más.

El ajuste se realizó en Google Colab sobre la capa 39 (expertos compartidos y su mezcla), el bloque de mezcla de salida final y parte de la matriz de salida del vocabulario. En tres de las cuantizaciones (UD-Q3_K_XL, UD-IQ2_M, UD-IQ2_XS) se inicializó el bloque de salida con un 35% de los pesos de la versión japonesa previa del mismo autor. Los datos de entrenamiento combinan Aya Dataset (japonés), OpenAssistant Conversations (japonés e inglés), JaQuAD, Databricks Dolly 15k en su versión japonesa, JCommonsenseQA y JSQuAD, además de problemas de redacción y cálculo generados por el propio autor y ejemplos sintéticos del modelo original. No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre pesos seleccionados.

El modelo original Huihui-Qwen4-35B-A3B-abliterated modifica las capas 3 a 31 del Qwen4 para reducir las respuestas de rechazo ("abliteration"). Esta ficha no evalúa el comportamiento ante peticiones dañinas, y la model card reconoce explícitamente que solo se comprobó la ausencia de rechazos ante seis peticiones benignas en japonés e inglés.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con especial énfasis en diálogo multi-turno.
- Comprensión lectora en japonés: continuación de artículos y extracción de respuestas literales del texto fuente (evaluado sobre JaQuAD y JSQuAD).
- Redacción con restricciones (longitud, palabras obligatorias), aunque con cumplimiento parcial según las pruebas del autor.
- Razonamiento aritmético básico, con resultados pobres en los ejemplos documentados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito (thinking).
- Alineamiento reducido: el modelo base está "abliterado", por lo que se espera menor tendencia al rechazo.

## Casos de uso

- Asistente conversacional en japonés para atención al cliente: el ajuste específico sobre diálogo (OpenAssistant, Aya) y la mejora de perplejidad en conversación (hasta −17,43% frente al Huihui original en UD-IQ4_XS) lo hacen adecuado para respuestas multi-turno en ese idioma.
- Extracción de respuestas sobre documentos japoneses: la evaluación JSQuAD muestra 54 aciertos exactos de 64 frente a 47 del original, lo que lo sitúa como candidato para tareas de question answering extractivo sobre corpus nipones.
- Continuación y resumen de artículos en japonés: la perplejidad en continuación de texto baja de 14,483 a 13,666 en JSQuAD, indicando mejor modelado del japonés escrito.
- Generación de borradores con restricciones de formato (longitud, palabras clave) en japonés: útil para plantillas periodísticas o de marketing, aunque el autor documenta incumplimientos ocasionales de longitud.
- Experimentación e investigación sobre alineamiento y abliteration: al derivar de un modelo sin rechazo, sirve para estudiar el efecto del ajuste fino sobre el comportamiento de rechazo en modelos MoE.
- Despliegue en entornos con VRAM limitada: las cuantizaciones IQ2 (12-14 GiB de parte 1) permiten ejecución en GPU de consumo alto o en configuraciones híbridas CPU-GPU mediante llama.cpp.
- Traducción y adaptación de contenido entre inglés y japonés en flujos internos, dado el soporte bilingüe declarado.

## Benchmarks y rendimiento

Los únicos datos publicados son evaluaciones en japonés del propio autor, basadas en perplejidad (PPL) y coincidencia exacta. No hay MMLU, HumanEval, GSM8K ni comparaciones con modelos de la competencia.

| Evaluación | Original Huihui | Versión JP previa | Este modelo |
|---|---:|---:|---:|
| PPL fija japonés (UD-IQ4_XS) | 16,970 | 14,970 | 14,013 |
| PPL JSQuAD, 128 preguntas | 14,483 | 13,814 | 13,666 |
| Extracción exacta JSQuAD (64 preguntas) | 47 | 52 | 54 |
| Extracción exacta JaQuAD (16 preguntas) | 11 | no disponible | 10 |

Mejora de PPL frente al Huihui original por cuantización (intervalo de confianza del 95% entre paréntesis):

| Formato | Parte 1 | Mejora vs. original | Mejora vs. JP previa |
|---|---:|---:|---:|
| UD-IQ4_XS | 19,11 GiB | −17,43% (−22,42 a −13,58) | −6,40% (−10,92 a −2,73) |
| UD-Q3_K_XL | 18,03 GiB | −14,25% (−18,11 a −11,18) | −3,20% (−6,20 a −0,64) |
| UD-IQ2_M | 14,06 GiB | −9,87% (−12,80 a −7,69) | +1,03% (−1,45 a +3,22) |
| UD-IQ2_S | 13,06 GiB | −8,96% (−12,24 a −6,39) | +1,56% (−1,09 a +3,92) |
| UD-IQ2_XS | 12,06 GiB | −9,46% (−12,17 a −7,40) | −2,01% (−4,71 a +0,20) |
| UD-IQ4_NL | 20,10 GiB | −13,45% (−15,77 a −11,22) | −6,31% (−8,49 a −4,22) |

En tareas de redacción con restricciones, ni el original ni el ajustado cumplieron todos los requisitos en más de 4 de 6 pruebas. En cálculo de presupuesto, el modelo respondió "320 yenes de exceso" cuando la respuesta correcta era "quedan 50 yenes".

## Requisitos de hardware

- VRAM estimada: la parte 1 de cada cuantización ocupa entre 12,06 GiB (UD-IQ2_XS) y 20,10 GiB (UD-IQ4_NL); a ello se suma la tabla Engram de 10,73 GiB (parte 2), que el ejemplo oficial coloca en CPU con `-ot per_layer_token_embd=CPU`, y la caché KV según la longitud de contexto.
- GPU recomendadas: para las cuantizaciones IQ2, una RTX 4090 (24 GB) puede alojar la parte 1 completa en GPU y derivar Engram a CPU; para IQ4_XS e IQ4_NL se recomienda A100 40 GB, H100 o configuraciones híbridas CPU-GPU.
- En GPU de consumo: sí, con las cuantizaciones IQ2 o IQ3 y gestión cuidadosa de la tabla Engram; las IQ4 requieren al menos 24 GB solo para la parte 1.
- Opciones de despliegue: llama.cpp (versión b13145 usada por el autor), llama-cli, llama-server; no se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF) | 35B-A3B nominal, 56,4B safetensors | no disponible | Apache 2.0 | GGUF en HF, 0 descargas | Fine-tune japonés de nicho |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF (base) | 35B-A3B | no disponible | Apache 2.0 | GGUF en HF | Modelo original sin ajuste japonés |
| Aikimi/Qwen4-35B-A3B-JP-GGUF (versión JP previa del autor) | 35B-A3B | no disponible | Apache 2.0 | GGUF en HF | Sin abliteration; peor PPL que este modelo |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B | no disponible | Apache 2.0 (según cadena de derivación) | Pesos originales en HF | Modelo de referencia con alineamiento estándar |

No se dispone de comparaciones con modelos de otros fabricantes (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- El modelo base está "abliterado": se han modificado las capas 3 a 31 para reducir rechazos. No se ha evaluado el comportamiento ante peticiones dañinas, y el autor solo comprobó la ausencia de rechazos en seis peticiones benignas.
- Riesgo de alucinación no cuantificado; el autor documenta errores concretos en cálculo aritmético y en el cumplimiento de restricciones de longitud en redacción.
- Mezcla de caracteres chinos simplificados en algunas generaciones japonesas: la model card indica que la cuarta iteración de entrenamiento de UD-IQ2_S fue descartada por este motivo, aunque el riesgo persiste en las versiones publicadas.
- El soporte idiomático se limita a japonés e inglés; no se garantiza calidad en castellano ni en otras lenguas.
- La longitud de contexto no se documenta; el ejemplo oficial usa 4096 tokens, lo que sugiere un uso previsto conservador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un "abliterated" cuyo comportamiento ético no está evaluado; conviene revisar la política de contenido antes de desplegarlo en producción.
- Repositorio con cero descargas y cero likes: no hay validación comunitaria ni reportes independientes de calidad.
- El recuento de parámetros en safetensors (56,4B) no coincide con la nomenclatura 35B-A3B; conviene verificar el tamaño real antes de planificar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF
- Modelo base (Huihui): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Versión japonesa previa del autor: https://huggingface.co/Aikimi/Qwen4-35B-A3B-JP-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release de llama.cpp usada: https://github.com/ggml-org/llama.cpp/releases/tag/b13145
- Licencia: https://huggingface.co/Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF/blob/main/LICENSE
- Datos de evaluación del autor: https://huggingface.co/Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF/blob/main/evaluation.json
- Dataset Aya: https://huggingface.co/datasets/CohereForAI/aya_dataset
- Dataset OpenAssistant: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset JaQuAD: https://huggingface.co/datasets/SkelterLabsInc/JaQuAD
- Dataset Dolly 15k japonés: https://huggingface.co/datasets/kunishou/databricks-dolly-15k-ja
- Dataset JSQuAD: https://huggingface.co/datasets/sbintuitions/JSQuAD
- Repositorio JGLUE (JCommonsenseQA): https://github.com/yahoojapan/JGLUE
