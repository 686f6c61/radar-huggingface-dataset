# everetteonhf/star-onnx

## Resumen

`everetteonhf/star-onnx` es una conversión a formato ONNX del modelo STAR (Style Transformer for Authorship Representations), desarrollado originalmente por el grupo AIDA-UPM (Universidad Politécnica de Madrid) y publicado en el artículo arXiv 2310.11081. STAR es un transformer basado en RoBERTa-large entrenado con aprendizaje contrastivo supervisado para representar el estilo de escritura de un autor como un vector (embedding) denso. El repositorio que nos ocupa no entrena un modelo nuevo: empaqueta los pesos originales en dos variantes ONNX (FP32 e INT8) para facilitar su despliegue en entornos de inferencia sin PyTorch.

La tarea principal del modelo es la extracción de características (`feature-extraction`): dado un texto, produce un embedding de estilo que puede usarse para tareas de atribución de autoría, verificación de autor, detección de cuentas coordinadas o análisis forense de texto. La arquitectura subyacente es RoBERTa-large (transformer encoder), con una longitud de contexto típica de 512 tokens y aproximadamente 355 millones de parámetros, aunque el repositorio no explicita estos datos y deben inferirse del modelo base.

Su relevancia radica en que ofrece una versión cuantizada (INT8, 339 MiB) lista para producción en CPU o GPUs modestas, algo poco habitual en modelos de representación de estilo. La licencia no está declarada en el repositorio, lo que constituye una limitación importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-large, base del modelo STAR) |
| Parametros totales | No disponible en el repositorio (RoBERTa-large tiene ~355M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el repositorio (RoBERTa-large: 512 tokens) |
| Tipos de cuantizacion | FP32 y INT8 (Q8) |
| Idiomas soportados | No disponibles (el modelo base se entrenó principalmente con texto en inglés de redes sociales) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`onnx/model.onnx` FP32, `onnx/model_q8.onnx` INT8) |

## Arquitectura y entrenamiento

El modelo base STAR se construye sobre RoBERTa-large, un transformer encoder de 24 capas y 355 millones de parámetros. El entrenamiento utiliza aprendizaje contrastivo supervisado (supervised contrastive learning) sobre pares de textos etiquetados por autor, de modo que los embeddings de un mismo autor quedan próximos en el espacio vectorial y los de autores distintos se separan. El artículo original (Huertas-Tato, Martín y Camacho, 2023) describe el uso de datos de redes sociales para aprender representaciones de estilo de escritura, no de contenido semántico.

La conversión a ONNX incluida en este repositorio no modifica la arquitectura ni el entrenamiento: exporta el modelo a FP32 (1,32 GiB) y aplica cuantización dinámica a INT8 (339 MiB). No se documenta en la model card qué método exacto de cuantización se empleó (por ejemplo, quantización dinámica de pesos y activaciones de ONNX Runtime) ni si se validó la degradación de precisión tras la cuantización.

## Capacidades

- Extracción de embeddings de estilo de escritura a partir de texto.
- Representación de autoría: el vector resultante permite comparar similitud entre textos mediante coseno o distancia euclídea.
- Uso en tareas de atribución de autoría, verificación de autor y clustering de textos por estilo.
- Inferencia en ONNX Runtime, lo que habilita despliegue en CPU, GPU y entornos edge.
- No es un modelo generativo: no produce texto, no hace razonamiento ni responde preguntas.
- No soporta tool calling ni uso como agente.
- No dispone de modo de razonamiento (thinking) ni capacidades multimodales.
- Capacidades multilingües no documentadas; el modelo base se orienta a inglés.

## Casos de uso

- Atribución de autoría forense: dado un texto anónimo, extraer su embedding y compararlo con los embeddings de autores candidatos para identificar al más probable. El modelo está diseñado específicamente para esta tarea.
- Detección de cuentas coordinadas en redes sociales: agrupar por similitud de estilo los embeddings de miles de publicaciones para detectar campañas de desinformación operadas por una misma entidad.
- Verificación de autor en plataformas de contenido: comprobar si un artículo enviado a una revista o plataforma mantiene el estilo de un autor registrado, como filtro previo a revisión humana.
- Análisis de estilo en investigación académica: estudiar la evolución del estilo de escritura de un autor a lo largo del tiempo agrupando sus embeddings por periodos.
- Clasificación de textos por registro o género: usar los embeddings como características de entrada para un clasificador ligero (regresión logística, SVM) entrenado con etiquetas de estilo.
- Despliegue en entornos con recursos limitados: la variante INT8 de 339 MiB permite ejecutar extracción de embeddings en CPU en servicios de bajo coste o en dispositivos edge sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de evaluación ni comparaciones con otros modelos, y la model card original tampoco las reproduce.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante FP32 (1,32 GiB de pesos) requiere aproximadamente 2-3 GB de VRAM en GPU; la variante INT8 (339 MiB) requiere menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP32 (GTX 1650, RTX 3050) o prácticamente cualquiera para INT8.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas, incluso en modelos de gama baja.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con soporte para cuantización dinámica; también puede servirse mediante Triton Inference Server o FastAPI con ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la información proporcionada. En CPU con INT8 y lotes pequeños, un encoder de 355M suele procesar decenas de textos por segundo, pero no hay datos publicados para este repositorio concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| everetteonhf/star-onnx | ~355M (RoBERTa-large) | No disponible (512 típico) | Embeddings de estilo | No disponible | ONNX (FP32, INT8) |
| AIDA-UPM/star | ~355M (RoBERTa-large) | No disponible (512 típico) | Embeddings de estilo | No disponible | PyTorch / safetensors |
| RoBERTa-large (base) | ~355M | 512 | Embeddings semánticos | MIT | PyTorch / ONNX |
| Sentence-BERT (roberta-large-nli-stsb) | ~355M | 512 | Embeddings de similitud semántica | Apache 2.0 | PyTorch |

La diferencia clave frente a RoBERTa-large y Sentence-BERT es que STAR está entrenado con aprendizaje contrastivo supervisado sobre etiquetas de autor, por lo que sus embeddings capturan estilo y no contenido semántico. Frente al modelo original AIDA-UPM/star, este repositorio solo añade la conversión ONNX y la cuantización INT8.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial está permitido; conviene contactar con el autor o consultar la licencia del modelo base antes de usarlo en producción.
- Idiomas no declarados: el modelo base se entrenó con datos de redes sociales en inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos en atribución de autoría cuando los textos son cortos o muy similares entre autores.
- La cuantización INT8 puede degradar la calidad de los embeddings; no se documenta ninguna evaluación de la pérdida de precisión tras la cuantización.
- Longitud de contexto limitada (512 tokens en RoBERTa-large): textos más largos deben truncarse o dividirse, lo que puede perder señal de estilo.
- Sesgos potenciales derivados de los datos de redes sociales usados en el entrenamiento original (dominio, registro informal, posibles sesgos demográficos).
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026; no hay evidencia de mantenimiento ni de validación por parte de la comunidad.
- No es un modelo generativo: no debe usarse para tareas de generación de texto, razonamiento o respuesta a preguntas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/everetteonhf/star-onnx
- Modelo base: https://huggingface.co/AIDA-UPM/star
- Artículo arXiv: https://arxiv.org/abs/2310.11081
- Repositorio GitHub de replicación: https://github.com/jahuerta92/star
