# kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-FP8PLE-MxWave

## Resumen

Qwen4-35B-A3B-MXFP4-FP8Attn-FP8PLE-MxWave es una conversión experimental de precisión mixta del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el desarrollador independiente kirillbilchenko mediante su herramienta MxWave. No se trata de un modelo entrenado desde cero, sino de una cuantización agresiva del modelo base que combina pesos MXFP4 en los expertos enrutados con FP8 en las capas que se leen en cada paso de decodificación (atención completa, proyecciones Gated DeltaNet y expertos compartidos). El objetivo es reducir el tráfico de memoria por token sin sacrificar demasiada precisión, algo crítico en hardware con ancho de banda limitado como el DGX Spark.

El modelo base es un transformer MoE híbrido con atención lineal Gated DeltaNet y capacidades multimodales (image-text-to-text). El checkpoint resultante ocupa 44,45 GB de descarga frente a los 113,65 GB del modelo en BF16, y está diseñado para ejecutarse en la imagen estándar `vllm/vllm-openai:qwen4` sin kernels ni código de modelo personalizados, gracias al uso de formatos estándar `compressed-tensors`.

Es relevante ahora porque demuestra una ruta práctica para desplegar un MoE multimodal de ~40,7 mil millones de parámetros totales (3B activos) en una única GPU Blackwell de consumo profesional, con una pérdida de precisión medida de apenas 1,06 puntos en GSM8K respecto al FP8 oficial de Qwen. La licencia Apache 2.0 facilita su uso comercial, aunque el autor advierte que es una versión temprana y no oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet (atención lineal) y atención completa; torre de visión multimodal |
| Parametros totales | 40.717.134.483 (según safetensors) |
| Parametros activos | 3B (aproximado, según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (E2M1 con escalas E8M0 por bloque de 32) en expertos enrutados; FP8 E4M3 en atención, Gated DeltaNet y expertos compartidos; BF16 en routers, embeddings, normas, cabeza de salida, torre de visión y cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (W4A16 en expertos, W8A8 en FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas que combina mecanismos de atención lineal Gated DeltaNet con capas de atención completa, además de una torre de visión para entrada image-text-to-text. Incluye una tabla de embeddings n-gram (denominada PLE o Engram en vLLM) de 20,5 GB y una cabeza MTP (multi-token prediction) para decodificación especulativa. Los expertos enrutados se almacenan como bancos fusionados (`gate_up_proj` con filas de gate primero, y `down_proj`), que MxWave despliega en módulos por experto para que el cargador de compressed-tensors de vLLM los reconozca.

Esta conversión no implica entrenamiento nuevo: es una cuantización post-entrenamiento. Los expertos enrutados (30.720 matrices lógicas) usan MXFP4 con una búsqueda de escala por reconstrucción MSE no ponderada, probando exponentes entre `floor(log2(p99.5/6))-4` y `floor(log2(p99.5/6))+1` y eligiendo el de menor error, lo que da un SQNR medio de 18,90 dB (mínimo 17,39 dB). Las capas FP8 usan redondeo al más cercano E4M3 con una escala por canal de salida (`max(|row|)/448`) y cuantización dinámica de activaciones por token en tiempo de ejecución, con un SQNR medio de 31,69 dB. La tabla n-gram es una copia byte a byte de la tabla FP8 oficial de Qwen (129 tensores verificados por SHA-256). La conversión se hizo en streaming en un DGX Spark y tardó unos 8 minutos. La revisión del 9 de diciembre de 2026 sustituyó únicamente los 31 tensores BF16 de la cabeza MTP por los pesos actualizados de Qwen (revisión `c93e56b887`), manteniendo el resto idéntico byte a byte.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Razonamiento matemático: GSM8K del 95,3 % en esta variante.
- Capacidades multimodales image-text-to-text gracias a la torre de visión preservada en BF16.
- Generación de código (capacidad del modelo base; sin benchmarks específicos publicados en esta ficha).
- Decodificación especulativa mediante la cabeza MTP incluida, que acelera la generación.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, pero esperable por herencia del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en hardware de gama alta de consumo profesional: el checkpoint de 44,45 GB cabe en una única DGX Spark (GB10/SM121) y alcanza unos 60 tok/s en un solo stream, lo que permite servir un MoE multimodal de 40,7B totales en una estación de trabajo.
- Razonamiento matemático en producción: con GSM8K del 95,3 %, es adecuado para asistentes de resolución de problemas cuantitativos, tutoría o verificación de cálculos donde se prioriza el tamaño reducido sobre la precisión máxima.
- Aplicaciones multimodales ligeras: la torre de visión en BF16 permite tareas image-text-to-text (descripción de imágenes, extracción de información visual) en el mismo despliegue que el texto.
- Servicio de inferencia con vLLM: al usar formatos `compressed-tensors` estándar, se integra en la imagen `vllm/vllm-openai:qwen4` con el frontend Rust y permite servir una API compatible con OpenAI sin kernels personalizados.
- Prototipado e investigación de cuantización: sirve como referencia reproducible para estudiar el impacto de MXFP4 en expertos y FP8 en capas de atención sobre la precisión final, con SQNR por matriz registrado en `mxwave-manifest.json`.
- Generación asistida con decodificación especulativa: la cabeza MTP incluida permite acelerar la generación en entornos de baja concurrencia donde la latencia por token es crítica.
- Evaluación comparativa de variantes de cuantización: al existir tres variantes del mismo autor (FP8PLE, BF16 n-gram y solo MXFP4), permite medir el compromiso entre tamaño y precisión en el mismo hardware.

## Benchmarks y rendimiento

| Benchmark | Este modelo (MXFP4 + FP8Attn + FP8PLE) | Qwen4-35B-A3B-MXFP4-FP8Attn (BF16 n-gram) | Qwen4-35B-A3B-MXFP4 | Qwen oficial FP8 |
|---|---:|---:|---:|---:|
| GSM8K | 95,3 % | 95,6 % | 96,3 % | 96,4 % |

El autor indica que la diferencia de 1,06 puntos frente al FP8 oficial tiene p = 0,049 en prueba pareada. El rendimiento de generación medido es de aproximadamente 60 tok/s en un solo stream sobre un DGX Spark, con la cabeza MTP anterior; no se han re-medido las cifras de velocidad y aceptación de borradores tras la actualización del 9 de diciembre de 2026. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- Descarga del checkpoint: 44,45 GB (41,40 GiB de datos de tensores indexados); el repo completo ocupa 47,4 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint está pensado para ejecutarse en una única DGX Spark (GB10, SM121), lo que sugiere un ajuste en torno a los 128 GB de memoria unificada de ese sistema. No se confirma que quepa en GPUs de consumo con 24 GB o 48 GB.
- GPU recomendadas: DGX Spark (GB10/SM121) es el hardware probado. Arquitectura Blackwell en general. No se han probado otras GPU según la información disponible.
- ¿Cabe en consumer GPU? Solo se confirma en DGX Spark; para RTX 4090 (24 GB) o RTX 5090 (32 GB) no hay datos y el tamaño del checkpoint lo hace improbable sin offloading adicional.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (frontend Rust opcional con `VLLM_USE_RUST_FRONTEND=1`). El autor menciona que vLLM puede mantener la tabla n-gram en disco en lugar de en memoria mediante flags de lanzamiento.
- Latencia y throughput: ~60 tok/s en un solo stream en un DGX Spark (medido con la cabeza MTP anterior). Throughput con concurrencia no disponible.
- Nota: la tabla n-gram de 20,5 GB puede residir en disco, lo que reduce la presión de memoria en el despliegue.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MXFP4-FP8Attn-FP8PLE) | 40,7B / 3B | no disponible | 95,3 % | Apache 2.0 | Hugging Face, 93 descargas |
| Qwen4-35B-A3B-MXFP4-FP8Attn (BF16 n-gram) | 40,7B / 3B | no disponible | 95,6 % | Apache 2.0 | Hugging Face, mismo autor |
| Qwen4-35B-A3B-MXFP4 | 40,7B / 3B | no disponible | 96,3 % | Apache 2.0 | Hugging Face, mismo autor |
| Qwen4-35B-A3B FP8 oficial | 40,7B / 3B | no disponible | 96,4 % | Apache 2.0 | Hugging Face, Qwen oficial |

Las tres variantes de MxWave y el FP8 oficial comparten el mismo modelo base, por lo que la comparación relevante es el compromiso entre tamaño del checkpoint y precisión. No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial: el autor indica explícitamente que no es un lanzamiento de Qwen ni de Alibaba.
- Estado temprano ("early release — smallest variant"): puede contener errores no detectados y no se garantiza estabilidad.
- Pérdida de precisión medible: 1,06 puntos por debajo del FP8 oficial en GSM8K, con p = 0,049 en prueba pareada; en tareas sensibles a la precisión numérica puede ser insuficiente.
- Riesgo de alucinación: inherente al modelo base; la cuantización MXFP4 de los expertos (SQNR medio 18,90 dB, ~11,35 % de error relativo de pesos) puede amplificarlo en dominios donde los expertos enrutados son críticos.
- Idiomas soportados no documentados: no se especifica la cobertura multilingüe de esta conversión.
- Longitud de contexto no documentada: no se confirma si la cuantización afecta a la ventana de contexto del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la responsabilidad sobre el comportamiento del modelo recae en el usuario.
- Dependencia de vLLM: requiere la imagen `vllm/vllm-openai:qwen4` y formatos `compressed-tensors`; no se documenta compatibilidad con llama.cpp, Ollama u otros motores.
- Cifras de velocidad no re-medidas: los 60 tok/s y los datos de aceptación de borradores corresponden a la cabeza MTP anterior, no a la revisión actual.
- Hardware probado limitado: solo se valida en un DGX Spark; el comportamiento en otras GPU Blackwell o en GPUs no Blackwell no está documentado.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-FP8PLE-MxWave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante BF16 n-gram: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave
- Variante solo MXFP4: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-MxWave
- Repositorio de la herramienta MxWave: https://github.com/kirillbilchenko/MxWave
