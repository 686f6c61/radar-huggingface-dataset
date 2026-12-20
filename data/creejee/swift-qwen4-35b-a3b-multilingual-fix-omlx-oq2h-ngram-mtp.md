# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2h-ngram-mtp es una cuantización de 2 bits (formato propietario `oQh v2` / `oqh-trellis` v2) de un modelo Qwen4 MoE de 35B parámetros totales con 3B activos, orientada exclusivamente al motor MLX de Apple Silicon mediante la librería oMLX. El autor, CreeJee, parte de `Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp` y le injerta en una sola pasada los ajustes de razonamiento conciso de `ukisai/Swift-Qwen4-35B-A3B` y los parches anti-fuga CJK de `Baguvics` y `LPFchan v3.2`, manteniendo el 100 % de los expertos enrutados, la cabeza MTP, el encoder de visión y las tablas N-gram PLE en BF16 byte a byte idénticas al modelo base.

La particularidad técnica más destacable es la gestión de memoria: de los ~55,5 GB en disco, 41,0 GB corresponden a la tabla N-gram PLE en BF16, que con `SSD N-gram Offload` habilitado consume 0 GB de RAM residente. Los pesos realmente residentes son ~14,6 GB, lo que permite ejecutar un MoE de 35B en Macs con 24 GB de memoria unificada. El modelo es multimodal (pipeline `image-text-to-text`), está licenciado bajo Apache 2.0 y soporta decodificación especulativa mediante MTP (multi-token prediction).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención estándar + GDN, encoder de visión, cabeza MTP y tabla N-gram PLE |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2h (2-bit Trellis con kernel Metal oQh v2), tablas PLE en BF16, lm_head en 8-bit affine gs=64 |
| Idiomas soportados | Multilingüe (parches específicos anti-fuga CJK; coreano mencionado en tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (15 shards, formato oMLX oqh-trellis v2) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de tipo Qwen4 con 35B parámetros totales y 3B activos, que combina bloques de atención estándar con capas GDN (Gated Delta Network), un encoder de visión y una cabeza de predicción multi-token (MTP) para decodificación especulativa. El pipeline declarado es `image-text-to-text`, lo que confirma capacidades de visión. La cuantización `oQ2h` aplica Trellis de 2 bits sobre 130 unidades del tronco (`t6` Trellis) y 61 módulos en affine, con el `lm_head` promovido a 8-bit affine (gs=64). El injerto de los LoRA de Swift y de los parches anti-fuga se hizo en una sola pasada en FP32/FP64, con coseno mínimo de 0,999844 sobre las filas activas del tronco y 0,99879 en el `lm_head` (223.789 filas activas).

No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). Sí se detalla que la matriz de importancia se calculó con 1.024 muestras y una cobertura de expertos del 99,96 %. La tabla N-gram PLE (41,0 GB en BF16) se mantiene sin cuantizar para preservar la precisión en tokens raros, multilingüe y código, y se puede descargar a SSD en tiempo de ejecución. El repositorio incluye verificación estática de shards con SHA-256 de los tensores no modificados.

## Capacidades

- Generación de texto y razonamiento conciso (parche Swift injertado).
- Capacidades multimodales de visión: entrada de imagen y texto (`image-text-to-text`).
- Multilingüe con correcciones específicas anti-fuga de caracteres CJK y soporte de coreano.
- Decodificación especulativa mediante MTP (`mtp_enabled: true`), con ganancia de throughput en Apple Silicon.
- Precisión reforzada en tokens raros, código y multilingüe gracias a la tabla PLE en BF16 con offload a SSD.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en Mac con 24 GB de memoria unificada: el modelo residente ocupa ~14,6 GB, por lo que un MacBook con 24 GB puede ejecutar un MoE de 35B con cuantización 2-bit y offload de la tabla PLE a SSD.
- Asistente multimodal en escritorio: al ser `image-text-to-text`, permite describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas sin salir del equipo local.
- Generación de código asistida en local: la tabla PLE en BF16 preserva la precisión en tokens raros y de código, útil para autocompletado y revisión en entornos sin conexión.
- Traducción y procesamiento multilingüe: los parches anti-fuga CJK y el soporte de coreano reducen la contaminación de caracteres entre idiomas en pipelines de traducción.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP acelera la generación multi-token, adecuada para bucles de razonamiento iterativo en local.
- Evaluación de cuantizaciones extremas: útil para investigadores que comparan la degradación de un MoE de 35B a 2 bits frente a tiers superiores (oQ2.5h, oQ3h, oQ4h, oQ6h del mismo track).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de fidelidad de la cuantización (coseno mínimo 0,999844 en el tronco y 0,99879 en el `lm_head`) y una tabla de evaluación en vivo en Apple Silicon (`verification/omlx_oq3h_live_eval.json`) sobre un prototipo hermano oQ3h, pero los valores de tokens y velocidad aparecen truncados en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM residente estimada: ~14,6 GB para los pesos cuantizados; la tabla PLE de 41,0 GB en BF16 se descarga a SSD con `qwen4_ple_ssd_offload: true` y consume 0 GB de RAM.
- Memoria unificada recomendada: 24 GB o más en Apple Silicon.
- GPU: exclusivamente Apple Silicon con soporte Metal; no es compatible con GPUs NVIDIA ni con `mlx-lm` estándar ni con `Splash`.
- Software obligatorio: oMLX v0.8.6rc2+ (v0.8.7+ recomendado) con motor MLX in-process (`external_engine: None`), `trust_remote_code: true` y `mtp_enabled: true`.
- Opciones de despliegue: solo oMLX; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (la tabla de evaluación en vivo está truncada en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2h-ngram-mtp | 35B totales / 3B activos | no disponible | oQ2h (2-bit Trellis) | Apache 2.0 | MLX / oMLX únicamente |
| Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp | 35B / 3B | no disponible | oQ2h | no disponible | MLX / oMLX |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | no disponible | BF16 (base) | no disponible | MLX |
| CreeJee Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ3h-ngram-mtp | 35B / 3B | no disponible | oQ3h (3-bit Trellis) | Apache 2.0 | MLX / oMLX, ~18,2 GB residentes |

## Limitaciones y advertencias

- Formato propietario `oQh v2` (oqh-trellis): solo ejecutable con oMLX v0.8.6rc2+; incompatible con `mlx-lm` estándar, `Splash`, vLLM, llama.cpp, Ollama y TGI.
- Requiere activar obligatoriamente `qwen4_ple_ssd_offload`, `trust_remote_code` y `mtp_enabled`; sin ellos el modelo no funciona correctamente.
- La cuantización a 2 bits puede degradar el rendimiento en tareas sensibles a la precisión numérica; el autor ofrece tiers superiores (oQ2.5h a oQ6h) para mitigarlo.
- Dependencia de SSD para la tabla PLE: la latencia de acceso a disco puede afectar al throughput en tokens raros y multilingües.
- Riesgo de alucinación no evaluado en la información disponible; no hay benchmarks publicados.
- Sesgos conocidos: no documentados.
- Longitud de contexto: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las licencias de los modelos base y LoRA injertados no se detallan en la información proporcionada.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2h-ngram-mtp
- Modelo base principal: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp
- Base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA anti-fuga: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Tiers hermanos del mismo track: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ3h-ngram-mtp (y oQ2.5h, oQ4h, oQ6h)
