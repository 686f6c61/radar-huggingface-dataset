# dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP es una conversión a formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario dsif2012. Se trata de un modelo de lenguaje híbrido MoE (Mixture of Experts) de 95.000 millones de parámetros totales con 7.000 millones activos por token, diseñado para inferencia en Apple Silicon mediante la librería MLX. La conversión preserva los 512 expertos enrutados por capa MoE en MXFP4 nativo sin pérdida (bit-exact) y mantiene el resto de pesos (densos, GDP, DSA, embeddings, LM-head) en BF16 original, además de conservar la cabeza MTP (Multi-Token Prediction) de profundidad 3 para decodificación especulativa.

El modelo base pertenece a la familia Mistral 5 y emplea una arquitectura híbrida que combina capas GDP (con `num_householder=3`), capas DSA (atención dispersa con `topk=2048`, NoPE y MQA 16:1), Wide Residual de 3 flujos, 4 FFN densos con squared-ReLU y 30 capas Latent MoE con 512 expertos y top-10. El repositorio ocupa 59,8 GB y está pensado para equipos Mac con 96 GB o más de memoria unificada, siendo 128 GB el escenario ideal.

Su relevancia radica en que permite ejecutar localmente en Apple Silicon un modelo de 95B con calidad cercana al original sin requerir re-cuantización adicional, gracias al empaquetado lossless de los expertos MXFP4 y a la integración con `mlx-lm` y `oMLX` para decodificación especulativa nativa con MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 32 capas GDP + 8 capas DSA, Wide Residual 3-stream, 4 FFN densos, 30 capas Latent MoE |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, group_size=32, bits=4) + BF16 (pesos no expertos) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (other) |
| Formato de pesos | safetensors (MLX), 13 shards, 1.133 tensores, 55,7 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de tipo Mixture of Experts con 95B parámetros totales y 7B activos. La arquitectura combina 32 capas GDP (con `num_householder=3`), 8 capas DSA (atención dispersa con `topk=2048`, NoPE y MQA 16:1), un bloque Wide Residual de 3 flujos, 4 FFN densos con activación squared-ReLU y 30 capas Latent MoE con 512 expertos enrutados, top-10 y dimensión latente de 768. La cabeza MTP nativa (`mtp_layers.0`, DSA + Latent MoE de 512 expertos MXFP4, `depth=3`) se conserva bajo el prefijo `mtp.*` para decodificación especulativa.

La conversión realizada por dsif2012 parte del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` (58,98 GiB, 60.861 tensores). Los expertos enrutados se reempaquetan sin pérdida desde OCP MXFP4 (`uint8` E2M1 + `uint8` UE8M0) a `QuantizedSwitchLinear(..., mode="mxfp4", group_size=32, bits=4)` de MLX, con una diferencia máxima absoluta de 0,0 frente a la referencia FP32. Los pesos no expertos (densos, GDP, DSA, embeddings, router, LM-head) se mantienen en BF16 original. Se omiten los tensores del codificador de visión (`vision_encoder.*`, `patch_merger.*`, `vision_language_adapter.*`, ~3,11 GiB) para inferencia solo de texto. El tokenizador original `tekken.json` y la plantilla de chat V15 de Mistral se conservan con coincidencia token a token verificada frente a `mistral_common` V15.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en modo solo texto (el codificador de visión se ha omitido en esta conversión).
- Razonamiento y matemáticas (capacidades heredadas del modelo base Mistral 5; sin benchmarks publicados en esta ficha).
- Generación de código (capacidad esperable del modelo base, no verificada con benchmarks en la información disponible).
- Decodificación especulativa nativa mediante la cabeza MTP de profundidad 3, compatible con `oMLX` (`jundot/omlx#6564`).
- Compatibilidad con `mlx-lm` (PR `ml-explore/mlx-lm#2203`) en modo baseline; `mlx-lm` ignora automáticamente `mtp.*` en `sanitize()`.
- Atención dispersa DSA con `topk=2048` y MQA 16:1, lo que reduce el crecimiento de la caché KV en contextos largos.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac Studio o MacBook Pro con 96-128 GB de memoria unificada: el modelo cabe en 55,7 GiB en disco y ronda los 50 GiB de memoria Metal en ejecución, lo que permite ejecutarlo en equipos Apple Silicon de gama alta sin GPU dedicada.
- Asistentes conversacionales de texto con contexto largo: la atención DSA con `topk=2048` y MQA 16:1 limita el crecimiento de la caché KV, lo que resulta adecuado para conversaciones multi-turno extensas en local.
- Decodificación especulativa con MTP en `oMLX`: la cabeza MTP de profundidad 3 permite acelerar la generación de tokens respecto a la decodificación autoregresiva estándar, con rollback de estado GDP sin recomputación.
- Sustitución de despliegues en la nube por inferencia local para cargas sensibles a privacidad: al ejecutarse íntegramente en el dispositivo, los datos no salen del equipo, lo que encaja en escenarios con requisitos de confidencialidad.
- Evaluación e investigación de arquitecturas híbridas GDP/DSA/MoE: el checkpoint conserva los pesos en BF16 y MXFP4 lossless, lo que permite estudiar el comportamiento de estas capas sin artefactos de cuantización adicional.
- Prototipado de pipelines de generación de texto con `mlx-lm`: el modelo funciona en modo baseline con `mlx-lm` sin necesidad de `oMLX`, lo que simplifica la integración en scripts y notebooks de investigación.
- Benchmarking de rendimiento en Apple Silicon: el repositorio publica mediciones de prefill y decode en Mac Studio M5 Max, lo que facilita comparar configuraciones de memoria y motores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia en Mac Studio M5 Max (128 GB) ejecutando la variante `Uncensored-MXFP4-MXFP8-MTP` (no exactamente este build, pero de la misma familia):

