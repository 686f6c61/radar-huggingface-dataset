# mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF es una cuantización GGUF oficial del modelo Tenet-4B-Qwen3-Unslop-v2, un fine-tune del Qwen/Qwen3-4B de Alibaba realizado por mr-andrey-isachenko mediante su pipeline "Lancet", orientado a eliminar rechazos innecesarios ("de-refusal") y reducir el estilo verboso o "slop" en las respuestas. El modelo conserva la arquitectura Transformer densa de Qwen3-4B (4.022 millones de parámetros) y se distribuye en formato GGUF para su uso directo en llama.cpp, Ollama, LM Studio y Jan.

La relevancia de esta ficha radica en que combina un ajuste fino conversacional y orientado a agentes con una receta de cuantización mixta "CKA-protected" (en lugar de un `llama-quantize` uniforme), lo que según el autor preserva mejor las capacidades del modelo base. Los benchmarks declarados por el autor (IFEval, GSM8K, MATH-500, GPQA Diamond y MMLU-Pro) sitúan al modelo en un rango competitivo para su tamaño, con 88,9 % de acierto estricto en GSM8K y 70,2 % en MATH-500.

El modelo está publicado bajo licencia Apache 2.0, soporta inglés, chino y ruso según la model card, y declara capacidades de conversación, código, uso de herramientas (tool calling) y flujos agénticos. Es una opción práctica para despliegues locales en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (receta mixta CKA-protected; variantes Q4_K_M, entre otras) |
| Idiomas soportados | Ingles, chino, ruso (segun model card); no disponibles en metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un Transformer denso de aproximadamente 4.000 millones de parámetros con atención estándar y modo de razonamiento opcional mediante etiquetas think. Sobre esa base, el autor aplica un fine-tune denominado "Unslop-v2" con su motor Lancet, cuyo objetivo declarado es reducir la verbosidad, los rechazos innecesarios y el estilo "slop" en las respuestas, manteniendo las capacidades conversacionales, de código y de uso de herramientas.

El pipeline de entrenamiento se apoya en tres datasets publicados por el propio autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR (este último sugiere entrenamiento con RLVR sobre tareas de SQL e incidentes). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. La cuantización se realiza con una receta mixta "CKA-protected" que, según el autor, protege las capas más sensibles en lugar de aplicar una cuantización uniforme con `llama-quantize`.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento paso a paso con modo think opcional (etiquetas think).
- Generación y edición de código, con soporte declarado para tareas de programación.
- Tool calling / function calling para integración con APIs y agentes.
- Flujos agénticos y razonamiento multi-paso (tag "agentic").
- Capacidades matemáticas y de razonamiento cuantitativo (respaldadas por resultados en GSM8K y MATH-500).
- Reducción de rechazos ("de-refusal") y de respuestas excesivamente verbosas ("unslop"), orientada a usos técnicos y de desarrollo.
- Compatibilidad con endpoints y librerías estándar de GGUF (llama.cpp, Ollama, LM Studio, Jan).

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o pipelines de CI/CD para generar y revisar código, con soporte de tool calling para invocar linters, tests o comandos del sistema. Su tamaño de ~4 B permite ejecutarlo en GPU de consumo.
- Agentes autónomos de resolución de tareas: gracias a sus capacidades agénticas declaradas y a la reducción de rechazos, es adecuado para orquestar llamadas a herramientas en flujos multi-paso (búsqueda, ejecución, verificación).
- Atención al cliente técnica: conversaciones multi-turno con contexto técnico, donde la reducción de verbosidad del ajuste "unslop" mejora la concisión de las respuestas.
- Análisis de datos e incidentes SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico en consultas SQL y diagnóstico de incidentes, útil para asistentes de bases de datos o SRE.
- Razonamiento matemático asistido: con un 70,2 % en MATH-500 y 88,9 % en GSM8K (strict), puede emplearse para tutoría o verificación de cálculos en entornos educativos o de análisis.
- Despliegue en entornos con recursos limitados: al distribuirse en GGUF cuantizado, cabe en GPU de 8-12 GB o incluso en Apple Silicon, permitiendo inferencia local sin depender de la nube.
- Prototipado de agentes con tool calling: útil para desarrolladores que necesitan un modelo pequeño con soporte de function calling para validar arquitecturas agénticas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (fuente: Tenet OpenEvals sobre vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8059 |
| IFEval | Instruction-level Strict Accuracy | 0,8597 |
| MATH-500 | Accuracy | 0,702 |
| GSM8K | Strict Match | 0,8893 |
| GSM8K | Accuracy | 0,7801 |
| GSM8K | Flexible Extract | 0,7801 |
| GPQA Diamond | Accuracy | 0,3434 |
| GPQA Diamond | Zero-shot Accuracy | 0,3434 |
| MMLU-Pro | Accuracy | 0,5635 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2,5 y ~3 GB para cuantizaciones Q4_K_M; hasta ~8-9 GB en FP16 (el repo completo ocupa 15,6 GB por incluir varias cuantizaciones).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4; también cabe en Apple Silicon con 8 GB unificados o más.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más usando Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio, Jan, y vLLM para la versión no cuantizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF | ~4,02 B | No disponible | Apache 2.0 | Fine-tune de Qwen3-4B con ajuste "unslop" y cuantización CKA-GGUF |
| Qwen/Qwen3-4B (base) | ~4,02 B | No disponible en esta ficha | Apache 2.0 | Modelo original de Alibaba; referencia directa |
| Llama 3.2 3B Instruct | ~3,2 B | 128 K (según documentación pública de Meta) | Llama 3.2 Community License | Alternativa de tamaño similar, licencia más restrictiva |
| Phi-3.5-mini-instruct | ~3,8 B | 128 K (según documentación pública de Microsoft) | MIT | Alternativa densa de tamaño comparable |

Los datos de contexto y benchmarks de los modelos comparables no se han verificado en la información proporcionada; se indican únicamente como referencia de categoría.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El ajuste "de-refusal" o "abliterated" puede reducir las salvaguardas del modelo base, aumentando el riesgo de generar contenido inapropiado o sensible; es responsabilidad del despliegador aplicar filtros adicionales.
- Riesgo de alucinación inherente a modelos de ~4 B, especialmente en dominios especializados (GPQA Diamond se sitúa en 34,3 %, lo que indica margen de mejora en razonamiento científico).
- La model card no detalla la longitud de contexto soportada; conviene verificarla en la configuración de llama.cpp antes de usos con contextos largos.
- Los idiomas declarados son inglés, chino y ruso; el soporte en castellano no está garantizado explícitamente.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3-4B también lo es, por lo que el uso comercial está permitido; no obstante, el ajuste "abliterated" puede plantear problemas de cumplimiento en entornos regulados.
- El modelo se distribuye únicamente en GGUF; para usos que requieran precisión completa (por ejemplo, fine-tuning adicional) debe acudirse a la versión no cuantizada.
- La cuantización mixta CKA-protected es una técnica propietaria del autor sin validación externa publicada; su ventaja frente a cuantización uniforme no está verificada de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF
- Modelo base no cuantizado: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Colección HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
