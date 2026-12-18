# botdevhq/Mistral-5-Nano-95B-MLX-48GB

## Resumen
Mistral-5-Nano-95B-MLX-48GB es una cuantización MLX de Mistral AI y NVIDIA (a través de la Nemotron Coalition) publicada por el usuario botdevhq, derivada del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de una arquitectura MoE de 95B de parámetros totales y 7B activos, cuantizada con el esquema BG4v3 a 2.0/2.0 bits por peso en todos los 512 expertos enrutados (sin poda de expertos ni calibración de tráfico), manteniendo el resto de tensores en precisión nativa. El objetivo es hacer viable la inferencia local en Macs Apple Silicon de 48 GB sin descarga a SSD.

El paquete ocupa 36.6 GB de repo, con 34.1 GiB de tensores totales y 31.0 GiB de pesos de texto (excluyendo la torre de visión Pixtral de 3.11 GiB). Incluye la cabeza MTP especulativa nativa de 3 pasos y está pensado para ejecutarse con botdevhq/mlx-serve. Su relevancia actual reside en demostrar que un MoE de 95B puede caber en memoria unificada de 48 GB manteniendo fidelidad razonable frente a la versión sin pérdida (79.16% de coincidencia Top-1 y 96.96% Top-5 en 1.449 posiciones evaluadas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MXFP8, GDP linear attention y cabeza MTP especulativa de 3 pasos |
| Parámetros totales | 95B (según nombre del modelo) |
| Parámetros activos | 7B (A7B, según nombre del modelo) |
| Longitud de contexto | No disponible explícitamente; se han verificado pruebas con 32K y 129K |
| Tipos de cuantización | BG4v3 trellis uniforme 2.0/2.0 bpw en los 512 expertos enrutados; resto de tensores en precisión nativa (MXFP8 y similares) |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento
El modelo base es un MoE desarrollado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition. La arquitectura combina capas MoE con 512 expertos enrutados por capa, una columna vertebral de atención MXFP8, GDP linear attention, embeddings y cabeza de salida no atados, routers, y una cabeza MTP (multi-token prediction) especulativa nativa de 3 pasos. La cuantización BG4v3 aplica compresión trellis uniforme de 2.0/2.0 bits por peso a los expertos enrutados sin calibración de tráfico, sin poda de expertos y sin sesgo de calibración, lo que permite que todas las capacidades multilingües, de código y razonamiento se preserven.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta ficha es la propia cuantización BG4v3, que reduce el modelo de 57.6 GiB a 34.1 GiB de tensores totales manteniendo la cabeza MTP intacta para decodificación especulativa. La torre de visión Pixtral (3.11 GiB) se omite en el arranque para servir solo texto.

## Capacidades
- Generación de texto en 50 idiomas, incluyendo multilingüe amplio (europeo, asiático, árabe, índico).
- Razonamiento y matemáticas (se mencionan pruebas de razonamiento y tareas de coding).
- Generación de código, con pruebas de 12 tareas de coding, razonamiento y herramientas.
- Soporte de tool calling y function calling (según la suite de 12 tareas evaluada).
- Decodificación especulativa nativa mediante cabeza MTP de 3 pasos.
- Modo de "effort" configurable (low y high) que afecta al rendimiento en tareas de razonamiento.
- Capacidad de visión: el modelo base incluye torre Pixtral, aunque esta ficha la omite en el arranque para servir solo texto.
- Razonamiento multi-paso y uso en agentes (se evalúan tareas de herramientas).

## Casos de uso
- Asistente de código local en Mac: el modelo puede generar y completar código con 35.9 tok/s en M4 Pro y 114.3 tok/s en M5 Ultra, integrándose en editores o pipelines locales sin depender de la nube.
- Atención al cliente multilingüe: con 50 idiomas soportados y contexto verificado de 32K, puede gestionar conversaciones multi-turno en varios idiomas desde un Mac de 48 GB.
- Procesamiento de documentos largos: las pruebas con 129K tokens plantados en M5 Ultra demuestran capacidad de recuperación de información en contextos extensos, útil para análisis de contratos o informes.
- Agentes autónomos con tool calling: la suite de 12 tareas de herramientas (11/12 en effort low) indica viabilidad para flujos de agente con llamadas a funciones en local.
- Prototipado de investigación en IA: permite experimentar con un MoE de 95B en hardware de consumo Apple Silicon, sin necesidad de GPUs de datacenter.
- Generación de código en CI/CD local: mediante mlx-serve y con MTP, puede servir como backend de generación en pipelines de integración en estaciones de trabajo Mac.
- Traducción y generación multilingüe: cobertura de 50 idiomas con pesos cuantizados que preservan todos los expertos, adecuado para tareas de traducción y generación en idiomas minoritarios incluidos en la lista.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| KL divergence (lower bound) vs Lossless | 0.1665 |
| Total variation (lower bound) vs Lossless | 0.1513 |
| Top-1 match vs Lossless | 79.16% |
| Top-5 match vs Lossless | 96.96% |
| Confident token flips (p >= 0.90) | 18/518 (3.47%) |
| Suite 12 tareas coding/reasoning/tool (effort low) | 11/12 (91.7%) |
| Suite 12 tareas coding/reasoning/tool (effort high) | 9/12 (75.0%) |
| Throughput solo Python MTP en M4 Pro 64 GB | 33.6 tok/s |
| Throughput code completion en M4 Pro | 35.9 tok/s |
| Throughput 4 chats concurrentes en M4 Pro | 47.2 tok/s |
| Throughput solo Python MTP en M5 Ultra | 107.5 tok/s |
| Throughput code completion en M5 Ultra | 114.3 tok/s |
| Throughput 8 chats concurrentes en M5 Ultra | 241.4 tok/s |
| Prefill en M4 Pro | ~91 tok/s |
| Prefill en M5 Ultra | 4,466 tok/s |
| Memoria wired tras carga MTP (M4 Pro) | 32.5 GiB |
| Memoria peak wired (M4 Pro, c=4) | 34.3 GiB |
| Memoria peak tras 129K (M5 Ultra) | 36.1 GiB |

## Requisitos de hardware
- VRAM/memoria unificada: 32.5 GiB wired tras carga MTP y 34.3 GiB peak en M4 Pro de 64 GB; se estima que cabe en un Mac de 48 GB con límite GPU por defecto (~36 GiB) a 32K de contexto, aunque no se ha verificado en hardware físico de 48 GB.
- GPU recomendadas: Apple Silicon M4 Pro (64 GB) y M5 Ultra (256 GB) verificados; no se ha probado en Macs de 48 GB reales.
- Cabe en GPU de consumo: sí, en Apple Silicon de 48 GB o superior (memoria unificada); no aplica a GPUs NVIDIA consumer por el formato MLX.
- Opciones de despliegue: botdevhq/mlx-serve (v26.12.4-botdev.6); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 30.8 a 35.9 tok/s solo MTP en M4 Pro; 107.5 tok/s en M5 Ultra; prefill de ~91 tok/s en M4 Pro (un prompt de 36K tarda ~6.6 minutos) y 4,466 tok/s en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-MLX-48GB | 95B totales / 7B activos | 32K verificado (129K en M5 Ultra) | Top-1 79.16% vs Lossless; 33.6 tok/s en M4 Pro | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX) |
| Mistral-5-Nano-95B-MLX-Lossless | 95B totales / 7B activos | No disponible | Referencia sin pérdida | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX) |
| Mistral-5-Nano-95B-MLX-48GB (64 GB BG4v3, referencia) | 95B totales / 7B activos | No disponible | Top-1 88.34% vs Lossless; 41.99 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX) |

No se dispone de comparativas con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias
- No se ha probado en hardware físico de Mac de 48 GB; el ajuste en 48 GB es una estimación basada en mediciones en M4 Pro de 64 GB.
- La fidelidad frente a la versión sin pérdida es limitada: 79.16% de coincidencia Top-1 y 3.47% de flips confiables, lo que puede afectar a tareas sensibles a la precisión.
- El prefill en M1 a M4 es lento (~91 tok/s en M4 Pro), con prompts largos que pueden tardar varios minutos.
- La torre de visión Pixtral se omite en el arranque para servir solo texto; no hay capacidades de visión en esta configuración.
- La licencia mistral-5-ecosystem-open-weight-license es "other" y puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE.md.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos no documentados en la información proporcionada.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a GPUs NVIDIA o AMD sin conversión.
- La cuantización BG4v3 es un esquema propio de Bot.dev; la compatibilidad con otras herramientas MLX no está garantizada.

## Enlaces
- Hugging Face: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-48GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Versión Lossless: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-Lossless
- Repositorio mlx-serve: https://github.com/botdevhq/mlx-serve
- Guía de configuración: https://bot.dev/local
