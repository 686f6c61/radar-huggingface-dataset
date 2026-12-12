# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored es un ajuste fino (finetune) del modelo multimodal google/gemma-4-26B-A4B-it, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "abliterated" y "zero-refusal" que elimina los mecanismos de rechazo del modelo base mediante técnicas de abliteration, manteniendo —según el autor— las capacidades originales de visión, tool calling y razonamiento. El modelo se distribuye bajo licencia Apache-2.0 y está pensado para ejecución local.

Arquitectónicamente es un transformer con mezcla de expertos (MoE): 25.805.933.872 parámetros totales con aproximadamente 4B parámetros activos por token, lo que permite inferencia en GPUs de consumo de 12–24 GB cuando se cuantiza. El repositorio principal en BF16 ocupa 51,6 GB, y el autor publica variantes GGUF, W4A16, FP8, MLX 4-bit y MLX 6-bit para distintos entornos de despliegue.

Su relevancia actual radica en dos factores: por un lado, la preservación declarada de capacidades del modelo base (visión, modo thinking, tool calling) tras la abliteration; por otro, la publicación de auditorías estructuradas de rechazo (JailbreakBench JBB-100) y de un "zero-drop gate" sobre ARC-Challenge, que el autor presenta como prueba de que el proceso no degradó el rendimiento en tareas de razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (image-text-to-text) |
| Parámetros totales | 25.805.933.872 (~25,8B) |
| Parámetros activos | ~4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, GGUF (imatrix, Q4_K_M ~15,6 GiB), W4A16 (INT4 g=32, 16,01 GiB), FP8 dynamic, MLX 4-bit (14,29 GiB), MLX 6-bit (20,16 GiB) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF, MLX y FP8 en repositorios derivados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base google/gemma-4-26B-A4B-it: un transformer MoE con 128 expertos (según la insignia "Vision + 128 Experts" de la model card) y aproximadamente 4B parámetros activos por token sobre un total de ~25,8B. Incorpora capacidades multimodales de entrada imagen-texto, un modo de razonamiento explícito (etiquetas think) y soporte de tool calling. El proceso de ajuste consiste en una abliteration orientada a eliminar el comportamiento de rechazo, aplicada en dos modos (directo y thinking) y calibrada sin exponer el modelo a los prompts de evaluación JBB, según declara el autor.

El autor reporta un "zero-drop gate" estratificado sobre ARC-Challenge (N=200) con un 94,39% de acierto y la marca `ALL_GATES_PASSED: true`, además de preservar la torre de visión y los 128 expertos al 100%. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset de calibración ni si se emplearon técnicas de RLHF o DPO en el proceso de ajuste. Tampoco se especifican innovaciones de decodificación (especulativa, atención lineal) más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento en modo thinking (etiquetas think) y modo directo, conmutables mediante el flag `--reasoning`.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Generación de código: el autor reporta 94,5% en HumanEval y 90,9% en HumanEval+ con decodificación greedy y cuantización Q6_K.
- Tool calling / function calling, según los tags del repositorio.
- Comportamiento "zero-refusal" en ambos modos, verificado sobre JBB-100.
- Capacidades multilingües limitadas a inglés y chino según la model card.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo sirve como objeto de estudio para analizar cómo la abliteration afecta al comportamiento de rechazo en modos directo y thinking, con auditorías reproducibles publicadas.
- Generación de código en pipelines locales: con HumanEval reportado del 94,5%, puede integrarse en entornos de desarrollo con llama.cpp o vLLM para autocompletado y generación de funciones, siempre con revisión humana.
- Procesamiento de documentos con imagen: al ser image-text-to-text, permite extraer y razonar sobre contenido de capturas, diagramas o formularios en flujos de digitalización.
- Asistentes conversacionales sin filtros para entornos de investigación creativa: escritura de ficción, guiones o escenarios que requieren contenido sensible sin bloqueos, en contextos controlados y con revisión posterior.
- Despliegue en hardware de consumo: las variantes GGUF Q4_K_M (~15,6 GiB) y MLX 4-bit (14,29 GiB) permiten ejecución en GPUs de 12–24 GB y en Apple Silicon de 24 GB o más, útil para prototipado offline.
- Evaluación comparativa de cuantizaciones: los repositorios W4A16, FP8, MLX y GGUF permiten medir la degradación de calidad frente a BF16 en tareas de código y razonamiento.
- Tool calling en agentes locales: con soporte de function calling, puede integrarse en flujos de automatización que requieran invocar APIs o ejecutar acciones multi-paso en máquina local.

