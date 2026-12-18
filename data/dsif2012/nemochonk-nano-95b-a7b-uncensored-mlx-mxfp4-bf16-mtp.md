# dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP es una conversión a formato MLX para Apple Silicon del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, a su vez una edición abliterated (eliminación direccional de rechazos en 72 tensores residuales densos de los bloques 8 a 35) del mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de un modelo híbrido MoE de 95.000 millones de parámetros totales con 7.000 millones activos, orientado a generación de texto y conversación.

La conversión preserva de forma bit-exacta los 14.336 expertos enrutados en MXFP4 nativo (512 expertos por capa MoE) y mantiene los pesos densos, GDP, DSA, embeddings y LM-head en BF16 original, además de conservar la cabeza MTP nativa de profundidad 3 para decodificación especulativa. El resultado ocupa 55,7 GiB en 13 shards y está pensado para ejecutarse en Mac con 96 GB de memoria unificada o más (128 GB ideal).

Su relevancia actual radica en que permite ejecutar localmente en Apple Silicon un modelo de 95B con arquitectura híbrida GDP/DSA y MoE de 512 expertos sin pérdida adicional de cuantización en los pesos densos, con soporte de decodificación especulativa MTP que eleva el throughput de decodificación hasta 1,38× respecto a la línea base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 32 capas GDP (`num_householder=3`) + 8 capas DSA (`topk=2048`, NoPE, MQA 16:1), 3-stream Wide Residual, 4 FFN densas con ReLU al cuadrado, 30 capas Latent MoE (512 expertos, top-10, latente de 768 dimensiones) |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (7.000 millones) |
| Longitud de contexto | No disponible de forma explícita; la arquitectura DSA con `topk=2048` y MQA 16:1 en 8 capas mantiene un crecimiento de KV cache muy reducido en contexto largo |
| Tipos de cuantizacion | MXFP4 en expertos enrutados (group_size=32, bits=4, E2M1 + UE8M0), BF16 en pesos densos, GDP, DSA, embeddings, router y LM-head |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiquetada como `other`) |
| Formato de pesos | Safetensors (MLX), 13 shards, 1.133 tensores, 55,7 GiB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que combina capas GDP (con `num_householder=3`), capas DSA (atención dispersa con `topk=2048`, sin codificación posicional y MQA 16:1) y capas Latent MoE con 512 expertos enrutados y top-10 activos sobre un espacio latente de 768 dimensiones. Incluye además un bloque 3-stream Wide Residual y cuatro FFN densas con activación ReLU al cuadrado. La cabeza MTP nativa (`mtp.*`) tiene profundidad 3 y su propia capa DSA con 512 expertos MXFP4 en Latent MoE, lo que habilita decodificación especulativa.

Esta build concreta no entrena el modelo: es una conversión de precisión del checkpoint OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (58,98 GiB, 60.861 tensores). Los 14.336 expertos enrutados se reempaquetan de forma bit-exacta desde OCP MXFP4 a `QuantizedSwitchLinear(..., mode="mxfp4", group_size=32, bits=4)` de MLX, con diferencia máxima absoluta de 0,0 frente a la referencia FP32. Los tensores del codificador de visión (`vision_encoder.*`, `patch_merger.*`, `vision_language_adapter.*`, unos 3,11 GiB) se omiten para inferencia solo de texto. El tokenizador es el original `tekken.json` con la plantilla de chat de Mistral V15, verificada token a token contra `mistral_common` V15. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en modo texto (la visión se omite en esta build).
- Razonamiento y matemáticas: no hay datos específicos publicados, aunque la arquitectura MoE de 512 expertos con 7B activos está diseñada para tareas de razonamiento.
- Generación de código: no disponible de forma explícita en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no disponibles; los idiomas soportados no están documentados.
- Decodificación especulativa mediante cabeza MTP nativa de profundidad 3 (compatible con oMLX; ignorada automáticamente por `mlx-lm` estándar).
- Comportamiento abliterated: responde a peticiones que el modelo original rechaza, al haberse eliminado la dirección de rechazo en 72 tensores residuales densos de los bloques 8 a 35.
- Atención dispersa DSA con `topk=2048` y MQA 16:1 en 8 capas, que reduce el crecimiento de la KV cache en contextos largos.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un modelo de 95B activando solo 7B por token en un Mac Studio con 96 GB o 128 GB de memoria unificada, aprovechando la cuantización MXFP4 nativa de los expertos y el formato MLX.
- Generación de texto de alta fidelidad: los pesos densos, embeddings y LM-head se mantienen en BF16 original, por lo que la calidad de las capas no expertas no sufre pérdida adicional de cuantización respecto al checkpoint de origen.
- Decodificación especulativa en producción local: con la cabeza MTP de profundidad 3 y el motor oMLX se alcanzan 95,8 tok/s en decodificación frente a 69,2 tok/s sin MTP (1,38×), adecuado para asistentes interactivos con baja latencia percibida.
- Procesamiento de contexto largo: la atención DSA con `topk=2048` y MQA 16:1 en solo 8 capas mantiene un crecimiento de KV cache muy pequeño; en la prueba needle-in-a-haystack con 2.751 tokens se midió un prefill de 1.547,7 tok/s y 53,2 tok/s de decodificación.
- Investigación sobre alineación y seguridad: al ser una edición abliterated, sirve para estudiar cómo se distribuye la dirección de rechazo en tensores residuales densos y cómo afecta la eliminación de esa dirección al comportamiento del modelo.
- Evaluación de arquitecturas híbridas GDP/DSA/MoE: útil para comparar el rendimiento de capas GDP con kernels Householder fusionados en Metal y de atención dispersa DSA frente a transformers densos en el mismo hardware.
- Despliegue de texto sin filtros en entornos controlados: para aplicaciones internas donde se requiere que el modelo no rechace peticiones legítimas que el modelo original declinaría, siempre con supervisión y cumplimiento de la licencia.

