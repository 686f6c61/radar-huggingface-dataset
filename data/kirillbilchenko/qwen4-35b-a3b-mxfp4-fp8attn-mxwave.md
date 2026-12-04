# kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave

## Resumen

Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave es una conversión experimental de precisión mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el desarrollador independiente kirillbilchenko mediante su herramienta MxWave. No se trata de un modelo entrenado desde cero, sino de una cuantización del checkpoint oficial de Qwen que combina pesos MXFP4 en los expertos enrutados y FP8 en las capas que se leen en cada paso de decodificación (proyecciones Gated DeltaNet, atención completa y expertos compartidos). El objetivo es reducir el tráfico de memoria durante la inferencia manteniendo la fidelidad numérica del modelo original.

El modelo conserva la arquitectura MoE multimodal del Qwen4-35B-A3B, con 40.717.134.483 parámetros totales y aproximadamente 3B activos por token, y está pensado para desplegarse en hardware Blackwell, concretamente en una DGX Spark (GB10/SM121) con vLLM. La motivación técnica es que, con solo 3B activos, los expertos MXFP4 leen unos 0,5 GB por token, por lo que la atención en BF16 se convierte en el principal coste de ancho de banda; pasarla a FP8 elimina alrededor de 1,4 GB de lecturas por paso.

