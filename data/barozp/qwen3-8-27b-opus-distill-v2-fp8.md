# barozp/Qwen3.8-27B-Opus-Distill-v2-FP8

## Resumen

Qwen3.8-27B-Opus-Distill-v2-FP8 es una cuantizacion en FP8 de un modelo multimodal de la familia Qwen 3.8, publicada por el usuario barozp en Hugging Face. El modelo parte de dos referencias: el modelo base oficial Qwen/Qwen3.8-27B y un ajuste fino derivado de este, barozp/Qwen3.8-27B-Opus-Distill-v2, que combina capacidades de razonamiento y vision con una destilacion orientada a reproducir el estilo de razonamiento de modelos tipo Opus. El resultado es un checkpoint image-text-to-text que acepta tanto texto como imagenes y que conserva las etiquetas think para el razonamiento explicito.

La relevancia de esta publicacion es practica: reduce el peso del repositorio de 55,58 GB en BF16 a 31,26 GB en FP8, lo que permite servir el modelo en GPUs donde los pesos BF16 no caben o donde se quiere aprovechar el matmul FP8 nativo. La cuantizacion es block-wise (e4m3, bloques de 128x128, escalado dinamico de activaciones) y sigue la receta del release oficial FP8 de Qwen, con la misma lista de exclusiones: torre de vision, cabeza MTP, normas, embeddings y proyecciones internas de Gated DeltaNet se mantienen en BF16.

El autor documenta una evaluacion pareada contra su fuente BF16 con lm-evaluation-harness, con deltas de -0,0012 en MMLU, -0,0040 en HellaSwag y -0,0060 en ARC-Challenge, todos dentro de un error estandar. El modelo tiene 27B parametros, licencia Apache 2.0 y esta pensado para stacks CUDA como sglang y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion completa y capas Gated DeltaNet, torre de vision y cabeza MTP (multi-token prediction) |
| Parametros totales | 27B (segun nombre y modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 e4m3 block-wise (128x128) en esta variante; BF16 en el modelo fuente; GGUF de BF16 a IQ1_M, MLX 4-bit y 8-bit, y MTPLX 3-bit y 4-bit en repos hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), libreria transformers |

## Arquitectura y entrenamiento

La arquitectura combina capas de atencion completa con capas Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste de contexto largo. Incluye ademas una torre de vision para entrada image-text-to-text y una cabeza MTP (multi-token prediction) pensada para decodificacion especulativa; el autor publica variantes MTPLX para Apple Silicon que explotan esa cabeza. La cuantizacion FP8 afecta a las proyecciones q/k/v/o de las capas de atencion completa, a las FFN y a las proyecciones in_proj y out_proj de Gated DeltaNet; el resto de tensores se mantiene en BF16.

El ajuste fino de origen, Qwen3.8-27B-Opus-Distill-v2, es una destilacion sobre el modelo base Qwen/Qwen3.8-27B orientada a razonamiento y vision, segun las etiquetas del repositorio (opus-distill, reasoning, vision, mtp). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion se hizo con cuantizacion de pesos por bloques a partir del rango de cada bloque, sin datos de calibracion, y con escalado dinamico de activaciones; se verifico ausencia de NaN/Inf y que los tensores de vision y MTP fuesen byte-identicos a la fuente BF16.

## Capacidades

- Generacion de texto y razonamiento con modo thinking explicito (etiquetas think en la plantilla de chat).
- Procesamiento de imagenes y texto conjuntamente (pipeline image-text-to-text): descripcion, VQA y razonamiento sobre documentos visuales.
- Generacion de codigo y matematicas, heredadas del modelo base Qwen 3.8 y del ajuste fino de destilacion.
- Decodificacion especulativa mediante cabeza MTP con algoritmo NEXTN en sglang, con parametros configurables de pasos y tokens borrador.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; el modelo base Qwen suele soportarlo, pero esta variante no lo documenta explicitamente.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en GPUs de 48-80 GB: el checkpoint FP8 de 31,26 GB permite cargar el modelo completo en una A100 80 GB, H100 80 GB o L40S 48 GB con margen para KV cache, algo que el BF16 de 55,58 GB no permite en varias de estas tarjetas.
- Analisis de documentos con imagenes: al conservar la torre de vision en BF16, el modelo puede recibir capturas, diagramas o paginas escaneadas y responder preguntas sobre ellas sin degradacion por cuantizacion en el encoder visual.
- Razonamiento asistido con trazas: el modo thinking permite obtener cadenas de razonamiento auditables en tareas de matematicas o analisis, util en entornos donde se requiere revisar el proceso y no solo la respuesta.
- Despliegue de bajo coste en sglang: el autor proporciona comandos listos para Ada, Hopper y Blackwell, lo que facilita montar un endpoint compatible con OpenAI en pocos pasos.
- Decodificacion especulativa en produccion: activando NEXTN con la cabeza MTP se puede reducir la latencia de generacion en cargas interactivas, a costa de memoria adicional para los tokens borrador.
- Prototipado en Apple Silicon: las variantes MLX 4-bit y 8-bit y MTPLX 3-bit y 4-bit del mismo ajuste permiten probar el modelo en Mac antes de desplegarlo en CUDA.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye el protocolo exacto de lm-evaluation-harness, lo que sirve como referencia reproducible para medir el impacto de FP8 en modelos multimodales hibridos.

