# KejueAI/gemma-4-31b-sonus-v4-fp8

## Resumen

KejueAI/gemma-4-31b-sonus-v4-fp8 es una versión cuantizada a FP8 del modelo multimodal google/gemma-4-31B-it, publicada por el usuario KejueAI en Hugging Face. El modelo base es un transformer de tipo Gemma4ForConditionalGeneration desarrollado por Google, con 31.273.088.876 parámetros totales y capacidad de entrada texto e imagen con salida de texto. La cuantización reduce los pesos y activaciones de FP16 a FP8, lo que disminuye aproximadamente a la mitad el espacio en disco y los requisitos de VRAM para inferencia.

La ficha técnica del autor indica que la cuantización se realizó con LLM Compressor aplicando un esquema de bloques de 128x128 para los pesos y cuantización dinámica por grupos de 128 para las activaciones, manteniendo la torre de visión, los embeddings y la cabeza de salida en su precisión original. El modelo está pensado para despliegue con vLLM y conserva las capacidades del modelo original: razonamiento con modo thinking, tool calling, procesamiento de imágenes y conversación multi-turno.

La relevancia de esta publicación radica en que permite ejecutar un modelo multimodal de 31B parámetros con la mitad de memoria que la versión original, manteniendo una recuperación de precisión cercana al 100 % en los benchmarks evaluados. La licencia declarada es Apache 2.0, aunque la model card enlaza a la licencia específica de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, texto e imagen) |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuración de despliegue recomendada por el autor |
| Tipos de cuantización | FP8 (pesos en bloques 128x128, activaciones dinámicas por grupo de 128); visión, embeddings y lm_head en precisión original |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors, compatible con transformers y vLLM (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint google/gemma-4-31B-it, un transformer multimodal de Google que acepta texto e imagen como entrada y genera texto. La arquitectura concreta es Gemma4ForConditionalGeneration, con una torre de visión separada y un decoder de lenguaje. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

La innovación técnica de esta publicación es la cuantización: se aplicó cuantización FP8 sin datos (data-free) con LLM Compressor, usando escalado por bloques de 128x128 en los pesos y escalado dinámico por grupo de 128 en las activaciones, únicamente en los operadores lineales de los bloques del transformer. La torre de visión, los embeddings y la cabeza de salida se mantienen en su precisión original para preservar la calidad multimodal. El resultado es un modelo listo para vLLM con el parser de razonamiento y de tool calling gemma4, y con el modo thinking activable mediante chat_template_kwargs.

## Capacidades

- Generación de texto y razonamiento, con modo thinking activable mediante la opción enable_thinking.
- Procesamiento de imágenes (image-text-to-text): acepta hasta 4 imágenes por prompt en la configuración de vLLM recomendada.
- Tool calling y function calling, con parser dedicado gemma4 y validación en BFCLv4.
- Razonamiento multi-paso y matemáticas, evaluado en GSM8K Platinum, MATH-500, AIME 2025 y MMLU-Pro.
- Generación de código, evaluado en LiveCodeBench v6.
- Seguimiento de instrucciones, evaluado en IFEval.
- Conversación multi-turno con plantilla de chat propia.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional con contexto largo: el modelo soporta hasta 32.768 tokens de contexto en la configuración recomendada, suficiente para mantener conversaciones multi-turno con historial extenso o documentos largos adjuntos.
- Análisis de documentos con imágenes: al aceptar hasta 4 imágenes por prompt, puede procesar capturas de pantalla, diagramas o páginas escaneadas junto con instrucciones en texto, útil en herramientas de extracción de información.
- Automatización de soporte técnico con tool calling: el soporte de function calling con parser gemma4 permite integrarlo en flujos donde el modelo consulta APIs, bases de conocimiento o sistemas de ticketing.
- Generación de código en pipelines de desarrollo: su rendimiento en LiveCodeBench v6 y el soporte de tool calling lo hacen adecuado para asistentes de código que invocan herramientas de compilación o tests.
- Razonamiento matemático y análisis cuantitativo: los resultados en GSM8K Platinum (95,78) y MATH-500 (89,40) lo sitúan como opción para resolución de problemas y verificación de cálculos.
- Despliegue en infraestructura con VRAM limitada: al ocupar aproximadamente la mitad que la versión FP16, permite servir un modelo de 31B multimodal en GPUs donde la versión original no cabría, con vLLM y tensor parallelism de 2.
- Evaluación de calidad de cuantizaciones: sirve como referencia para comparar la degradación de FP8 frente al modelo original en tareas de instrucción, razonamiento y function calling.

## Benchmarks y rendimiento

Resultados del modelo cuantizado frente al original, sin thinking, según la model card:

| Categoría | Benchmark | gemma-4-31B-it | FP8-block | Recuperación |
|---|---|---|---|---|
| Instrucciones | IFEval (prompt-level strict) | 90,70 | 91,25 | 100,6 % |
| Instrucciones | IFEval (inst-level strict) | 93,45 | 94,00 | 100,6 % |
| Razonamiento | GSM8K Platinum | 95,78 | 95,78 | 100,0 % |
| Razonamiento | MMLU-Pro | 85,41 | 85,44 | 100,0 % |
| Razonamiento | MATH-500 | 89,40 | no disponible en el extracto | no disponible |

La model card indica que también se evaluó en AIME 2025, GPQA Diamond, LiveCodeBench v6 (sin thinking) y BFCLv4 (con thinking), pero los valores de esas filas no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: al reducir de 16 a 8 bits por parámetro, el peso del modelo ocupa aproximadamente 31 GB, frente a unos 62 GB en FP16. Con overhead de activaciones, caché KV y torre de visión, se recomienda al menos 40 GB de VRAM total para contexto moderado.
- GPU recomendadas: el autor propone tensor-parallel-size 2, lo que encaja con 2x A100 40 GB, 2x H100 40/80 GB o 2x L40S. Una sola H100 80 GB o A100 80 GB puede ser suficiente para contexto corto.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 con contexto completo; sería necesario contexto muy reducido o cuantizaciones adicionales no publicadas.
- Despliegue: vLLM es la opción validada (versiones RHOAI 3.5, RHAIIS 3.5 y vLLM 0.24.0), con parámetros --reasoning-parser gemma4, --tool-call-parser gemma4, --enable-auto-tool-choice y --limit-mm-per-prompt. También es cargable con transformers.
- Optimización: para cargas solo de texto, el autor recomienda --limit-mm-per-prompt '{"image": 0, "audio": 0}' para liberar la memoria del encoder de visión y ampliar el contexto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KejueAI/gemma-4-31b-sonus-v4-fp8 | 31,27B | 32.768 (config. vLLM) | FP8 | apache-2.0 | Hugging Face, 17 descargas |
| google/gemma-4-31B-it | 31,27B | no disponible | FP16/BF16 | licencia Gemma 4 | Hugging Face (modelo base) |
| RedHatAI/gemma-4-31B-it-FP8-block | 31,27B | 32.768 (config. vLLM) | FP8 | apache-2.0 | Hugging Face (referencia de la model card) |

El modelo de KejueAI replica la receta de cuantización de RedHatAI/gemma-4-31B-it-FP8-block, que es la fuente de la model card citada. La diferencia principal frente al original es el tamaño en disco (33,3 GB frente a aproximadamente el doble en FP16) y la compatibilidad con vLLM en FP8.

## Limitaciones y advertencias

- La model card del autor es una copia de la de RedHatAI, por lo que los benchmarks reportados corresponden a esa cuantización concreta y no necesariamente a este repositorio; conviene validar el modelo en el caso de uso propio.
- La licencia declarada es apache-2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; es necesario verificar los términos reales antes de uso comercial.
- No hay información sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base en la información proporcionada.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la documentación disponible.
- El repositorio tiene muy poca tracción (17 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que no hay evidencia comunitaria de su calidad.
- La cuantización FP8 puede degradar tareas no evaluadas, especialmente las multimodales, ya que la torre de visión se mantiene en precisión original pero el resto del modelo no.
- El despliegue requiere vLLM con soporte de compressed-tensors y los parsers gemma4; no se garantiza compatibilidad con otras herramientas de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KejueAI/gemma-4-31b-sonus-v4-fp8
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Model card de referencia (RedHatAI): https://huggingface.co/RedHatAI/gemma-4-31B-it-FP8-block/blob/main/README.md
- Guía de uso con vLLM: https://recipes.vllm.ai/Google/gemma-4-31B-it
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://docs.vllm.ai/en/latest/
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Leaderboard BFCL: https://gorilla.cs.berkeley.edu/leaderboard.html
