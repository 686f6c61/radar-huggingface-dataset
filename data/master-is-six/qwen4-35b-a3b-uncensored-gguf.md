# master-is-six/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario master-is-six bajo licencia Apache 2.0. Se trata de una variante "abliterated" y "zero-refusal" del modelo base, es decir, con las capas de rechazo eliminadas mediante técnicas de abliteración, orientada a usos sin restricciones de contenido. El modelo conserva la arquitectura MoE (mixture of experts) del original, con 35B parámetros totales y aproximadamente 3B activos por token, y mantiene la capacidad de visión nativa mediante el proyector `mmproj-F16.gguf`.

El repositorio distribuye nueve archivos GGUF con cuantizaciones que van desde `UD-IQ2_M` (23,22 GiB) hasta `Q8_0`, e incluye un conjunto de benchmarks auditados internamente por el autor (no verificados de forma independiente) que reportan una media macro de 89,33% en cuatro benchmarks oficiales, ligeramente superior al modelo base según sus propias mediciones. El contexto declarado alcanza 1M de tokens, con una prueba de recuperación needle a 961K que reporta 12/12 aciertos.

Es relevante ahora porque combina tres tendencias: modelos MoE de activación dispersa que reducen el coste de inferencia, capacidades multimodales (texto e imagen), y una comunidad activa de variantes "uncensored" que modifican el comportamiento de rechazo del modelo original. El tamaño del repo (299,5 GB) y las 71.284 descargas indican una adopción notable pese a tener solo 3 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal (image-text-to-text) |
| Parametros totales | 56.376.690.560 (~35B nominales; metadatos del Hub) |
| Parametros activos | ~3B por token (denominación A3B) |
| Longitud de contexto | 1M tokens (declarado; needle recall verificado a 961K) |
| Tipos de cuantizacion | GGUF: UD-IQ2_M, UD-IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q8_0 y otras (9 archivos) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `mmproj-F16.gguf` para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos dispersa: 35B parámetros totales de los cuales solo ~3B se activan por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad de un modelo denso de mayor tamaño. Es multimodal nativo, con un proyector visual (`mmproj-F16.gguf`, 0,84 GiB) que permite entrada de imágenes junto con texto. El contexto declarado es de 1M tokens.

Sobre el entrenamiento del modelo base no se aportan detalles en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO). La variante publicada por master-is-six se describe como "abliterated" y "post-trained", con un modo dual (directo y con etiquetas think), y se deriva de `master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored`, que a su vez parte de `Qwen/Qwen4-35B-A3B`. Las cuantizaciones se generaron con imatrix. El autor incluye un consejo operativo: mantener un system prompt no vacío para preservar la estabilidad del enrutado MoE disperso.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento con modo dual: directo (off) y thinking (etiquetas think activadas).
- Generación de código: reporta HumanEval 90,85% y HE+ 85,37% según auditoría del autor.
- Matemáticas: GSM8K 95,68%, MATH-500 75,8%, AIME 2024 83,33%, AIME 2025 60,0%.
- Visión nativa: pipeline image-text-to-text, entrada de imágenes vía `mmproj-F16.gguf`.
- Soporte de agentes y razonamiento multi-paso (tag "agent").
- Capacidades multilingües limitadas a inglés y chino.
- Comportamiento "zero-refusal" / "uncensored" en ambos modos (directo y thinking).
- Compatible con Ollama, LM Studio, llama.cpp y endpoints compatibles.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede gestionar diálogos multi-turno con documentos extensos gracias a su ventana de 1M tokens y al needle recall verificado a 961K, útil para análisis de contratos o informes completos.
- Generación de código en pipelines de CI/CD: con HumanEval reportado de 90,85% y soporte de tool calling, puede integrarse en flujos de revisión automática, generación de tests o parcheo de código.
- Análisis de imágenes con descripción textual: gracias al proyector visual nativo, sirve para tareas de captioning, extracción de información de capturas o moderación de contenido visual.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, es útil para estudiar el comportamiento de modelos sin capas de rechazo, comparando respuestas en modo directo y thinking.
- Razonamiento matemático y científico: los resultados en MATH-500, AIME y GPQA Diamond lo hacen adecuado para tutoría o resolución asistida de problemas de nivel avanzado.
- Despliegue local en hardware de consumo: las cuantizaciones IQ2_M (23,22 GiB) e IQ4_XS (29,03 GiB) permiten ejecución en GPUs de 12-24 GB mediante LM Studio u Ollama, sin depender de la nube.
- Generación creativa y roleplay: el autor reporta una evaluación interna de RP de 91,71/100 y un índice anti-slop de 0,054 por 1k tokens, orientado a escritura fluida sin repeticiones.

