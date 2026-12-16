# IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF es una cuantización GGUF de la serie APEX publicada por IsValorum sobre el modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B. El modelo original es un Mixture of Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, derivado de la familia Qwen4, orientado a razonamiento "token-efficient" con etiquetas think y pipeline image-text-to-text (capacidad multimodal de entrada).

La ficha corresponde a la variante MicroPlus de la familia VAL-APEX, con un peso aproximado de 9,94 GiB en disco, cuantizaciones mixtas IQ2_XS e IQ2_XXS combinadas con capas de mayor precisión (Q4_K, Q5_K, Q6_K, Q8_0) y calibración mediante imatrix. Además, se ha aplicado una ablación nativa en BF16 sobre 32 tensores de proyección de salida (7 `attn_output`, 20 `ssm_out`, 5 `ffn_down_shexp`) mediante un transplante direccional de delta (`W_ThinkingCap + 1.6 * (W_ablit - W_base)`), con el objetivo de eliminar rechazos residuales duros.

Su relevancia radica en que permite ejecutar un MoE de 35B con solo 3B activos en hardware de consumo mediante llama.cpp y V-Agent, manteniendo el comportamiento de razonamiento del modelo base. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4; incluye tensores `ssm_out` y `ffn_down_shexp`, lo que sugiere componentes híbridos SSM/MoE |
| Parametros totales | 35B (según el identificador del modelo) |
| Parametros activos | 3B (según el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS, IQ2_XXS, Q4_K, Q5_K, Q6_K, Q8_0 (mapa por tensor auditado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 102,6 GB con múltiples variantes |
| Tamano de la variante MicroPlus | 9,94 GiB |
| Pipeline | image-text-to-text (entrada multimodal) |
| Modelo base | bottlecapai/ThinkingCap-Qwen4-35B-A3B |
| Cuantizado por | IsValorum |
| Calibracion | imatrix |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B totales con 3B activos por token. El mapa de tensores auditado del GGUF revela la presencia de tensores `ssm_out` (20 bloques afectados por la ablación) junto a `attn_output` (7 bloques) y `ffn_down_shexp` (5 bloques), lo que indica una arquitectura híbrida que combina atención clásica con capas de tipo state-space model (SSM) y expertos compartidos en la FFN. Los bloques de atención se distribuyen en el rango `blk.{3..39:4}` (10 bloques con paso 4).

El proceso de cuantización aplica precisión mixta: los tensores globales `output.weight` (Q6_K) y `token_embd.weight` (Q4_K) se mantienen en precisión relativamente alta, mientras que las proyecciones de atención (`attn_q`, `attn_k`, `attn_output`) usan Q5_K y Q8_0, y el resto del cuerpo se comprime a IQ2_XS/IQ2_XXS con calibración imatrix. La ablación se realizó en BF16 antes de cuantizar, mediante un transplante direccional de delta con factor 1.6 sobre 32 tensores de proyección de salida, eliminando rechazos duros residuales observados en pruebas locales sin degradar el razonamiento ni la precisión lógica según el autor. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (etiquetas think) y énfasis en eficiencia de tokens ("token-efficient", "efficient-thinking").
- Capacidad multimodal de entrada: pipeline image-text-to-text, admite imágenes junto a texto.
- Razonamiento lógico y matemáticas (según el autor, la ablación preserva la precisión lógica).
- Soporte de cuantización extrema (IQ2_XS/IQ2_XXS) para despliegue en hardware limitado.
- Ejecución local mediante llama.cpp (CUDA, Vulkan, CPU) y V-Agent.
- Comportamiento "abliterated": rechazos reducidos frente al modelo base.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Razonamiento local en portátiles con GPU de consumo: la variante MicroPlus de 9,94 GiB cabe en GPUs de 12-16 GB VRAM con cuantización IQ2, permitiendo ejecutar un MoE de 35B con 3B activos en equipos personales.
- Asistentes de escritorio con herramientas: mediante V-Agent (siete servidores MCP para ficheros, comandos, búsqueda web, navegador, descargas y Hugging Face), el modelo puede orquestar flujos de agente en Windows 10/11 sin telemetría ni cuenta.
- Análisis de imágenes con razonamiento: el pipeline image-text-to-text permite describir, extraer información o razonar sobre capturas y documentos escaneados en local.
- Investigación sobre ablación y seguridad: útil para estudiar el efecto del transplante direccional de delta en 32 tensores sobre la tasa de rechazos y la fidelidad de razonamiento.
- Evaluación de cuantizaciones extremas: caso de estudio para medir la degradación de un MoE 35B/3B al comprimirlo a IQ2_XS/IQ2_XXS con imatrix frente a Q4_K/Q8_0.
- Prototipado de pipelines de razonamiento token-efficient: el énfasis del modelo en ahorro de tokens lo hace adecuado para entornos con presupuesto de contexto o latencia ajustado.
- Despliegue offline en entornos sin conexión: llama.cpp con CUDA, Vulkan o CPU permite inferencia completamente local sin dependencias de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la variante MicroPlus: aproximadamente 9,94 GiB de pesos; con overhead de contexto y KV cache, se recomienda un mínimo de 12 GB VRAM para uso cómodo.
- Otras variantes de la familia: NanoPlus (11,57 GiB) y MiniPlus (14,39 GiB), orientadas a GPUs de 16 GB y 24 GB respectivamente.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090; también A100/H100 para despliegues de mayor concurrencia, aunque el modelo está optimizado para hardware de consumo.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más para MicroPlus; con 16 GB o más para NanoPlus y MiniPlus.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (Windows 10/11), y cualquier runtime compatible con GGUF; el autor menciona además los motores Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B VAL-APEX MicroPlus Abliterated (este) | 35B | 3B | no disponible | Apache 2.0 | GGUF IQ2_XS/IQ2_XXS + Q4-Q8 mixto, ablacionado, 9,94 GiB |
| ThinkingCap-Qwen4-35B-A3B VAL-APEX MiniPlus Abliterated | 35B | 3B | no disponible | Apache 2.0 | Misma familia, 14,39 GiB, mayor precisión |
| ThinkingCap-Qwen4-35B-A3B VAL-APEX NanoPlus Abliterated | 35B | 3B | no disponible | Apache 2.0 | Misma familia, 11,57 GiB, punto intermedio |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | Modelo original sin cuantizar ni ablacionar |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- La cuantización IQ2_XS/IQ2_XXS es extremadamente agresiva y puede degradar la calidad frente a Q4_K o superiores, especialmente en tareas de razonamiento largo o matemáticas.
- La ablación elimina rechazos de seguridad: el modelo puede generar contenido que el modelo base rechazaría; debe revisarse antes de uso en producción.
- El transplante direccional de delta con factor 1.6 no está validado por terceros; el autor afirma preservar el razonamiento, pero no hay benchmarks públicos que lo confirmen.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe consistente.
- Longitud de contexto no documentada: no se puede planificar el uso en escenarios de contexto largo sin verificarla empíricamente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la cadena de derivación deben verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria.
- El tamaño del repo (102,6 GB) refleja múltiples variantes; descargar solo el fichero GGUF deseado.
- Sin datos de sesgos conocidos ni de riesgo de alucinación medido.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante MiniPlus base: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MiniPlus abliterated: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus base: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante NanoPlus abliterated: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus base: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Mapa por tensor: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF/blob/main/tensor-map.tsv
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (releases): https://github.com/IsValorum/V-Agent/releases/latest
- Apoyo al autor: https://ko-fi.com/isvalorum
