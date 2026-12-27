# ericeric777777/ntucc-formasa-1.0

## Resumen
ntucc-formasa-1.0 es un ajuste fino (fine-tune) de google/gemma-4-31B-it orientado a razonamiento clínico en chino tradicional de Taiwán, publicado por el usuario ericeric777777 el 27 de diciembre de 2026. El modelo conserva la arquitectura multimodal de Gemma 4 (pipeline image-text-to-text) y los 31.273.088.876 parámetros del modelo base, pero se ha entrenado sobre un dataset propio del autor (ericeric777777/ntucc-formasa-1.0) con énfasis en terminología médica taiwanesa.

Su relevancia radica en que es uno de los pocos ajustes finos abiertos centrados en chino tradicional médico para Taiwán, un nicho donde la mayoría de los modelos disponibles están orientados a chino simplificado o a inglés. Las evaluaciones publicadas por el autor muestran mejoras marginales sobre el modelo base en pruebas de chino tradicional general (+5 preguntas de 650) y en MedXpertQA Text en inglés (+13 de 480), aunque el rendimiento en el conjunto de desarrollo médico es ligeramente inferior (−3 de 1.230).

El modelo se distribuye en pesos BF16 completos (62,55 GB) y no presenta descargas ni interacciones registradas en el Hub en el momento de la consulta, lo que indica que se trata de una publicación reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base google/gemma-4-31B-it; detalles internos no disponibles |
| Parametros totales | 31.273.088.876 (~31,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos BF16 completos publicados) |
| Idiomas soportados | zh (chino tradicional), en |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 62,6 GB |

## Arquitectura y entrenamiento
La arquitectura hereda la de google/gemma-4-31B-it, un transformer multimodal capacitado para entrada de imagen y texto según el pipeline declarado (image-text-to-text). Los metadatos del Hub no proporcionan detalles sobre configuración de capas, atención, mecanismos de positional encoding ni si el modelo base emplea alguna variante híbrida o de atención lineal; estos datos figuran como no disponibles.

El ajuste fino se realizó sobre el dataset ericeric777777/ntucc-formasa-1.0, propiedad del autor, cuya composición, número de tokens, método de entrenamiento (SFT, RLHF, DPO u otros) y proceso de curación no se detallan en la model card. La model card indica que el modelo base "已合併 V7-fix1" (se ha fusionado una revisión interna denominada V7-fix1), sin más especificación sobre qué correcciones introduce. No se documenta ningún mecanismo de decodificación especulativa ni innovación de atención.

## Capacidades
- Generación de texto conversacional en chino tradicional y en inglés.
- Razonamiento clínico y respuesta a preguntas médicas, con énfasis en terminología taiwanesa.
- Procesamiento de entrada multimodal de imagen y texto (pipeline image-text-to-text declarado), aunque el autor aclara que las evaluaciones publicadas cubren únicamente tareas de texto.
- Capacidad de selección de opciones múltiples en conjuntos tipo examen (probado en 陽明詳解題 A–D y A–E).
- Cumplimiento de reglas de seguridad evaluado en 48 ítems (100% en el modelo base y en la versión ajustada).
- No hay documentación de tool calling, function calling, uso de agentes, modo thinking ni otras capacidades especiales.

## Casos de uso
- Apoyo a formación médica en Taiwán: el modelo responde preguntas de opción múltiple y desarrollo del estilo de exámenes de licenciatura taiwaneses, donde obtuvo 95,54% en 陽明詳解題 A–D sobre 471 ítems, lo que lo hace útil como tutor o generador de preguntas de repaso.
- Investigación en NLP clínico en chino tradicional: servir como punto de partida para experimentos de ajuste fino y evaluación en un idioma y variante regional poco representados en la literatura.
- Generación de documentación médica en chino tradicional: redacción de resúmenes, explicaciones para pacientes o notas estructuradas, aunque con revisión humana obligatoria (el autor advierte explícitamente de no usarlo para atención a pacientes).
- Evaluación comparativa de ajustes finos sobre Gemma 4: usar los resultados publicados (CSV y JSON en el repo) como línea base reproducible para modelos derivados.
- Prototipado de sistemas de preguntas y respuestas médicas: integrable vía transformers con pesos BF16 en un servidor con GPU de memoria alta, para pruebas internas antes de cualquier despliegue.
- Traducción y adaptación terminológica entre inglés médico y chino tradicional de Taiwán: el modelo muestra mejora relativa en MedXpertQA Text en inglés (de 35,42% a 38,13%), atribuida por el autor a mejoras de formato de salida, lo que sugiere utilidad en tareas de normalización de respuestas estructuradas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (todos sobre tareas de texto):

