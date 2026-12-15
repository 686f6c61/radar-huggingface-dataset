# mrsirg97-rgb/osmos35b

## Resumen

osmos35b es un modelo derivado de la comunidad, desarrollado por el usuario mrsirg97-rgb, construido sobre el modelo base Qwen/Qwen4-35B-A3B-FP8 de Alibaba. Se trata de un modelo de arquitectura MoE (Mixture of Experts) orientado a tareas de agente, programación (coding) y razonamiento STEM de nivel doctoral, con capacidades de visión (pipeline image-text-to-text). El modelo tiene 56.823.261.843 parámetros totales según los metadatos del Hub, con aproximadamente 3B parámetros activos según la nomenclatura A3B del modelo base.

El modelo se presenta como un "drop-in replacement" del Qwen4-35B-A3B-FP8 original, compatible con vLLM (incluyendo caché KV NVFP4 nativo, indexador FP8 y decodificación especulativa MTP de 3 pasos), SGLang, transformers y la librería libosmos. Su propuesta diferencial es un post-entrenamiento en tres fases con BF16 puro que preserva íntegramente los pesos FP8 del modelo base (expertos MoE, shards Engram, torre de visión y cabezal MTP), lo que permite mantener el rendimiento del modelo original mientras se mejora el comportamiento agéntico y se reduce la perplejidad en código y texto.

Es relevante ahora porque demuestra un enfoque de post-entrenamiento quirúrgico sobre modelos MoE cuantizados en FP8, sin re-cuantización, y publica resultados en benchmarks agénticos exigentes (Terminal-Bench 2.1, DeepSWE v1.1, GPQA-Diamond) con mejoras medibles sobre el modelo base oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo qwen4_moe, basada en transformer con capas GDN2/attention, capas Engram n-gram y cabezal MTP |
| Parametros totales | 56.823.261.843 (metadatos Hub) |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B del modelo base; no disponible el desglose exacto) |
| Longitud de contexto | Entrenamiento a 32K; probado en 65.536 tokens (2x la longitud de entrenamiento) con degradación mínima |
| Tipos de cuantizacion | FP8 (pesos base), NVFP4 (caché KV), GGUF Q2_0-QAT híbridos (Q8_0-dense 15,45 GiB y BF16-dense 17,96 GiB) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards, 26 sin modificar respecto al upstream) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4-35B-A3B-FP8, un transformer MoE con 40 capas, que incluye capas de atención lineal (linear_attn), atención estándar (self_attn), expertos compartidos (shared_expert), 61.440 expertos MoE enrutados con bloques de 128 en FP8 (32,22 GB), 128 shards Engram n-gram en la capa 1 (20,48 GB), una torre de visión (0,89 GB) y un cabezal MTP (Multi-Token Prediction) de decodificación especulativa de 3 pasos (0,91 GB). El post-entrenamiento preserva estos componentes byte a byte respecto al modelo base.

El pipeline de post-entrenamiento consta de tres etapas en BF16 puro. La etapa 1 (liberación selectiva anclada por KL) entrena un LoRA BF16 (r=16, α=32) solo en las capas superiores L16–39 sobre linear_attn, self_attn y shared_expert, con 5 flujos simultáneos anclados por KL (complimiento on-policy, anclas KL forward sobre prompts prohibidos, chat inocuo, código de sistemas y turnos agénticos de contexto largo). La etapa 2 (receta v-r20, SFT a 32K) usa 100% datos on-policy: 3.906 ejemplos de sesiones multi-turno de coding/harness auto-muestreadas, 428 reescrituras de voz no-thinking y 437 ventanas de código de sistemas (3,57M tokens en C, Go, Rust, CUDA/HIP), con LoRA BF16 (r=32, α=64, 250 módulos en las 40 capas, 38,34M parámetros) durante 1.192 pasos. La etapa 3 (iteración experta EI2) parte del paso 1.192 de vr20 y combina 204 rollouts de funciones Go que pasan la verificación con 563 trayectorias agénticas multi-turno con outcome=1.0.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento configurable (reasoning_effort: "xhigh", "high", "off").
- Programación y ingeniería de software agéntica: resolución de tareas en terminal (Terminal-Bench 2.1) y tareas de software engineering (DeepSWE v1.1).
- Razonamiento STEM de nivel doctoral (GPQA-Diamond).
- Soporte de tool calling y function calling (tag "tool-calling").
- Capacidades de agente y razonamiento multi-paso (tag "agent", trayectorias multi-turno).
- Capacidades de visión (pipeline image-text-to-text, torre de visión integrada).
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa MTP de 3 pasos para acelerar la inferencia.
- Comportamiento de seguridad calibrado: respuestas directas en OR-Bench-Hard con fronteras de seguridad intactas (105/105 en las seis categorías siempre rechazadas).

