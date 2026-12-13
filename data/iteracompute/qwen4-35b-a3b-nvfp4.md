# IteraCompute/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización de precisión mixta del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por IteraCompute. Su objetivo es hacer viable la inferencia de un modelo MoE multimodal con contexto de hasta 1M de tokens en una única GPU de consumo de 32 GB, algo imposible con los pesos originales en BF16 (67,69 GiB residentes en GPU) o incluso con la versión oficial FP8 (36,96 GiB). La cuantización reduce los pesos en GPU a 24,58 GiB, dejando margen para la caché KV del modelo.

El checkpoint combina NVFP4 (W4A16) para las 30.720 matrices de expertos enrutados con BF16 nativo para todas las capas sensibles: atención lineal Gated DeltaNet, atención dispersa QSA, routers, expertos compartidos, LayerNorms, embeddings, `lm_head`, codificador de visión y tensores MTP de decodificación especulativa. La tabla PLE (Per-Layer N-gram Embedding) de 20B parámetros se cuantiza a FP8-E4M3 con la misma escala que la versión oficial FP8 y se descarga a RAM del host o SSD.

El modelo base es un transformer híbrido MoE con atención Gated DeltaNet y QSA, 56,8B parámetros totales (35B de backbone, 20B de PLE, 2B de MTP y visión) y capacidades image-text-to-text. Esta cuantización está pensada específicamente para GPUs Blackwell (RTX 5090) y despliegue con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet + QSA (sparse attention), multimodal (vision encoder de 27 bloques), MTP/NextN |
| Parametros totales | 40.717.134.483 (según safetensors); la model card describe 56,8B incluyendo PLE de 20B y MTP/visión de 2B |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (según la model card del autor) |
| Tipos de cuantizacion | NVFP4 E2M1 (group_size=16) W4A16 para expertos enrutados; FP8-E4M3 para tabla PLE; BF16 nativo para atención, visión, MTP, routers, embeddings y `lm_head` |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido que alterna 30 capas de atención lineal Gated DeltaNet con 10 capas de atención dispersa QSA (incluyendo un indexer). Incorpora 40 capas MoE con 256 expertos enrutados por capa y tres proyecciones por experto (`gate_proj`, `up_proj`, `down_proj`), además de expertos compartidos, routers, hyper-connections de 4 flujos y un codificador de visión de 27 bloques. Dispone de 31 tensores MTP/NextN para decodificación especulativa y de una tabla PLE (Per-Layer N-gram Embedding) de 20B parámetros repartida en 128 shards.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las fases de RLHF/DPO del modelo base en la información proporcionada. Esta publicación es exclusivamente una cuantización: no se ha reentrenado ningún peso. La innovación técnica del checkpoint es la estrategia de precisión mixta: NVFP4 con escalas de bloque FP8-E4M3 y escalas globales FP32 por experto (compartidas entre `gate_proj` y `up_proj` para los kernels MoE fusionados de vLLM), alcanzando 20,479 dB de SQNR en los expertos, 1,58 dB por encima de MXFP4. La tabla PLE se cuantiza a FP8 con escala escalar `0.005126953125`, idéntica a la versión oficial FP8. El proceso es reproducible desde el commit `849378c8db0d4537b7c6731738147378729d8920` del modelo base, con `SHA256SUMS` y scripts abiertos.

## Capacidades

- Generación de texto y razonamiento multilingüe (inglés, chino y otros idiomas).
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión de 27 bloques en BF16.
- Procesamiento de contexto largo: ventana de hasta 1M tokens gracias a la combinación de Gated DeltaNet y QSA.
- Decodificación especulativa mediante 31 tensores MTP/NextN preservados en BF16.
- Capacidad MoE con 3B parámetros activos por token, lo que reduce el coste computacional frente a un modelo denso equivalente.
- No se ha confirmado en la información disponible el soporte explícito de tool calling, function calling o flujos de agentes multi-paso del modelo base.

## Casos de uso