## Benchmarks y rendimiento

Evaluacion pareada del autor con lm-evaluation-harness 0.4.12, backend HF, transformers 5.15.0, torch 2.11.0+cu128, 0-shot, limite 500, semilla 1234, en NVIDIA RTX PRO 6000 Blackwell (97 GB):

| Tarea | Metrica | Fuente BF16 | Este repo (FP8) | Delta |
|---|---|---:|---:|---:|
| MMLU | acc | 0,8474 | 0,8462 | -0,0012 |
| HellaSwag | acc_norm | 0,7520 | 0,7480 | -0,0040 |
| ARC-Challenge | acc_norm | 0,6240 | 0,6180 | -0,0060 |

Todos los deltas estan dentro de un error estandar (aproximadamente ±0,02 con 500 muestras). La perplejidad en Wikitext no se incluye porque la evaluacion de loglikelihood agota la memoria incluso en 97 GB con el fallback en torch puro. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 31,26 GB en disco; en inferencia hay que sumar KV cache y buffers, por lo que se recomienda al menos 40-48 GB para contextos moderados.
- GPUs recomendadas: H100 80 GB, A100 80 GB, L40S 48 GB, RTX PRO 6000 Blackwell (97 GB). En sm_89 y sm_90 (Ada y Hopper) sglang funciona con los flags por defecto.
- Consumer GPU: cabe en RTX 5090 (32 GB) solo con cuantizaciones mas agresivas (GGUF IQ o MLX 4-bit), no con este FP8 completo; en RTX 4090 (24 GB) no cabe en FP8.
- En Blackwell consumer (sm_120) flashinfer falla la comprobacion de arquitectura; el autor indica anadir --attention-backend triton, --disable-cuda-graph y --sampling-backend pytorch.
- Opciones de despliegue: sglang (recomendado por el autor), transformers con trust_remote_code y kernels==0.16.0 para matmul FP8 nativo; llama.cpp y Ollama mediante el repositorio GGUF hermano; mlx-vlm para las variantes MLX.
- Latencia y throughput: no disponibles; el autor no publica medidas de throughput ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| barozp/Qwen3.8-27B-Opus-Distill-v2-FP8 | 27B | no disponible | safetensors FP8 | Apache 2.0 | Este modelo; ajuste fino destilado con vision y MTP |
| barozp/Qwen3.8-27B-Opus-Distill-v2 | 27B | no disponible | safetensors BF16 | Apache 2.0 | Fuente BF16 del mismo ajuste, 55,58 GB |
| Qwen/Qwen3.8-27B-FP8 | 27B | no disponible | safetensors FP8 | Apache 2.0 | Modelo base oficial sin el ajuste fino; usado como receta de cuantizacion |
| Qwen/Qwen3.8-27B | 27B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar |

No se encontro otra build FP8 del ajuste de barozp en el Hub en la fecha indicada por el autor. La comparacion de calidad frente a Qwen/Qwen3.8-27B-FP8 no se realizo: se uso solo como referencia de receta y de paridad de carga.

## Limitaciones y advertencias

- La cuantizacion FP8 introduce una degradacion pequena pero medible: hasta -0,0060 en ARC-Challenge en la evaluacion del autor, dentro del error estadistico pero no nula.
- La evaluacion se limita a tres tareas de conocimiento general con 500 muestras; no hay datos sobre codigo, matematicas ni benchmarks multimodales, donde el impacto de FP8 podria ser distinto.
- La perplejidad en Wikitext no pudo medirse por falta de memoria en el fallback de torch, lo que deja sin verificar la degradacion en modelado de lenguaje puro.
- El ajuste fino de origen es una destilacion no oficial sobre Qwen3.8-27B; no hay documentacion publica sobre el dataset de destilacion ni sobre posibles sesgos introducidos.
- No se detallan los idiomas soportados; el rendimiento fuera de ingles y chino es incierto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste intermedio deben cumplir sus propias condiciones; conviene revisar la licencia de Qwen/Qwen3.8-27B.
- El autor no registra la revision del checkpoint fuente ni las versiones del script de cuantizacion, lo que limita la reproducibilidad exacta del build.
- En GPUs Blackwell consumer se requieren flags adicionales y desactivar CUDA graphs, lo que puede reducir el throughput.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; como todo modelo generativo, requiere validacion en produccion.

## Enlaces

- Repositorio FP8: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-FP8
- Fuente BF16 del ajuste: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Release FP8 oficial de Qwen (receta): https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- GGUF con mmproj: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-GGUF
- MLX 4-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-4bit
- MLX 8-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-8bit
- MTPLX 3-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-3bit
- MTPLX 4-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-4bit
- Discusion con reproduccion por cmarsili: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-FP8/discussions/2
