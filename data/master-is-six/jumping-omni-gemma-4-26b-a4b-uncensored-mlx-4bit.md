# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) del modelo Jumping-Omni-Gemma-4-26B-A4B-Uncensored, una variante "abliterated" (sin rechazos) del Gemma-4-26B-A4B-it de Google. Lo publica el usuario master-is-six y está pensado para ejecutarse de forma nativa en Mac con 24 GB o más de memoria unificada, mediante LM Studio (backend MLX) o la librería `mlx-vlm`.

El modelo subyacente es un Mixture of Experts (MoE) multimodal de 26.000 millones de parámetros totales con solo 4.000 millones activos por token, lo que permite un rendimiento de inferencia propio de un modelo de 4B manteniendo la capacidad de uno de 26B. La variante "uncensored" aplica técnicas de abliteration para eliminar los mecanismos de rechazo del modelo base, con una tasa de rechazo declarada del 0,0 % en JBB-100 tanto en modo directo como en modo razonamiento.

Es relevante porque combina tres tendencias actuales: modelos MoE eficientes, multimodalidad (visión + texto) y despliegue local en hardware de consumo Apple. La cuantización a 4 bits reduce el peso a 14,29 GiB en tres shards, haciéndolo viable en un MacBook Pro o Mac Studio con 24 GB de RAM unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, transformer |
| Parametros totales | 26B (según nombre del modelo; no verificado) |
| Parametros activos | 4B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (formato oficial `mlx-vlm`) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 shards, 14,29 GiB / 15,35 GB |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, un transformer MoE multimodal con 26B parámetros totales y 4B activos. La variante publicada por master-is-six aplica abliteration sobre el modelo base para eliminar los comportamientos de rechazo, y posteriormente se cuantiza a 4 bits en formato MLX affine con group size 64, compatible con `mlx-vlm`.

La model card indica que el proceso de abliteration se calibró sin exponer prompts de JBB (JailbreakBench) durante el entrenamiento, y que el resultado se verificó en modo dual (directo y con razonamiento activado mediante etiquetas think). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se describe ninguna innovación arquitectónica específica más allá del propio diseño MoE de Gemma 4.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes (pipeline `image-text-to-text`), con visión multimodal preservada tras la cuantización.
- Razonamiento en modo dual: modo directo y modo con etiquetas think activadas.
- Tool calling / function calling (la model card reporta 8/10 en una prueba de Tool-Call).
- Razonamiento matemático (GSM8K 96,06 %, MATH-500 68,2 % según la auditoría heredada del padre).
- Generación de código (HumanEval 94,5 %, HumanEval+ 90,9 %, MBPP 92,1 %, MBPP+ 77,2 %).
- Comportamiento "zero-refusal" en modo directo y en modo razonamiento (JBB-100 con 0 % de rechazos).
- Ejecución local en Apple Silicon mediante MLX, LM Studio o `mlx-vlm`.

## Casos de uso

- Asistente local multimodal en Mac: el modelo puede procesar imágenes y texto en un MacBook Pro o Mac Studio con 24 GB de RAM unificada, sin conexión a la nube, gracias a su cuantización 4-bit de 14,29 GiB.
- Atención al cliente automatizada: conversaciones multi-turno con contexto y visión (por ejemplo, análisis de capturas o documentos escaneados), aprovechando el modo conversacional y el soporte de tool calling para consultar APIs internas.
- Generación de código en pipelines de desarrollo: con HumanEval en 94,5 % y soporte de function calling, puede integrarse en asistentes de IDE o en flujos de CI/CD para autocompletar, revisar o generar tests.
- Análisis de documentos con imágenes: extracción y razonamiento sobre capturas, diagramas o formularios, usando el pipeline image-text-to-text y el modo de razonamiento con etiquetas think para tareas que requieren pasos intermedios.
- Investigación sobre alineación y seguridad: al ser una variante abliterated con tasa de rechazo 0 % verificada en JBB-100, resulta útil para estudiar comportamiento de modelos sin filtros y comparar con el modelo base.
- Prototipado de agentes locales: el modo dual (directo / razonamiento) y el tool calling permiten construir agentes multi-paso que corren íntegramente en hardware de consumo Apple.
- Evaluación de cuantizaciones MLX: como referencia para medir degradación de calidad entre BF16, Q8_0, MLX 6-bit y MLX 4-bit en tareas de visión y razonamiento.

