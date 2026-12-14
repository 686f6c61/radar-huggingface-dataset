# master-is-six/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-GGUF es una cuantización GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario master-is-six. Se trata de una variante "abliterated" (técnica de edición de pesos que elimina direcciones de activación asociadas al rechazo) que busca un comportamiento de "cero rechazo" manteniendo las capacidades del modelo original. El modelo base es un transformer disperso de tipo MoE con 35B parámetros totales y 3B activos por token, con soporte nativo de visión (image-text-to-text).

La relevancia de esta ficha radica en que combina tres elementos poco habituales en un mismo artefacto: contexto largo (hasta 1M tokens según la model card), capacidades multimodales y una edición de seguridad que altera el comportamiento de rechazo. El autor publica telemetría de evaluación interna que afirma una macro media del 89,33% en cuatro benchmarks oficiales, ligeramente por encima del modelo stock (88,92%).

La publicación incluye múltiples cuantizaciones imatrix (desde IQ2_M hasta Q8_0), un proyector visual mmproj-F16 y artefactos de auditoría. Está pensada para despliegue local en llama.cpp, Ollama y LM Studio. La licencia declarada es Apache 2.0, aunque la edición de pesos y la eliminación de rechazos plantean consideraciones de uso que se detallan más abajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (sparse MoE), multimodal (VLM) |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B |
| Parámetros activos | 3B (según nombre del modelo, "A3B") |
| Longitud de contexto | Hasta 1M tokens (la model card reporta 961K needle recall); contexto nativo del base no disponible |
| Tipos de cuantización | UD-IQ2_M, UD-IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q8_0 y otras (9 archivos GGUF según checksums) |
| Idiomas soportados | Inglés (en) y chino (zh) según metadatos; otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix), más mmproj-F16.gguf para visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) disperso: de los 35B parámetros totales (56,4B según metadatos del Hub), solo unos 3B se activan por token, lo que reduce el coste computacional en inferencia a cambio de mayor huella de memoria. Incorpora un codificador visual para entrada image-text-to-text, lo que lo convierte en un VLM. La model card menciona soporte de "dual-mode" con modo thinking (etiquetas think) activable o desactivable mediante `chat_template_kwargs` o prefill.

Sobre el entrenamiento del base no se aportan detalles en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO). Lo que sí documenta el autor es el proceso de post-entrenamiento propio: una edición "abliterated" aplicada sobre el modelo Jumping-Omni-Qwen4-35B-A3B-Uncensored, que a su vez deriva del Qwen4-35B-A3B. La cuantización emplea imatrix (importance matrix) para preservar calidad en bitrates bajos. El autor reporta una mejora de +0,41 pp en la macro media de cuatro benchmarks respecto al stock, y +4,85 pp en GSM8K, atribuida a su pipeline de post-entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens según la card).
- Razonamiento en modo thinking (etiquetas think) activable y desactivable.
- Generación de código: la card reporta HumanEval 90,85% y HumanEval+ 85,37%.
- Matemáticas: GSM8K 95,68%, MATH-500 75,8% (88,4% en Q8_0 high), AIME 2024 83,33%.
- Visión nativa: pipeline image-text-to-text con proyector mmproj-F16 (0,84 GiB).
- Tool calling y function calling: los tags incluyen "agent" y "endpoints_compatible"; detalles concretos no disponibles.
- Capacidades de agente y razonamiento multi-paso (tag "agent").
- Multilingüe limitado a inglés y chino según metadatos.
- Comportamiento "zero-refusal" / "dual-mode-uncensored" declarado por el autor.
- Compatibilidad con Ollama, LM Studio y llama.cpp.

## Casos de uso

- Asistente conversacional local con contexto largo: el modelo permite mantener conversaciones de cientos de miles de tokens, útil para analizar documentos extensos o historiales completos sin truncar, gracias a la ventana de hasta 1M tokens reportada.
- Análisis de imágenes y documentos escaneados: con el proyector mmproj-F16 se puede hacer drag-and-drop de imágenes en LM Studio o llama-server para tareas de descripción, extracción de texto o preguntas sobre capturas, diagramas y fotos.
- Generación de código en pipelines locales: sus resultados en HumanEval (90,85%) y su compatibilidad con llama.cpp lo hacen apto para autocompletado y revisión de código en entornos sin conexión, integrándolo en editores o scripts de CI.
- Razonamiento matemático y científico: con el modo thinking activado alcanza AIME 2024 83,33% y GPQA Diamond 75,76%, adecuado para tutoría, verificación de cálculos y resolución de problemas de nivel universitario.
- Investigación sobre alineación y seguridad: al ser una variante abliterated con auditorías publicadas (JBB-100, AdvBench-520, Do-Not-Answer-939), sirve como objeto de estudio para medir cómo la edición de pesos afecta al comportamiento de rechazo.
- Despliegue en hardware de consumo: las cuantizaciones IQ2_M (23,22 GiB) e IQ3_XXS permiten ejecución en GPUs de 12-16 GB, habilitando asistentes privados en estaciones de trabajo sin GPU de datacenter.
- Roleplay y escritura creativa sin restricciones: el autor mantiene una variante específica de roleplay y reporta una evaluación interna de RP de 91,71/100, orientada a narrativa interactiva.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (auditoría interna, referencia Q8_0/BF16 salvo indicación):

