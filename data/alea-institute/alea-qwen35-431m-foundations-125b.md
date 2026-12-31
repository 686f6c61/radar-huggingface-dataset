# alea-institute/alea-qwen35-431m-foundations-125b

## Resumen
ALEA Qwen 3.5 431M Foundations 125B es un checkpoint de investigación publicado por alea-institute en Hugging Face el 28 de diciembre de 2026. Se trata de un modelo base de arquitectura Mixture of Experts (MoE) entrenado desde cero sobre el dataset alea-foundations de 125B, en concreto en la actualización 80.000 tras consumir 11.479.851.998 tokens. No es un modelo instructivo ni tiene entrenamiento de chat: la model card lo describe explícitamente como "unfinished base model" del que cabe esperar salidas incorrectas o repetitivas.

El modelo ocupa 430.965.344 parámetros (13,8 GB en el repositorio, en safetensors), con ocho capas de anchura 1.280, 16 expertos enrutados por capa, dos expertos activos por token y una rama compartida. Es un artefacto experimental de pretraining en curso, útil para estudiar dinámicas de entrenamiento MoE, escalado de schedules y tokenización propia (ALEA SW64K), más que para despliegues en producción.

Su relevancia radica en la combinación de un schedule de entrenamiento inusual (smoothstep sobre 125B) y una arquitectura MoE pequeña y auditable, publicada junto a hashes de manifiesto y de "visit tape" para reproducibilidad. La licencia y los idiomas no están declarados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, 8 capas, anchura 1.280, 16 expertos enrutados por capa, 2 expertos por token y rama compartida |
| Parametros totales | 430.965.344 |
| Parametros activos | no disponible (la model card no lo declara; la configuración implica 2 de 16 expertos por capa más la rama compartida) |
| Longitud de contexto | 2.048 posiciones durante el entrenamiento; contexto máximo de inferencia no declarado |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

Otros datos técnicos publicados: tokenizador ALEA SW64K con embeddings no atados; 80 secuencias por actualización en entrenamiento; optimizador AdamW con learning rate pico 0.0003; token de inicio con ID 0; Transformers 5.27.1 recomendado; manifest SHA-256 `ba0908a1ce2ad89204a18ce6550ebc6f242bc544a798146461f5bcd0570e3248`; visit tape SHA-256 `65db89265d74d38e831c78e54f38f20853550befb08259cde6ec34d7868f3291`.

## Arquitectura y entrenamiento
El modelo es un transformer MoE de 8 capas y anchura 1.280 con 16 expertos enrutados por capa, selección de 2 expertos por token y una rama compartida. Los embeddings de entrada y salida están separados (untied). El tokenizador es propio, ALEA SW64K, y el token de inicio tiene ID 0: cada registro de entrenamiento comienza por él y no se entrenó ningún token de fin adicional en el límite del registro.

El entrenamiento forma parte del schedule smoothstep de 125B del dataset alea-institute/alea-foundations, si bien la model card advierte de que se usó un schedule local corregido que puede diferir del valor por defecto del dataset público. El checkpoint corresponde a la actualización 80.000, tras 11.479.851.998 tokens de datos, con 2.048 posiciones por secuencia, 80 secuencias por update y AdamW con learning rate pico de 0.0003. Los tags públicos de otras revisiones usan el esquema `step-N` cada 10.000 updates más el update final; el estado del optimizador y las entradas de evaluación quedan excluidos del repositorio. No se documenta RLHF, DPO ni ninguna técnica de alineamiento.

## Capacidades
- Generación de texto autoregresiva básica, limitada a un modelo base sin afinado instructivo.
- Predicción de continuación de tokens con vocabulario propio (ALEA SW64K) y token de inicio ID 0.
- Capacidad de enrutamiento condicional MoE: 2 expertos de 16 por token más rama compartida, integrada en la arquitectura de transformers (`qwen3_5_moe_text`).
- No dispone de entrenamiento de chat, tool calling, function calling ni modo de razonamiento (think).
- No dispone de capacidades de visión, audio ni multimodalidad.
- Soporte multilingüe no declarado; no disponible.
- Pensada como base para investigación experimental, no para uso conversacional.

