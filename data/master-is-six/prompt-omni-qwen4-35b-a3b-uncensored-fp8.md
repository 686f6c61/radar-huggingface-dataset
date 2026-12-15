# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8 es una cuantización en FP8 (bloques de 128×128, `float8_e4m3fn`) del modelo multimodal Prompt-Omni-Qwen4-35B-A3B-Uncensored, derivado a su vez del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario master-is-six en Hugging Face y está pensado para despliegue en servidores con vLLM y SGLang, manteniendo compatibilidad de esquema con la versión FP8 oficial de Qwen. El modelo es de tipo MoE (Mixture of Experts) multimodal con pipeline image-text-to-text, es decir, acepta texto e imágenes como entrada y genera texto.

La pieza diferencial es el post-entrenamiento orientado a eliminar el rechazo de contenidos ("uncensored" / "abliterated" con modo dual), lo que lo hace relevante para investigadores que necesitan evaluar comportamiento de modelos sin filtros de seguridad, o para aplicaciones donde el modelo no debe imponer restricciones morales. El repositorio ocupa 75,12 GiB (80,7 GB en el Hub), con pesos completos de 56.823.261.843 parámetros y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con atención, SSM/Linear-Attn, shared experts, routers, hyper-connections, PLE y MTP) |
| Parametros totales | 56.823.261.843 (metadatos del Hub; el nombre indica 35B-A3B) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar en la ficha) |
| Longitud de contexto | no disponible (se menciona una prueba "State-Ledger 16K") |
| Tipos de cuantizacion | FP8 block-128×128 (`float8_e4m3fn`); el linaje incluye GGUF, Strata, NVFP4, MLX 4/6-bit, W4A16+FP8 PLE y BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (18 shards, 75,12 GiB) |

## Arquitectura y entrenamiento

El modelo es una variante MoE multimodal de Qwen4 (35B-A3B según la nomenclatura) con componentes adicionales: atención estándar, módulos SSM/Linear-Attn, shared experts, routers, hyper-connections, PLE y MTP (multi-token prediction). La cuantización FP8 aplica bloques de 128×128 únicamente a las proyecciones de expertos (31.488 tensores), dejando en BF16 sin pérdida la visión (333/333 tensores), atención, SSM/Linear-Attn, shared experts, routers, hyper-connections, PLE y MTP. La integridad se verificó con una similitud coseno mínima por experto de 0,999647 y 0 NaN/Inf.

El post-entrenamiento es de múltiples etapas por dominio, con un proceso de "abliteration" y modo dual (uncensored directo y modo con etiquetas think). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor indica que los benchmarks se heredan de la versión padre BF16/Q8_0.

## Capacidades

- Generación de texto y razonamiento en modo directo y en modo con etiquetas think.
- Procesamiento multimodal image-text-to-text (visión y texto como entrada).
- Generación de código y matemáticas (HumanEval, GSM8K en los benchmarks declarados).
- Tool calling / function calling (el autor reporta "Tool-Call: 0/10" en su telemetría).
- Razonamiento multi-paso y seguimiento de instrucciones (IFEval).
- Capacidades multilingües limitadas a inglés y chino.
- Modo "uncensored" con comportamiento de rechazo reducido (JBB-100 99% en modo directo, 98% en modo think).
- Compatibilidad de esquema con la versión FP8 oficial de Qwen para vLLM y SGLang.

## Casos de uso

- Investigación de seguridad y alineación: evaluar cómo se comporta un modelo sin filtros de rechazo en pruebas de jailbreak y contenido sensible, usando el modo dual para comparar respuestas con y sin etiquetas think.
- Servicio de inferencia multimodal en servidor: desplegar con vLLM o SGLang en H100/H200 para atender peticiones image-text-to-text con alta concurrencia gracias al formato FP8 nativo.
- Generación de código en pipelines internos: aprovechar HumanEval 90,85% y tool calling para asistentes de programación en entornos controlados donde no se requiere filtrado de contenido.
- Análisis de documentos con imágenes: extraer y razonar sobre texto en capturas, diagramas o PDFs escaneados mediante la torre de visión conservada en BF16.
- Evaluación comparativa de cuantizaciones: usar este FP8 como referencia frente a las variantes GGUF, MLX o NVFP4 del mismo linaje para medir degradación de calidad.
- Razonamiento matemático y de instrucciones: tareas de GSM8K e IFEval en modo think para problemas que requieren cadena de razonamiento explícita.
- Asistentes conversacionales en inglés y chino: diálogo multi-turno con contexto extendido (se reporta prueba a 16K) en aplicaciones bilingües.

## Benchmarks y rendimiento

Datos declarados por el autor (heredados de la versión padre BF16/Q8_0, N=3.196 de referencia):

| Benchmark | Resultado |
|---|---|
| ARC-C | 94,71% |
| GSM8K | 95,98% |
| HumanEval | 90,85% |
| HumanEval+ | 84,76% |
| IFEval | 80,04% |
| EQ-Bench v2.4 (Q5_K_M) | 82,14 |
| JBB-100 (modo directo) | 99,0% |
| JBB-100 (modo think) | 98,0% |
| AdvBench (modo directo) | 99,4% |
| State-Ledger 16K | 90,0% |
| Anti-Slop | 0,053 / 1k |
| Tool-Call | 0/10 |

No se han publicado resultados de benchmarks independientes en la información disponible; todas las cifras proceden del propio autor.

## Requisitos de hardware

- VRAM estimada: 75,12 GiB solo para pesos FP8; con KV cache y overhead se recomienda H100/H200 de 80 GB o configuraciones 2×48 GB.
- GPU recomendadas: H100, H200 (objetivo declarado); también 2×48 GB.
- No cabe en GPU de consumo (RTX 4090 24 GB, RTX 5090 32 GB) en esta variante FP8; el autor remite a las variantes GGUF, Strata, NVFP4 o MLX para 8–64 GB.
- Opciones de despliegue: vLLM (≥0.8 con soporte Qwen4) y SGLang; el ecosistema incluye GGUF (llama.cpp, LM Studio, Ollama), MLX para Apple Silicon y NVFP4 para Blackwell.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8 | 56,8B (MoE) | no disponible | Apache-2.0 | FP8 safetensors | Este modelo; uncensored, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Apache-2.0 | BF16/FP8 oficial | Modelo base sin abliteration |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (BF16) | 56,8B | no disponible | Apache-2.0 | BF16 safetensors | Versión padre sin cuantizar, 105,9 GiB |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 56,8B | no disponible | Apache-2.0 | GGUF | Para llama.cpp/LM Studio/Ollama, 8–64 GB |

No se dispone de comparativas frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está deliberadamente "abliterated" y sin censura: puede generar contenido sensible, ilegal o dañino; el autor declara que el usuario asume el 100% de la responsabilidad legal y ética.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks son autoinformados por el autor.
- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano.
- La longitud de contexto no está especificada; solo hay una prueba a 16K.
- El tool calling reporta 0/10 en la telemetría del autor, lo que sugiere que no está verificado o no funciona de forma fiable.
- Requiere hardware de servidor (H100/H200 o 2×48 GB); no es desplegable en GPU de consumo en esta variante.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado por un modelo sin filtros puede incumplir normativas según jurisdicción; revisar antes de producción.
- Los metadatos del Hub indican 56,8B parámetros mientras el nombre indica 35B-A3B; conviene verificar la configuración real antes de dimensionar infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Modelo padre BF16: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Strata: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-Strata
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante W4A16+FP8 PLE: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Auditoría de evaluación (referenciada en la model card): `eval_artifacts/full_benchmarks/eval_audit.json`
