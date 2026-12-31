# Fendrix-Studio/Stera-AI-Lite

## Resumen

Stera-AI-Lite (también etiquetado como Stera AI Version 16.0.2) es un modelo multimodal de visión y lenguaje derivado de Qwen/Qwen3-VL-4B-Instruct y publicado por Fendrix-Studio, un colectivo sin ánimo de lucro con sede en Francia. El modelo se distribuye en formato GGUF cuantizado (Q4_K_M para el modelo de lenguaje y F16 para el proyector de visión), lo que facilita su ejecución local en equipos de consumo mediante LM Studio o llama.cpp.

El repositorio acumula unas 3.400 descargas y 10 likes en el Hub, con pesos totales de aproximadamente 1.720 millones de parámetros según los metadatos del Hub, aunque la model card se refiere al modelo como "Stera-AI-Lite (2B)". La licencia es Apache 2.0, lo que permite uso comercial y modificación sin restricciones adicionales significativas.

Su relevancia radica en ofrecer una alternativa ligera y de código abierto para tareas de visión-lenguaje y generación de código en entornos locales, si bien la documentación disponible es escasa y los benchmarks publicados por el autor son estimaciones sin metodología detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3-VL-4B-Instruct, multimodal visión-lenguaje) |
| Parametros totales | 1.720.574.976 (según metadatos del Hub); la model card indica "2B" |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje), F16 (proyector de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna en la documentación disponible. Los metadatos del Hub indican que el modelo base es Qwen/Qwen3-VL-4B-Instruct, un modelo multimodal de visión y lenguaje de la familia Qwen3-VL, lo que sugiere una arquitectura transformer con un proyector de visión acoplado al modelo de lenguaje. El repositorio incluye dos ficheros GGUF: `model-Stera_Lite_V16-Q4_K_M.gguf` para el modelo de lenguaje y `mmproj-Stera_Lite_V16-f16.gguf` como proyector de visión en F16, necesario para el análisis de imágenes.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) más allá de la cuantización Q4_K_M del modelo principal.

## Capacidades

- Generación de texto conversacional en modo chat.
- Comprensión de imágenes mediante el proyector de visión incluido (análisis visual, descripción de imágenes).
- Generación y asistencia en código, según las etiquetas del repositorio (`code`).
- Capacidades de agente y uso de herramientas, inferidas de las etiquetas y de los benchmarks estimados por el autor (tool use, agentes autónomos).
- Compatibilidad con endpoints de text-generation-inference (etiqueta `endpoints_compatible`).
- No se documentan capacidades de audio, thinking mode explícito ni otros modos especiales.

## Casos de uso

- Asistente conversacional local con visión: el modelo puede integrarse en LM Studio para mantener conversaciones de chat que incluyan imágenes como entrada, aprovechando el proyector F16 para tareas de descripción y análisis visual en equipos de consumo.
- Generación de código en entornos locales: las etiquetas `code` y el origen en Qwen3-VL lo hacen adecuado para autocompletado y asistencia de programación en IDE mediante backends GGUF (llama.cpp, Ollama).
- Análisis de documentos con imágenes: extracción de información de capturas, diagramas o documentos escaneados combinando entrada visual y salida textual.
- Automatización de tareas de agente en local: los benchmarks estimados de tool use y agentes sugieren su uso en flujos de llamada a funciones, aunque con rendimiento limitado por el tamaño del modelo.
- Prototipado de aplicaciones multimodal: útil para desarrolladores que necesiten un modelo pequeño con visión para validar pipelines antes de escalar a modelos mayores.
- Educación e investigación: al ser Apache 2.0 y ejecutable en hardware modesto, sirve para experimentación académica en visión-lenguaje sin coste de infraestructura.

## Benchmarks y rendimiento

La model card incluye una tabla de "Estimated Performance Benchmarks" que el autor presenta como estimaciones comparativas de Stera-AI-Lite (2B) frente a Qwen3-32B, DeepSeek-V4-Flash y Claude Opus 5. No se documenta la metodología ni la fuente de estas cifras, por lo que deben interpretarse con cautela.

| Benchmark | Stera-AI-Lite (2B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---:|---:|---:|---:|
| Agentic coding (DeepSWE 1.1) | 15.4 | 31.5 | 54.4 | 57.2 |
| Agentic coding (SWE-bench Pro) | 18.6 | 55.8 | 56.0 | 58.1 |
| SWE-bench Multilingual | 24.1 | 75.8 | -- | 79.4 |
| NL2Repo-Bench | 16.3 | 41.1 | 54.2 | 50.8 |
| CoWorkBench | 22.7 | 65.1 | 45.1 | 71.3 |
| JobBench | 16.2 | 27.6 | 41.3 | 39.8 |
| Agents' Last Exam | 14.5 | 33.6 | -- | 38.5 |
| Toolathlon Verified | 25.9 | 50.6 | 70.3 | 73.1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_M de un modelo de ~1,7-2B parámetros, el modelo de lenguaje ocupa aproximadamente 1-1,5 GB; el proyector de visión F16 añade varios cientos de MB. En total, es razonable esperar un consumo de 2-4 GB de VRAM según contexto y overhead.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090). En GPUs de datacenter (A100, H100) funcionaría sobradamente, aunque el modelo es demasiado pequeño para aprovecharlas.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 4 GB o más.
- Opciones de despliegue: LM Studio (recomendado por el autor), llama.cpp, Ollama y cualquier runtime compatible con GGUF. La etiqueta `endpoints_compatible` sugiere compatibilidad con text-generation-inference.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stera-AI-Lite | ~1,7-2B | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4B | No disponible en esta ficha | Apache 2.0 (según el modelo base) | Hugging Face |
| Qwen3-32B | 32B | No disponible en esta ficha | Apache 2.0 | Hugging Face |

El modelo es una derivación cuantizada del Qwen3-VL-4B-Instruct; frente a su base, Stera-AI-Lite reduce el tamaño mediante cuantización Q4_K_M a cambio de una posible pérdida de precisión. Frente a modelos de mayor tamaño como Qwen3-32B, los benchmarks estimados del autor sitúan a Stera-AI-Lite muy por debajo en tareas de código y agentes, lo cual es coherente con la diferencia de parámetros.

## Limitaciones y advertencias

- Los benchmarks publicados son "estimados" por el autor, sin metodología ni reproducibilidad documentada; no deben tomarse como resultados verificados.
- No se documentan idiomas soportados ni longitud de contexto, lo que dificulta planificar su uso en producción.
- El modelo está cuantizado en Q4_K_M, lo que introduce pérdida de precisión respecto al modelo base en fp16/bf16.
- Al derivar de Qwen3-VL-4B-Instruct, hereda los sesgos y riesgos de alucinación propios de los modelos de lenguaje de ese tamaño, acentuados por la cuantización.
- La model card está redactada por un equipo menor de edad y contiene afirmaciones no verificables (por ejemplo, comparaciones con Claude Opus 5); conviene tratar la documentación con escepticismo.
- Aunque la licencia Apache 2.0 permite uso comercial, no se detallan restricciones adicionales ni términos de uso aceptable.
- No se especifica si el modelo ha sido ajustado (fine-tuning) sobre el base o si solo se ha cuantizado, lo que afecta a la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Web de Fendrix Studio: https://fendrixstudio.netlify.app/
- Aplicación Stera AI (próximamente): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Vídeo demo Stera OS: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/Stera%20OS.mp4
