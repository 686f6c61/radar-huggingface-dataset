# kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave

## Resumen

Este repositorio contiene una conversión experimental de precisión mixta del modelo `Qwen/Qwen4-35B-A3B`, un modelo MoE multimodal de la familia Qwen4 desarrollado por Alibaba. La conversión la firma el usuario independiente kirillbilchenko mediante su herramienta MxWave, y no es una publicación oficial de Qwen ni de Alibaba. El objetivo es reducir el tráfico de memoria en inferencia manteniendo la calidad del checkpoint oficial en FP8: los expertos enrutados se cuantizan a MXFP4 y las capas que se leen en cada paso de decodificación (proyecciones Gated DeltaNet, atención completa y expertos compartidos) pasan a FP8.

El modelo base tiene 40.717.134.483 parámetros totales según los safetensors del repo, con 3B de parámetros activos por token (arquitectura MoE con 40 capas). El checkpoint cuantizado ocupa 69,1 GB en el repositorio, con unos 60,47 GiB de datos de tensores indexados, partiendo de 113,65 GB en BF16. La motivación técnica es clara: con solo 3B activos, los expertos MXFP4 leen unos 0,5 GB por token, de modo que los pesos de atención y Gated DeltaNet en BF16 se convierten en el cuello de botella de ancho de banda; pasarlos a FP8 elimina unos 1,4 GB de lecturas por paso.

Es relevante ahora por dos motivos. Primero, demuestra una ruta de despliegue práctica en hardware Blackwell de consumo profesional (DGX Spark, GB10/SM121) con el contenedor estándar `vllm/vllm-openai:qwen4`, sin kernels ni código de modelo personalizado. Segundo, publica métricas concretas de velocidad y calidad (unos 61 tok/s en un stream, +41 % frente al FP8 oficial; GSM8K 95,6 % frente a 96,4 %) que permiten evaluar el compromiso entre rendimiento y precisión. Es una release temprana y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con Gated DeltaNet y atención completa (qwen4_moe) |
| Parametros totales | 40.717.134.483 |
| Parametros activos | 3B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | 65.536 tokens en la configuración de lanzamiento documentada (max-model-len) |
| Tipos de cuantizacion | MXFP4 (E2M1 con escalas E8M0 por bloque de 32) en expertos enrutados; FP8 E4M3 en atención, GDN y expertos compartidos; BF16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas que combina capas de atención completa con capas Gated DeltaNet, e incluye una torre de visión (pipeline image-text-to-text) y una tabla de embeddings n-gram en BF16 (denominada PLE por Qwen y Engram en vLLM) de unos 41 GB. Los expertos enrutados se almacenan como bancos fusionados (`gate_up_proj` con las filas de gate primero, y `down_proj`). El checkpoint incluye además una cabeza MTP (multi-token prediction) para decodificación especulativa, actualizada a la revisión `c93e56b887` de Qwen, con solo los 31 tensores `mtp.*` reemplazados.

La cuantización la realiza MxWave. Para MXFP4 no se usa la escala máxima del bloque, sino una búsqueda de escala por minimización del error cuadrático de reconstrucción de pesos: para cada bloque se prueban exponentes de escala entre `floor(log2(p99.5 / 6)) - 4` y `floor(log2(p99.5 / 6)) + 1`, más el menor exponente que evita clipping, y se conserva el de menor MSE. Sobre 30.720 matrices de expertos esto da un SQNR medio de 18,90 dB (mínimo 17,39 dB), equivalente a un error relativo de pesos de aproximadamente el 11,35 %. No se usa calibración de activaciones, de routing ni basada en Hessian. Las capas FP8 usan redondeo al más cercano en E4M3 con una escala por canal de salida (`max(|row|) / 448`) y cuantización dinámica de activaciones por token en tiempo de ejecución; el SQNR medio de pesos FP8 es 31,69 dB (mínimo 31,57 dB) sobre 250 matrices. En runtime, los expertos usan la ruta W4A16 `MarlinExperts` y las capas FP8 la ruta W8A8 `CutlassFP8ScaledMMLinearKernel`. La conversión se ejecutó en streaming sobre una DGX Spark y tardó unos 8 minutos. Los datos de entrenamiento del modelo base no se detallan en la información disponible.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal imagen-texto: la torre de visión se conserva en BF16 y el pipeline es image-text-to-text.
- Generación de código y matemáticas: el checkpoint reporta GSM8K del 95,6 %, lo que indica competencia matemática sólida.
- Decodificación especulativa mediante cabeza MTP, con pesos actualizados a la última revisión de Qwen.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible explícitamente en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en estación de trabajo con GPU Blackwell: el checkpoint está pensado para ejecutarse en una DGX Spark (GB10/SM121) con el contenedor oficial de vLLM, lo que permite servir el modelo en local sin infraestructura de centro de datos.
- Servicio de inferencia multimodal de bajo coste: al mantener la torre de visión en BF16 y cuantizar solo el cuerpo del modelo, se puede usar para descripción de imágenes, respuesta a preguntas visuales y extracción de información de documentos en un único nodo.
- Evaluación de cuantización en producción: sirve como referencia para equipos que quieran medir el impacto de MXFP4 en expertos frente a FP8 en atención, con SQNR por matriz registrado en `mxwave-manifest.json`.
- Razonamiento matemático asistido: con GSM8K del 95,6 %, es adecuado para tutores o asistentes de resolución de problemas donde el coste por token importa.
- Prototipado de agentes con contexto largo: la ventana de 65.536 tokens configurada permite conversaciones multi-turno y documentos extensos en un solo nodo.
- Investigación en decodificación especulativa: la cabeza MTP incluida permite experimentar con draft heads y medir tasas de aceptación en vLLM.
- Despliegue con embeddings n-gram en disco: la tabla PLE/Engram de unos 41 GB puede mantenerse en disco con los flags de vLLM, lo que reduce la presión de VRAM en entornos con memoria limitada.