| Motor / Modo | Contexto | Prefill | Decode | Memoria Metal pico |
|---|---|---:|---:|---:|
| `mlx-lm` (`ml-explore/mlx-lm#2203`, baseline) | Corto | 105,8 tok/s | 72,8 tok/s | 50,3 GiB (54,0 GB) |
| `oMLX` (`jundot/omlx#6564`, `mtp_enabled=False`) | Corto | — | 69,2 tok/s | 50,4 GiB |

Nota del autor: durante las pruebas había otros servicios locales residentes en la máquina.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~50 GiB de memoria Metal en ejecución para el build de 55,7 GiB en disco; el autor asume el límite por defecto de GPU wired de macOS (~75% de la RAM: 96 GB → ~72 GB, 128 GB → ~96 GB).
- Equipos recomendados: Mac con 96 GB o más de memoria unificada; 128 GB es el escenario ideal según el autor.
- No cabe en GPUs consumer convencionales (RTX 4090 de 24 GB, etc.) en este formato MLX; el repositorio está orientado exclusivamente a Apple Silicon.
- Opciones de despliegue: `mlx-lm` (PR `ml-explore/mlx-lm#2203`, modo baseline) y `oMLX` (`jundot/omlx#6564`, con decodificación especulativa MTP nativa).
- Latencia y throughput: prefill de 105,8 tok/s y decode de 72,8 tok/s en `mlx-lm` sobre Mac Studio M5 Max; decode de 69,2 tok/s en `oMLX` con `mtp_enabled=False` (mediciones del autor con servicios en segundo plano activos).
- Variantes alternativas del mismo autor para otros tamaños de Mac: `oQ4e` (~54 GiB, 96/128 GB), `oQ3e` (~47 GiB, 64 GB), `oQ2e` (~36 GiB, 48/64 GB), con visión Pixtral y MTP nativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP (este) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight | Hugging Face (MLX, safetensors) |
| NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight | Hugging Face (MLX, safetensors) |
| NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight | Hugging Face (MLX, safetensors) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. Las diferencias conocidas son de precisión y tamaño en disco: MXFP4+BF16 (55,7 GiB) frente a MXFP4+MXFP8 (51,9 GiB), y variante Uncensored frente a Preview.

## Limitaciones y advertencias

- Esta conversión es solo de texto: se han omitido los tensores del codificador de visión (`vision_encoder.*`, `patch_merger.*`, `vision_language_adapter.*`, ~3,11 GiB), por lo que no soporta entrada de imágenes.
- Requiere soporte específico de arquitectura NemoChonk en `mlx-lm` (PR `ml-explore/mlx-lm#2203`) u `oMLX` (PR `jundot/omlx#6564`); no funcionará en versiones sin esos cambios.
- La decodificación especulativa MTP solo está disponible en `oMLX`; `mlx-lm` ignora `mtp.*` en `sanitize()` y funciona en modo baseline.
- Requiere Apple Silicon con 96 GB o más de memoria unificada; no es desplegable en GPUs NVIDIA/AMD en este formato.
- La licencia `mistral-5-ecosystem-open-weight` (categoría "other") impone restricciones que deben revisarse en `LICENSE.md` antes de uso comercial; no se detallan en la información disponible.
- El modelo base es una versión "Preview", por lo que puede presentar inestabilidades o comportamientos no definitivos respecto a versiones finales.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- El autor advierte de que las mediciones de rendimiento se realizaron con otros servicios locales residentes en la máquina, lo que puede afectar a los números publicados.
- El recuento de parámetros no está verificado por Hugging Face; el tamaño del repo (59,8 GB) no debe usarse para inferir VRAM directamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Uncensored MXFP4+MXFP8+MTP: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- Variante Uncensored MXFP4+BF16+MTP: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP
- Variante Preview MXFP4+MXFP8+MTP: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP
- Variante oQ4e (96/128 GB): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Variante oQ3e (64 GB): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Variante oQ2e (48/64 GB): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Colección de 6 modelos: https://huggingface.co/collections/dsif2012/nemochonk-nano-95b-a7b-mlx-mtp-6b24355420354b8287418de9
- PR de `mlx-lm`: https://github.com/ml-explore/mlx-lm/pull/2203
- PR de `oMLX`: https://github.com/jundot/omlx/pull/6564
- Repositorio `oMLX`: https://github.com/jundot/omlx
