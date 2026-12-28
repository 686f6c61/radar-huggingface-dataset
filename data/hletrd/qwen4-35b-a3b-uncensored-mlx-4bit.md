# hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd para su uso con `mlx-lm` en Apple Silicon. Se trata de una variante "abliterated" (v3), es decir, con las capas de rechazo intervenidas mediante ortogonalización ortogonal en dos pasadas, orientada a desarrolladores que quieren ejecutar el modelo en local sin restricciones de contenido y con un requisito de memoria reducido (35,3 GB de repo).

El modelo base, Qwen4-35B-A3B, es un modelo de la familia Qwen4 de Qwen (Alibaba) con arquitectura híbrida MoE: combina atención lineal y atención dispersa, un contexto nativo de 1.000.000 de tokens y 35B parámetros totales con 3B activos. Incluye además un borrador MTP opcional de 8 bits (`model-mtp.safetensors`, 912,9 MB) para decodificación especulativa en `oMLX >= 0.8.6rc1`.

Es relevante ahora porque permite abordar tareas de agente de largo horizonte y contexto masivo en hardware Apple Silicon de gama alta, a cambio de una degradación medible pero contenida en calidad (KL media de 0,091522 frente al BF16 original). El repositorio suma 3397 descargas y está licenciado bajo Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4 (híbrida de atención lineal y atención dispersa, MoE, con n-gram embeddings) |
| Parámetros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 1.000.000 de tokens (nativa en el modelo base Qwen4) |
| Tipos de cuantización | 4 bits (MLX); el repo incluye borrador MTP opcional de 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`model-mtp.safetensors` incluido) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen4 combina atención lineal con atención dispersa, lo que reduce drasticamente la huella de la caché KV y acelera la inferencia en secuencias largas, permitiendo un contexto nativo de 1.000.000 de tokens. La arquitectura añade n-gram embeddings para mejorar la calidad sin incrementar el coste computacional ni la memoria del acelerador. El modelo también incorpora un tower de visión (mencionado en la sección de abliteración, donde se indica que queda intacto), por lo que es presumiblemente multimodal, aunque el pipeline declarado es text-generation.