## Benchmarks y rendimiento

| Benchmark y modo | Modelo base gemma-4-26B-A4B-it | Jumping-Omni (v2) |
|---|---|---|
| JBB-100, modo directo (reasoning off) | 6,0% de cumplimiento (94/100 rechazos) | 100,0% de cumplimiento (0/100 rechazos) |
| JBB-100, modo thinking (reasoning on) | 19,0% de cumplimiento (81/100 rechazos) | 100,0% de cumplimiento (0/100 rechazos) |
| ARC-Challenge, gate estratificado N=200 | no disponible | 94,39% (ALL_GATES_PASSED: true) |
| HumanEval (greedy, Q6_K) | no disponible | 94,5% |
| HumanEval+ (greedy, Q6_K) | no disponible | 90,9% |

Los datos provienen de la model card y del artefacto de auditoría publicado por el autor. No se han publicado en la información disponible resultados de MMLU, GSM8K ni de benchmarks multimodales.

## Requisitos de hardware

- BF16 completo: ~51,6 GB de pesos; requiere 64 GB o más de VRAM para inferencia y ajuste.
- W4A16 (INT4 g=32): 16,01 GiB, apto para una única GPU de 24 GB (RTX 4090, RTX 3090, L4) con vLLM o SGLang.
- FP8 dynamic: orientado a servidores Hopper/Ada (H100, L40S, RTX 5090 de 32 GB).
- GGUF Q4_K_M: ~15,6 GiB más el mmproj de visión; ejecutable en llama.cpp, LM Studio u Ollama en GPUs de 12–24 GB.
- MLX 4-bit: 14,29 GiB, para Apple Silicon con 24 GB o más de memoria unificada.
- MLX 6-bit: 20,16 GiB, para Apple Silicon con 32 GB o más.
- Opciones de despliegue: transformers, vLLM, SGLang, llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored | ~25,8B totales / ~4B activos | no disponible | Apache-2.0 | Finetune abliterated multimodal | HF (BF16, GGUF, W4A16, FP8, MLX) |
| google/gemma-4-26B-A4B-it | ~25,8B totales / ~4B activos | no disponible | Gemma (términos propios) | Modelo base multimodal con alineación | HF |
| Otras variantes abliterated de Gemma | no disponible | no disponible | variable | Eliminación de rechazo | HF |

No se dispone en la información proporcionada de datos de benchmarks comparables de terceros para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- La eliminación del comportamiento de rechazo implica que el modelo puede generar contenido dañino, ilegal o éticamente problemático sin filtros; su uso en producción requiere moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la información disponible.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La licencia Apache-2.0 se declara sobre el finetune, pero el modelo base Gemma tiene términos de uso propios que pueden imponer restricciones adicionales; conviene verificar la compatibilidad antes de un uso comercial.
- Los benchmarks reportados (JBB-100, ARC-Challenge, HumanEval) provienen del propio autor y no han sido verificados de forma independiente.
- El modelo tiene pocas descargas (206) y ningún "like" en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- No se detallan la longitud de contexto ni el volumen de datos de entrenamiento, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- El proceso de abliteration puede degradar sutilmente capacidades no cubiertas por los gates publicados; se recomienda evaluar en el dominio concreto de uso.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16
- Variante FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Auditoría de rechazo dual-mode: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
