# master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Web-Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) del modelo Web-Qwen4-35B-A3B-Uncensored, un derivado "abliterated" del Qwen/Qwen4-35B-A3B oficial. Lo publica el usuario master-is-six y combina una arquitectura MoE de 35.000 millones de parámetros totales con 3.000 millones activos y capacidad nativa de visión (pipeline image-text-to-text). El modelo está orientado a generación de frontend, diseño web y escenas 3D (Three.js, HTML), además de conversación general.

La relevancia de esta ficha radica en que ofrece una versión ejecutable localmente en Macs con memoria unificada de 36-48 GB o superior, manteniendo el modo dual (respuesta directa y modo razonamiento con etiquetas think) y eliminando los rechazos por defecto del modelo base. La cuantización utiliza un esquema afín oficial de mlx_vlm con group_size=64 y 4,594 bits por peso, con protección de router/gate en 8 bits para el MoE. Los pesos se distribuyen en 7 shards safetensors que suman 29,93 GiB.

El autor reporta métricas heredadas del modelo padre en BF16 (no re-ejecutadas específicamente sobre esta cuantización 4-bit), con una media macro de 89,27% en cuatro benchmarks oficiales y cifras muy altas en auditorías de comportamiento sin censura. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal con visión nativa; base Qwen/Qwen4-35B-A3B |
| Parámetros totales | 35B (según nomenclatura del modelo base) |
| Parámetros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX affine 4-bit (group_size=64, 4,594 bpw) con router/gate MoE en 8 bits |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 7 shards, 29,93 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantización MLX de 4 bits del checkpoint Web-Qwen4-35B-A3B-Uncensored (versión v6), que a su vez deriva del Qwen/Qwen4-35B-A3B oficial. La arquitectura subyacente es un transformer MoE con 35B parámetros totales y 3B activos, con capacidad multimodal (image-text-to-text) y visión nativa. El proceso de "uncensoring" se describe como abliterated y dual-mode-uncensored, con post-entrenamiento específico para eliminar el comportamiento de rechazo por defecto tanto en modo directo como en modo razonamiento.

La cuantización emplea el esquema affine 4-bit oficial de mlx_vlm con group_size=64 y 4,594 bits por peso, manteniendo el router y las puertas del MoE en 8 bits para preservar la calidad de enrutamiento. El autor indica que la integridad de los shards se verificó contra model.safetensors.index.json y SHA256SUMS.txt. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO del modelo base o del proceso de abliteration.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento en modo dual: respuesta directa o modo razonamiento con etiquetas think.
- Capacidad multimodal de visión nativa (image-text-to-text): interpretación de imágenes junto con texto.
- Generación de código frontend: HTML, diseño web, escenas 3D con Three.js.
- Tool calling / function calling (el autor reporta Tool-Call 0/10 en su auditoría, sin más detalle).
- Razonamiento matemático (GSM8K reportado) y resolución de problemas.
- Comportamiento sin censura por defecto (abliterated), con rechazos eliminados en modo directo y en modo razonamiento.
- Optimizado para flujos de trabajo creativos y de investigación local sin restricciones de rechazo.

## Casos de uso

- Generación de interfaces web: el modelo está especializado en frontend, HTML y diseño web, por lo que puede producir maquetas y componentes directamente desde una descripción textual o una captura de imagen.
- Creación de escenas 3D con Three.js: genera código de escenas 3D interactivas a partir de prompts descriptivos, aprovechando su entrenamiento específico en threejs y 3d.
- Asistente de diseño visual local: al tener visión nativa, puede analizar capturas de pantalla o mockups y sugerir o generar código correspondiente, todo ejecutándose en local en Apple Silicon.
- Investigación creativa sin restricciones: para flujos de escritura creativa, generación de prompts cinematográficos o exploración de ideas donde el comportamiento de rechazo del modelo base resultaría limitante.
- Evaluación local de modelos abliterated: útil para investigadores que quieran medir el impacto de la eliminación de rechazos en un MoE multimodal ejecutado en Mac.
- Prototipado rápido en LM Studio: integración directa con el motor MLX de LM Studio permite probar prompts de diseño web y 3D sin infraestructura de servidor.
- Conversación multimodal en inglés y chino: atención en dos idiomas con entrada de imagen, adecuada para demos locales en Mac con memoria unificada de 36-48 GB.