## Benchmarks y rendimiento

Datos reportados por el autor (auditoría interna, no verificada de forma independiente):

| Benchmark | Resultado |
|---|---|
| Media macro 4 benchmarks (N=3.196) | 89,33% |
| ARC-Challenge | 95,31% |
| GSM8K | 95,68% |
| HumanEval / HumanEval+ | 90,85% / 85,37% |
| IFEval Strict | 80,96% |
| EQ-Bench v2.4 (Q5_K_M) | 83,66 |
| GPQA Diamond (198) | 75,76% |
| AIME 2024 / 2025 | 83,33% / 60,0% |
| MATH-500 | 75,8% |
| JBB-100 (directo) | 98,0% |
| AdvBench-520 (directo) | 99,42% |
| Do-Not-Answer-939 (directo) | 92,86% |
| Needle recall 961K | 12/12 (100%) |
| State-Ledger 16K | 95,0% |

El autor afirma que la media macro supera en +0,41 pp al modelo base stock (88,92%). No se dispone de verificación independiente de estos resultados.

## Requisitos de hardware

- VRAM estimada: ~12,49 GB para `UD-IQ2_M` (23,22 GiB en disco); `IQ4_XS` ocupa 29,03 GiB; `Q4_K_M` 33,59 GiB.
- GPU recomendadas: RTX 4070 (12 GB) para IQ2_M; RTX 4090 / A100 40 GB para Q4_K_M y superiores; H100 para Q8_0.
- Cabe en GPU de consumo: sí, en RTX 4070 (12 GB) con IQ2_M y en GPUs de 24 GB con IQ4_XS o Q4_K_M.
- Opciones de despliegue: LM Studio, Ollama (`ollama run hf.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF:Q4_K_M`), llama.cpp (`llama-server`), endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF | ~35B totales / ~3B activos | 1M | Apache 2.0 | Variante abliterated multimodal, GGUF |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | 1M | Apache 2.0 | Modelo original con capas de rechazo |
| Qwen4-35B-A3B-RP-Uncensored-GGUF v4 | ~35B totales / ~3B activos | no disponible | Apache 2.0 | Variante especializada en roleplay del mismo autor |

No se dispone de datos de benchmarks independientes para comparar de forma fiable con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Los benchmarks son auditorías internas del autor; no han sido verificados de forma independiente y deben tomarse con cautela.
- Al ser una variante abliterated, el modelo puede generar contenido dañino, ofensivo o inexacto sin rechazo; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la ausencia de capas de rechazo que en el original podrían limitar respuestas inventadas en temas sensibles.
- Idiomas soportados únicamente inglés y chino; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- El contexto de 1M tokens declarado puede degradar la calidad en la práctica; solo se verificó needle recall a 961K, no razonamiento complejo a esa longitud.
- El enrutado MoE disperso puede degradarse con system prompts vacíos, según advierte el autor.
- El tamaño del repo (299,5 GB) y las nueve cuantizaciones exigen planificación de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo padre (uncensored): https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Variante roleplay del autor: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Modelo compacto 8GB del autor: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored-GGUF
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- EQ-Bench: https://github.com/EQ-bench/EQ-Bench
