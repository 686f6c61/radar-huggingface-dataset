# karwin7664/BX-NemoChonk-Flash-422B-Pruned-MXFP4

## Resumen

BX-NemoChonk-Flash-422B-Pruned-MXFP4 es una conversión a GGUF v3 del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario karwin7664. Se trata de un modelo multimodal (image-text-to-text) de arquitectura MoE con componentes híbridos (referencias a SSM y a un "DSA indexer"), podado por neuronas muertas y cuantizado en MXFP4 para los expertos enrutados y en Q8_0 para el backbone denso. El autor indica una reducción de 67,15B parámetros (16,31% de neuronas muertas) mediante poda ragged pad64 por experto.

El modelo está orientado específicamente a hardware Blackwell (sm_120a / sm_121a) y a un runtime propietario denominado BlackwellXceed, con soporte de offload híbrido CPU (AVX2/FMA) para configuraciones de una sola RTX 5090 de 32 GB más RAM de sistema. Incluye dos sidecars: uno de MTP (multi-token prediction) para decodificación especulativa y otro de visión basado en un encoder Pixtral de 30 capas en BF16.

Su relevancia es limitada y experimental: el repositorio tiene 0 descargas y 0 likes, el recuento de parámetros no está verificado y la licencia es una licencia "other" específica del ecosistema Mistral 5. Debe tratarse como una conversión de terceros no oficial, no como un lanzamiento validado del desarrollador original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con componentes híbridos (referencias a SSM y a DSA indexer); encoder de visión Pixtral de 30 capas |
| Parametros totales | No disponible de forma verificada. El nombre del modelo indica 422B y 24B activos, pero el recuento no está verificado y no debe inferirse de él |
| Parametros activos | No disponible de forma verificada (el nombre sugiere A24B) |
| Longitud de contexto | No disponible (el ejemplo de arranque usa --ctx 16384, que es un parámetro de configuración, no una especificación del modelo) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, GGUF type 39), Q8_0 (backbone denso), BF16 (sidecar de visión, ssm_alpha/beta, DSA indexer), F32 (norms, router, ssm_conv1d, ssm_a, ssm_dt.bias, wide_res_*) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF v3, 11 shards para el modelo principal, más sidecars MTP y Vision |

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE con componentes híbridos: aparecen tensores de tipo SSM (ssm_alpha, ssm_beta, ssm_conv1d, ssm_a, ssm_dt.bias), un "DSA indexer" en BF16 y capas MoE con expertos enrutados (ffn_up_exps, ffn_down_exps, ffn_gate_inp, exp_probs_b.bias) con activación ReLU². No se proporcionan detalles sobre el número de capas, dimensión oculta, número de expertos, tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Toda esa información figura como no disponible.

La contribución de esta conversión es el post-procesado: poda de neuronas muertas por experto (detección de filas nulas en w1 o columnas nulas en w2, incluyendo +0.0 y -0.0 en los nibbles), compactación a ceil_64(n_alive) con un tensor I32[512] de índices por capa, y cuantización MXFP4 de los expertos enrutados. El autor afirma que w1 queda bit-exacto (0.0000000 de error) mediante reordenación de nibbles interleaved a SplitHalf32, y que w2 queda bit-exacto en los 5.166 expertos no podados, con SQNR mínimo de 26,97 dB y coseno mínimo de 0,99925 en los expertos compactados de capas tempranas. El backbone denso se cuantiza a Q8_0 con un SQNR declarado de ~45,3 dB. Estas cifras son afirmaciones del autor y no se han verificado de forma independiente.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text, etiqueta "conversational").
- Procesamiento de imágenes mediante el sidecar de visión Pixtral de 30 capas en BF16 (3,16 GiB).
- Decodificación especulativa mediante el sidecar MTP (multi-token prediction), de 5,85 GiB.
- Ejecución de expertos MoE en MXFP4 con kernels nativos de tensor cores Blackwell (mma.m16n8k64.kind::mxf4nvf4) y GEMV de decodificación con cvt.rn.f16x2.e2m1x2.
- Offload híbrido CPU con AVX2/FMA sin copia para VRAM limitada.
- Caché LRU dinámica de expertos calientes en VRAM sobre capas ragged.
- No se documenta en la información disponible: soporte de tool calling o function calling, capacidades de agentes, razonamiento multi-paso explícito, modo de pensamiento con etiquetas think, audio, ni lista de idiomas soportados.

## Casos de uso