## Benchmarks y rendimiento

| Metrica | Este checkpoint | Qwen4-35B-A3B FP8 oficial | Condiciones |
|---|---:|---:|---|
| GSM8K | 95,6 % | 96,4 % | p = 0,13, diferencia no significativa |
| Throughput, 1 stream | ~61 tok/s | ~43 tok/s (implícito, +41 %) | DGX Spark, mismas settings |
| Throughput, 4 streams | 179 tok/s | ~152 tok/s (implícito, +18 %) | DGX Spark, mismas settings |

El checkpoint alternativo `Qwen4-35B-A3B-MXFP4-MxWave`, con atención en BF16, reporta GSM8K del 96,3 % y unos 51 tok/s. Las cifras de velocidad se midieron con la cabeza MTP anterior y no se han vuelto a medir tras la actualización del 2026-12-09. No hay datos publicados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 69,1 GB, con 60,47 GiB de datos de tensores indexados; el lanzamiento documentado usa `--gpu-memory-utilization 0.62`, lo que sugiere un dispositivo con memoria unificada amplia, no una GPU de consumo con VRAM dedicada.
- GPU probada: DGX Spark (GB10, SM121, arquitectura Blackwell).
- GPU recomendadas: Blackwell (GB10, B200) por las rutas Marlin y Cutlass FP8; no se documenta soporte en A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma que quepa en RTX 4090 (24 GB) ni similares; el tamaño del checkpoint lo hace inviable sin offloading agresivo.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (digest `sha256:63a160da...`); no se mencionan llama.cpp, Ollama ni TGI.
- Flags relevantes: `--enable-prefix-caching`, `--max-model-len 65536`, `--max-num-seqs 8`, `--kv-cache-dtype fp8`, `--disable-flashinfer-autotune`, `VLLM_USE_RUST_FRONTEND=1`.
- Latencia y throughput: ~61 tok/s en un stream y 179 tok/s en cuatro streams en una DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave | 40,7B totales / 3B activos | 65.536 | 95,6 % | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (FP8 oficial) | 40,7B totales / 3B activos | no disponible | 96,4 % | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-MXFP4-MxWave | 40,7B totales / 3B activos | no disponible | 96,3 % | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Release temprana y experimental: el propio autor la etiqueta como tal y advierte de que no es una publicación oficial de Qwen ni de Alibaba.
- Pérdida de calidad medible: el SQNR medio de los expertos MXFP4 es de 18,90 dB (error relativo de pesos del 11,35 %), y GSM8K baja 0,8 puntos frente al FP8 oficial, aunque la diferencia no sea estadísticamente significativa.
- Las cifras de velocidad no se han vuelto a medir tras la actualización de la cabeza MTP del 2026-12-09.
- Dependencia de hardware Blackwell: las rutas Marlin y Cutlass FP8 documentadas no garantizan funcionamiento en A100, H100 ni GPU de consumo.
- La tabla de embeddings n-gram de unos 41 GB exige gestión explícita de memoria o mantenerla en disco.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del modelo base.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; se heredan del modelo base.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B por si impone condiciones adicionales.
- No se documenta soporte de tool calling ni de agentes multi-paso en este checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint alternativo con atención BF16: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-MxWave
- Herramienta MxWave: https://github.com/kirillbilchenko/MxWave