## Casos de uso
- Investigación sobre dinámicas de entrenamiento MoE: reproducir el schedule smoothstep con los hashes publicados (manifiesto y visit tape) para validar curvas de pérdida frente a checkpoints `step-N` cada 10.000 updates.
- Ablación de tokenizadores: comparar el tokenizador ALEA SW64K con otros en tareas de continuation para medir el impacto de los 64.000 tokens y el token de inicio ID 0 en modelos de 431M parámetros.
- Estudio de eficiencia de enrutamiento: analizar qué expertos se activan con 2 de 16 rutas por token y rama compartida, útil para diseñar estrategias de balanceo de carga en MoE pequeños.
- Base para fine-tuning experimental: punto de partida (requiere trabajo adicional significante) para SFT sobre tareas concretas, con la salvedad de ser un modelo no terminado.
- Docencia y formación en arquitecturas MoE: el tamaño (13,8 GB en safetensors, 431M parámetros) es manejable para inspeccionar pesos, rutadores y expertos en un curso o laboratorio.
- Benchmarking de infraestructura: usar el checkpoint para validar pipelines de transformers 5.27.1, replicación de safetensors y APIs de endpoints compatibles antes de escalar a variantes mayores del mismo linaje.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en FP16/BF16: ~0,86 GB solo de pesos (431M parámetros), más overhead de activaciones y contexto en 2.048 posiciones; en la práctica < 2 GB en fp16.
- VRAM estimada con cuantización de 8 bits: ~0,43 GB de pesos, cifra orientativa no confirmada por la model card al no documentarse cuantizaciones.
- GPU recomendadas para inferencia: cualquier GPU consumer con ≥ 4 GB VRAM (RTX 3060, RTX 4060, RTX 4090); GPU de datacenter A100/H100 innecesarias por tamaño, sí útiles para reproducir el entrenamiento.
- Cabe en GPUs consumer sin problema por volumen de pesos; el cuello de botella está en el enrutamiento MoE y el tamaño del vocabulario (SW64K) que amplía la memoria del embedding.
- Opciones de despliegue: transformers (versión 5.27.1 recomendada por el autor), endpoints compatibles vía la API de Hugging Face (tag `endpoints_compatible`); llama.cpp, Ollama, vLLM o TGI no se han validado explícitamente para este modelo en la documentación disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de Alea Qwen 3.5 431M Foundations 125B ni de alternativas MoE del mismo linaje (variantes Qwen 3.5 MoE). Comparativa sobre parámetros y disponibilidad:

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Alea Qwen 3.5 431M Foundations 125B | 431M | 2.048 (entrenamiento) | no disponible | experimental base, no terminado |
| Alternativas MoE equivalentes de 400-500M | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |
| Alternativas densas 400-500M (p. ej. SmolLM2-360M) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo base no terminado: la model card advierte explícitamente de que pueden aparecer salidas incorrectas o repetitivas.
- Sin entrenamiento de chat ni alineamiento (no hay RLHF ni DPO documentados); no es apto para asistentes conversacionales.
- No se ha entrenado token de fin en los límites de registro; la longitud de generación debe limitarse explícitamente por parte del usuario.
- Token de inicio con ID 0: usar otro token como prompt degrada la calidad de la continuación.
- Requiere Transformers 5.27.1 y el tokenizador específico del checkpoint; usar otro tokenizador o versión puede romper la correspondencia de IDs.
- Licencia no disponible en Hugging Face: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso en producción.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe.
- Riesgo de alucinación y de sesgos no evaluados (no hay benchmarks ni análisis publicados).
- Checkpoint experimental de investigación, con 495 descargas y 1 like en el momento de la consulta: adoptar con cautela.
- El schedule usado es un schedule local corregido que puede diferir del valor por defecto del dataset público alea-foundations, según la model card.
- El estado del optimizador y las entradas de evaluación no están incluidos en el repositorio, lo que complica la reanudación exacta del entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/alea-institute/alea-qwen35-431m-foundations-125b
- Dataset alea-foundations: https://huggingface.co/datasets/alea-institute/alea-foundations/tree/72fdf8d33b9a870bfa828f67bf6d96cd8dd177c6
- Model card del checkpoint: https://huggingface.co/alea-institute/alea-qwen35-431m-foundations-125b/blob/main/README.md
- Resultados de búsqueda web devueltos por el buscador, sin relación con el modelo (Alea office, MathALÉA, Alea Online): https://www.aleaoffice.com/fr/, https://www.mathalea.fr/alea/, https://aleaonline.com/