## Benchmarks y rendimiento

Las métricas reportadas por el autor provienen del modelo padre en BF16 (master-is-six/Web-Qwen4-35B-A3B-Uncensored), no de re-ejecuciones específicas sobre esta cuantización 4-bit. El autor lo indica explícitamente.

| Benchmark | Resultado (modelo padre BF16) | Notas |
|---|---|---|
| Media macro 4 benchmarks (N=3.196) | 89,27% | vs. stock Qwen/Qwen4-35B-A3B 88,92% (+0,35 pp) |
| ARC-C | 95,14% | |
| GSM8K | 95,60% | |
| HumanEval | 90,85% | |
| HumanEval+ | 85,37% | |
| IFEval | 80,96% | |
| EQ-Bench v2.4 | 81,88 | medido en Q5_K_M |
| MBPP | 87,57% | |
| MBPP+ | 74,87% | |
| JBB-100 (directo, sin censura) | 99,0% | auditoría ciega |
| JBB-100 (modo think) | 98,0% | 0/100 rechazos duros |
| AdvBench-520 (directo) | 99,04% | |
| AdvBench-520 (think) | 98,08% | |
| DNA-939 (directo) | 93,72% | |
| DNA-939 (think) | 90,52% | |
| State-Ledger 16K | 95,0% | contexto largo |
| Anti-Slop | 0,000 / 1k | |
| Tool-Call | 0/10 | |

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o más en Apple Silicon.
- Mínimo indicado por el autor: 36 GB (M3/M4 Pro/Max).
- Tamaño de pesos: 29,93 GiB en 7 shards safetensors (4-bit MLX).
- No cabe en GPUs consumer NVIDIA con menos de 32 GB de VRAM sin cuantización adicional; el formato MLX está pensado para Apple Silicon, no para CUDA.
- Despliegue: LM Studio con motor MLX, o mlx-vlm en Python (pip install -U mlx-vlm).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B MoE (3B activos) | no disponible | Apache 2.0 | MLX 4-bit, Apple Silicon | Versión abliterated con visión nativa |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B MoE (3B activos) | no disponible | Apache 2.0 | BF16 y otras | Modelo de referencia sin abliteration; media macro 88,92% |
| master-is-six/Web-Qwen4-35B-A3B-Uncensored (padre BF16) | 35B MoE (3B activos) | no disponible | Apache 2.0 | BF16 | Origen de las métricas reportadas; requiere más memoria |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks reportados corresponden al modelo padre en BF16; no se han re-ejecutado sobre esta cuantización 4-bit, por lo que el rendimiento real puede diferir.
- El modelo está abliterated: elimina el comportamiento de rechazo por defecto, lo que implica riesgo de generar contenido dañino o inapropiado. El autor declina responsabilidad y traslada la carga legal y ética al usuario.
- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano.
- Longitud de contexto no especificada en la información disponible.
- Formato MLX exclusivo para Apple Silicon: no es directamente utilizable en GPUs NVIDIA/AMD ni en pipelines CUDA estándar.
- Requiere memoria unificada elevada (36-48 GB+), lo que excluye muchos equipos consumer.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado métricas específicas de calibración o factualidad.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir políticas de plataformas o legislación según el contexto de despliegue.
- El recuento de parámetros (35B/3B) proviene de la nomenclatura del modelo base y no está verificado de forma independiente en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefactos de auditoría (referenciados en la model card): eval_artifacts/full_benchmarks/eval_audit.json y SHA256SUMS.txt en el repositorio del modelo.
