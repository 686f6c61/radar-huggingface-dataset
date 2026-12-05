# Atlas3D/Qwen4-35B-A3B-GGUF

## Resumen

`Atlas3D/Qwen4-35B-A3B-GGUF` es una colección de cuantizaciones GGUF "zero-cleaved" del modelo `Qwen/Qwen4-35B-A3B`, publicada por Atlas3D en Hugging Face. El modelo base es un MoE multimodal (image-text-to-text) de aproximadamente 35,9 mil millones de parámetros totales, con 256 expertos enrutados por capa de los que 8 se activan por token, y una tabla de embebidos por capa (PLE) de 20,5 mil millones de parámetros que puede descargarse a RAM de CPU para reducir el consumo de VRAM a cero en ese componente.

La relevancia de esta ficha reside en el enfoque de ingeniería del release: todas las cuantizaciones mantienen los 256 expertos vivos por capa, imponen un suelo mínimo de 3 bits en los expertos MoE para evitar la "cliff" de INT2, y protegen en alta precisión la atención, el gated delta-net (GDN), los expertos compartidos, los routers y las proyecciones de salida. Según la model card, cada fichero fue verificado en GPU real antes de la publicación (perplejidad, recall factual, código Python ejecutable, cumplimiento de JSON, recuperación de agujas en contexto largo y ajuste exacto de VRAM). La licencia es Apache-2.0, heredada del modelo base, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con gated delta-net (GDN), 40 capas, 256 expertos enrutados por capa, 8 activos por token, expertos compartidos, tabla PLE por capa |
| Parametros totales | 35.896.231.808 (≈ 35,9 B, dato safetensors) |
| Parametros activos | no disponible (8 expertos enrutados activos por token; total activo por token no publicado) |
| Longitud de contexto | no disponible en la ficha base (los ejemplos usan 32.768 y 16.384 tokens; atlas-ingine hasta 49.152) |
| Tipos de cuantizacion | Atlas-Q4_K_M, Atlas-IQ4_XS, Atlas-Q3_K_M, Atlas-IQ3_M; tablas PLE en IQ4_NL y Q8_0; MTP en Q8_0; variante FP8 sin cuantizar vía atlas-ingine |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (trunks y tablas PLE); checkpoint origen en BF16; variante FP8 para atlas-ingine |

## Arquitectura y entrenamiento

La arquitectura combina un transformer MoE con 40 capas y 256 expertos enrutados por capa (8 activos por token) junto a un componente gated delta-net (GDN), lo que sugiere un diseño híbrido attention/SSM. Un elemento distintivo es la tabla de embebidos de tokens por capa (PLE, per-layer token embedding) de 20,5 mil millones de parámetros, que en este release se distribuye como ficheros independientes ("split PLE") que se cargan en RAM de CPU con 0 B de VRAM, separando así el trunk cuantizado del modelo.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no hay datos publicados en la información disponible. El trabajo de Atlas3D se centra en la posproducción: cuantización activación-calibrada con imatrix, conversión desde el checkpoint BF16 lossless con un commit fijado de `ggml-org/llama.cpp` (`c3e91d61a2`), y verificación en GPU de cada fichero antes del release. El motor `atlas-ingine` añade atención query-sparse (QSA) con un calendario de ensanchamiento (`128,512,2048,dense`) y recibos criptográficos "Verified Ledger".

## Capacidades

- Pipeline image-text-to-text: procesamiento de entrada multimodal (imagen + texto) y generación de texto conversacional.
- Generación de texto y código Python ejecutable (verificado en GPU según la model card).
- Cumplimiento estricto de formato JSON (raw JSON compliance), útil para salidas estructuradas.
- Recall factual y perplejidad validados por cuantización.
- Recuperación de información en contexto largo (needle retrieval) verificada.
- Compatibilidad con el motor `atlas-ingine` (atención query-sparse, QSA) y con el motor `Strata` de Niko1221 de forma drop-in.
- Módulo MTP (multi-token prediction) en Q8_0 para decodificación especulativa, incluido como fichero complementario.
- Soporte de tool calling / agentes: no disponible explícitamente en la información proporcionada (el tag "conversational" y el uso de `--jinja` en llama-server sugieren plantillas de chat estándar).

## Casos de uso

- Chatbot local en GPU de consumo: con `Atlas-Q4_K_M` en una RTX 3090/4090 (24 GB), el trunk queda 100 % residente en VRAM y la tabla PLE en RAM de CPU, permitiendo conversaciones multimodales sin servidores en la nube.
- Despliegue en GPU de 12 GB: `Atlas-IQ3_M` con offload de expertos MoE de capas superiores a CPU mantiene el pico de VRAM por debajo de 12 GiB, viable en una RTX 3060.
- Portátiles con 8 GB de VRAM: `Atlas-IQ3_M` con offload ampliado de expertos (o el modo nativo FP8 LRU de atlas-ingine con mmap a NVMe) permite inferencia local en hardware muy limitado.
- Agentes que exigen JSON estricto: la verificación de "raw JSON compliance" hace adecuado el modelo para pipelines que parsean salidas estructuradas sin postproceso tolerante.
- Búsqueda en documentos largos (RAG / needle retrieval): la verificación de recuperación en contexto largo lo hace apto para pregunta-respuesta sobre corpus extensos.
- Servidores de inferencia autosuficientes: `llama-server` con `--ple`, `Strata` o `atlas-ingine` permiten exponer endpoints OpenAI-compatibles en Linux o WSL2.
- Entornos con RAM de host restringida: `atlas-ingine` Stage-2A ofrece los pesos FP8 completos (56,03 GiB) con un RSS de host acotado a 1,80 GiB y recibos verificables, útil para auditoría de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta verificaciones cualitativas por fichero (perplejidad, recall factual, código Python ejecutable, JSON raw, needle retrieval de contexto largo y ajuste de VRAM), sin números concretos ni comparativas con otros modelos.