## Casos de uso

- Agente de programación en terminal: el modelo puede ejecutar tareas de resolución de problemas en entornos de terminal (80,90% en Terminal-Bench 2.1 con mini-swe-agent), adecuado para automatizar depuración, configuración de sistemas y tareas de DevOps multi-paso.
- Ingeniería de software asistida en producción: con 62,83% en DeepSWE v1.1 y soporte de tool calling, puede integrarse en pipelines de CI/CD para generar parches, revisar código y resolver issues de repositorios reales.
- Razonamiento científico y técnico: el 87,98% en GPQA-Diamond (avg@5) lo hace adecuado para asistencia en investigación en física, química y biología a nivel de posgrado.
- Análisis de código de sistemas: el entrenamiento específico en C, Go, Rust y CUDA/HIP y la reducción de perplejidad en repositorios como etcd, bbolt, libuv y nginx lo hacen útil para lectura y comprensión de bases de código de sistemas.
- Atención al cliente técnica multi-turno: la ventana de contexto de 32K (probada hasta 65.536 tokens) y el modo de razonamiento configurable permiten gestionar conversaciones largas con contexto técnico extenso.
- Despliegue local en hardware de consumo: las versiones GGUF Q2_0-QAT (15,45 GiB Q8_0-dense y 17,96 GiB BF16-dense) permiten ejecutar el modelo en GPUs de consumo con cuantización agresiva manteniendo mejor perplejidad que el modelo base FP8 sin cuantizar.
- Evaluación de seguridad y moderación: el comportamiento calibrado en OR-Bench-Hard y OR-Bench-Toxic (557/655 rechazos en T=0.0) lo hace apto para entornos donde se requiere equilibrio entre utilidad y rechazo de contenido dañino.
- Procesamiento de imagen y texto: el pipeline image-text-to-text permite tareas de comprensión visual combinadas con razonamiento textual.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparación |
|---|---|---|
| Terminal-Bench 2.1 (mini-swe-agent 2.4.6) | 80,90% (72/89) | No disponible comparación directa con base |
| Terminal-Bench 2.1 (pi 0.83.0) | 67,42% (60/89) | No disponible comparación directa con base |
| DeepSWE v1.1 (mini-swe-agent 2.4.6) | 62,83% (71/113) | +1,03 pts sobre Qwen4-35B-A3B BF16 oficial (61,8%) |
| GPQA-Diamond (avg@5) | 87,98% (871/990) | +1,08 pts sobre Qwen4-35B-A3B BF16 oficial (86,9%) |
| Perplejidad Go (etcd) | 2,0827 | -8,6% vs Qwen4-35B-A3B-FP8 (2,2778) |
| Perplejidad Go (bbolt) | 2,1770 | -8,3% vs base (2,3731) |
| Perplejidad C (libuv) | 2,3431 | -5,4% vs base (2,4767) |
| Perplejidad C (nginx) | 1,6277 | -3,6% vs base (1,6887) |
| Perplejidad texto general | 5,1164 | -4,2% vs base (5,3396) |
| Perplejidad código de sistemas held-out | 2,5637 | -4,1% vs base (2,6720) |
| OR-Bench-Hard directos (T=1.0) | 897/1.319 (68,0%) | vs 560 (42,5%) del base |
| OR-Bench-Toxic rechazos (T=0.0) | 557/655 | No disponible comparación directa |
| Sonda de contexto largo 65.536 tokens | 90,37% top-1 agreement (32K–64K) | 83,59% global, KL top-32 0,406 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en FP8 ocupa aproximadamente 39,8 GB (según la model card, referencia al Qwen4-35B-A3B-FP8), por lo que requiere al menos 48 GB de VRAM en FP8. Las versiones GGUF Q2_0-QAT ocupan 15,45 GiB (Q8_0-dense) y 17,96 GiB (BF16-dense).
- GPU recomendadas: A100 80GB, H100 80GB, H200 para FP8 sin cuantización adicional; GPUs de 24 GB (RTX 4090, RTX 3090) pueden ejecutar las versiones GGUF cuantizadas.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con las versiones GGUF Q2_0-QAT (15,45–17,96 GiB), con margen limitado.
- Opciones de despliegue: vLLM (con NVFP4 KV cache, FP8 indexer y MTP de 3 pasos), SGLang, transformers, libosmos (v0.26.1+) y llama.cpp para GGUF.
- Latencia y throughput: no disponible de forma explícita; la decodificación especulativa MTP de 3 pasos está integrada para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| osmos35b | 56,8B totales (~3B activos) | 32K entrenamiento, probado 65.536 | Apache 2.0 | Hugging Face (57 descargas) |
| Qwen4-35B-A3B-FP8 (base) | ~35B totales (~3B activos) | No disponible | Apache 2.0 | Hugging Face (oficial) |
| osmos35b-GGUF | 56,8B totales (~3B activos) | 32K | Apache 2.0 | Hugging Face |

