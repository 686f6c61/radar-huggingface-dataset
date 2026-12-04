# bowmanslayer/Qwen4-35B-A3B-W4A16

## Resumen

Qwen4-35B-A3B-W4A16 es una cuantización comunitaria del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba Cloud. La publica el usuario bowmanslayer bajo licencia Apache-2.0 y su objetivo es hacer viable la inferencia de un modelo MoE de gran tamaño en hardware de consumo, concretamente en dos NVIDIA RTX 3090 (Ampere SM86) de 24 GB cada una mediante tensor parallelism de grado 2. Se trata de una cuantización W4A16: los expertos enrutados del MoE se almacenan en INT4 simétrico con group_size=32, mientras que el resto de componentes críticos permanecen en BF16 o en el FP8 oficial del modelo base.

El modelo conserva las capacidades del original: visión multimodal (pipeline image-text-to-text), tool calling nativo con parser `qwen4`, control de razonamiento mediante los parámetros `enable_thinking` y `reasoning_effort`, y una cabeza especulativa MTP (multi-token prediction) integrada. La arquitectura combina 40 capas de decoder más 1 capa MTP, con 256 expertos por capa y atención lineal Gated DeltaNet junto con Qwen Sparse Attention e indexer. El checkpoint ocupa 42,58 GiB en disco.

La relevancia de esta ficha radica en que demuestra que un MoE de 35B parámetros totales con visión y contexto de 262K tokens puede servirse en dos GPU consumer con un throughput de hasta 222 tok/s en decodificación de un solo stream. La clave técnica es el offload a RAM del host de la tabla PLE (N-gram) de 20,5 GB en FP8, leída mediante zero-copy CUDA UVA, lo que libera VRAM para caché KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet linear attention, Qwen Sparse Attention + indexer, 4-stream Hyper-Connections, vision tower y cabeza MTP especulativa |
| Parametros totales | 35B (33,0B en expertos enrutados + componentes compartidos) |
| Parametros activos | 3B (A3B, según nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens (262K) con KV cache FP8; 131K con KV BF16 |
| Tipos de cuantizacion | W4A16 INT4 simétrico group_size=32 en expertos enrutados; FP8 E4M3 en tabla PLE; BF16 en embed_tokens, lm_head, atención, routers, vision tower y MTP no-experto |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized), compatible con vLLM MarlinExperts |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 40 capas de decoder y 256 expertos por capa, de los cuales se activan 3B parámetros por token. Incorpora mecanismos poco habituales: atención lineal Gated DeltaNet combinada con Qwen Sparse Attention y un indexer dedicado, conexiones Hyper-Connections de 4 streams y una cabeza MTP que permite decodificación especulativa nativa. El pipeline es multimodal image-text-to-text, con una torre de visión que se mantiene intacta en BF16 en esta cuantización.

Esta versión W4A16 no reentrena ni modifica el comportamiento del modelo: es una cuantización post-entrenamiento. Los expertos enrutados se comprimen a INT4 simétrico con group_size=32 aplicando clipping óptimo MSE con ratio 11, empaquetados mediante compressed-tensors para ejecutarse de forma nativa en los kernels MarlinExperts de vLLM. La tabla PLE (N-gram) de 20,5 GB se reutiliza byte a byte desde la versión FP8 oficial del modelo base, distribuida en 128 shards más una escala global. El resto de pesos permanece en BF16. No se aplicaron modificaciones de seguridad ni de comportamiento respecto al modelo original safety-aligned. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o las etapas de RLHF/DPO del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking controlable mediante `enable_thinking` y `reasoning_effort`.
- Razonamiento matemático: 96,0% en GSM8K (n=50) medido en esta cuantización.
- Conocimiento general y profesional: 84,0% en MMLU-Pro y 74,0% en MMLU (n=50).
- Comprensión multimodal: pipeline image-text-to-text con soporte de hasta 4 imágenes por prompt en la configuración de despliegue recomendada (vídeo desactivado, `video:0`).
- Tool calling / function calling nativo con parser `qwen4` y `--enable-auto-tool-choice` en vLLM.
- Agentes y razonamiento multi-paso con parser de razonamiento dedicado (`qwen4`).
- Decodificación especulativa integrada mediante cabeza MTP, con configuración óptima de 2 tokens especulativos en 2× RTX 3090.
- Contexto largo de hasta 262K tokens con KV cache en FP8.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia técnica con documentos extensos: el contexto de 262K tokens permite ingerir manuales, bases de conocimiento o repositorios completos y mantener conversaciones multi-turno sin truncar, algo viable gracias a la caché KV de hasta 539.056 tokens en la configuración FP8.
- Análisis de imágenes en flujos de inspección o soporte: la torre de visión en BF16 sin cuantizar permite procesar hasta 4 imágenes por prompt para tareas de descripción, extracción de datos o diagnóstico visual.
- Agentes autónomos con tool calling: el parser `qwen4` y el soporte de function calling en vLLM permiten integrar el modelo en bucles de agente que invocan APIs, bases de datos o herramientas internas, con razonamiento multi-paso controlable.
- Generación de código en pipelines de CI/CD: con 230 tok/s de decodificación en modo código (MTP=2) sobre 2× RTX 3090, es adecuado para revisión automática de PRs, generación de tests o documentación técnica en entornos con hardware limitado.
- Despliegue on-premise con requisitos de privacidad: al caber en dos GPU consumer, permite servir un modelo multimodal de 35B en infraestructura propia sin depender de la nube, útil en sectores regulados.
- Investigación y evaluación de cuantizaciones: sirve como referencia reproducible para estudiar el impacto de W4A16 sobre un MoE multimodal, con benchmarks medidos y matriz de throughput publicada.
- Procesamiento por lotes de documentación mixta (texto e imagen): el throughput agregado de hasta 730 tok/s en 4 streams permite clasificar, resumir o extraer información de lotes de documentos con imágenes a coste contenido.

