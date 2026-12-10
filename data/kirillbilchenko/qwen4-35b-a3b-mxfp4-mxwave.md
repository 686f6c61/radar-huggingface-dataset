# kirillbilchenko/Qwen4-35B-A3B-MXFP4-MxWave

## Resumen

Qwen4-35B-A3B-MXFP4-MxWave es una conversión experimental del modelo multimodal Qwen/Qwen4-35B-A3B de Alibaba, publicada por el desarrollador independiente kirillbilchenko. No se trata de un modelo nuevo, sino de una cuantización selectiva: únicamente los pesos de los expertos enrutados de las 40 capas de lenguaje se almacenan en formato MXFP4 (W4A16), mientras que el resto de componentes (expertos compartidos, routers, atención, torre de visión, embeddings, cabeza MTP) se mantienen en BF16 exacto. El objetivo es reducir el peso del checkpoint de 113,65 GB en BF16 a 66,33 GB (61,78 GiB) para hacerlo desplegable en hardware con memoria unificada limitada, concretamente una DGX Spark con GB10.

El modelo base es un transformer MoE multimodal con 56.823 millones de parámetros totales y aproximadamente 3B activos por token (de ahí el sufijo A3B), orientado a tareas image-text-to-text. Esta conversión emplea la herramienta MxWave del propio autor y produce pesos en el formato estándar `compressed-tensors` `mxfp4-pack-quantized`, de modo que funciona en la imagen oficial `vllm/vllm-openai:qwen4` sin kernels ni código de modelo personalizados. La licencia Apache 2.0 del modelo base se preserva.