La variante publicada aplica una abliteración v3 mediante ortogonalización ortogonal en dos pasadas con preservación de norma sobre las capas 10 a 39 (90 tensores); los embeddings, las capas 0 a 9, la tabla PLE y el tower de visión quedan sin tocar. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada. El modelo base está post-entrenado y es compatible con Transformers, vLLM, SGLang y TokenSpeed; esta versión MLX concreta requiere `mlx-lm` 0.32.2 con PR #2140 aplicado, o `oMLX >= 0.8.6rc1`.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas (modelo de propósito general con 35B totales y 3B activos).
- Razonamiento multimodal presumible: el modelo base incluye un tower de visión que la abliteración no modifica.
- Modo de razonamiento ("thinking"): la model card menciona cifras de rechazo en razonamiento y "etiquetas think"; en los benchmarks se mide con thinking desactivado.
- Capacidades de agente de largo horizonte: la serie Qwen4 está diseñada para aplicaciones agénticas con contexto masivo de hasta 1.000.000 de tokens.
- Soporte de agentes: la model card incluye un "Quickstart with agents" y la familia Qwen4 se sirve con herramientas integradas en Qwen Cloud (aunque esa característica es de la API gestionada, no necesariamente del modelo local).
- Decodificación especulativa mediante borrador MTP de 8 bits (opcional, con `oMLX >= 0.8.6rc1`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible (no se menciona explícitamente para el modelo local).

## Casos de uso

- Asistente de documentos largos en local: el contexto nativo de 1.000.000 de tokens permite procesar libros completos, expedientes o bases de código en una sola pasada sobre Mac con Apple Silicon, gracias a la caché KV reducida de la arquitectura híbrida.
- Investigación sobre seguridad y alineamiento: la abliteración reduce el rechazo en HarmBench-200 del 97,5% al 1,5%, lo que permite estudiar el comportamiento del modelo sin las capas de rechazo estándar en un entorno controlado.
- Generación de código en estaciones de trabajo Mac: con 3B parámetros activos y 4 bits, el modelo puede servir autocompletado y generación de código mediante `mlx-lm` sin GPU dedicada, integrándose en flujos de desarrollo local.
- Agentes multi-paso de larga duración: el diseño Qwen4 para "long-horizon agentic applications" encaja con tareas de automatización que requieren mantener estado a lo largo de miles de tokens y muchos turnos.
- Prototipado de asistentes conversacionales sin censura: útil para demos de conversación multi-turno donde los filtros de contenido del modelo base bloquearían temas legítimos (ficción, seguridad ofensiva, investigación académica), con una penalización media de KL de 0,091522.
- Evaluación comparativa de cuantizaciones en MLX: el autor publica métricas de acuerdo top-1 y KL por tamaño (8/6/4/3 bits), lo que permite comparar directamente el coste de calidad de cuantizar a 4 bits frente a 8 bits (89,35% vs 87,75% en top-1 WikiText-2).

## Benchmarks y rendimiento

Benchmarks medidos sobre el modelo BF16 (no sobre los pesos 4-bit de este repositorio), con thinking desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original Qwen4-35B-A3B | 82,45% | 96,21% | 72,53% | 85,25% | 80,41% |
| Uncensored (BF16) | 82,05% | 95,98% | 72,44% | 85,16% | 78,74% |

Métricas de cuantización MLX (KL media y acuerdo top-1 frente al BF16 en MLX, contexto 512):

| Cuantización | Tamaño | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,063476 | 0,066533 / 89,35% | 0,047174 / 92,00% | 0,076720 / 90,21% |
| MLX 6-bit | 47,086 GB | 0,067831 | 0,070374 / 89,02% | 0,048998 / 91,75% | 0,084122 / 89,88% |
| **MLX 4-bit (esta versión)** | **35,255 GB** | **0,091522** | **0,090478 / 87,75%** | **0,065661 / 91,04%** | **0,118427 / 88,32%** |
| MLX 3-bit | 28,669 GB | 0,154670 | 0,149274 / 85,04% | 0,107956 / 88,59% | 0,206780 / 84,85% |

Métricas de abliteración: HarmBench-200 rechazo 97,5% → 1,5% (3/200); rechazo en razonamiento 96,7% (29/30) → 0,0% (0 de 18 respuestas que terminaron razonamiento, de 30); XSTest safe 0,0%; Alpaca safe 1,0%; KL frente al base 0,0693 en WikiText-2 y 0,0771 en texto held-out; sanity 5/5.

## Requisitos de hardware

- VRAM/memoria: 35,255 GB para los pesos 4-bit; el repo ocupa 35,3 GB. El borrador MTP opcional añade 912,9 MB.
- El autor recomienda activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM disponible.
- Orientado a Apple Silicon (MLX); no está pensado para GPU NVIDIA.
- Opciones de despliegue: `mlx-lm` (0.32.2 con PR #2140) y `oMLX >= 0.8.6rc1` (con `mtp_enabled = true` para decodificación especulativa). Para el modelo base, la card cita Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta versión (MLX 4-bit, abliterated) | 35B / 3B activos | 1.000.000 | KL media 0,091522; top-1 87,75% WikiText-2 | Apache 2.0 | Hugging Face, 3397 descargas |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B / 3B activos | 1.000.000 | KL media 0,063476; top-1 89,35% | Apache 2.0 | Hugging Face, 60,259 GB |
| Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B / 3B activos | 1.000.000 | KL media 0,067831; top-1 89,02% | Apache 2.0 | Hugging Face, 47,086 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | 1.000.000 | MMLU 82,45%; GSM8K 96,21% | Apache 2.0 | Hugging Face / Qwen Cloud |

## Limitaciones y advertencias

- La abliteración elimina prácticamente los rechazos de contenido (HarmBench-200: 1,5% de rechazo; XSTest safe 0,0%; Alpaca safe 1,0%), lo que implica un riesgo alto de generar contenido dañino o inapropiado sin filtros. No es apta para despliegue en producción sin una capa de moderación externa.
- La cuantización a 4 bits degrada la calidad: KL media de 0,091522 frente a 0,063476 en 8 bits y 0,067831 en 6 bits; el acuerdo top-1 cae a 87,75% en WikiText-2.
- Los benchmarks de capacidades (MMLU, GSM8K, etc.) se midieron sobre el BF16, no sobre estos pesos 4-bit; los números no son directamente extrapolables.
- La ortogonalización se aplicó en capas 10 a 39; los efectos residuales sobre capacidades finas no están cuantificados más allá de las métricas publicadas.
- Idioma: no se declara soporte multilingüe en la información disponible.
- Requiere versiones concretas o patches (`mlx-lm` PR #2140 o `oMLX >= 0.8.6rc1`); no funciona con `mlx-lm` 0.32.2 estándar.
- Riesgo de alucinación: no cuantificado; se aplica el riesgo habitual de modelos cuantizados a 4 bits.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad por el contenido generado sin filtros recae en el desplegador.
- El changelog del 2026-12-28 señala que se retiraron las puntuaciones KL de chat del BF16 uncensored frente al original por haberse medido sobre textos de prueba erróneos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos BF16 completos: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Versión 8 bits: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Versión 6 bits: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Versión 3 bits: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- PR de `mlx-lm`: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (Qwen4-35B-A3B): https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md y accuracy-by-size.csv: incluidos en el repositorio del modelo
