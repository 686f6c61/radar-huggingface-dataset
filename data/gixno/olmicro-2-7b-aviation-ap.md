# gixno/olmicro-2.7b-aviation-ap

## Resumen

Olmicro-2.7B Aviation & A&P Study Tutor es un ajuste fino (fine-tune) supervisado del modelo base `allenai/olmicro-2.7b-base`, desarrollado por el usuario gixno. Está especializado en la preparación de exámenes para técnicos de mantenimiento aeronáutico (A&P, Airframe and Powerplant) según la normativa de la FAA estadounidense. El modelo parte de una arquitectura híbrida que combina Gated DeltaNet (80%) con atención completa (20%), sin codificación posicional (NoPE), y una ventana de contexto de 64K tokens, con 2.688.613.632 parámetros totales.

El problema que aborda es la falta de asistentes de estudio abiertos y verificables para el dominio aeronáutico, un campo donde la precisión técnica y la trazabilidad a fuentes regulatorias son críticas. El ajuste se realizó sobre un corpus de 12.996 pares de pregunta-respuesta generados a partir de manuales públicos de la FAA (FAA-H-8083-30B, 31B, 32B, AC 43.13-1B y 14 CFR Partes 21, 39, 43, 65 y 91), complementado con datos generales de instrucción (smoltalk) para preservar capacidades.

Es relevante ahora porque demuestra que un modelo pequeño (2.7B) puede alcanzar un 91% de acierto en preguntas de opción múltiple sobre capítulos no vistos, superando a su base en 5 puntos porcentuales, y porque todo el pipeline (datos, entrenamiento LoRA, evaluación) es reproducible y abierto bajo licencia Apache 2.0. El modelo está diseñado para responder con formato estructurado (respuesta correcta, justificación y referencia a la normativa FAA), lo que lo hace útil en contextos de estudio y evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 80% Gated DeltaNet + 20% atención completa, NoPE |
| Parámetros totales | 2.688.613.632 (2.69B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 64K tokens |
| Tipos de cuantización | 4-bit (nf4 con doble cuantización, vía bitsandbytes); bf16 nativo |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado), adaptador LoRA PEFT (checkpoint-500) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer híbrido que combina capas de Gated DeltaNet (un mecanismo de atención lineal recurrente) con capas de atención completa en una proporción 4:1 (80% Gated DeltaNet, 20% atención completa). Emplea NoPE (sin codificación posicional explícita) y soporta una ventana de contexto de 64K tokens. El modelo requiere `transformers>=5.12,<5.16` (probado con 5.15.1) y `trust_remote_code=True`; en GPUs Ampere/Ada/Hopper (sm_80+) se recomienda instalar `flash-linear-attention==0.5.2` para kernels rápidos, mientras que en Windows o GPUs Turing (sm_75) se usa el fallback nativo de PyTorch.

El entrenamiento consistió en un ajuste fino con LoRA nativo en bf16 sobre el modelo base. La configuración LoRA fue r=32, alpha=64, dropout=0.05, con 63.725.568 parámetros entrenables (2.32% del total), aplicados a los 11 tipos de proyecciones lineales descubiertas dinámicamente en ambas clases de capas (`a_proj`, `attn_gate`, `b_proj`, `down_proj`, `g_proj`, `gate_proj`, `k_proj`, `o_proj`, `q_proj`, `up_proj`, `v_proj`). Se usó enmascaramiento de pérdida estricto solo en la completación (tokens de sistema y usuario enmascarados a -100). El conjunto de entrenamiento mezcló 11.607 ítems de FAA A&P con 1.741 ítems de instrucción general (smoltalk, solo split de train), totalizando 13.348 ejemplos con un máximo de 609 tokens y sin truncamiento. Se entrenó durante 2 épocas (1.670 pasos) con LR coseno de 1.5e-4 y batch efectivo de 16, en una NVIDIA L4 (22 GiB VRAM) durante 2h03m. El checkpoint final (checkpoint-500) se seleccionó automáticamente por `load_best_model_at_end=True` con eval_loss de 1.2907 sobre 671 ejemplos de validación retenidos.

## Capacidades

- Generación de texto especializada en mantenimiento aeronáutico y preparación de exámenes A&P.
- Respuesta a preguntas de opción múltiple con formato estructurado: letra correcta, justificación técnica y referencia a la normativa FAA.
- Razonamiento técnico sobre airframe, powerplant, general, inspección y reparación (AC 43.13-1B) y regulaciones 14 CFR.
- Capacidad de citar fuentes regulatorias concretas (manuales FAA, CFR) dentro de la respuesta.
- Soporte de conversación multi-turno con contexto largo (64K tokens), adecuado para sesiones de estudio extensas.
- Capacidad de instrucción general preservada parcialmente mediante el replay de smoltalk (1.741 ejemplos).
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Preparación de exámenes A&P: el modelo puede generar preguntas de práctica y respuestas justificadas con referencia a la normativa FAA, usando su contexto de 64K para incluir varios capítulos de estudio en una misma sesión.
- Tutoría interactiva multi-turno: un estudiante puede plantear dudas técnicas sobre sistemas de aeronave y recibir explicaciones estructuradas con citas a FAA-H-8083-30B/31B/32B, aprovechando el formato de respuesta consistente.
- Generación de material de estudio: a partir de fragmentos de manuales FAA, el modelo puede producir pares de pregunta-respuesta y justificaciones para crear bancos de preguntas, replicando el pipeline de datos del autor.
- Asistencia en la interpretación de regulaciones 14 CFR: el modelo puede responder consultas sobre Partes 21, 39, 43, 65 y 91, citando la subparte correspondiente, útil para técnicos que necesitan referencia rápida.
- Verificación de procedimientos de inspección y reparación: con AC 43.13-1B en contexto, el modelo puede resumir prácticas aceptables y métodos de reparación, sirviendo como apoyo documental (no como sustituto del juicio técnico).
- Despliegue en entornos con hardware limitado: al caber en 4-bit en GPUs de 6 GB (por ejemplo, RTX A3000), puede integrarse en aplicaciones de escritorio o portátiles para formación en campo, sin depender de la nube.
- Evaluación automatizada de conocimiento: el modelo puede actuar como generador de preguntas y respuestas de referencia para plataformas de e-learning, con formato de salida parseable (letra + justificación + referencia).