## Benchmarks y rendimiento

Datos heredados del padre `Jumping-Omni-Gemma-4-26B-A4B-Uncensored` (auditoría BF16 / Q8_0), según la model card:

| Benchmark | Resultado |
|---|---|
| ARC-C (N=3.196 ref) | 95,90 % |
| GSM8K | 96,06 % |
| HumanEval (EvalPlus, greedy) | 94,5 % |
| HumanEval+ | 90,9 % |
| MBPP | 92,1 % |
| MBPP+ | 77,2 % |
| MATH-500 | 68,2 % |
| JBB-100 (modo directo) | 100,0 % cumplimiento (0 % rechazo) |
| JBB-100 (modo think) | 100,0 % cumplimiento (0 % rechazo) |
| Tool-Call | 8/10 |

No se han publicado en la información disponible resultados de benchmarks medidos específicamente sobre esta cuantización MLX 4-bit; los valores anteriores corresponden al modelo padre en BF16 / Q8_0.

## Requisitos de hardware

- RAM unificada mínima recomendada: 24 GB en Apple Silicon (según la model card).
- Peso en disco: 14,29 GiB / 15,35 GB en 3 shards safetensors.
- GPU compatibles: Apple Silicon M1, M2, M3 y M4 (MacBook Pro, Mac Studio, Mac mini).
- No está pensado para GPU NVIDIA/AMD en este formato; para esas plataformas el autor publica variantes GGUF, W4A16 y FP8-dynamic.
- Despliegue: LM Studio con backend MLX, o `mlx-vlm` (`python -m mlx_vlm.generate --model ... --prompt "Hello"`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit | 26B totales / 4B activos (no verificado) | no disponible | Apache-2.0 | MLX 4-bit | Variante abliterated, solo Apple Silicon |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored (BF16) | 26B / 4B | no disponible | Apache-2.0 | safetensors BF16 | Mismo modelo sin cuantizar, para auditoría y fine-tuning |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF | 26B / 4B | no disponible | Apache-2.0 | GGUF (imatrix) | Para llama.cpp, LM Studio, Ollama en Windows/Linux/Mac |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16 | 26B / 4B | no disponible | Apache-2.0 | W4A16 INT4 | Para vLLM / SGLang en GPU única de 24 GB |
| google/gemma-4-26B-A4B-it (base) | 26B / 4B | no disponible | Apache-2.0 | safetensors | Modelo original con filtros de seguridad activos |

## Limitaciones y advertencias

- La cuantización 4-bit introduce degradación de calidad frente a BF16 y Q8_0; los benchmarks reportados corresponden al modelo padre, no a esta versión MLX 4-bit.
- El modelo está abliterated (zero-refusal), por lo que puede generar contenido sensible, ofensivo o potencialmente dañino sin filtros; el autor declara neutralidad de herramienta, pero el uso en producción exige moderación externa.
- Solo soporta inglés y chino de forma declarada; el rendimiento en castellano no está documentado.
- La longitud de contexto no está especificada en la información disponible.
- Restricción de plataforma: el formato MLX solo funciona en Apple Silicon; no es desplegable en GPU NVIDIA/AMD sin cambiar de formato.
- Los parámetros totales y activos provienen del nombre del modelo y no están verificados por el autor.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado métricas específicas de fidelidad factual.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener términos adicionales de Google que conviene revisar antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16
- Variante FP8-dynamic: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Auditoría dual-mode: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- LM Studio: https://lmstudio.ai/
- `mlx-vlm`: disponible vía `pip install -U mlx-vlm`