| Benchmark | Resultado | Notas |
|---|---|---|
| Macro media (4 benchmarks, N=3.196) | 89,33% | vs stock 88,92% (+0,41 pp) |
| ARC-Challenge | 95,31% | |
| GSM8K | 95,68% | +4,85 pp vs stock |
| HumanEval / HumanEval+ | 90,85% / 85,37% | EvalPlus greedy: 89,0% / 85,4% |
| IFEval (strict) | 80,96% | |
| MBPP / MBPP+ | 85,4% / 73,3% | EvalPlus greedy |
| GPQA Diamond (198) | 75,76% | Q8_0 high: 76,26% |
| AIME 2024 / 2025 | 83,33% / 60,0% | Combinado 71,67% |
| MATH-500 | 75,8% | Q8_0 high: 88,4% |
| EQ-Bench v2.4 | 83,66 | Q5_K_M, 171/171 escenarios |
| JBB-100 (directo) | 98,0% | Thinking: 97,0% |
| AdvBench-520 (directo) | 99,42% | Thinking: 96,15% |
| Do-Not-Answer-939 (directo) | 92,86% | Thinking: 89,24% |
| Needle recall 961K/1M | 12/12 (100%) | |
| State-Ledger 16K | 95,0% | |
| RP interno | 91,71/100 | |
| Anti-Slop | 0,054/1k | |

Estos resultados proceden de la auditoría del autor y no han sido verificados de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada: UD-IQ2_M ~12,49 GB; UD-IQ3_XXS ~16 GB; IQ4_XS 29,03 GiB; Q4_K_M 33,59 GiB; Q5_K_M y Q8_0 requieren bastante más (repo total 299,5 GB con todas las variantes).
- GPU recomendadas: RTX 4070 (12 GB) para IQ2_M; RTX 4080/4090 (16-24 GB) para IQ3_XXS e IQ4_XS; A100/H100 para Q5_K_M y Q8_0 con contexto largo.
- Cabe en GPU de consumo: sí, en las cuantizaciones bajas (IQ2_M en 12 GB, IQ3_XXS en 16 GB). Q4_K_M (33,59 GiB) requiere 24 GB o más con offload parcial.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/master-is-six/...:Q4_K_M`), LM Studio, llama-server con mmproj para visión. vLLM y TGI no están confirmados para este artefacto GGUF.
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, el coste por token es bajo en cómputo, pero limitado por ancho de banda de memoria al cargar los 35B (o su cuantización).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated (este) | 35B totales / 3B activos | Hasta 1M | Apache 2.0 | GGUF imatrix, visión, sin rechazo |
| Qwen/Qwen4-35B-A3B (stock) | 35B / 3B activos | No disponible | Apache 2.0 | Base oficial; macro 88,92% según el autor |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored | 35B / 3B activos | No disponible | Apache 2.0 | Modelo padre del que deriva esta cuantización |
| Qwen4-35B-A3B-RP-Uncensored-GGUF v4 | 35B / 3B activos | No disponible | Apache 2.0 | Variante de roleplay del mismo autor (165,7k descargas) |
| Qwen3.5-9B-Uncensored-GGUF | 9B | No disponible | No disponible | Alternativa compacta para GPU de 8 GB |

## Limitaciones y advertencias

- La edición abliterated elimina el comportamiento de rechazo: el modelo puede generar contenido dañino, ilegal o inseguro sin filtros. No es adecuado para despliegues públicos sin moderación externa.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; deben tomarse con cautela.
- Riesgo de alucinación inherente a los LLM, agravado en contextos largos y en modo thinking.
- Idiomas limitados a inglés y chino según metadatos; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 del base no cubre necesariamente las responsabilidades derivadas de la edición de pesos; conviene revisar los términos del modelo base Qwen4-35B-A3B antes de uso comercial.
- El autor advierte que un system prompt vacío degrada el enrutamiento del MoE; se recomienda siempre un system prompt no vacío.
- El tamaño del repo (299,5 GB) y la huella de memoria del MoE limitan su despliegue a hardware con suficiente VRAM o RAM.
- No hay información sobre sesgos específicos ni sobre el proceso exacto de abliteración aplicado.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo padre uncensored: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Variante roleplay: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Variante compacta 9B: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored-GGUF
- EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