## Benchmarks y rendimiento

Capacidad evaluada con `enable_thinking=false`, seed 20261204, 50 preguntas por suite, en 2× RTX 3090 NVLink con TP=2:

| Benchmark | Qwen4-35B-A3B-W4A16 |
|---|---|
| GSM8K (n=50) | 96,0% (48/50) |
| ARC-Challenge (n=50) | 96,0% (48/50) |
| MMLU-Pro (n=50, 10-way) | 84,0% (42/50) |
| MMLU (n=50, 12 subjects) | 74,0% (37/50) |
| Media (n=200) | 87,5% |

Throughput en 2× RTX 3090 NVLink, TP=2, util=0.90, 512 tokens, modo no-thinking:

| Configuración | Capacidad KV | Prosa 1 stream (TTFT / decode) | Código 1 stream (TTFT / decode) | Agregado 4 streams (prosa / código) |
|---|---|---|---|---|
| PLE=cpu, MTP=0, BF16 KV | 310.583 | 60 ms / 132,4 tok/s | 57 ms / 132,5 tok/s | 424,3 / 428,2 tok/s |
| PLE=cpu, MTP=1, BF16 KV | 310.583 | 87 ms / 169,1 tok/s | 103 ms / 197,7 tok/s | 580,9 / 632,5 tok/s |
| PLE=cpu, MTP=1, FP8 KV, 262K | 539.056 | 84 ms / 192,6 tok/s | 77 ms / 194,7 tok/s | 595,5 / 639,0 tok/s |
| PLE=cpu, MTP=2, BF16 KV (pico) | 251.990 | 85 ms / 222,4 tok/s | 72 ms / 230,0 tok/s | 641,5 / 730,1 tok/s |
| PLE=cpu, MTP=2, FP8 KV, 262K | 431.983 | 86 ms / 209,8 tok/s | 76 ms / 216,0 tok/s | 502,0 / 680,6 tok/s |
| PLE=cpu, MTP=3, FP8 KV, 262K | 461.445 | 89 ms / 198,3 tok/s | 88 ms / 224,5 tok/s | 529,9 / 621,5 tok/s |

No se han publicado resultados de benchmarks frente a modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM: 12,33 GiB de pesos por GPU con TP=2 en 2× RTX 3090, dejando 6,8–10 GiB por GPU para caché KV (252K–539K tokens según configuración).
- GPU recomendadas: 2× RTX 3090 (Ampere SM86) con NVLink; sin NVLink requiere `NCCL_P2P_DISABLE=1` y `NCCL_CUMEM_ENABLE=0`. No se documenta compatibilidad con otras GPU en la información disponible.
- Consumer GPU: sí, en 2× RTX 3090. No cabe en una sola GPU consumer por el tamaño del checkpoint (42,58 GiB) y la tabla PLE de 20,5 GB.
- RAM del host: ≥64 GB con `--ulimit memlock=-1` para el modo `cpu_offload=true` de la tabla PLE; con menos de 48 GB libres, usar `--engram-config.disk_offload true` (streaming vía `os.preadv` y page cache de Linux).
- Despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`) con `--trust-remote-code`, `--tensor-parallel-size 2`, `--max-model-len 262144`, `--kv-cache-dtype fp8`, `--speculative-config` con método `mtp` y 2 tokens especulativos.
- Latencia y throughput: TTFT de 60–103 ms según configuración; decodificación de 132–230 tok/s por stream y hasta 730 tok/s agregados en 4 streams con MTP=2.
- Configuración óptima: MTP=2 es el punto dulce en 2× RTX 3090 (+68% en prosa y +74% en código respecto a MTP=0); MTP=3 degrada la prosa a 198,3 tok/s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, se puede comparar con el modelo base y su versión FP8 oficial:

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16 (este) | 35B totales / 3B activos | 262K | W4A16 INT4 + FP8 PLE | Apache-2.0 | Hugging Face, 2× RTX 3090 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | no disponible | FP8 E4M3 | Apache-2.0 | Hugging Face |

No se han publicado en la información disponible comparativas de rendimiento frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Cuantización no oficial: es una derivación comunitaria sin garantía, proporcionada AS-IS; no cuenta con el respaldo del equipo Qwen.
- Los benchmarks de capacidad se midieron con n=50 por suite (n=200 total), lo que implica un margen de error elevado y no permite comparaciones finas con otros modelos.
- El modo thinking está desactivado en las evaluaciones publicadas; el rendimiento en modo razonamiento no está documentado.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá de lo que ofrezca el modelo base.
- Riesgo de alucinación inherente al modelo base; la cuantización INT4 de los expertos puede introducir degradación adicional no cuantificada en tareas de nicho.
- Requiere hardware específico (2× RTX 3090 Ampere SM86) y configuración de offload de la tabla PLE; no se documenta funcionamiento en otras arquitecturas de GPU.
- El despliegue exige `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene auditar los ficheros antes de usarlo en producción.
- La configuración recomendada limita a 4 imágenes por prompt y desactiva vídeo (`video:0`); no se documenta soporte de vídeo.
- Sin NVLink, el rendimiento puede degradarse por la comunicación entre GPU; el autor indica variables de entorno alternativas pero no publica métricas para ese escenario.
- Licencia Apache-2.0 permite uso comercial, pero al ser una derivación cuantizada conviene conservar la atribución exigida por la sección 4b y verificar la licencia del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bowmanslayer/Qwen4-35B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 oficial (origen de la tabla PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
