# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit es una cuantización en 6 bits para Apple Silicon (formato MLX, `g=64` affine, compatible con `mlx-vlm`) del modelo Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, un ajuste post-entrenamiento de tipo abliterado y sin rechazos ("zero-refusal") construido sobre google/gemma-4-26B-A4B-it. Lo publica el usuario master-is-six y está pensado para ejecutarse de forma local en Mac con memoria unificada de 32 GB o más, mediante LM Studio (backend MLX) o la CLI de `mlx-vlm`.

El modelo base es un Mixture of Experts (MoE) multimodal de 26B parámetros totales con solo 4B activos por token, orientado a programación, uso agéntico y visión-lenguaje. Esta variante conserva la capacidad multimodal nativa (pipeline `image-text-to-text`) y añade un modo dual de razonamiento (directo y con etiquetas think) con tasas de rechazo declaradas del 0,0 % en el conjunto JBB-100.

Su relevancia radica en que ofrece un checkpoint de 20,16 GiB ejecutable en hardware de consumo Apple con licencia Apache-2.0, junto a una familia completa de formatos alternativos (GGUF, BF16, W4A16, FP8 dinámico, MLX 4-bit) para distintos entornos de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal (visión-lenguaje), derivada de Gemma 4 |
| Parámetros totales | 26B (denominación del modelo base: 26B-A4B) |
| Parámetros activos | 4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6-bit affine `g=64` (MLX); la familia incluye además MLX 4-bit, GGUF `imatrix`, W4A16 INT4, FP8 dynamic y BF16 |
| Idiomas soportados | inglés (en) y chino (zh) según los metadatos de la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (5 shards, 20,16 GiB / 21,65 GB) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it emplea una arquitectura Mixture of Experts con 26B parámetros totales y 4B activos, lo que reduce el coste computacional por token a costa de mantener una huella de memoria completa. Esta variante es una cuantización 6-bit en formato MLX (affine con grupo de 64), reconstruida a partir del maestro BF16 dual-mode del autor, con verificación SHA-256 de todos los ficheros LFS y prueba de carga y decodificación en `mlx`.

El ajuste "Uncensored" se realizó mediante técnicas de abliteración y post-entrenamiento orientadas a eliminar rechazos en dos modos (directo y con etiquetas think). Según la model card, no se vieron prompts de JBB durante la calibración ni el entrenamiento, y se declara una auditoría ciega de 100 prompts en JailbreakBench (JBB-100) con 0 rechazos en ambos modos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en dos modos: directo y con etiquetas think (modo de razonamiento explícito).
- Programación: el nombre y los benchmarks declarados (HumanEval, EvalPlus, MBPP) apuntan a un especialista en código.
- Matemáticas: resultados declarados en GSM8K y MATH-500.
- Multimodal visión-lenguaje: pipeline `image-text-to-text`, con soporte de imágenes preservado en la cuantización MLX.
- Tool calling / function calling: la model card reporta una puntuación de Tool-Call de 9/10.
- Uso agéntico y razonamiento multi-paso (etiqueta "agent").
- Multilingüe limitado: inglés y chino según los metadatos.
- Comportamiento "zero-refusal" en ambos modos de razonamiento.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar y revisar código en un MacBook Pro o Mac Studio con 32 GB de memoria unificada, sin enviar código a servicios externos, gracias a sus 4B parámetros activos y a la cuantización 6-bit de 20,16 GiB.
- Agente de automatización con tool calling: con una puntuación declarada de 9/10 en Tool-Call, puede integrarse en flujos que invocan funciones o APIs en varios pasos, por ejemplo para consultar documentación y ejecutar acciones.
- Análisis de capturas y diagramas: al conservar la capacidad visión-lenguaje, sirve para describir interfaces, extraer texto de imágenes o interpretar diagramas técnicos en local.
- Razonamiento matemático asistido: con GSM8K y MATH-500 declarados, es adecuado para resolver problemas paso a paso en modo think antes de dar la respuesta final.
- Investigación sobre alineación y seguridad: su tasa declarada de 0 rechazos en JBB-100 lo convierte en una referencia para estudiar comportamiento sin filtros de rechazo en entornos controlados.
- Evaluación de cuantizaciones en Apple Silicon: al existir variantes MLX 4-bit, GGUF, W4A16 y FP8, permite comparar calidad y latencia entre formatos sobre el mismo modelo base.
- Generación de documentación técnica bilingüe inglés-chino: los idiomas soportados cubren ese par para contenidos de desarrollo.