- Inferencia multimodal en una sola RTX 5090 de 32 GB: el backbone denso en Q8_0 ocupa ~15,13 GiB de VRAM más 1,46 GiB de embeddings en host, lo que deja margen para caché KV, expertos MXFP4 calientes y el sidecar MTP residente en VRAM. Es el escenario para el que el autor diseñó explícitamente la conversión.
- Despliegue en DGX Spark o RTX PRO 6000: el runtime BlackwellXceed aprovecha los tensor cores FP4/MXFP8 nativos, con 1.677 TFLOPS declarados en prefill para el MoE enrutado y 838 TFLOPS en prefill MXFP8 para el backbone denso.
- Servicio de chat con imágenes: el pipeline image-text-to-text y el sidecar Pixtral permiten atender consultas sobre imágenes en un endpoint HTTP (el ejemplo de arranque expone el puerto 8080 con --host 0.0.0.0).
- Decodificación de baja latencia en generación larga: el sidecar MTP con --draft 3 permite decodificación especulativa para reducir el coste por token en escenarios de streaming.
- Evaluación comparativa de poda de neuronas muertas: el modelo sirve como caso de estudio reproducible de poda ragged pad64 por experto, con checksums SHA-256 y manifest incluidos para verificar la integridad de la conversión.
- Investigación sobre cuantización MXFP4 en MoE: los datos de SQNR y coseno por capa permiten analizar el impacto de la cuantización de 4 bits en expertos enrutados frente al backbone denso en Q8_0.
- No se recomienda su uso en producción sin validación propia: el repositorio tiene 0 descargas, el recuento de parámetros no está verificado y el runtime requerido (BlackwellXceed) es específico y no estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de fidelidad de la conversión (error bit-exacto de w1, SQNR mínimo de 26,97 dB en w2 compactado, coseno mínimo de 0,99925, SQNR de ~45,3 dB en el backbone Q8_0) y cifras de rendimiento teórico de hardware (1.677 TFLOPS en prefill MXFP4, 838 TFLOPS en prefill MXFP8), que no son benchmarks de calidad del modelo.

## Requisitos de hardware

- Tamaño en disco: 184,20 GiB (197,78 GB) para el modelo principal en 11 shards, más 5,85 GiB del sidecar MTP y 3,16 GiB del sidecar de visión. El repositorio completo ocupa 207,5 GB.
- VRAM del backbone denso: ~15,13 GiB en GPU más 1,46 GiB de embeddings en RAM de host (frente a ~28,0 GiB del BF16 oficial, según el autor).
- VRAM total: no es posible determinarla de forma fiable porque el recuento de parámetros no está verificado y los expertos MoE se cargan dinámicamente. El autor plantea un escenario de una RTX 5090 de 32 GB con offload híbrido a RAM de host, lo que implica que el modelo completo no cabe en 32 GB de VRAM.
- GPU recomendadas: RTX 5090 (32 GB), DGX Spark y RTX PRO 6000, todas con arquitectura Blackwell (sm_120a / sm_121a). Los kernels MXFP4 nativos requieren estas arquitecturas.
- GPU de consumo: solo cabe parcialmente en una RTX 5090 mediante offload híbrido CPU; no hay datos para GPUs Ampere o Ada, y los kernels nativos no están disponibles en ellas.
- Opciones de despliegue: el autor indica exclusivamente el runtime BlackwellXceed (comando "vx serve"). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se citan cifras teóricas de tensor cores, no medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-NemoChonk-Flash-422B-Pruned-MXFP4 | No verificado (nombre: 422B totales, 24B activos) | No disponible | GGUF v3 (MXFP4 + Q8_0) | mistral-5-ecosystem-open-weight-license | Repositorio de terceros, 0 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | No disponible | No disponible | No disponible | No disponible | Modelo base oficial referenciado |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (MoE multimodal de gran tamaño en GGUF) para establecer una comparativa con datos verificables. La única referencia sólida es el modelo base del que deriva esta conversión.

## Limitaciones y advertencias

- Conversión de terceros no oficial: el autor es karwin7664, no mistralai, y el repositorio tiene 0 descargas y 0 likes. No hay validación independiente de la calidad tras la poda y la cuantización.
- Recuento de parámetros no verificado: la propia información de Hugging Face advierte de que no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Dependencia de hardware y runtime propietarios: los kernels MXFP4 nativos requieren Blackwell (sm_120a / sm_121a) y el despliegue se documenta solo con BlackwellXceed. No hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Riesgo de degradación por poda: aunque el autor declara error bit-exacto en w1 y en w2 no podado, los expertos compactados de capas tempranas presentan un SQNR mínimo de 26,97 dB y coseno de 0,99925, lo que implica pérdida de fidelidad no nula. No hay benchmarks de calidad que cuantifiquen el impacto en tareas reales.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar un rendimiento multilingüe concreto.
- Restricciones de licencia: la licencia es "mistral-5-ecosystem-open-weight-license" (etiquetada como "other"), con un archivo LICENSE.md en el repositorio. No se detallan en la información disponible las condiciones de uso comercial, por lo que deben revisarse antes de cualquier despliegue en producción.
- Tamaño del repositorio: 207,5 GB, lo que exige almacenamiento considerable y descarga de 11 shards más dos sidecars.
- Ausencia de datos de entrenamiento, contexto e idiomas: impide evaluar si el modelo es adecuado para tareas de contexto largo o multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-NemoChonk-Flash-422B-Pruned-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face (no se proporciona URL directa en la información disponible)
- Checksums: SHA256SUMS.txt y manifest.json en el repositorio de Hugging Face (no se proporcionan URL directas en la información disponible)