La relevancia de esta ficha es doble: por un lado, muestra una técnica de cuantización granular (solo expertos enrutados, con búsqueda de escala por MSE) que preserva los componentes sensibles en precisión original; por otro, documenta el despliegue práctico en hardware Blackwell de consumo profesional (SM121), incluyendo trucos como el offload a disco de la tabla de embeddings n-gram de 41 GB. Es una release temprana con métricas limitadas y sin comparación aún contra el checkpoint FP8 oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4-MoE) con Gated DeltaNet, atención completa, hiperconexiones y torre de visión |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3B (sufijo A3B del modelo base) |
| Longitud de contexto | 65.536 tokens configurados en el ejemplo de despliegue (máximo del modelo base no disponible) |
| Tipos de cuantizacion | MXFP4 W4A16 (E2M1 con escalas E8M0 por bloque de 32) solo en expertos enrutados; resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`mxfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de lenguaje. Incorpora mecanismos de atención híbridos: capas con Gated DeltaNet (atención lineal recurrente) combinadas con capas de atención completa, además de un indexador QSA y conexiones residuales del tipo hyper-connections. Los expertos enrutados se almacenan como bancos fusionados (`gate_up_proj` con las filas de gate primero, y `down_proj`), con 30.720 matrices lógicas de experto en total (61.440 tensores empaquetados incluyendo escalas). Dispone de cabeza MTP (multi-token prediction) para decodificación especulativa y de una tabla de embeddings n-gram (PLE en terminología de Qwen, Engram en vLLM) de aproximadamente 41 GB en BF16.

Esta conversión no entrena el modelo: aplica cuantización post-entrenamiento con MxWave. Para cada bloque de 32 pesos prueba exponentes de escala desde `floor(log2(p99.5/6)) - 4` hasta `floor(log2(p99.5/6)) + 1`, más el menor exponente que evita recorte, y elige el que minimiza el error cuadrático de reconstrucción de pesos. No usa calibración de activaciones, routing ni Hessianos. El resultado es un SQNR medio de 18,90 dB (mínimo 17,39 dB) sobre las 30.720 matrices, equivalente a un error relativo de pesos de aproximadamente 11,35%. La conversión se ejecutó en streaming sobre una DGX Spark en unos 8 minutos. El adaptador `qwen4-moe-routed-experts` despliega los bancos fusionados en módulos por experto, el layout que espera el cargador MoE de compressed-tensors en vLLM. Los 1.386 tensores fuera del alcance cuantizado se copian exactamente desde el modelo fuente; la cabeza MTP se actualizó el 2026-12-09 con los 31 tensores BF16 de la revisión `c93e56b887` de Qwen.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Razonamiento matemático: el autor reporta un 96,3% en GSM8K con thinking desactivado.
- Modo thinking configurable mediante `reasoning_effort` (el ejemplo de despliegue usa `"none"` para desactivarlo).
- Tool calling y function calling: la receta de vLLM incluye `--enable-auto-tool-choice` con parser `qwen4`.
- Decodificación especulativa mediante cabeza MTP integrada (`--speculative-config` con método `mtp`).
- Soporte de agentes y razonamiento multi-paso a través del parser de razonamiento `qwen4` y contexto de 65.536 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Procesamiento de imagen: torre de visión preservada en BF16 exacto.

## Casos de uso

- Despliegue en hardware de memoria unificada limitada: el checkpoint de 66 GB con offload a disco de la tabla n-gram permite servir el modelo en una única DGX Spark, algo inviable con el BF16 de 113,65 GB.
- Asistente multimodal con razonamiento matemático: con un 96,3% en GSM8K sin thinking, es adecuado para resolución de problemas numéricos en producción donde la latencia importa y no se quiere activar cadena de pensamiento.
- Agente con tool calling: la integración con `--enable-auto-tool-choice` y el parser `qwen4` permite construir agentes que invocan APIs externas en flujos multi-paso.
- Servicio de inferencia OpenAI-compatible: el ejemplo de despliegue expone un endpoint `/v1` con vLLM, apto para integrarse en aplicaciones existentes sin cambiar de SDK.
- Procesamiento de documentos con imagen y texto: la torre de visión intacta en BF16 permite tareas de image-text-to-text como extracción de información de capturas o formularios.
- Evaluación de técnicas de cuantización: investigadores pueden usar esta release como referencia para medir el impacto de MXFP4 solo en expertos frente al checkpoint FP8 oficial, con manifest de SQNR por matriz incluido.
- Prototipado en un solo nodo: con 47,4 GiB de caché KV (unos 2,65M tokens) y 8 secuencias máximas, sirve para entornos de desarrollo y pruebas de carga moderada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GSM8K (test completo, 1.319 preguntas) | 96,3% (1.270/1.319) | Zero-shot, thinking off (`reasoning_effort: none`), máx. 1.024 tokens de salida, MTP=1, temperatura 0 |
| Throughput single-stream | ~51 tok/s | DGX Spark GB10, configuración del ejemplo |
| Throughput 4 streams | ~159 tok/s | DGX Spark GB10, MTP=1 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible. La comparación contra el checkpoint FP8 oficial de Qwen está en curso según el autor y aún no se ha publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,8 GiB de pesos del modelo en memoria de GPU reportados con la configuración del ejemplo; el checkpoint completo ocupa 66,33 GB en disco.
- GPU probada: NVIDIA DGX Spark con GB10 (SM121, arquitectura Blackwell). Los tags mencionan compatibilidad Blackwell.
- GPU recomendadas: no disponibles más allá de la DGX Spark; el backend `MarlinExperts` y el formato compressed-tensors son compatibles con GPUs NVIDIA modernas, pero no se han publicado pruebas en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no confirmado; el requisito de 23,8 GiB de pesos más caché KV excede la VRAM de la mayoría de GPUs de consumo, aunque el offload de la tabla n-gram a disco reduce la presión.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (sha256 `63a160daa7b2...`), backend MoE `marlin`, `--kv-cache-dtype fp8` (los kernels NVFP4 K/V de esa imagen no soportan compute capability 12.1), `--engram-config '{"disk_offload":true}'` para mantener la tabla n-gram de 41 GB en SSD.
- Latencia y throughput: ~51 tok/s single-stream y ~159 tok/s con 4 streams y MTP=1; el servidor tarda unos 2 minutos en arrancar.
- Caché KV: 47,4 GiB reportados, aproximadamente 2,65M tokens con la configuración indicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4-MxWave (esta ficha) | 56,8B totales / ~3B activos | 65.536 configurados | MXFP4 W4A16 en expertos, BF16 resto | Apache 2.0 | Hugging Face, 70 descargas |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales / ~3B activos | No disponible | BF16 (113,65 GB) | Apache 2.0 | Hugging Face, oficial |
| Checkpoint FP8 oficial de Qwen | No disponible | No disponible | FP8 | Apache 2.0 | Hugging Face, oficial (comparación pendiente según el autor) |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada; la comparación contra el FP8 oficial está en curso.

## Limitaciones y advertencias

- Release temprana y experimental: el propio autor la califica como tal; no es una publicación oficial de Qwen ni de Alibaba.
- Métricas limitadas: solo hay GSM8K y throughput; no hay MMLU, HumanEval ni evaluaciones multimodales publicadas.
- Las cifras de velocidad y aceptación de borradores se midieron con la cabeza MTP anterior y no se han re-medido tras la actualización del 2026-12-09.
- Pérdida de precisión inherente: SQNR medio de 18,90 dB implica un error relativo de pesos de aproximadamente 11,35% en los expertos; puede degradar tareas sensibles no cubiertas por GSM8K.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Dependencia de hardware específico: probado solo en DGX Spark GB10 (SM121); los kernels NVFP4 K/V no funcionan en esa compute capability y se requiere FP8 para la caché KV.
- El offload a disco de la tabla n-gram es necesario en el hardware probado; sin él, el motor no encontró espacio para la caché KV.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una conversión no oficial conviene verificar la licencia y términos del modelo base Qwen4-35B-A3B antes de producción.
- Solo 70 descargas y 0 likes: comunidad mínima, sin validación independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-MxWave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta MxWave: https://github.com/kirillbilchenko/MxWave
- Receta de despliegue en DGX Spark: https://github.com/tonyd2wild/Qwen4-35B-A3B-DGX-Spark
