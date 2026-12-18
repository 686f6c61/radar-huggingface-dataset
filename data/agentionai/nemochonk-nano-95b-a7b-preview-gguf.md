# agentionai/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral AI, con 95.192.439.439 parámetros totales y 6,7B parámetros activos por token. Este repositorio concreto, publicado por AgentionAI, ofrece una conversión a formato GGUF de los pesos oficiales sin cuantización adicional: los expertos se mantienen en el formato MXFP4 original de Mistral bit a bit, las capas de atención pasan de FP8 a BF16 (ensanchado, no re-cuantizado) y el resto permanece en BF16.

El modelo combina capas gated delta-net con capas de atención dispersa (sparse attention), emplea 512 expertos con 10 activos por token y utiliza un vocabulario tekken de 262.000 tokens. Es un modelo solo de texto: esta versión no incluye proyector de visión ni cabezas de predicción multi-token (MTP). Su relevancia radica en que permite ejecutar los pesos oficiales de Mistral en llama.cpp, aunque requiere una build específica con el PR #35028, ya que la versión principal de llama.cpp todavía no soporta esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capas gated delta-net y capas de atención dispersa |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6,7B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos, copiados bit a bit), BF16 (atención ensanchada desde FP8 y resto de pesos) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other") |
| Formato de pesos | GGUF (dos shards: 44,5 GB + 13,5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE que mezcla capas gated delta-net (un mecanismo de estado recurrente lineal) con capas de atención dispersa. La capa MoE cuenta con 512 expertos, de los cuales se activan 10 por token, lo que da lugar a los 6,7B parámetros activos sobre un total de 95,2B. El vocabulario tekken alcanza los 262.000 tokens. La conversión a GGUF preserva los expertos en MXFP4 sin pérdida, ensancha las capas de atención de FP8 a BF16 y mantiene el resto en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificación especulativa; las cabezas MTP no están incluidas en esta conversión. El modelo base fue publicado por Mistral AI el 16 de diciembre de 2026 (commit `9cd610c3`).

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento con control de esfuerzo mediante el parámetro `reasoning_effort` de la plantilla de chat propia del modelo (requiere `--jinja`).
- Soporte de arquitectura MoE con activación dispersa (10 de 512 expertos).
- Modelo solo de texto: sin capacidades de visión, audio ni proyector multimodal.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades específicas de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en llama.cpp: ejecutar los pesos oficiales de Mistral en entornos locales compilando llama.cpp con el PR #35028 y lanzando `llama-server` con `--jinja` para aplicar la plantilla de chat.
- Generación de texto conversacional con control de razonamiento: usar el parámetro `reasoning_effort` de la plantilla para ajustar la profundidad de razonamiento según la tarea.
- Base para cuantizaciones propias: el GGUF sirve como fuente para `llama-quantize` y generar variantes más pequeñas adaptadas a hardware con menos VRAM.
- Despliegue en servidores con GPU de gran memoria: aprovechar los 6,7B parámetros activos por token para obtener throughput elevado en inferencia con MoE disperso.
- Evaluación de la arquitectura híbrida delta-net + atención dispersa: investigar el comportamiento de las capas recurrentes lineales frente a atención clásica en tareas de contexto.
- Integración en pipelines de generación de texto en producción que requieran pesos abiertos con licencia de ecosistema Mistral, sujeto a los términos comerciales de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 58 GB en el formato GGUF BF16/MXFP4 (dos shards de 44,5 GB y 13,5 GB), más overhead de contexto y KV cache.
- GPU recomendadas: no disponible de forma explícita; por el tamaño de pesos, se requiere hardware con al menos ~60-80 GB de VRAM (por ejemplo, A100 80GB, H100 80GB o configuraciones multi-GPU).
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en este formato; sería necesario generar cuantizaciones más pequeñas con `llama-quantize`.
- Opciones de despliegue: llama.cpp (build con PR #35028), `llama-server` con `--jinja`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el propio modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es la alternativa directa en formato original (no GGUF), con los mismos 95,2B parámetros totales y 6,7B activos.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| agentionai/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B | 6,7B | no disponible | Mistral 5 Ecosystem Open-Weight | GGUF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B | 6,7B | no disponible | Mistral 5 Ecosystem Open-Weight | pesos originales |

## Limitaciones y advertencias

- La versión principal de llama.cpp no puede cargar el modelo todavía; es obligatorio compilar con el PR #35028.
- Es un modelo solo de texto: no incluye proyector de visión ni cabezas MTP.
- La licencia Mistral 5 Ecosystem Open-Weight exige una licencia comercial separada de Mistral AI si se ofrece el modelo como servicio (Model-as-a-Service) o si la empresa supera los 1.000 millones de dólares de ingresos.
- La licencia obliga a incluir el aviso de copyright y permiso en cualquier copia.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.
- El tamaño de 58 GB limita el despliegue a hardware de gama alta o a cuantizaciones adicionales generadas por el usuario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Mistral AI: https://huggingface.co/mistralai
- llama.cpp PR #35028: https://github.com/ggml-org/llama.cpp/pull/35028
- llama.cpp: https://github.com/ggml-org/llama.cpp
- AgentionAI: https://huggingface.co/agentionai
