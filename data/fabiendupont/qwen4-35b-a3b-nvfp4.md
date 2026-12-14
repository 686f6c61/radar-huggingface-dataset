# fabiendupont/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una versión cuantizada del checkpoint Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario fabiendupont. Se trata de una compresión a NVFP4 (pesos de 4 bits en coma flotante y activaciones dinámicas de 4 bits, esquema W4A4) de los expertos enrutados de un modelo MoE de la familia Qwen4, manteniendo el resto de módulos en su precisión original. El objetivo es reducir el tamaño en disco un 23% (de 57 GB a 44 GB) y mejorar el throughput en saturación un 29% respecto a la ruta de re-cuantización MXFP4 en tiempo de carga.

La relevancia de esta ficha radica en que documenta un pipeline de cuantización sin calibración (`model_free_ptq` de LLM Compressor) aplicado a un MoE con expertos en FP8 por bloques, incluyendo correcciones específicas para el cargador de vLLM (el denominado "engram load fix") y la restauración de la lista de módulos ignorados que LLM Compressor descarta al guardar. Es, por tanto, un ejemplo técnico de cómo producir checkpoints NVFP4 servibles en vLLM ≥ 0.34 sin datos de calibración.

El modelo base es un MoE de 35B parámetros totales con aproximadamente 3B activos por token (según la nomenclatura A3B), licencia Apache 2.0. El checkpoint cuantizado conserva esa licencia y está pensado para despliegue en vLLM con soporte de decodificación especulativa MTP-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4), con engram n-gram de 20B parámetros para MTP-3 y módulos de atención con proyecciones lineales |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | ~3B por token (según nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4): pesos 4-bit float, group size 16, escalas FP8E4M3, simétrico, estrategia tensor-group; activaciones de entrada 4-bit dinámicas (escala por tensor calculada en carga); módulos protegidos en FP8 original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`); tamaño del repo 46,9 GB (44 GB según model card) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B parámetros totales y ~3B activos, que incorpora un "engram" (tabla n-gram de 20B parámetros) empleado para decodificación especulativa MTP-3, proyecciones de atención lineal, hyper-connections y un experto compartido además de los expertos enrutados. Los expertos enrutados del checkpoint original están almacenados en FP8 con bloques de 128×128.

La cuantización se realizó con LLM Compressor 0.15.0 mediante la receta `model_free_ptq`, que no requiere datos de calibración: los expertos FP8 por bloques se descomprimen y se recuantizan a NVFP4 con activaciones dinámicas. Solo se cuantizan los expertos enrutados; los 1.923 módulos protegidos (embeddings, lm_head, engram, gates del router, proyecciones del experto compartido, 99 proyecciones de atención, hyper-connection y todas las normalizaciones) permanecen en su precisión original. El checkpoint incluye una corrección del cargador de vLLM para el engram (que de otro modo se castea a bf16 sin aplicar su escala de cuantización) y un paso de post-procesado que restaura la lista de ignorados en `config.json` y añade los tensores de escala global de entrada `w13/w2` que espera el kernel W4A4 MoE de vLLM. No se dispone de información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un LLM de propósito general; el checkpoint cuantizado mantiene las capacidades del base según los benchmarks de recuperación (GSM8K-Platinum 89,91; MMLU-Pro 66,00).
- Razonamiento matemático: evaluado en GSM8K-Platinum con 5-shot, con recuperación del 101% respecto al FP8 original.
- Decodificación especulativa MTP-3: soportada con el engram incluido, lo que acelera la generación en vLLM.
- Servicio en vLLM ≥ 0.34 con `--trust-remote-code`, despachando a `CompressedTensorsW4A4Nvfp4MoEMethod` con kernels FlashInferExperts `[w=nvfp4, a=nvfp4]`.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio, thinking mode): no disponible; la receta de cuantización menciona un módulo `model.visual` en la lista de ignorados, lo que sugiere que el modelo base podría incluir componentes visuales, pero no se confirma en la información disponible.

## Casos de uso

- Servicio de inferencia de alto throughput en una sola GPU: el checkpoint está medido en un nodo GB10 (DGX Spark) con TP=1, alcanzando 371 tok/s en saturación con 512 streams; adecuado para despliegues de API interna donde prima el rendimiento agregado sobre la latencia de un solo stream.
- Evaluación de pipelines de cuantización NVFP4: sirve como referencia reproducible para validar recetas `model_free_ptq` con activaciones dinámicas en modelos MoE, incluyendo las correcciones necesarias para el cargador de vLLM.
- Razonamiento matemático y QA de conocimiento: con recuperación del 101% en GSM8K-Platinum y 98,5% en MMLU-Pro respecto al FP8, es apto para tareas de resolución de problemas y preguntas de opción múltiple donde el ahorro de memoria importa.
- Despliegue en hardware con memoria limitada: los 44 GB en disco frente a los 57 GB del FP8 permiten alojar el modelo en configuraciones de GPU única con menos VRAM que la versión stock, manteniendo los módulos sensibles en FP8.
- Generación de texto a gran escala con decodificación especulativa: el soporte MTP-3 con el engram corregido permite acelerar la generación en vLLM sin parches adicionales.
- Investigación sobre cuantización W4A4 en MoE: el checkpoint y la receta documentada permiten estudiar el impacto de cuantizar activaciones junto con pesos en la calidad y el throughput de modelos con expertos enrutados.

## Benchmarks y rendimiento

Calidad (lm-evaluation-harness v0.4.13, servidor vLLM 0.34, NVIDIA GB10):

| Benchmark | Base FP8 | NVFP4 | Recuperación |
|---|---|---|---|
| GSM8K-Platinum, 5-shot, 1.209 preguntas | 89,00 | 89,91 | 101,0% |
| MMLU-Pro, 5-shot CoT, 1.400 preguntas | 67,00 | 66,00 | 98,5% |

Rendimiento (GuideLLM 0.8.1, nodo GB10 único, vLLM 0.34, TP=1, MTP-3):

| Métrica | NVFP4 (en disco) | MXFP4 (re-cuantización en carga) |
|---|---|---|
| Texto real, un solo stream | 52,9 tok/s | 54,6 tok/s |
| Saturación a 512 streams | 371 tok/s | 288 tok/s |

El checkpoint NVFP4 es un 29% más rápido en saturación que la ruta MXFP4 del proveedor, con un coste del 3% en un solo stream y un 23% menos de tamaño de archivo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 44 GB en disco y el modelo base tiene 35B parámetros, por lo que la inferencia requiere al menos una GPU con memoria suficiente para los pesos cuantizados más los módulos protegidos en FP8 y el engram de 20B parámetros (los requisitos exactos no se detallan).
- GPU recomendadas: NVIDIA GB10 (DGX Spark) es la plataforma medida; no se documentan otras GPU en la información disponible.
- ¿Cabe en GPU de consumo? no disponible; el tamaño del checkpoint (44 GB) y la presencia de un engram de 20B parámetros en FP8 hacen improbable su ajuste en GPU de consumo de 24 GB, pero no se confirma.
- Opciones de despliegue: vLLM ≥ 0.34 con `--trust-remote-code`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52,9 tok/s en un solo stream y 371 tok/s en saturación con 512 streams en GB10 con TP=1 y MTP-3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 35B totales, ~3B activos | no disponible | NVFP4 W4A4 | Apache 2.0 | Hugging Face, vLLM ≥ 0.34 |
| Qwen4-35B-A3B-FP8 (base) | 35B totales, ~3B activos | no disponible | FP8 por bloques 128×128 | Apache 2.0 | Hugging Face |
| Ruta MXFP4 en carga (proveedor) | 35B totales, ~3B activos | no disponible | MXFP4 (solo pesos) | Apache 2.0 (presumible) | Re-cuantización en tiempo de carga |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El checkpoint depende de correcciones específicas del cargador de vLLM (engram load fix y tensores de escala `w13/w2`); sin ellas, el modelo produce salida incorrecta aunque los safetensors sean formalmente válidos.
- Requiere vLLM ≥ 0.34 con `--trust-remote-code`; no se garantiza compatibilidad con otras versiones o backends.
- Solo se cuantizan los expertos enrutados; el resto de módulos permanece en FP8, por lo que el ahorro de memoria es parcial y el modelo sigue necesitando una GPU de gran capacidad.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de factualidad.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus componentes deben verificarse por separado.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El checkpoint tiene 40 descargas y 0 likes en el momento de la consulta; es una publicación de un tercero, no oficial de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/fabiendupont/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- GuideLLM: https://github.com/vllm-project/guidellm