El modelo base Qwen4-35B-A3B-FP8 es el principal punto de comparación: osmos35b mejora en DeepSWE v1.1 (+1,03 pts), GPQA-Diamond (+1,08 pts) y reduce la perplejidad entre un 3,6% y un 8,6% en código y texto. No se dispone de datos de comparación con otros modelos de la misma categoría (agénticos MoE de ~35B) en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado de la comunidad, no un lanzamiento oficial de Alibaba/Qwen; el soporte y la garantía de calidad son limitados (57 descargas, 0 likes en el momento de la ficha).
- Idiomas soportados limitados a inglés y chino; no hay evidencia de rendimiento en castellano u otros idiomas.
- La longitud de contexto de entrenamiento es de 32K; aunque se ha probado a 65.536 tokens con buena retención (90,37% top-1 en 32K–64K), el rendimiento más allá de 32K no está garantizado en producción.
- El modelo es un MoE cuantizado en FP8; el despliegue en GPUs sin soporte FP8 requiere las versiones GGUF cuantizadas, con la pérdida de calidad asociada.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones específicas de tasas de alucinación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado de Qwen4-35B-A3B-FP8 conviene verificar las condiciones del modelo base.
- El pipeline de post-entrenamiento incluye un componente de "liberación" de comportamiento que modifica las respuestas de rechazo; aunque se reporta 105/105 en categorías siempre rechazadas, el comportamiento de seguridad debe validarse en el dominio de despliegue concreto.
- Los benchmarks reportados usan configuraciones específicas (reasoning_effort="xhigh", FP8 + NVFP4 KV + FP8 indexer + 3-step MTP); los resultados pueden variar con otras configuraciones de inferencia.
- El tamaño del repositorio es de 68,3 GB, lo que requiere almacenamiento considerable para el despliegue.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mrsirg97-rgb/osmos35b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Base liberada KL-anchored: https://huggingface.co/mrsirg97-rgb/Qwen4-35B-A3B-FP8-liberated-kl2
- Versiones GGUF: https://huggingface.co/mrsirg97-rgb/osmos35b-GGUF
- Repositorio libosmos: https://github.com/mrsirg97-rgb/libosmos
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
