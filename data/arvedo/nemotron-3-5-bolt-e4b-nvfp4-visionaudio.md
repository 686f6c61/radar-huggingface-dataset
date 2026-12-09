# arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio

## Resumen

Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio es una cuantizacion de 4 bits en formato NVFP4 del modelo NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 de NVIDIA, publicada por el usuario arvedo. El modelo base deriva de google/gemma-4-E4B-it y ha sido post-entrenado por NVIDIA para tareas multimodales de imagen-texto y audio. Esta version cuantizada comprime el checkpoint original de 14,89 GiB a 6,00 GB en disco (5,20 GiB de VRAM en tiempo de ejecucion), manteniendo segun el autor mas del 99,6% de la precision del BF16 original.

La relevancia de esta ficha reside en que permite ejecutar un modelo multimodal de 8.000 millones de parametros con ventana de contexto de 128k en GPUs Blackwell y Rubin con un consumo de VRAM muy reducido, algo impensable con los pesos en BF16. Incluye dos ediciones (estandar y low-memory) mas un repositorio hermano en GGUF para llama.cpp.

La arquitectura subyacente es un transformer denso de tipo Gemma 4, con tablas de embedding token y per-layer (PLE) de 3.490 millones de parametros, cuantizadas a FP8 en la edicion estandar y a NVFP4 en la edicion low-memory. La licencia es OpenMDW 1.1, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), con embedding token + per-layer PLE |
| Parametros totales | 7.996.156.490 (8,0 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128k tokens (calibrado a esa longitud) |
| Tipos de cuantizacion | NVFP4 (W4A4) en capas transformer; MXFP8 (E4M3 + E8M0, escalas de bloque de 32) en encoders de vision y audio; FP8 en embeddings (edicion estandar); NVFP4 en embeddings (edicion low-memory); lm_head en 4 bits B12xBlockscaledLinear (W4A16) |
| Idiomas soportados | Ingles, aleman, frances, espanol, italiano y japones |
| Licencia | OpenMDW 1.1 (other) |
| Formato de pesos | safetensors (vLLM); existe repositorio hermano en GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4, post-entrenado por NVIDIA a partir de google/gemma-4-E4B-it. La innovacion de esta publicacion no esta en el entrenamiento sino en la cuantizacion: las 42 capas transformer se empaquetan en NVFP4 con calibracion a contexto de 128k, los encoders de vision y audio se cuantizan en MXFP8 con escalas de bloque de 32, y las tablas de embedding (token y PLE) se tratan por separado segun la edicion. La edicion estandar guarda las tablas en FP8 mediante un kernel Triton de una sola pasada; la edicion low-memory las empaqueta en NVFP4 y usa un kernel Triton fusionado de decodificacion por registros que lee un 44% menos de bytes por lookup.

El autor indica que la cuantizacion se ha realizado con ModelOpt y que se ha validado sobre 20.565 preguntas de texto y 2.203 de vision y audio, con una delta media de -0,31% en texto y paridad superior al 100% en vision y audio respecto al BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (pipeline image-text-to-text).
- Comprension de audio.
- Ventana de contexto de 128k tokens, adecuada para documentos largos y conversaciones extensas.
- Capacidades multilingues en ingles, aleman, frances, espanol, italiano y japones.
- Despliegue optimizado en vLLM con kernels especificos para Blackwell y Rubin.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) y contexto de hasta 128k tokens, lo que permite mantener historiales largos sin truncar.
- Analisis de documentos escaneados: al combinar vision y contexto largo, puede procesar lotes de facturas o formularios y responder preguntas sobre ellos en una sola pasada.
- Transcripcion y analisis de audio: la entrada de audio permite resumir reuniones o extraer acciones concretas de grabaciones, integrado en pipelines de vLLM.
- Asistencia tecnica en produccion: con 5,20 GiB de VRAM en la edicion estandar, se puede desplegar en una unica GPU Blackwell de gama media para tareas de soporte interno.
- Procesamiento por lotes de alto rendimiento: el autor reporta 46.853 tok/s de prefill en lote a c=32, lo que lo hace adecuado para indexado o clasificacion masiva de documentos.
- Despliegue en entornos con VRAM limitada: la edicion low-memory (4,65 GiB) permite ejecutar el modelo en GPUs de consumo con soporte Blackwell, o en el repositorio GGUF para CPU.
- Investigacion en cuantizacion: sirve como referencia reproducible para evaluar el impacto de NVFP4 y MXFP8 en modelos multimodales.

## Benchmarks y rendimiento

| Benchmark | Base BF16 | NVFP4 estandar | NVFP4 low-memory |
|---|---|---|---|
| Suite de texto (20.565 preguntas) | 79,40% | 79,09% (-0,31%) | 78,74% (-0,66%) |
| Suite vision y audio (2.203 preguntas) | referencia | 73,81% | 73,72% |
| Decodificacion pura 32k, c=1 (tok/s) | 59,2 | 120,9 | no disponible |
| Decodificacion pura 32k, c=32 (tok/s) | sin memoria | 491,5 | no disponible |
| Prefill 32k, c=32 (tok/s) | no disponible | 46.853,4 | no disponible |

Los datos de rendimiento proceden del benchmark de Wikipedia de 32k (25.258 tokens de prompt por peticion) sobre DGX Spark GB10. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,20 GiB en la edicion estandar; 4,65 GiB en la edicion low-memory; aproximadamente 6,8 GB con el GGUF en llama.cpp.
- GPUs recomendadas: NVIDIA Blackwell (serie RTX 50, B200) y Rubin; el autor menciona DGX Spark GB10 como plataforma de validacion.
- Cabe en GPU de consumo: si, en modelos Blackwell con al menos 6-8 GB de VRAM; no es compatible con arquitecturas anteriores sin soporte NVFP4.
- Opciones de despliegue: vLLM (con el parche vllm_nemotron_patch.py para la edicion low-memory), llama.cpp mediante el repositorio GGUF.
- Latencia y throughput: 120,9 tok/s de decodificacion pura a c=1 en contexto de 32k; 491,5 tok/s a c=32; 46.853 tok/s de prefill a c=32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio (esta ficha) | 8,0B | 128k | OpenMDW 1.1 | Hugging Face, vLLM y GGUF |
| NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 (base) | 8,0B | 128k | OpenMDW 1.1 | Hugging Face |
| google/gemma-4-E4B-it (origen) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks comparativos con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion NVFP4 requiere GPUs NVIDIA Blackwell o Rubin; no funciona en arquitecturas anteriores.
- La edicion estandar y la low-memory presentan pequenas diferencias de precision (-0,31% frente a -0,66% en texto); conviene elegir segun el presupuesto de VRAM.
- El modelo base es un post-entrenamiento de Gemma 4, por lo que hereda los sesgos y limitaciones del modelo original, no detallados en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- La licencia OpenMDW 1.1 impone condiciones para uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- El soporte de audio y vision esta validado por el autor, pero no se detallan tasas de error por tarea.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Repositorio principal: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio
- Edicion low-memory: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio/tree/low-memory
- Repositorio GGUF: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo de origen: https://huggingface.co/google/gemma-4-E4B-it
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Patrocinador: https://cdemy.de/
