# hletrd/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una cuantización en 4 bits para MLX de Qwen/Qwen3.8-27B, un modelo denso de 27.000 millones de parámetros con codificador visual nativo, publicado por el usuario hletrd. El modelo base pertenece a la generación Qwen3.8 de Alibaba, construida sobre la arquitectura de Qwen3.5, e incorpora un diseño híbrido con Gated DeltaNet (atención lineal) y Gated Attention, además de Multi-Token Prediction (MTP) entrenado en varios pasos.

La variante de hletrd elimina los rechazos del modelo de lenguaje mediante una proyección sin entrenamiento (abliteration), manteniendo el codificador visual sin cambios en BF16. El paquete ocupa 17,74 GB repartidos en cuatro ficheros y está pensado para ejecutarse con `mlx-vlm` en Mac con Apple Silicon, con un mínimo recomendado de 32 GB de memoria unificada.

Su relevancia radica en que ofrece las capacidades del Qwen3.8-27B (contexto nativo de 262.144 tokens extensible a 1.000.000, comprensión de imagen y vídeo, control flexible de razonamiento) en un formato de bajo peso ejecutable localmente en hardware Apple, con una divergencia media KL de 0,0256 respecto al modelo BF16 sin censura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador visual; híbrido Gated DeltaNet + Gated Attention, con MTP |
| Parámetros totales | 27B |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantización | 4-bit MLX (disponible también versión 8-bit del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4 ficheros, 17,74 GB); codificador visual en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con codificador visual acoplado. El layout oculto se organiza en 16 bloques de la forma 3 × (Gated DeltaNet → FFN) seguido de 1 × (Gated Attention → FFN), con dimensión oculta de 5120, 64 capas y FFN de dimensión intermedia 17.408. Gated DeltaNet emplea 48 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 24 cabezas para Q y 4 para KV con dimensión 256 y RoPE de dimensión 64. El vocabulario está acolchado a 248.320 tokens. Se entrena con Multi-Token Prediction en varios pasos.

El proceso de post-entrenamiento del modelo original incluye las fases de pre-training y post-training de Qwen, con mejora declarada en tareas de código, trabajo profesional, investigación y tareas agénticas de largo horizonte. La variante de hletrd aplica una pasada de eliminación de rechazos sin entrenamiento (proyección) sobre el modelo de lenguaje; el codificador visual permanece sin modificar en BF16. La evaluación de fidelidad se realizó en PyTorch sobre NVIDIA H200 contra el modelo BF16 sin censura, en ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 held-out).

## Capacidades

- Generación de texto, razonamiento y tareas de código, matemáticas e investigación.
- Comprensión nativa de imagen y vídeo (pipeline `image-text-to-text`), incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Control flexible de razonamiento: modo thinking activado por defecto, desactivable por petición, con ajuste de profundidad mediante `reasoning_effort` y retención de contexto de razonamiento histórico mediante `preserve_thinking`.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para tareas de varios pasos.
- Compatibilidad con harnesses y herramientas de desarrollo populares del ecosistema Qwen.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistencia de código en local: el modelo puede generar y revisar código en un Mac con Apple Silicon sin depender de la nube, aprovechando su ventana de 262.144 tokens para incluir repositorios completos en el contexto.
- Análisis de documentos e imágenes: al ser un modelo visión-lenguaje nativo, puede extraer información de diagramas STEM, capturas o documentos escaneados y responder preguntas sobre ellos en una única pasada.
- Procesamiento de vídeo de larga duración: su soporte nativo de vídeo de hasta una hora permite resumir o indexar grabaciones sin segmentación manual previa.
- Agentes autónomos de varios pasos: la planificación mejorada y el manejo de retroalimentación del entorno lo hacen adecuado para pipelines donde el modelo ejecuta herramientas y corrige su rumbo según los resultados.
- Investigación y redacción técnica: con contexto extensible a 1.000.000 de tokens, puede trabajar sobre corpus largos (papers, normativa, documentación) manteniendo coherencia entre secciones.
- Escenarios que requieren ausencia de rechazos: la variante sin censura resulta útil en investigación de seguridad, red teaming o generación de contenido creativo sin filtros, siempre que se respete la licencia Apache-2.0 y las políticas aplicables.
- Prototipado en estación de trabajo Apple: al ocupar 17,74 GB en 4 bits, permite probar un modelo de 27B con visión en un Mac de 32 GB de memoria unificada sin GPU dedicada.

## Benchmarks y rendimiento

Evaluación de fidelidad de la cuantización frente al modelo BF16 sin censura, medida en PyTorch sobre H200 con ventanas de 512 tokens:

| Build | Tamaño | Wiki KL | Chat KL | Held-out KL | Mean KL | Mean top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 17,74 GB | 0,0202 | 0,0218 | 0,0350 | 0,0256 | 93,35% | 7/7 |
| MLX 8-bit | 29,50 GB | 0,0010 | 0,0017 | 0,0010 | 0,0012 | 98,73% | 7/7 |

La model card del modelo base menciona una tabla de resultados de benchmarks de texto, pero los valores numéricos no están disponibles en la información proporcionada. Tampoco se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Requisitos de hardware

- Memoria unificada: mínimo 32 GB en Apple Silicon según la model card (los pesos ocupan 17,74 GB).
- GPU recomendadas: Apple Silicon (M-series) con 32 GB o más de memoria unificada; la evaluación de fidelidad se hizo en NVIDIA H200, pero el formato MLX está orientado a Apple.
- GPU de consumo: no aplica en el sentido habitual; el formato MLX no se ejecuta en GPUs NVIDIA o AMD de consumo.
- Despliegue: `mlx-vlm>=0.8.6` mediante `python -m mlx_vlm.generate`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MLX-4bit | 27B | 262.144 (ext. 1.000.000) | MLX 4-bit, 17,74 GB | Apache-2.0 | Variante sin censura, visión nativa, solo Apple Silicon |
| Qwen3.8-27B-Uncensored-MLX-8bit | 27B | 262.144 (ext. 1.000.000) | MLX 8-bit, 29,50 GB | Apache-2.0 | Mismo autor; Mean KL 0,0012 y top-1 98,73%, requiere más memoria |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 (ext. 1.000.000) | Transformers safetensors | Apache-2.0 | Modelo original con rechazos; compatible con vLLM, SGLang, TokenSpeed |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de rechazos puede degradar la calidad en dominios sensibles y aumenta el riesgo de generar contenido inapropiado; requiere filtros o políticas de uso adicionales en producción.
- La cuantización a 4 bits introduce una divergencia media KL de 0,0256 y una coincidencia top-1 del 93,35% frente al BF16, lo que puede afectar a tareas de precisión (código, matemáticas, razonamiento largo).
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 convencionales sin reconversión.
- El codificador visual permanece en BF16, por lo que el consumo de memoria en inferencia con imagen es mayor que el sugerido por el tamaño total del paquete.
- Los idiomas soportados no están documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la variante sin censura pueden estar sujetos a las políticas de uso de Qwen y a la legislación aplicable sobre contenido generado.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- No se han publicado resultados de benchmarks estándar para esta variante cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 8-bit del mismo autor: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/MANIFEST
- Qwen Cloud (servicio gestionado del modelo base): https://www.qwencloud.com/models/qwen3.8-27b
