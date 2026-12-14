# AustinM731/glm-5.3-flash-iqr-v4-mtp

## Resumen

GLM-5.3-Flash IQR-V4 + Native MTP es una conversión cuantizada del modelo multimodal zai-org/GLM-5.3-Flash, publicada por el usuario AustinM731 en formato `.rad`, el contenedor propietario del motor de inferencia radiance orientado a GPUs AMD con arquitectura RDNA4 y stack ROCm. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue que empaqueta los pesos del modelo base en un único fichero de 162,60 GiB con cuantización mixta de 4 bits e int8, preservando la torre de visión y añadiendo una capa de decodificación especulativa nativa (MTP, multi-token prediction) correspondiente a la capa 45 del checkpoint original.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de cuantización agresiva sobre una arquitectura MoE con atención MLA y mecanismos DSA (DeepSeek Sparse Attention, por las siglas de sus indexadores), lo que permite ejecutar un modelo de gran tamaño en hardware de consumo profesional AMD. Por otro lado, incluye mediciones de throughput reales sobre 4× Radeon AI PRO R9700 en TP4 con `expert_tiered`, mostrando ganancias de entre el 22 % y el 79 % al activar la especulación MTP con 2 tokens.

El modelo resuelve el problema de servir un LLM multimodal de gran escala en un entorno AMD/ROCm sin depender de CUDA ni de formatos propietarios de NVIDIA. Su contexto declarado alcanza los 524.288 tokens, lo que lo sitúa en la gama de modelos de contexto largo para tareas de código, agentes y análisis documental extenso. La licencia MIT del artefacto facilita su integración comercial, aunque las condiciones del modelo base deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, indexadores DSA, proyecciones y estado KDA, conexiones mHC y torre de visión; capa MTP adicional para decodificación especulativa |
| Parametros totales | no disponible (el repo pesa 174,6 GB; el contenedor `.rad` ocupa 162,60 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (`max-model-len: 524288` en la configuración de referencia) |
| Tipos de cuantizacion | Expertos enrutados en 4 bits (IQR-V4, trellis computado `tcq=16`, `tcq_code=mad`, `fwht128`, una escala f32 por fila); lineales densos, expertos compartidos y MLA `q_a`/`kv_a`/`q_b`/`output` en int8 rotado (IQ8R, `group=256`, `fwht128`); resto en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (contenedor único del motor radiance); no se publican safetensors ni GGUF |
| Tamano del fichero | 162,60 GiB (`174.594.022.936` bytes), SHA-256 `e7dee9cd1a18808d281c0e2f9e3bd499a16e5ec50ad5b7c46dd8c83cf481153a` |
| Modelo base | zai-org/GLM-5.3-Flash (rev `46a050bec13002ad29ee795c16e61cf4fa3c4a9c`) |
| Contenedor base | animusnull/glm-5.3-flash-iqr-v4 (rev `a2d63477`), capas 0–44 y torre de visión preservadas byte a byte |
| Motor de inferencia | radiance (AMD RDNA4 / ROCm); requiere el PR StillDeadcode/radiance#661 para `num-speculative-tokens > 0` |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer de mezcla de expertos (MoE) con atención multi-head latente (MLA), indexadores DSA para atención dispersa, proyecciones y estado KDA, conexiones mHC y una torre de visión que habilita el pipeline image-text-to-text. Esta conversión no entrena ni ajusta el modelo: reutiliza las capas 0–44 y la torre de visión del contenedor `animusnull/glm-5.3-flash-iqr-v4` mediante `rad-convert --reuse --in-place`, y añade la capa 45 del checkpoint original de zai-org, que contiene 599 pesos `mtp.*` (576 expertos enrutados IQR-V4, 6 lineales IQ8R y 17 tensores BF16/F32). La receta de cuantización aplicada es `glm53-iqr-v4.recipe`.

La innovación técnica principal es la inclusión del cabezal nativo de predicción multi-token (MTP) como especulador serial, que permite decodificación especulativa sin un modelo borrador separado. Los expertos enrutados de las capas 3–45 se comprimen con códigos trellis computados de 4 bits, mientras que los lineales del tronco y del MTP usan int8 rotado (IQ8R) con grupo de 256 y transformada FWHT de 128 puntos. El resto de tensores (proyecciones y estado KDA, MLA `kv_b`, indexadores DSA, routers, normas, conexiones mHC, `eh_proj`, embeddings, `lm_head` y torre de visión) se conserva en BF16/F32. La caché KV se almacena en int8 (`kv-cache-dtype: i8`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 524.288 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de visión preservada del modelo base.
- Generación de código y matemáticas, si bien no se publican benchmarks específicos en la información disponible.
- Soporte de tool calling y function calling: la propia tabla de throughput incluye una celda `tool c1 512tok` que alcanza 124,9 tok/s con MTP=2, lo que evidencia uso en escenarios de herramientas.
- Razonamiento agéntico multi-paso, favorecido por el contexto largo y la especulación MTP.
- Decodificación especulativa nativa (MTP) con 1 a 3 o más tokens especulativos; se recomienda 2 en 4× R9700.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a sus 524.288 tokens de contexto, manteniendo coherencia en sesiones largas sin truncar el historial.
- Generación de código en producción: la celda `code c1 d32K-session` a 103,7 tok/s con MTP=2 demuestra viabilidad para autocompletado y generación en sesiones de 32K tokens, integrable en pipelines de CI/CD vía API compatible con el motor radiance.
- Agentes con tool calling: la celda `tool c1 512tok` alcanza 124,9 tok/s con MTP=2 (+78,9 % frente a baseline), lo que lo hace adecuado para orquestación de herramientas en bucles agénticos donde la latencia de decodificación es crítica.
- Análisis de documentos extensos con imágenes: al conservar la torre de visión y un contexto de 524K tokens, puede procesar informes, contratos o manuales técnicos con figuras y tablas en una sola pasada.
- Generación de JSON estructurado: la celda `json c8 512tok` logra 240,7 tok/s agregados con MTP=2, útil para extracción de datos y pipelines de enriquecimiento por lotes.
- Redacción asistida de prosa técnica: la celda `prose c16 512tok` alcanza 223,1 tok/s agregados, adecuada para generación de documentación a escala con múltiples secuencias concurrentes.
- Despliegue en infraestructura AMD on-premise: el contenedor `.rad` y el overlay Docker permiten servir el modelo en clústeres ROCm sin dependencia de CUDA, con TP4 sobre 4× R9700.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de throughput, sobre 4× Radeon AI PRO R9700 en TP4 `expert_tiered` con KV en int8, Radiance 2.3.0, `max-model-len: 524288`, `host-pool-mib: 65536` y `prefix-cache-mib: 8192`, con una carga de 36 celdas en bucle cerrado de 60 s por celda:

| Celda | k=0 (baseline) | MTP=2 | Ganancia |
|---|---:|---:|---:|
| `code c1 512tok` dec p50 | 69,4 tok/s | 106,5 tok/s | +53,5 % (2,26 tok/blk) |
| `code c1 d8K-session` dec p50 | 67,0 tok/s | 111,0 tok/s | +65,7 % (2,54 tok/blk) |
| `code c1 d32K-session` dec p50 | 65,9 tok/s | 103,7 tok/s | +57,4 % (2,35 tok/blk) |
| `prose c1 512tok` dec p50 | 70,2 tok/s | 97,2 tok/s | +38,5 % (2,01 tok/blk) |
| `json c1 512tok` dec p50 | 70,4 tok/s | 101,0 tok/s | +43,5 % (2,11 tok/blk) |
| `tool c1 512tok` dec p50 | 69,8 tok/s | 124,9 tok/s | +78,9 % (2,60 tok/blk) |
| `code c16 512tok` agg | 175,4 tok/s | 228,1 tok/s | +30,0 % |
| `prose c16 512tok` agg | 182,8 tok/s | 223,1 tok/s | +22,0 % |
| `json c8 512tok` agg | 186,2 tok/s | 240,7 tok/s | +29,3 % |
| `tool c8 512tok` agg | 159,1 tok/s | 237,1 tok/s | +49,0 % |

## Requisitos de hardware

- VRAM estimada: el contenedor pesa 162,60 GiB. En la configuración de referencia se reparte en TP4 sobre 4× Radeon AI PRO R9700 (32 GB cada una, 128 GB totales) con `placement: expert_tiered` y `host-pool-mib: 65536`, lo que implica uso de memoria host para parte de los expertos.
- GPU recomendadas: 4× AMD Radeon AI PRO R9700 es la configuración medida y validada. No hay datos publicados para otras GPUs.
- GPU de consumo: no cabe en una única GPU de consumo. Requiere al menos 4 GPUs RDNA4 de 32 GB o equivalente en un clúster ROCm.
- Opciones de despliegue: exclusivamente el motor radiance (RDNA4 / ROCm). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato `.rad` propietario. Para MTP se necesita el PR #661 o el overlay `docker.io/aml731/radiance:2.3.0-glm53-mtp` (`sha256:e6fdee6ef424302c67ac8c5e72947e3e1013da3f33f486a87004de0b0a640571`).
- Latencia y throughput: 65,9–70,4 tok/s en decodificación single-stream sin MTP; 97,2–124,9 tok/s con MTP=2. Agregado con concurrencia: 159,1–186,2 tok/s sin MTP y 223,1–240,7 tok/s con MTP=2.
- Memoria host: `host-pool-mib: 65536` (64 GiB) y `prefix-cache-mib: 8192` (8 GiB) en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware | Throughput publicado |
|---|---|---|---|---|---|---|
| AustinM731/glm-5.3-flash-iqr-v4-mtp | no disponible | 524.288 | `.rad` (radiance) | MIT | 4× AMD R9700 (ROCm) | 97–125 tok/s dec con MTP=2 |
| animusnull/glm-5.3-flash-iqr-v4 | no disponible | no disponible | `.rad` (radiance) | no disponible | AMD RDNA4 | no disponible |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | safetensors (original) | no disponible | GPU NVIDIA/AMD según motor | no disponible |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (Llama, Qwen, DeepSeek) en términos de parámetros, benchmarks o contexto, por lo que la comparativa se limita a los artefactos derivados del mismo modelo base.

## Limitaciones y advertencias

- El formato `.rad` es propietario del motor radiance y no es portable a otros motores de inferencia; no hay safetensors ni GGUF publicados.
- La decodificación especulativa MTP requiere el PR StillDeadcode/radiance#661, no incluido en la release oficial 2.3.0; sin él, debe servirse con `num-speculative-tokens: 0` y se pierden las ganancias de throughput.
- El modelo está diseñado y medido exclusivamente para AMD RDNA4 con ROCm; no hay validación en NVIDIA, Apple Silicon ni CPU.
- No se publican benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que no es posible evaluar la degradación introducida por la cuantización IQR-V4 de 4 bits frente al modelo base.
- No se declaran los idiomas soportados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación inherente a los LLM; no se documentan mitigaciones específicas en esta conversión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia MIT se aplica al artefacto de conversión, pero las condiciones del modelo base zai-org/GLM-5.3-Flash deben verificarse por separado antes de uso comercial.
- El uso de memoria host (`host-pool-mib: 65536`) implica que el rendimiento depende de la latencia y el ancho de banda de la RAM del servidor, no solo de la VRAM.
- El repositorio tiene solo 14 descargas y 2 likes en el momento de la ficha, lo que indica validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinM731/glm-5.3-flash-iqr-v4-mtp
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Contenedor base: https://huggingface.co/animusnull/glm-5.3-flash-iqr-v4
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- PR de soporte MTP: https://codeberg.org/StillDeadcode/radiance/pulls/661
- Overlay Docker: `docker.io/aml731/radiance:2.3.0-glm53-mtp` (`sha256:e6fdee6ef424302c67ac8c5e72947e3e1013da3f33f486a87004de0b0a640571`)
