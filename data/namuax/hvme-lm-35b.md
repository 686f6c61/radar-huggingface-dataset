# namuax/hvme-lm-35b

## Resumen

hvme-lm-35b es un ajuste fino (fine-tuning) del modelo Qwen4-35B-A3B-FP8 de la familia Qwen, desarrollado por el usuario namuax como parte del proyecto hvme, un toolkit de razonamiento causal. El modelo está especializado en responder preguntas causales en inglés y coreano mediante el uso de herramientas externas: el modelo escribe el grafo causal, las variables y las probabilidades declaradas como una llamada a herramienta, un motor causal (hvme) calcula la respuesta y el modelo la reporta en su mensaje final.

El repositorio contiene los pesos completos en BF16 (LoRA fusionada sobre el modelo base, semilla 0) junto con tres adaptadores LoRA (seed0, seed1, seed2) que respaldan las métricas de media de 3 semillas. El modelo base es un MoE (Mixture of Experts) con 35B parámetros totales y aproximadamente 3B activos, según la nomenclatura del ID. Su relevancia radica en que combina un modelo de lenguaje grande con un motor de inferencia causal externo, logrando puntuaciones muy altas en benchmarks especializados como Gym v3 (1.000), CLadder (0.920) y Corr2Cause (0.980).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con Gated DeltaNet en capas de atención; incluye torre de visión en el modelo base |
| Parametros totales | 35B (según nomenclatura del ID; recuento no verificado) |
| Parametros activos | ~3B (según nomenclatura A3B del ID; no verificado) |
| Longitud de contexto | 4.096 tokens en entrenamiento; 16.384 tokens configurados en el ejemplo de despliegue con vLLM |
| Tipos de cuantizacion | Pesos publicados en BF16 (sin configuración de cuantización); el modelo base está en FP8 bloque |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), más adaptadores LoRA en `lora/seed0`–`seed2` |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B-FP8, una arquitectura MoE con atención que incluye capas Gated DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`) y una torre de visión (congelada durante el ajuste). El ajuste fino se realizó con LoRA de rango 16 y alpha 32, sin dropout, aplicado a las proyecciones de atención q/k/v/o, a las proyecciones Gated DeltaNet y a las puertas/up/down del experto compartido. Los routers, los expertos enrutados, la torre de visión y `lm_head` permanecieron congelados. La fusión se hizo como W + (alpha/r)·BA en fp32, desquantizando los expertos enrutados de FP8 bloque a BF16.

El entrenamiento utilizó aproximadamente 35.900 ejemplos, todos con etiquetas calculadas por el motor causal: 25.400 trayectorias de llamadas a herramientas sobre preguntas de hvme Gym (incluyendo turnos de recuperación de errores y erratas), 9.000 trayectorias para consultas numéricas (ATE, CDE, ETT, NDE, NIE, PN/PS), ascendencia de grafos, preguntas de front-door/instrumento/identificación y superficies KoCLadder renderizadas directamente en coreano, y 1.500 respuestas correctas de KMMLU train generadas por el modelo base para preservar la capacidad general en coreano. Se entrenó 1 época con tasa de aprendizaje 1e-4, schedule coseno, batch efectivo 16 y longitud máxima de 4.096 tokens, usando una NVIDIA B300 por semilla.

## Capacidades

- Generación de texto y razonamiento causal en inglés y coreano.
- Llamada a herramientas (tool calling) con tres herramientas específicas: `causal_engine` (cálculo de cantidades causales/probabilísticas como ATE, CDE, ETT, NDE, NIE, cotas PN/PS, probabilidades condicionales y marginales), `causal_discovery` (inferencia de hipótesis causales a partir de correlaciones e independencias declaradas) y `causal_graph` (preguntas estructurales sobre grafos: ascendencia, d-separación, ajuste, conjuntos front-door e instrumental, identificabilidad).
- Razonamiento multi-paso mediante múltiples turnos de llamadas a herramientas.
- Modo no-thinking (la evaluación se realizó con `enable_thinking: false`).
- Capacidades multilingües limitadas a inglés y coreano.
- No es un asistente general: su entrenamiento y evaluación se centran en preguntas causales en los estilos descritos.

## Casos de uso

- Evaluación de relaciones causales en investigación: el modelo permite plantear preguntas causales estructuradas (grafos, probabilidades) y obtener cálculos exactos delegando en el motor hvme, útil en estudios de epidemiología o ciencias sociales donde se necesita formalizar supuestos causales.
- Análisis de identificabilidad en diseños experimentales: mediante `causal_graph`, el modelo puede responder si una cantidad causal es identificable dado un grafo, qué conjuntos de ajuste o variables instrumentales son válidos, o si existe sesgo de colisionador, apoyando la planificación de experimentos.
- Descubrimiento causal asistido: con `causal_discovery`, el modelo puede determinar si un conjunto de correlaciones e independencias implica una hipótesis causal (esqueleto, v-estructuras, clase de equivalencia de Markov), útil para exploración inicial de datos observacionales.
- Educación y formación en inferencia causal: el modelo puede servir como tutor interactivo en inglés o coreano para explicar conceptos como ATE, NDE, NIE o d-separación, ya que genera la representación formal y reporta el resultado del motor.
- Procesamiento de preguntas causales en coreano: el modelo está entrenado específicamente con superficies KoCLadder en coreano, lo que lo hace adecuado para aplicaciones en ese idioma donde se requiera razonamiento causal formal.
- Integración en pipelines de análisis con vLLM: el modelo se puede servir con vLLM (versión 0.35 nightly) y un cliente hvme que lee las llamadas a herramientas de la salida cruda del modelo, ejecuta el motor y devuelve el resultado como mensaje de herramienta, permitiendo automatizar consultas causales en lote.
- Validación de modelos causales en producción: dado que el motor calcula las respuestas y el modelo las reporta, el sistema es adecuado para escenarios donde se requiere trazabilidad del cálculo causal, siempre que se verifiquen las respuestas antes de tomar decisiones.

## Benchmarks y rendimiento

Evaluación en modo no-thinking, temperatura 0, `max_tokens` 4096. El modelo recibe las tres herramientas y puede llamarlas en varios turnos; la respuesta final se lee de su último mensaje.

| Modelo | Gym v3 | CLadder | Corr2Cause | KoCLadder ko | KoCLadder en | CauGym | CaLM (tool) | CaLM (route) | KMMLU |
|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base, mismas herramientas) | 0.948 | 0.860 | 0.980 | 0.840 | 0.880 | 0.662 | 0.861 | 0.799 | 0.708 |
| hvme-lm-9b | 0.988 | 0.900 | 0.980 | 0.828 | 0.920 | 0.756 | 0.859 | 0.916 | 0.667 |
| **hvme-lm-35b, media 3 semillas** | **0.997** | **0.918** | **0.980** | **0.866** | **0.918** | **0.771** | **0.889** | **0.896** | **0.717** |
| hvme-lm-35b, fusionado (este repo) | 1.000 | 0.920 | 0.980 | 0.860 | 0.904 | 0.778 | 0.882 | 0.899 | 0.711 |

Tamaño de las evaluaciones: Gym v3 (520 ítems), CLadder (50 por nivel), Corr2Cause (300 ítems de test), KoCLadder ko/en (501/501 ítems), CauGym (15 por tipo, 6 tipos), CaLM (30 por tipo, 45 tareas en inglés) y KMMLU (20 por asignatura). Todos los benchmarks se usaron solo para evaluación, nunca para entrenamiento.

## Requisitos de hardware

- El repositorio ocupa 113,9 GB, correspondiente a pesos completos en BF16 de un modelo MoE de 35B parámetros totales.
- VRAM estimada para inferencia en BF16: aproximadamente 70 GB solo para pesos, más overhead de activaciones y KV cache; se requiere al menos una GPU con 80 GB (A100 80GB, H100 80GB) o configuración multi-GPU.
- El modelo base está en FP8, lo que reduce el requisito de VRAM a aproximadamente 35-40 GB para los pesos; el repositorio publicado está en BF16.
- No cabe en GPU de consumo (RTX 4090 con 24 GB) en BF16 sin cuantización adicional; no se proporcionan pesos GGUF ni cuantizados en el repositorio.
- Opciones de despliegue: vLLM (versión 0.35 nightly, según el ejemplo de la model card), con `--language-model-only --max-model-len 16384` y tokenizer de compatibilidad Jinja (`tokenizer-compat/`). También se puede servir el modelo base FP8 con LoRA habilitado (`--enable-lora --max-lora-rank 16 --lora-modules hvme=<repo>/lora/seed0`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Gym v3 | CLadder | CaLM (route) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| hvme-lm-35b (este repo) | 35B totales / ~3B activos | 4.096 entrenamiento; 16.384 en despliegue | 1.000 | 0.920 | 0.899 | Apache 2.0 | Hugging Face (namuax/hvme-lm-35b) |
| hvme-lm-9b | 9B (no especificado si MoE) | no disponible | 0.988 | 0.900 | 0.916 | no disponible | no disponible en la información |
| Qwen4-35B-A3B-FP8 (base) | 35B totales / ~3B activos | no disponible | 0.948 | 0.860 | 0.799 | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B-FP8) |

hvme-lm-35b supera al modelo base en todos los benchmarks causales, con mejoras destacadas en Gym v3 (+0.052), CauGym (+0.116) y CaLM route (+0.100). Frente a hvme-lm-9b, el modelo de 35B es superior en Gym v3, CLadder, KoCLadder ko, CauGym, CaLM (tool) y KMMLU, pero ligeramente inferior en CaLM (route) (0.899 frente a 0.916) y en KoCLadder en (0.904 frente a 0.920).

## Limitaciones y advertencias

- Entrenado y evaluado para preguntas causales en los estilos descritos; no es un asistente general más allá de lo que verifica KMMLU.
- CaLM en modo route (0.899) está ligeramente por debajo de hvme-lm-9b (0.916); las preguntas causales de sentido común respondidas sin herramientas son su área más débil.
- La precisión no es perfecta; no usar las respuestas para tomar decisiones sin verificarlas.
- KoCLadder se generó y comprobó automáticamente, sin revisión humana.
- Los esquemas de las herramientas y el motor causal forman parte del paquete hvme, que aún no es público; el modelo se puede cargar y servir, pero las respuestas que requieren herramientas dependen de ese motor.
- Los scripts de evaluación y el motor no son públicos todavía.
- El modelo solo soporta inglés y coreano; no hay soporte multilingüe más allá de esos dos idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el funcionamiento completo depende de un componente (el motor hvme) no publicado.
- El recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/namuax/hvme-lm-35b
- Repositorio del proyecto hvme: https://github.com/namuax/hvme
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper CLadder (Jin et al., 2023): no disponible en la información proporcionada
- Paper Corr2Cause (Jin et al., 2024): no disponible en la información proporcionada
