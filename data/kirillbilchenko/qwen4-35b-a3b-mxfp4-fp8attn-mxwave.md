# kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave

## Resumen

Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave es una conversión experimental de precisión mixta del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por kirillbilchenko mediante la herramienta MxWave. El modelo base, de arquitectura MoE con atención híbrida, cuenta con aproximadamente 40.700 millones de parámetros totales y unos 3.000 millones activos por token, e incorpora una torre de visión que lo habilita para tareas image-text-to-text. Esta conversión no es un lanzamiento oficial de Qwen ni de Alibaba.

El objetivo de la conversión es reducir el tráfico de memoria durante la decodificación en hardware Blackwell (DGX Spark, GB10/SM121). Los expertos enrutados se cuantizan a MXFP4 (W4A16) y las capas que se leen en cada paso de decodificación (proyecciones Gated DeltaNet, atención completa y expertos compartidos) a FP8 E4M3. Según el autor, esto elimina unos 1,4 GB de lecturas por paso y reporta unas 61 tok/s en un único stream (+41% frente al checkpoint FP8 oficial de Qwen) y 179 tok/s en 4 streams (+18%).

La relevancia actual radica en que demuestra una ruta de despliegue práctica para modelos MoE multimodales de ~35B en un único dispositivo de consumo profesional, usando formatos estándar `compressed-tensors` que funcionan en la imagen estándar de vLLM sin kernels ni código de modelo personalizados. El checkpoint ocupa 69,1 GB en el repositorio, de los cuales unos 41 GB corresponden a la tabla de embeddings n-gram (PLE/Engram) que vLLM puede mantener en disco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con atención híbrida (Gated DeltaNet + atención completa), torre de visión y cabecera MTP; tipo `qwen4_moe` |
| Parámetros totales | 40.717.134.483 (~40,7B) |
| Parámetros activos | ~3B (denominación A3B del modelo base) |
| Longitud de contexto | 65.536 tokens (valor usado en los flags de lanzamiento del autor; el máximo del modelo base no se detalla) |
| Tipos de cuantización | MXFP4 (E2M1 con escalas E8M0 de bloque 32) para expertos enrutados; FP8 E4M3 para expertos compartidos, GDN y atención completa; BF16 para routers, indexadores, hiperconexiones, embeddings, normas, cabecera de salida, torre de visión y cabecera MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (W4A16 para expertos, W8A8 para capas FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención híbrida que combina capas Gated DeltaNet (atención lineal) con capas de atención completa, además de hiperconexiones, una tabla de embeddings n-gram (denominada PLE por Qwen y Engram en vLLM), una torre de visión y una cabecera MTP para decodificación especulativa. Los expertos enrutados se almacenan en el modelo original como bancos fusionados (`gate_up_proj` con filas de gate primero, y `down_proj`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de RLHF o DPO del modelo base.

Esta ficha describe una conversión de cuantización, no un reentrenamiento. El autor aplica una búsqueda de escalas por reconstrucción MSE sin ponderar: para cada bloque de 32 pesos prueba exponentes de escala desde `floor(log2(p99.5/6)) - 4` hasta `floor(log2(p99.5/6)) + 1`, más el menor exponente que evita recorte, y conserva el de menor error. El resultado es un SQNR medio de 18,90 dB (mínimo 17,39 dB) en las 30.720 matrices de expertos, equivalente a un error relativo de peso de aproximadamente el 11,35%. Las 250 matrices FP8 usan redondeo al más cercano con una escala por canal de salida (`max(|row|)/448`) y cuantización dinámica de activaciones por token en tiempo de ejecución. No se emplea calibración de activaciones, de routing ni basada en Hessian. La conversión se realizó por streaming de porciones acotadas de expertos en un único DGX Spark y tardó unos 8 minutos.

## Capacidades

- Generación de texto y razonamiento multistep, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text mediante la torre de visión, conservada en BF16.
- Generación de código y matemáticas, con resultados reportados de GSM8K del 95,6% en esta conversión.
- Decodificación especulativa mediante la cabecera MTP actualizada (revisión `c93e56b887`), con los 31 tensores `mtp.*` en BF16.
- Despliegue en vLLM con soporte de prefix caching, KV cache en FP8 y `--max-num-seqs` configurable.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia en un único DGX Spark: el checkpoint está medido y validado en GB10/SM121 con la imagen `vllm/vllm-openai:qwen4`, lo que permite levantar un endpoint compatible con OpenAI a unas 61 tok/s en un solo stream sin necesidad de clústeres multi-GPU.
- Atención al cliente multimodal: la torre de visión en BF16 y la ventana de 65.536 tokens permiten gestionar conversaciones multi-turno con imágenes adjuntas (capturas, documentos escaneados) manteniendo contexto largo.
- Procesamiento de documentos con imágenes: extracción y razonamiento sobre formularios, facturas o capturas, aprovechando la combinación de visión y generación de texto del modelo base.
- Evaluación de modelos en hardware de borde profesional: la reducción a 60,47 GiB de datos indexados (frente a 113,65 GB en BF16) y la posibilidad de mantener la tabla PLE en disco facilitan prototipado en estaciones de trabajo con una sola GPU Blackwell.
- Razonamiento matemático y resolución de problemas: el GSM8K del 95,6% lo hace adecuado para asistentes de cálculo y verificación en entornos educativos o de análisis, con la advertencia de que la diferencia frente al FP8 oficial no es estadísticamente significativa.
- Despliegue de alta concurrencia moderada: los 179 tok/s agregados en 4 streams permiten servir varias sesiones simultáneas con `--max-num-seqs 8` y prefix caching activado, útil para demos internas y herramientas de productividad.
- Experimentación con cuantización mixta: sirve como referencia reproducible para investigadores que quieran comparar MXFP4 en expertos frente a FP8 en atención, dado que el autor publica el manifiesto con el SQNR por matriz.

## Benchmarks y rendimiento

| Métrica | Este modelo (MXFP4 + FP8 attn) | Qwen4-35B-A3B FP8 oficial | MXFP4 con atención BF16 (variante del autor) |
|---|---|---|---|
| Throughput 1 stream | ~61 tok/s (+41%) | referencia | ~51 tok/s |
| Throughput 4 streams | 179 tok/s (+18%) | referencia | no disponible |
| GSM8K | 95,6% | 96,4% | 96,3% |
| SQNR pesos expertos (MXFP4) | 18,90 dB medio (mín. 17,39 dB) | no aplica | no disponible |
| SQNR pesos FP8 | 31,69 dB medio (mín. 31,57 dB) | no aplica | no aplica |

Las mediciones se realizaron en un único DGX Spark con ajustes idénticos. El autor indica que la diferencia en GSM8K no es estadísticamente significativa (p = 0,13). No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible. Las cifras de velocidad y aceptación de borradores se midieron con la cabecera MTP anterior y no se han vuelto a medir tras la actualización del 9 de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada: los datos indexados suman 60,47 GiB; el autor lanza con `--gpu-memory-utilization 0.62` en un DGX Spark, lo que sugiere que parte de la tabla PLE/Engram (unos 41 GB) puede mantenerse en disco en lugar de en memoria.
- GPU recomendadas: DGX Spark (GB10 / SM121) es el único hardware probado y reportado. Los kernels usados (`MarlinExperts` para MXFP4 W4A16 y `CutlassFP8ScaledMMLinearKernel` para FP8 W8A8) están orientados a arquitecturas Blackwell.
- GPU de consumo: no hay datos de funcionamiento en RTX 4090 u otras GPU consumer; el uso de kernels Blackwell y el tamaño del checkpoint lo hacen poco probable sin verificación adicional.
- Opciones de despliegue: vLLM mediante la imagen `vllm/vllm-openai:qwen4` (digest `sha256:63a160...`), con `--trust-remote-code`, `--enable-prefix-caching`, `--max-model-len 65536`, `--kv-cache-dtype fp8` y `--disable-flashinfer-autotune`. No se mencionan soportes de llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~61 tok/s en un stream y 179 tok/s en 4 streams en un DGX Spark, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MXFP4 + FP8 attn) | 40,7B totales / ~3B activos | 65.536 (configurado) | 95,6% | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B FP8 oficial | ~35B / ~3B activos | no disponible | 96,4% | Apache 2.0 (modelo base) | Hugging Face, oficial |
| Qwen4-35B-A3B-MXFP4-MxWave (variante del autor) | 40,7B totales / ~3B activos | no disponible | 96,3% | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B en BF16 | ~35B / ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, oficial |

La comparativa se limita a las variantes del propio modelo base, ya que la información proporcionada no incluye alternativas de otros fabricantes con prestaciones equivalentes.

## Limitaciones y advertencias

- Lanzamiento temprano y experimental: el propio autor lo etiqueta como "early release" y no es una publicación oficial de Qwen ni de Alibaba.
- La pérdida de precisión es medible: SQNR medio de 18,90 dB en expertos equivale a un error relativo de peso de en torno al 11,35%, y el GSM8K baja 0,8 puntos frente al FP8 oficial (diferencia no significativa, p = 0,13).
- Las cifras de velocidad y aceptación de borradores no se han vuelto a medir tras la actualización de la cabecera MTP del 9 de diciembre de 2026.
- Dependencia de hardware Blackwell: los kernels `MarlinExperts` y `CutlassFP8ScaledMMLinearKernel` y la imagen `vllm/vllm-openai:qwen4` limitan el despliegue a esta plataforma; no hay validación en otras GPU.
- Idiomas soportados no documentados en esta ficha; conviene verificar el comportamiento multilingüe del modelo base antes de usarlo en producción en idiomas distintos del inglés o el chino.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad ni de sesgos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser una conversión no oficial conviene revisar los términos del modelo base Qwen4-35B-A3B y citar correctamente la autoría.
- La tabla de embeddings n-gram (unos 41 GB) requiere configuración específica de vLLM para mantenerse en disco; un mal ajuste de memoria puede provocar OOM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con atención en BF16: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-MxWave
- Repositorio de la herramienta MxWave: https://github.com/kirillbilchenko/MxWave