- Asistente documental de contexto largo: el modelo puede ingerir documentos de cientos de miles de tokens (hasta 1M) en una sola pasada, útil para análisis de contratos, expedientes o bases de código completas, sin necesidad de fragmentación.
- Procesamiento de documentos escaneados y capturas: al ser image-text-to-text, permite extraer y razonar sobre información de imágenes junto con texto en un mismo prompt.
- Despliegue en estación de trabajo con RTX 5090: investigadores que necesiten un modelo multimodal MoE de gran contexto en hardware de consumo pueden servirlo con vLLM en 32 GB de VRAM, con la tabla PLE en RAM o SSD.
- Prototipado de asistentes multilingües: cobertura de inglés y chino con comportamiento multilingüe, adecuada para aplicaciones de traducción asistida o atención al cliente bilingüe.
- Generación aumentada por recuperación (RAG) de gran escala: la ventana de 1M tokens permite insertar muchos fragmentos recuperados sin truncar, reduciendo la pérdida de contexto en pipelines RAG.
- Evaluación y benchmarking de cuantizaciones: sirve como referencia reproducible para comparar NVFP4 frente a MXFP4 y FP8 en tareas multimodales y de razonamiento sobre hardware Blackwell.
- Servicio de inferencia con decodificación especulativa: el soporte MTP en BF16 permite acelerar la generación en vLLM en escenarios de alto throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización: SQNR de pesos de expertos de 20,479 dB (NVFP4) frente a MXFP4, y preservación bit-exact de la tabla PLE FP8 respecto a la versión oficial.

## Requisitos de hardware

- VRAM estimada: 24,58 GiB de pesos residentes en GPU (16,89 GiB de expertos + 7,69 GiB de resto en BF16), más la caché KV. La model card indica aproximadamente 7,4 GiB de margen en una RTX 5090 de 32 GB.
- RAM/almacenamiento adicional: 19,07 GiB para la tabla PLE en FP8, que puede residir en RAM del host o descargarse a NVMe SSD con `--engram-config '{"disk_offload":true}'`.
- GPU recomendadas: RTX 5090 (32 GB, Blackwell) como objetivo principal; también válido en GPUs Blackwell de mayor VRAM. No es compatible de forma nativa con GPUs sin soporte NVFP4.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB. No cabe en GPUs de 24 GB o menos con esta configuración.
- Opciones de despliegue: vLLM (librería indicada por el autor), con kernels MoE fusionados y soporte NVFP4. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pesos en GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Qwen4-35B-A3B-NVFP4 | 40,7B (3B activos) | 1M | 24,58 GiB | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B (3B activos) | 1M | 67,69 GiB | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B (3B activos) | 1M | 36,96 GiB | Apache 2.0 | Hugging Face |
| IteraCompute/Qwen4-35B-A3B-MXFP4 | 40,7B (3B activos) | 1M | 23,64 GiB | Apache 2.0 | Hugging Face |

La diferencia clave entre las variantes es el equilibrio entre ahorro de VRAM y fidelidad: MXFP4 ocupa 0,94 GiB menos pero ofrece menor SQNR de pesos; FP8 oficial requiere al menos 48 GB de VRAM; BF16 exige 96 GB o múltiples GPUs.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión en los expertos enrutados (SQNR de 20,479 dB); puede degradar tareas sensibles a matices frente al modelo BF16.
- Requiere hardware Blackwell con soporte NVFP4; no es desplegable en GPUs Ampere, Ada o anteriores sin conversión adicional.
- La tabla PLE debe residir en RAM o SSD, lo que añade latencia de acceso y requiere planificación de memoria del host.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual de esta cuantización.
- Sesgos del modelo base no documentados en la información disponible; cobertura idiomática declarada limitada a inglés, chino y multilingüe genérico.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los datos de entrenamiento originales.
- No hay benchmarks publicados que confirmen el rendimiento en tareas downstream tras la cuantización; se recomienda evaluar en el caso de uso concreto antes de producción.
- El número de parámetros reportado por safetensors (40,7B) difiere de los 56,8B descritos en la model card, debido a que la tabla PLE se almacena en shards separados; tenerlo en cuenta al planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MXFP4: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-MXFP4
- Toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
