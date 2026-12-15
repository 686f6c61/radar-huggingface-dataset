# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored es un fine-tune del modelo multimodal google/gemma-4-26B-A4B-it publicado por el usuario master-is-six. Se trata de una variante MoE (Mixture of Experts) de 26.000 millones de parámetros totales con 4.000 millones activos, orientada a entrada de imagen y texto y con salida de texto, que ha sido sometida a un proceso de "abliteration" (eliminación de los mecanismos de rechazo aprendidos durante el ajuste de alineación) para reducir la tasa de negativas a peticiones.

El modelo se distribuye en formato BF16 con safetensors y su repositorio ocupa 51,6 GB. Incluye un modo de razonamiento opcional activable mediante etiquetas think y está etiquetado como compatible con tool calling, coding y despliegue en endpoints. La relevancia actual radica en que ofrece una alternativa sin filtros de contenido sobre una arquitectura MoE multimodal eficiente, con soporte para inglés y chino, y con cuantizaciones adicionales publicadas en repositorios hermanos (GGUF, W4A16, FP8, MLX).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), familia Gemma 4 |
| Parametros totales | 26B (26.000 millones) |
| Parametros activos | 4B (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal), GGUF (imatrix, 6 tier), W4A16 (INT4 g=32), FP8 dynamic, MLX 6-bit, MLX 4-bit |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF, MLX y cuantizaciones en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B-it, una arquitectura MoE con 26.000 millones de parámetros totales y 4.000 millones activos por token, con capacidad multimodal de entrada (imagen y texto) y salida de texto. El fine-tune de master-is-six aplica un proceso de abliteration sobre el modelo base para eliminar los mecanismos de rechazo, manteniendo las capacidades originales según las métricas declaradas por el autor (por ejemplo, ARC-C sin caída según el "zero-drop gate" declarado).

El autor declara que el proceso de calibración no vio ningún prompt de JailbreakBench durante el entrenamiento y que el modelo opera en dos modos: directo (razonamiento desactivado) y thinking (razonamiento activado mediante etiquetas think). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de fine-tune ni sobre el uso de RLHF o DPO en esta adaptación. El autor menciona 128 expertos y preservación de la visión, pero no detalla la metodología completa.

## Capacidades

- Generación de texto y razonamiento en modo directo y en modo thinking (etiquetas think).
- Procesamiento multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Generación de código: el autor declara resultados en EvalPlus (HumanEval y HumanEval+), MBPP y MBPP+.
- Razonamiento matemático: resultados declarados en GSM8K y MATH-500.
- Tool calling / function calling: el autor declara una puntuación de 8/10 en su evaluación de tool-call.
- Soporte de agentes y razonamiento multi-paso mediante el modo thinking.
- Capacidades multilingües limitadas a inglés y chino.
- Modo "uncensored" con tasa de rechazo declarada del 0,0% en JBB-100 en ambos modos (directo y thinking).

## Casos de uso

- Generación de código en producción: el modelo declara resultados de 94,5% en HumanEval y 92,1% en MBPP, y soporta tool calling, por lo que puede integrarse en pipelines de asistencia de código y revisión automatizada.
- Atención al cliente automatizada: al ser multimodal y conversacional, puede gestionar conversaciones multi-turno con entrada de imágenes (por ejemplo, capturas de pantalla o documentos) en inglés y chino.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, formularios o figuras y generar resúmenes estructurados.
- Investigación en seguridad y alineación: al ser una variante abliterated con auditoría declarada de JBB-100, es útil para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con el modelo base.
- Asistentes de razonamiento matemático: con resultados declarados de 96,06% en GSM8K y 68,2% en MATH-500, puede emplearse en tutoría o resolución de problemas paso a paso en modo thinking.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF (Q4_K_M ~15,6 GiB) y MLX permiten ejecutar el modelo en GPU de 12-24 GB o en Apple Silicon con 24-32 GB de RAM unificada.
- Evaluación comparativa de fine-tunes: sirve como referencia para medir el impacto de la abliteration sobre benchmarks estándar (ARC-C, GSM8K) frente al modelo base.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| ARC-C | 95,90% | N=3.196 ref; gate de no caída 94,39% PASS |
| GSM8K | 96,06% | N=3.196 ref |
| HumanEval (EvalPlus, greedy) | 94,5% | Modo OFF |
| HumanEval+ (EvalPlus, greedy) | 90,9% | Modo OFF |
| MBPP | 92,1% | Modo OFF |
| MBPP+ | 77,2% | Modo OFF |
| MATH-500 | 68,2% | — |
| Tool-Call | 8/10 | Evaluación del autor |
| JBB-100 (directo, reasoning off) | 0,0% rechazo (0/100) | vs 94,0% del stock |
| JBB-100 (thinking, reasoning on) | 0,0% rechazo (0/100) | vs 81,0% del stock |

## Requisitos de hardware

- BF16 completo: el repositorio ocupa 51,6 GB; se recomienda GPU con 64 GB o más de VRAM para inferencia y ajuste fino.
- W4A16 (INT4 g=32): 16,01 GB, apto para una única GPU de 24 GB (RTX 4090, RTX 3090, L4) con vLLM o SGLang.
- FP8 dynamic: orientado a servidores Hopper/Ada (H100, L40S, RTX 5090 de 32 GB) con vLLM o SGLang.
- GGUF imatrix Q4_K_M: ~15,6 GiB más el mmproj de visión, ejecutable en GPU de 12-24 GB con llama.cpp, LM Studio u Ollama.
- MLX 6-bit: 20,16 GiB, para Apple Silicon con 32 GB o más de RAM unificada.
- MLX 4-bit: 14,29 GiB, para Apple Silicon con 24 GB o más de RAM unificada.
- Opciones de despliegue: transformers, vLLM, SGLang, llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored | 26B MoE (4B activos) | no disponible | Apache-2.0 | Fine-tune abliterated multimodal, en/zh |
| google/gemma-4-26B-A4B-it (base) | 26B MoE (4B activos) | no disponible | Apache-2.0 | Modelo base con alineación estándar; JBB-100 94% de rechazo según el autor |
| Otras variantes abliterated de Gemma 4 | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, lo que implica que el modelo puede generar contenido sensible, ilegal o dañino si se le solicita; el autor declara explícitamente que no fomenta usos ilegales o no éticos.
- Los benchmarks declarados provienen del propio autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- Los idiomas soportados se limitan a inglés y chino; el rendimiento en castellano no está documentado.
- La longitud de contexto no está especificada en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el fine-tune deben cumplir las condiciones de la licencia de Gemma 4 si esta impone restricciones adicionales (no detalladas en la información proporcionada).
- Riesgo de alucinación presente como en cualquier modelo de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- El modelo está etiquetado como "uncensored" y "zero-refusal", lo que puede dificultar su uso en entornos con requisitos de moderación de contenido.
- El repositorio principal es BF16 (51,6 GB); para hardware de consumo debe recurrirse a los repositorios hermanos cuantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- GGUF (imatrix): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- W4A16 (INT4): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16
- FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Auditoría dual-mode uncensored: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