Es relevante ahora porque demuestra una vía práctica de cuantización mixta compatible con el runtime estándar de vLLM (formatos compressed-tensors, sin kernels personalizados) y porque reporta mejoras medibles de throughput (~61 tok/s en un stream, +41% frente al FP8 oficial) con una degradación de GSM8K pequeña y no significativa estadísticamente. Se trata de una versión temprana y no oficial de Qwen ni de Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4-MoE) con Gated DeltaNet, atención completa, hiper-conexiones y torre de visión |
| Parametros totales | 40.717.134.483 |
| Parametros activos | ~3B (modelo A3B) |
| Longitud de contexto | 65.536 tokens (valor usado en los flags de lanzamiento de vLLM) |
| Tipos de cuantizacion | MXFP4 E2M1 con escalas E8M0 por bloque de 32 (expertos enrutados, W4A16); FP8 E4M3 con escalas por canal y activaciones dinámicas por token (W8A8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vllm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal con 40 capas, donde los expertos enrutados se almacenan como bancos fusionados (`gate_up_proj` con filas de gate primero, y `down_proj`). Incorpora capas Gated DeltaNet, atención completa, hiper-conexiones, una tabla de embeddings n-gram (PLE/Engram) de aproximadamente 41 GB en BF16, una cabeza MTP (multi-token prediction) y una torre de visión. El modelo procesa entradas image-text-to-text.

Esta versión no entrena el modelo: es una conversión de cuantización. Los expertos enrutados de las 40 capas se cuantizan a MXFP4 mediante una búsqueda de escala por reconstrucción MSE no ponderada (se prueban exponentes de escala alrededor de `floor(log2(p99.5/6))` y se elige el de menor MSE), alcanzando un SQNR medio de 18,90 dB (mínimo 17,39 dB) en 30.720 matrices. Las capas Gated DeltaNet (`in_proj_qkv/z`, `out_proj`), la atención completa (`q/k/v/o_proj`) y los expertos compartidos se convierten a FP8 E4M3 con una escala por canal de salida, logrando un SQNR medio de 31,69 dB. Se mantienen en BF16 exacto los routers, `in_proj_a/b`, el indexador QSA, las hiper-conexiones, la tabla n-gram, la cabeza MTP, embeddings, normas, cabeza de salida y torre de visión (1.386 tensores de paso en precisión de origen). La conversión se realizó en streaming sobre una DGX Spark en unos 8 minutos.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso con modo de pensamiento, soportado mediante el parser de razonamiento `qwen4` en vLLM (etiquetas think).
- Tool calling y function calling, con parser `qwen4` y `--enable-auto-tool-choice`.
- Decodificación especulativa mediante la cabeza MTP (`num_speculative_tokens: 1`).
- Procesamiento de imágenes a través de la torre de visión, conservada en BF16.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de contexto largo de hasta 65.536 tokens en la configuración probada.

## Casos de uso

- Despliegue en estaciones DGX Spark: el checkpoint está optimizado para GB10/SM121 y permite servir el modelo en una única máquina con vLLM, usando `--engram-config '{"disk_offload":true}'` para mantener la tabla n-gram de 41 GB en SSD y liberar memoria para la caché KV.
- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes y texto gracias a su ventana de 65.536 tokens y a la torre de visión en BF16, adecuado para soporte con capturas o documentos escaneados.
- Asistentes con tool calling: la integración con el parser `qwen4` y `--enable-auto-tool-choice` permite construir agentes que invocan APIs externas en pipelines de automatización.
- Razonamiento con decodificación especulativa: la cabeza MTP permite acelerar la generación en producción reduciendo el coste por token en cargas de razonamiento y código.
- Investigación en cuantización: el manifiesto `mxwave-manifest.json` con SQNR por matriz y la comparación con el FP8 oficial lo convierten en un caso de estudio para evaluar precisiones mixtas en MoE.
- Servicio de inferencia de bajo coste: con ~61 tok/s en un stream y 179 tok/s en 4 streams en una DGX Spark, es adecuado para prototipos y entornos de investigación que no justifican GPUs de datacenter.
- Procesamiento de documentos largos: la ventana de 65.536 tokens y el soporte image-text-to-text permiten resumir o extraer información de documentos extensos con imágenes intercaladas.

## Benchmarks y rendimiento

| Metrica | Este modelo (MXFP4 + FP8 attn) | Qwen4-35B-A3B FP8 oficial |
|---|---|---|
| GSM8K | 95,6% | 96,4% |
| Throughput 1 stream | ~61 tok/s (+41%) | referencia |
| Throughput 4 streams | 179 tok/s (+18%) | referencia |

La diferencia en GSM8K no es estadísticamente significativa (p = 0,13) según el autor. Como alternativa, la variante con atención en BF16 (`Qwen4-35B-A3B-MXFP4-MxWave`) reporta GSM8K 96,3% y ~51 tok/s. Mediciones realizadas en una DGX Spark con ajustes idénticos. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint indexado ocupa 60,47 GiB (64.931.014.136 bytes) frente a 113,65 GB en BF16; con la tabla n-gram de 41 GB en disco, la memoria en GPU se reduce considerablemente.
- GPU recomendadas: DGX Spark (GB10/SM121) es el hardware probado; arquitectura Blackwell en general. Otras GPU no están validadas en la información disponible.
- Cabe en GPU de consumo: no disponible; el modelo probado es una DGX Spark, no una GPU de consumo convencional.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (commit sha256 indicado en la model card), backend MoE `marlin`, `--kv-cache-dtype fp8`, `--gpu-memory-utilization 0.62`, `--max-num-seqs 8`, `--max-model-len 65536`, `--disable-flashinfer-autotune`.
- Latencia y throughput: ~61 tok/s en un stream y 179 tok/s en 4 streams en una DGX Spark; la decodificación especulativa MTP está habilitada en la configuración recomendada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave | 40,7B totales / ~3B activos | 65.536 | 95,6% | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-MXFP4-MxWave (BF16 attn) | 40,7B totales / ~3B activos | no disponible | 96,3% | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B FP8 oficial | 40,7B totales / ~3B activos | no disponible | 96,4% | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Versión temprana y experimental: el propio autor la etiqueta como "early release"; no es una publicación oficial de Qwen ni de Alibaba.
- Degradación pequeña de calidad: GSM8K baja de 96,4% a 95,6% frente al FP8 oficial; aunque no es significativa estadísticamente, debe tratarse como un intercambio.
- Dependencia de hardware específico: probado únicamente en DGX Spark (GB10/SM121); el rendimiento en otras GPU no está validado.
- Requiere la imagen de vLLM `vllm/vllm-openai:qwen4` y flags concretos (`--moe-backend marlin`, `--kv-cache-dtype fp8`, `--engram-config`); sin ellos el motor puede no encontrar espacio para la caché KV.
- La tabla n-gram de 41 GB debe offloadearse a disco; sin ello ocupa memoria del sistema.
- Sesgos conocidos: no disponible en la información proporcionada; se heredan los del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados: no disponible.
- Licencia apache-2.0, que permite uso comercial, pero al ser una conversión no oficial conviene verificar la licencia del modelo base y la procedencia de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con atención en BF16: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-MxWave
- Repositorio de la herramienta MxWave: https://github.com/kirillbilchenko/MxWave