## Benchmarks y rendimiento

Resultados sobre 100 preguntas de opción múltiple de capítulos y subpartes CFR no vistos, sin solapamiento de fragmentos con el conjunto de entrenamiento:

| Dominio FAA | Base `allenai/olmicro-2.7b-base` | Fine-tuned `olmicro-2.7b-aviation-ap` | Delta |
|---|---:|---:|---:|
| Overall (100 MCQs) | 86.0% | 91.0% | +5.0% |
| 14 CFR (Partes 21/39/43/65/91) | 81.8% | 100.0% | +18.2% |
| AC 43.13-1B | 64.7% | 82.4% | +17.7% |
| Powerplant (FAA-H-8083-32B) | 85.0% | 90.0% | +5.0% |
| Airframe (FAA-H-8083-31B) | 90.6% | 90.6% | 0.0% |
| General (FAA-H-8083-30B) | 100.0% | 95.0% | -5.0% |

El mejor checkpoint de generalización fue checkpoint-500, con eval_loss de 1.2907 sobre 671 ejemplos de validación retenidos. El ajuste elimina el parloteo del modelo base y produce respuestas estructuradas que terminan limpiamente en `<|endoftext|>`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2.0 GB en 4-bit (nf4 con doble cuantización); el peso fusionado en bf16 ocupa 5.38 GB, por lo que en bf16 se recomienda al menos 8-10 GB de VRAM para inferencia con contexto moderado.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento, 22 GiB), A100, H100 para bf16 con contexto largo; RTX 4090, RTX A3000, RTX 3090 para inferencia cuantizada.
- Cabe en GPU de consumo: sí, en 4-bit en GPUs de 6 GB o más (por ejemplo, RTX A3000); en bf16 requiere GPUs de gama alta o profesionales.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (versión fijada a >=5.12,<5.16); `bitsandbytes` para cuantización 4-bit; `accelerate` para `device_map="auto"`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El entrenamiento LoRA de 1.670 pasos sobre 13.348 ejemplos tardó 2h03m en una L4, pero no se aportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `gixno/olmicro-2.7b-aviation-ap` | 2.69B | 64K | A&P / FAA | Apache 2.0 | Hugging Face |
| `allenai/olmicro-2.7b-base` | 2.69B | 64K | General | Apache 2.0 (según base) | Hugging Face |
| Modelos de 2-3B de propósito general (p. ej., familia Qwen o Llama) | ~2-3B | variable | General | variable | Hugging Face |

La comparación directa con alternativas especializadas en aviación no está disponible en la información proporcionada. Frente a su modelo base, la mejora medida es de +5.0 puntos en overall, con ganancias notables en 14 CFR (+18.2) y AC 43.13-1B (+17.7), aunque con una ligera caída en General (-5.0). No se han publicado comparativas con otros fine-tunes de aviación en la información disponible.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Riesgo de alucinación en citas regulatorias: aunque el formato incluye referencias a la FAA, el modelo puede generar números de parte, sección o subparte incorrectos; toda cita debe verificarse contra la fuente oficial.
- El benchmark se basa en 100 preguntas de opción múltiple; el tamaño reducido de la evaluación limita la significancia estadística de las diferencias (especialmente la caída de -5.0 en General).
- La especialización es estrecha: fuera del dominio A&P/FAA, el rendimiento puede degradarse respecto al modelo base, aunque se incluyó replay de smoltalk para mitigarlo.
- Requiere `trust_remote_code=True` y una versión concreta de `transformers` (>=5.12,<5.16), lo que añade complejidad de despliegue y riesgo de incompatibilidades.
- En GPUs Turing (sm_75) o Windows se usa el fallback de PyTorch para Gated DeltaNet, con posible penalización de rendimiento frente a los kernels de `flash-linear-attention`.
- No debe usarse como sustituto del juicio de un técnico certificado ni como fuente regulatoria oficial; es una herramienta de estudio.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud del contenido técnico.
- No se documentan capacidades de tool calling, agentes ni vision, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gixno/olmicro-2.7b-aviation-ap
- Modelo base: https://huggingface.co/allenai/olmicro-2.7b-base
- Dataset FAA A&P: https://huggingface.co/datasets/gixno/faa-ap-study-qa
- Repositorio GitHub (pipeline, scripts y notebook de Colab): https://github.com/abod707/olmicro-aviation-ap
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
