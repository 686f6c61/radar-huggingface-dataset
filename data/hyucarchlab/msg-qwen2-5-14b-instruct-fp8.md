# HYUCarchLab/MSG-Qwen2.5-14B-Instruct-FP8

## Resumen

MSG-Qwen2.5-14B-Instruct-FP8 es una versión cuantizada en FP8 dinámico del modelo Qwen2.5-14B-Instruct, publicada por el usuario HYUCarchLab como checkpoint de reproducción para los experimentos MSG (RAG). No se trata de un modelo entrenado desde cero, sino de una conversión del backbone original de Qwen a precisión FP8, distribuida junto con el tokenizer utilizado en dichos experimentos. El modelo hereda la arquitectura y capacidades del Qwen2.5-14B-Instruct de Alibaba.

El interés de esta ficha es doble: por un lado, documenta una conversión FP8 concreta de un modelo de 14.770.033.664 parámetros (unos 14,77 mil millones), y por otro, sirve como referencia para quienes necesiten reproducir pipelines de RAG sobre un backbone Qwen2.5 a menor huella de memoria. El repositorio ocupa 16,3 GB y tiene un uso muy limitado (26 descargas, 0 likes en el momento de la consulta), por lo que debe tratarse como un artefacto de investigación más que como un modelo de producción consolidado.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial sin restricciones adicionales más allá de las del upstream. La información publicada por el autor es muy escasa: la model card se limita a indicar que es una cuantización FP8 dinámica para la reproducción de MSG y a remitir al modelo original para los términos de licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado a FP8 dinámico |
| Parámetros totales | 14.770.033.664 (≈14,77 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Qwen2.5-14B-Instruct) |
| Tipos de cuantización | FP8 dinámico |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint es una conversión de precisión del Qwen2.5-14B-Instruct, un transformer decoder-only de la familia Qwen2 con 14,77 mil millones de parámetros. La modificación introducida por el autor consiste en una cuantización a FP8 con escalado dinámico, orientada a reducir la huella de memoria del backbone durante los experimentos MSG (RAG). No se documenta ningún entrenamiento adicional, ajuste fino ni proceso de alineación propio por parte de HYUCarchLab: las capacidades del modelo son las del Qwen2.5-14B-Instruct original, sujetas a la posible degradación numérica introducida por la cuantización.

No se dispone de información sobre el dataset de calibración utilizado para la cuantización FP8, ni sobre el número de tokens, la composición de datos o si se aplicaron técnicas de RLHF/DPO en esta conversión (el base Qwen2.5-14B-Instruct sí incorpora alineación por parte de Alibaba, pero no se detalla en esta model card). Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del Qwen2.5-14B-Instruct.
- Razonamiento, matemáticas y generación de código (capacidades del modelo base, no verificadas específicamente tras la cuantización FP8).
- Soporte de tool calling y function calling (propio del base Qwen2.5-Instruct; no confirmado explícitamente en esta model card).
- Capacidades multilingües del modelo original (no detalladas en la información disponible).
- Uso como backbone en pipelines de RAG, que es el propósito declarado del checkpoint (experimentos MSG).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en esta ficha.

## Casos de uso

- Reproducción de experimentos MSG/RAG: el checkpoint está pensado explícitamente para reproducir los resultados de MSG sobre un backbone Qwen2.5-14B, por lo que su uso principal es la validación de pipelines de recuperación aumentada con un modelo de 14B en FP8.
- Despliegue en entornos con VRAM limitada: la cuantización FP8 reduce aproximadamente a la mitad el peso de los pesos respecto a BF16, permitiendo servir un modelo de 14B en GPUs de 24 GB con margen para el contexto.
- Generación de código asistida: al heredar Qwen2.5-14B-Instruct, puede emplearse en autocompletado y revisión de código dentro de pipelines de CI/CD, siempre que se valide el impacto de la cuantización en la calidad.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo, aprovechando la ventana del modelo base (no confirmada en esta ficha).
- Procesamiento de documentos con RAG: indexación y respuesta sobre corpus documentales, combinando el modelo con un retriever externo.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la degradación de FP8 dinámico frente a BF16 en tareas de razonamiento y generación.
- Prototipado de agentes con tool calling: integración en frameworks de agentes que requieran un modelo Instruct de tamaño medio con soporte de funciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 15-16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 18-22 GB para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) para contextos cortos y batches pequeños.
- Cabe en GPU consumer de 24 GB con cuantización FP8 y contexto limitado; en GPUs de 16 GB requeriría cuantizaciones adicionales (p. ej. INT8/INT4 vía otras herramientas), no incluidas en este repo.
- Opciones de despliegue: transformers (formato nativo del repo), text-generation-inference (tag endpoints_compatible), y potencialmente vLLM si soporta la configuración FP8 concreta; llama.cpp/Ollama requerirían conversión a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MSG-Qwen2.5-14B-Instruct-FP8 | 14,77 B | no disponible | Apache 2.0 | safetensors (FP8) | Cuantización FP8 para experimentos MSG |
| Qwen/Qwen2.5-14B-Instruct | 14,77 B | no disponible en esta ficha | Apache 2.0 | safetensors (BF16) | Modelo base original, referencia de calidad |
| Otras cuantizaciones de Qwen2.5-14B (GPTQ/AWQ/GGUF) | 14,77 B | variable | Apache 2.0 | GPTQ/AWQ/GGUF | Ampliamente disponibles en la comunidad; no comparadas numéricamente aquí |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantización FP8 dinámica puede introducir degradación numérica en tareas sensibles (matemáticas, código, razonamiento largo); no se han publicado evaluaciones que cuantifiquen dicha degradación.
- Riesgo de alucinación inherente al modelo base Qwen2.5-14B-Instruct, no mitigado por esta conversión.
- Sesgos conocidos del modelo original no documentados en esta model card; deben asumirse los del upstream.
- Idiomas soportados no especificados en la información disponible; se heredan del base, pero sin confirmación.
- Longitud de contexto no indicada en esta ficha; debe consultarse la model card de Qwen2.5-14B-Instruct.
- Repositorio con muy baja tracción (26 descargas, 0 likes) y sin mantenimiento documentado; no recomendable como dependencia de producción sin validación propia.
- Licencia Apache 2.0 heredada; verificar los términos del upstream Qwen2.5-14B-Instruct para uso comercial.
- No se proporcionan pesos en GGUF ni otras cuantizaciones alternativas en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/HYUCarchLab/MSG-Qwen2.5-14B-Instruct-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio Qwen2.5 (GitHub): no disponible en la información proporcionada
- Paper o blog de MSG: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