## Requisitos de hardware

- 24 GB de VRAM (RTX 3090, RTX 4090): `Atlas-Q4_K_M` (21,58 GiB, flagship) o `Atlas-IQ4_XS` (19,27 GiB, mejor para contexto largo); PLE en RAM de CPU (`PLE-Q8_0` con 64 GB de host o `PLE-IQ4_NL` con 32 GB).
- 16 GB de VRAM (RTX 4060 Ti 16G, RTX 5070 Ti): `Atlas-IQ4_XS` o `Atlas-Q3_K_M`, con `PLE-IQ4_NL` en CPU.
- 12 GB de VRAM (RTX 3060 12G, RTX 4070): `Atlas-IQ3_M` o `Atlas-Q3_K_M`, con offload de expertos MoE de las capas 18-39 a CPU (`-ot`), verificado ≤ 12 GiB de pico.
- 8 GB de VRAM (RTX 4060 Laptop 8G): `Atlas-IQ3_M` con offload ampliado (estimado ≤ 7,5 GiB, no medido en vivo) o modo nativo FP8 LRU de `atlas-ingine` con mmap a NVMe.
- RAM de host: 16-32 GB para `PLE-IQ4_NL` (10,73 GiB); 32-64+ GB para `PLE-Q8_0` (20,27 GiB).
- Despliegue: `llama.cpp` (Linux y Windows 10/11 vía WSL2, build con soporte `qwen4exp` y `--ple`), motor `Strata` de Niko1221, y `atlas-ingine` Stage-2A (FP8 completo, Linux y WSL2 verificados en sm_86 y sm_89; builds MSVC nativos de Windows no probados).
- Latencia y throughput: no disponibles (no se publican tokens/s ni métricas de latencia).
- Recomendaciones prácticas: en WSL2, guardar los modelos en ext4 nativo (`~/models/...`) y nunca en el montaje 9P de `C:`; en GPU de 12 GB con compositor de escritorio, reservar 1 GiB (`--pp-vram-cap-mb 11264`).

## Comparativa con modelos similares

| Caracteristica | Atlas3D/Qwen4-35B-A3B-GGUF | Qwen/Qwen4-35B-A3B (base) | Alternativas comparables |
|---|---|---|---|
| Parametros totales | ≈ 35,9 B (35.896.231.808) | ≈ 35,9 B | no disponible |
| Arquitectura | MoE 256 expertos/capa, 8 activos, GDN, PLE por capa | MoE 256 expertos/capa, 8 activos, GDN, PLE por capa | no disponible |
| Formato | GGUF cuantizado (3-4 bits) + PLE split + FP8 (atlas-ingine) | BF16 lossless (safetensors) | no disponible |
| Longitud de contexto | 16K-49K según configuración de despliegue | no disponible | no disponible |
| Licencia | Apache-2.0 | Apache-2.0 | no disponible |
| Diferencia clave | Cuantizaciones verificadas para GPUs de 8-24 GB, expertos 256/256 vivos, suelo 3-bit | Checkpoint original sin cuantizar | no disponible |

Nota: no se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría (rendimiento, benchmarks); los datos comparables no están disponibles.

## Limitaciones y advertencias

- La configuración de 8 GB de VRAM es estimada, no medida en vivo en este release; puede requerir ajustar el índice de capa inicial del offload si el compositor de escritorio reserva VRAM adicional.
- En Windows, los builds nativos MSVC CUDA de `atlas-ingine` no fueron probados; los caminos verificados son Linux y WSL2 con sm_86 y sm_89.
- El uso de WSL2 sobre el montaje 9P de `C:` degrada gravemente la carga de modelos; debe usarse ext4 nativo.
- Sesgos conocidos: no disponibles (no se documentan en la model card).
- Riesgo de alucinación: no se cuantifica en la información disponible; solo se reportan verificaciones de recall factual por fichero cuantizado.
- Idiomas soportados: no disponibles; no hay garantía explícita de rendimiento en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `Qwen/Qwen4-35B-A3B`.
- La variante FP8 completa requiere 56,03 GiB de pesos: sin `atlas-ingine` con streaming/LRU, no es viable en GPUs de consumo.
- Los trunks Q3/IQ3 imponen un suelo de 3 bits para evitar la degradación INT2, pero la pérdida de calidad respecto a Q4_K_M no está cuantificada numéricamente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor compatible Strata: https://huggingface.co/Niko1221/Strata
- llama.cpp (referencia upstream usada, commit `c3e91d61a2`): https://github.com/ggml-org/llama.cpp
- Paper, blog o demos adicionales: no disponibles
