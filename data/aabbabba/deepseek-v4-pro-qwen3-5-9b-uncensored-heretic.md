# aabbabba/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic

## Resumen
DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic es una versión "abliterated" (decensurada) del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, un fine-tune de razonamiento de Qwen3.5-9B destilado a partir de respuestas generadas por DeepSeek-V4-Pro en modo Max Effect. El autor, aabbabba, ha aplicado la herramienta Heretic v2.0.0.dev0 para eliminar los mecanismos de rechazo del modelo original mediante una técnica de ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 9 a 24.

El modelo base concentra su señal de entrenamiento supervisado en matemáticas y resolución de problemas STEM, con aproximadamente 250.000 muestras, preservando la eficiencia y desplegabilidad de la clase de 9B parámetros. La intervención heretic reduce los rechazos de 100/100 a 3/100 en la evaluación del autor, con una divergencia KL de 0,0422 respecto al original, lo que indica que la mayor parte del comportamiento se conserva.

Es relevante para desarrolladores e investigadores que necesitan un modelo compacto de razonamiento sin restricciones de contenido para tareas de investigación, generación creativa sin filtros o experimentación con sistemas de IA, aunque su uso en producción exige cautela por la ausencia de salvaguardas. La arquitectura subyacente es transformer denso con soporte multimodal image-text-to-text y capacidad de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; se infiere compatibilidad con GGUF/AWQ por tags, pero no confirmado) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo base es un fine-tune de Qwen3.5-9B, un transformer denso de ~9,4B parámetros con soporte multimodal (image-text-to-text) según los tags del repositorio. El entrenamiento del modelo base consistió en destilación de DeepSeek-V4-Pro en modo Max Effect, con aproximadamente 250.000 muestras centradas en matemáticas y razonamiento científico. Se aplicaron etapas de SFT y RL (con GSPO según los tags), además de evaluación con MTP (multi-token prediction) y NVFP4. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset.

La intervención heretic aplica una ablación de rango arbitrario (ARA) sobre las capas 9 a 24, con parámetros concretos: start_layer_index 9, end_layer_index 24, preserve_good_behavior_weight 0,8264, steer_bad_behavior_weight 0,0003, overcorrect_relative_weight 0,9645 y neighbor_count 12. Esta técnica modifica los pesos para suprimir direcciones de activación asociadas a rechazos, preservando el resto del comportamiento (KL 0,0422). El resultado es un modelo que mantiene las capacidades de razonamiento del original pero sin los filtros de seguridad.

## Capacidades
- Generación de texto y razonamiento multi-paso con descomposición estructurada de problemas.
- Razonamiento matemático y STEM: entrenado específicamente en ~250.000 muestras de matemáticas y ciencia.
- Capacidades multimodales image-text-to-text (según tags del repo).
- Tool calling y function calling (tags: tool-use, function-calling).
- Soporte de agentes y razonamiento multi-paso.
- Multilingüe: inglés, chino, coreano, japonés, español y ruso.
- Modo de razonamiento (reasoning) con etiquetas think, heredado del modelo base.
- Sin mecanismos de rechazo: responde a prácticamente cualquier petición (3/100 rechazos frente a 100/100 del original).
- Transferencia cross-domain: mejoras pequeñas en programación y tool use pese a no recibir SFT específico de código.

## Casos de uso
- Investigación en seguridad de IA: el modelo permite estudiar el comportamiento de modelos sin salvaguardas y comparar con la versión original para analizar qué direcciones de activación codifican los rechazos, usando los parámetros ARA documentados.
- Generación creativa sin filtros: escritura de ficción, guiones o contenido narrativo que aborde temas sensibles sin las restricciones habituales, aprovechando la ausencia de rechazos (3/100).
- Resolución de problemas matemáticos y STEM: el entrenamiento con ~250.000 muestras de matemáticas y ciencia lo hace adecuado para tutoría técnica, verificación de demostraciones o generación de problemas resueltos paso a paso.
- Asistente de razonamiento en investigación científica: para explorar hipótesis o desarrollar argumentos técnicos donde se requiere descomposición multi-paso y no hay restricciones de contenido.
- Experimentación con tool calling y agentes: los tags indican soporte de function calling, útil para prototipar pipelines de agentes que necesitan un modelo compacto de 9B desplegable en una sola GPU.
- Evaluación comparativa de destilación: al ser un fine-tune destilado de DeepSeek-V4-Pro, sirve para medir cuánto razonamiento de un profesor grande se transfiere a un alumno de 9B, comparando con el modelo base.
- Procesamiento multimodal de documentos: la capacidad image-text-to-text permite extraer y razonar sobre información de imágenes y texto combinados en tareas de análisis documental.

## Benchmarks y rendimiento
El autor solo publica métricas de la intervención heretic, no benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | Este modelo | Modelo original (Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B) |
|---|---|---|
| Rechazos | 3/100 | 100/100 |
| Divergencia KL | 0,0422 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: ~19 GB (9,4B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM en cuantización de 8 bits: ~10-11 GB; en 4 bits: ~6-7 GB (estimación, no confirmada por el autor).
- GPU recomendadas: A100 40GB/80GB, H100 para FP16 sin compromisos; RTX 4090 (24 GB) para FP16 justo o 8 bits con holgura.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 ajustado o 8 bits; en RTX 3090 (24 GB) similar; en GPUs de 12-16 GB solo con cuantización 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), vLLM y llama.cpp/Ollama previsiblemente compatibles por ser safetensors de arquitectura Qwen, aunque no confirmado explícitamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (este) | 9,4B | No disponible | Apache 2.0 | Sin filtros, 3/100 rechazos, multimodal |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (base) | 9,4B | No disponible | Apache 2.0 | Con filtros, 100/100 rechazos, mismo razonamiento |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | ~4B | No disponible | No disponible | Versión 4B de la misma intervención |
| xtools-at/Qwen3.5-9B-DeepThought-STEM | 9,4B | No disponible | No disponible | Fine-tune científico basado en este modelo |

## Limitaciones y advertencias
- Ausencia de salvaguardas: el modelo ha sido decensurado deliberadamente; puede generar contenido dañino, ofensivo o ilegal sin rechazo. No apto para aplicaciones de cara al público sin moderación externa.
- Riesgo de alucinación: como todo modelo de 9B, puede inventar datos, especialmente en dominios fuera de matemáticas y STEM, donde no recibió SFT específico.
- Sesgos: hereda los sesgos del modelo base y del proceso de destilación de DeepSeek-V4-Pro; la ablación puede alterar comportamientos de forma no prevista (KL 0,0422 indica cambios medibles).
- Contexto e idioma: la longitud de contexto no está documentada; el soporte multilingüe se limita a los seis idiomas declarados (en, zh, ko, ja, es, ru), con calidad probablemente desigual fuera de inglés y chino.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la naturaleza decensurada puede incumplir términos de servicio de plataformas o normativas locales.
- Sin benchmarks estándar publicados: no hay evidencia de rendimiento en MMLU, HumanEval o GSM8K, solo métricas de rechazo y KL.
- Repositorio sin descargas ni likes (0/0) y creado en diciembre de 2026: ecosistema y validación comunitaria inexistentes, lo que aumenta el riesgo en producción.

## Enlaces
- Hugging Face: https://huggingface.co/aabbabba/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Versión 4B: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Fine-tune científico DeepThought: https://huggingface.co/xtools-at/Qwen3.5-9B-DeepThought-STEM
- Heretic: https://heretic-project.org