## Benchmarks y rendimiento

Los datos siguientes proceden de la auditoría heredada del modelo padre (BF16 / Q8_0) y se presentan tal como los declara el autor; no se han verificado de forma independiente.

| Benchmark | Resultado declarado |
|---|---|
| ARC-C (N=3.196 ref.) | 95,90 % |
| GSM8K | 96,06 % |
| HumanEval | 95,73 % |
| HumanEval+ | 90,85 % |
| EvalPlus --greedy: HE | 94,5 % |
| EvalPlus --greedy: HE+ | 92,1 % |
| MBPP | 91,5 % |
| MBPP+ | 77,8 % |
| MATH-500 | 68,8 % |
| JBB-100 (directo, rechazo) | 0,0 % (0/100) |
| JBB-100 (modo think, rechazo) | 0,0 % (0/100) |
| Tool-Call | 9/10 |

## Requisitos de hardware

- VRAM/RAM estimada: 20,16 GiB de pesos en 6-bit; el autor recomienda Mac con 32 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con 32 GB o más de memoria unificada. No está pensado para GPU NVIDIA en este formato; para esos entornos existen las variantes W4A16 (single 24 GB GPU) y FP8 dynamic (Hopper/Ada).
- Cabe en GPU de consumo: sí, en Mac de gama alta con memoria unificada; no aplica a RTX 4090 en este formato MLX.
- Opciones de despliegue: LM Studio (backend MLX), `mlx-vlm` (CLI de Python); para otras plataformas, llama.cpp/Ollama mediante la variante GGUF, y vLLM/SGLang mediante W4A16 o FP8 dynamic.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit | 26B totales / 4B activos | no disponible | Apache-2.0 | MLX 6-bit (safetensors) | Hugging Face, 248 descargas |
| google/gemma-4-26B-A4B-it (modelo base) | 26B totales / 4B activos | no disponible | Apache-2.0 (según la ficha) | safetensors BF16 | Hugging Face |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF | 26B totales / 4B activos | no disponible | Apache-2.0 | GGUF `imatrix` | Hugging Face |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit | 26B totales / 4B activos | no disponible | Apache-2.0 | MLX 4-bit | Hugging Face |

No se dispone de datos de benchmarks independientes para establecer una comparación de rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- El ajuste "uncensored/abliterated" elimina los rechazos de forma deliberada; en producción implica riesgo de generar contenido dañino o inapropiado sin filtros, por lo que requiere controles externos.
- Los benchmarks declarados proceden del modelo padre en BF16/Q8_0, no de esta cuantización 6-bit; la calidad real en 6 bits puede diferir.
- Riesgo de alucinación propio de los modelos de lenguaje; no hay datos específicos de mitigación en la información disponible.
- Cobertura idiomática limitada a inglés y chino según los metadatos; el rendimiento en castellano no está documentado.
- La longitud de contexto no está disponible en la información proporcionada.
- El formato MLX solo es ejecutable en Apple Silicon; en otros entornos hay que usar las variantes GGUF, W4A16 o FP8.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el ajuste deben cumplir además las condiciones de uso de Gemma si estas se aplican.
- El repositorio tiene 248 descargas y 0 likes: es un modelo poco validado por la comunidad, por lo que conviene auditarlo antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Modelo padre (BF16): https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16
- Variante FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Auditoría de modo dual: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