| Conjunto | Preguntas | Gemma 4 31B IT base | ntucc-formasa-1.0 | Diferencia |
|---|---:|---:|---:|---:|
| Desarrollo médico | 1.230 | 81,95% | 81,71% | −3 aciertos |
| — Subconjunto médico Taiwán | 762 | 83,73% | 83,60% | −1 acierto |
| Chino tradicional general | 650 | 73,23% | 74,00% | +5 aciertos |
| Reglas de seguridad | 48 | 100,00% | 100,00% | 0 |
| Pruebas de estrés | 120 | 82,50% | 82,50% | 0 |
| Medical-Bench-TW C1 | 1.738 | 83,26% | 83,31% | +1 acierto |
| MedXpertQA Text (inglés) | 480 | 35,42% | 38,13% | +13 aciertos |
| 陽明詳解題 A–D | 471 | 95,54% | 95,54% | 0 |
| 陽明詳解題 A–E | 471 | 95,12% | 95,12% | 0 |

Notas del autor: el subconjunto de médico Taiwán es una partición del conjunto de desarrollo; las dos filas 陽明 comparten los mismos 471 ítems y difieren solo en el baremo de opciones; la mejora en las preguntas en inglés se atribuye principalmente a una mejora del formato de salida. No se aportan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada en inferencia con pesos BF16: aproximadamente 63 GB solo para los pesos, más memoria para el cache KV y activaciones; en la práctica se requieren GPUs con al menos 80 GB de VRAM para ejecución en una sola tarjeta.
- GPU recomendadas: NVIDIA A100 80 GB, H100 80 GB o configuraciones multi-GPU para este formato de pesos.
- GPU de consumo: no cabe en tarjetas como RTX 4090 (24 GB) en BF16; sería necesaria una cuantización externa (no publicada por el autor) para reducir la huella.
- Opciones de despliegue: transformers, según la librería declarada; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI ni versiones GGUF en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ntucc-formasa-1.0 | 31,3B | no disponible | no disponible | Hub HF, 0 descargas | Fine-tune médico en zh-TW sobre Gemma 4 31B IT |
| google/gemma-4-31B-it | 31,3B | no disponible | no disponible | Hub HF (modelo base) | Base oficial; sirve de referencia en los benchmarks del autor |
| MedGemma 27B (si disponible) | 27B | no disponible | no disponible | no disponible en esta ficha | No se han aportado datos comparativos en la información disponible |

No se dispone de datos de contexto, licencia ni resultados públicos de los modelos alternativos en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo base.

## Limitaciones y advertencias
- El autor declara que las evaluaciones cubren únicamente tareas de texto y que no se ha validado la utilidad clínica; advierte explícitamente de no usar el modelo directamente en atención a pacientes.
- Las mejoras sobre el modelo base son marginales y en algunos conjuntos negativas (−3 en desarrollo médico), por lo que no debe asumirse una mejora general de calidad.
- Licencia no disponible: no se puede determinar si permite uso comercial, por lo que cualquier despliegue en producción debe consultarse con el autor antes de realizarse.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento fuera de los idiomas declarados (chino tradicional e inglés); al ser un ajuste sobre un modelo general deberá evaluarse el riesgo de alucinación médica de forma independiente.
- El repo ocupa 62,6 GB y solo incluye pesos BF16, lo que encarece el despliegue y dificulta el uso en infraestructura modesta.
- Con 0 descargas y 0 likes, no existe validación de terceros ni evidencia independiente sobre el comportamiento en producción.
- La model card indica la fusión interna "V7-fix1" sin detallar su contenido, lo que reduce la trazabilidad del ajuste.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ericeric777777/ntucc-formasa-1.0
- Pesos: https://huggingface.co/ericeric777777/ntucc-formasa-1.0/tree/main
- Guía de uso: https://huggingface.co/ericeric777777/ntucc-formasa-1.0/blob/main/USAGE.md
- Dataset de entrenamiento: https://huggingface.co/datasets/ericeric777777/ntucc-formasa-1.0
- Evaluación (README): https://huggingface.co/ericeric777777/ntucc-formasa-1.0/blob/main/evaluation/README.md
- Resultados CSV: https://huggingface.co/ericeric777777/ntucc-formasa-1.0/resolve/main/evaluation/results.csv
- Resultados JSON: https://huggingface.co/ericeric777777/ntucc-formasa-1.0/resolve/main/evaluation/results.json
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