## Benchmarks y rendimiento

Datos medidos en un Apple Mac Studio M5 Max con 128 GB de RAM sobre la build `Uncensored-MXFP4-MXFP8-MTP` (no esta build BF16), con otros servicios en segundo plano residentes en la máquina:

| Motor / modo | Contexto | Prefill | Decode | Memoria Metal pico |
|---|---|---:|---:|---:|
| `mlx-lm` (PR #2203, línea base) | Corto | 105,8 tok/s | 72,8 tok/s | 50,3 GiB |
| `oMLX` (PR #6564, `mtp_enabled=False`) | Corto | — | 69,2 tok/s | 50,4 GiB |
| `oMLX` (`mtp_enabled=True, depth=1`) | Corto | — | 95,8 tok/s (1,38×) | 52,1 GiB |
| `oMLX` (`mtp_enabled=True, depth=2`) | Corto | — | 95,6 tok/s (1,38×) | 52,1 GiB |
| `oMLX` (`mtp_enabled=True, depth=3`) | Corto | — | 91,6 tok/s (1,32×) | 52,1 GiB |
| DSA needle-in-a-haystack (`S > topk=2048`) | 2.751 tok | 1.547,7 tok/s | 53,2 tok/s | — |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria unificada: 96 GB o más, con 128 GB como configuración ideal. El autor asume el límite de GPU wired por defecto de macOS (aproximadamente el 75 % de la RAM: 96 GB dan unos 72 GB y 128 GB unos 96 GB).
- Tamaño en disco: 55,7 GiB (13 shards) para esta build MXFP4 + BF16; la variante MXFP4 + MXFP8 ocupa 51,9 GiB.
- GPU recomendadas: Apple Silicon de gama alta (Mac Studio M5 Max de 128 GB fue la máquina de pruebas). No aplica a GPU NVIDIA o AMD: el formato es MLX y requiere Apple Silicon.
- ¿Cabe en GPU consumer? No en GPUs consumer convencionales; sí en Mac con memoria unificada de 96 GB o superior.
- Opciones de despliegue: `mlx-lm` (requiere el PR ml-explore/mlx-lm#2203 para soporte de la arquitectura NemoChonk, kernel Metal fusionado de GDP Householder y atención dispersa DSA) y `oMLX` (requiere jundot/omlx#6564, que añade decodificación especulativa MTP de profundidad 3 con rollback de estado GDP sin recómputo).
- Memoria Metal pico observada: 50,3 GiB con `mlx-lm` y 52,1 GiB con `oMLX` y MTP activado.
- Latencia y throughput: 72,8 tok/s de decodificación en `mlx-lm`; hasta 95,8 tok/s con MTP profundidad 1 en `oMLX`; prefill de 105,8 tok/s en contexto corto y 1.547,7 tok/s en la prueba DSA con 2.751 tokens.
- Conversión: el pipeline de conversión streaming mmap tardó unos 92 s en un M5 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP (esta build) | 95B totales / 7B activos | No disponible (DSA `topk=2048`) | MXFP4 expertos + BF16 densos | mistral-5-ecosystem-open-weight | Hugging Face, formato MLX |
| NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP | 95B totales / 7B activos | No disponible | MXFP4 expertos + MXFP8 densos | mistral-5-ecosystem-open-weight | Hugging Face, 51,9 GiB |
| NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP | 95B totales / 7B activos | No disponible | MXFP4 expertos + BF16 densos | mistral-5-ecosystem-open-weight | Hugging Face, 55,7 GiB |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (modelo base) | 95B totales / 7B activos | No disponible | Checkpoint original (58,98 GiB) | mistral-5-ecosystem-open-weight | Hugging Face |

No se dispone de datos de benchmarks de calidad ni de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint deriva de una edición abliterated: responde a peticiones que el modelo original rechaza. No debe desplegarse sin filtros a usuarios finales no confiables.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de calidad publicados.
- Idiomas soportados: no documentados.
- Licencia: mistral-5-ecosystem-open-weight (etiquetada como `other`); es responsabilidad del usuario cumplir sus términos para uso comercial.
- Solo texto: los tensores del codificador de visión se omiten en esta build, por lo que no hay capacidades multimodales.
- Exclusivo de Apple Silicon: requiere MLX y, para la arquitectura NemoChonk, los PRs ml-explore/mlx-lm#2203 y/o jundot/omlx#6564; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- Requiere memoria unificada de 96 GB o más; no cabe en GPUs consumer convencionales.
- Los benchmarks de throughput se midieron sobre la build MXFP4 + MXFP8, no sobre esta build MXFP4 + BF16, y con otros servicios residentes en la máquina, por lo que las cifras son orientativas.
- El recuento de parámetros del repositorio no está verificado por el autor de la ficha; el tamaño se infiere del checkpoint de origen y del tamaño del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build MXFP4 + MXFP8 (Uncensored): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- Build MXFP4 + MXFP8 (Preview): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP
- Build MXFP4 + BF16 (Preview): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2203
- PR de soporte en oMLX: https://github.com/jundot/omlx/pull/6564
- Licencia: LICENSE.md en el repositorio del modelo
