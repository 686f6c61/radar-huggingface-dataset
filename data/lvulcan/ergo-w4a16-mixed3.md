# lvulcan/Ergo-W4A16-mixed3

## Resumen

Ergo-W4A16-mixed3 es una cuantizacion GPTQ de solo pesos, en precision mixta 3/4 bits, del modelo Amazon-FMR/Ergo-bf16, un transformer de tipo mixture-of-experts (MoE) de aproximadamente 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, con una ventana de contexto de 1.048.576 tokens. La publica el usuario lvulcan en Hugging Face y no esta afiliada ni respaldada por Amazon. El objetivo es hacer servible un modelo de escala frontera en hardware asequible: reduce el checkpoint de unos 2,2 TB en bf16 a 432 GB, lo que permite desplegarlo en 8 GPU A100 de 80 GB manteniendo el contexto completo.

La relevancia practica esta en la receta de cuantizacion: los expertos enrutados de las capas 5 a 59 se almacenan en int3 simetrico con grupo de 128, mientras que las capas 1-4 y 60-63, la atencion, los expertos compartidos y la MLP densa de la capa 0 se mantienen en int4. Routers, normas, embeddings y LM head quedan sin cuantizar en bf16/fp32. El checkpoint usa el formato `pack-quantized` de compressed-tensors y requiere un parche sobre vLLM nightly para funcionar, ademas de paralelismo de expertos en la configuracion probada.

Se trata, por tanto, de un artefacto de inferencia orientado a produccion con vLLM, no de un modelo nuevo: hereda las capacidades y limitaciones del Ergo original, con la perdida de calidad adicional que introduce la cuantizacion de los expertos a 3 bits. No se han publicado evaluaciones formales de benchmarks sobre esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con expertos enrutados y compartidos, norma RMSNorm por experto |
| Parametros totales | 869.327.732.480 (~869 mil millones, segun safetensors); la model card del autor declara ~1,1 billones |
| Parametros activos | ~55 mil millones (declarado en la model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GPTQ weight-only mixta: int3 simetrico (grupo 128) en expertos de capas 5-59; int4 simetrico (grupo 128) en expertos de capas 1-4 y 60-63, atencion, expertos compartidos y MLP densa de capa 0; bf16/fp32 en routers, normas, gates residuales, embeddings y LM head |
| Idiomas soportados | Ingles (segun el tag `en` de la model card); no se detallan mas idiomas |
| Licencia | Amazon Ergo Open-Weights License, con su Acceptable Use Policy (Exhibit A); uso comercial sujeto a los terminos de dicha licencia |
| Formato de pesos | safetensors en formato `pack-quantized` de compressed-tensors; un fichero por experto |
| Tamano del repositorio | 463,6 GB (checkpoint cuantizado de 432 GB frente a ~2,2 TB en bf16) |
| Libreria de inferencia | vLLM (nightly 0.35.0rc1.dev564+g04e567bad probado) |
| Modelo base | Amazon-FMR/Ergo-bf16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con expertos enrutados y expertos compartidos, atencion multi-cabeza con proyecciones `wqkv` y `wo`, una MLP densa en la capa 0 y una norma RMSNorm especifica por experto enrutado (`expert_output_norm_scale`). El checkpoint conserva el layout original de nombres de Ergo (`layers.N.attention.wqkv`, `layers.N.feed_forward.experts.E.up_proj`, etc.), que es el que espera la implementacion de Ergo en vLLM.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: no hay datos sobre el corpus de preentrenamiento, el numero de tokens, ni las fases de RLHF/DPO del modelo base en la informacion disponible. La receta de cuantizacion se aplico con llm-compressor 0.15.0 mediante `GPTQModifier`, con dampening 0.01 y act-order estatico, calibrando con 512 muestras de 2048 tokens de `HuggingFaceH4/ultrachat_200k` (split train_sft) renderizadas con la plantilla de chat. Cada uno de los 16.128 expertos enrutados recibio datos de calibracion derivados de los tokens que le fueron enrutados, sin fallbacks, y la norma de salida por experto se mantuvo en el forward de calibracion.

Como innovacion tecnica destacable, el checkpoint emplea el kernel Humming de MoE agrupado de vLLM, el unico kernel WNA16 de MoE que soporta `uint3b4`, parcheado para entregar las salidas por ruta al hook de post-norma de experto de Ergo; los expertos en 4 bits corren sobre Marlin. El parche tambien redirige los nombres por experto de compressed-tensors al cargador de MoE fusionado y registra el kernel como hookable para Ergo.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con plantilla de chat.
- Razonamiento de varios pasos: la model card menciona un parser de razonamiento (`--reasoning-parser ergo`) en la configuracion de servicio, lo que sugiere soporte de modo de razonamiento con etiquetas think.
- Tool calling y function calling: la configuracion de vLLM incluye `--tool-call-parser ergo` y `--enable-auto-tool-choice`.
- Contexto extremadamente largo: recuperacion verificada en una prueba de needle-in-a-haystack con 900.000 tokens de prompt.
- Codigo y matematicas: la validacion cualitativa reporta respuestas correctas en prompts cortos de razonamiento, programacion y traduccion.
- Capacidades multilingues: la model card solo declara ingles; no hay detalle sobre otros idiomas.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1.048.576 tokens de contexto, el modelo puede ingerir bases de codigo completas o volcados de documentacion y responder preguntas cruzadas sin troceado, algo inviable en modelos de contexto corto.
- Atencion al cliente sobre historiales largos: permite mantener conversaciones multi-turno con todo el historial y la base de conocimiento en el mismo prompt, reduciendo la perdida de contexto en interacciones prolongadas.
- Agentes con tool calling: el soporte de `--tool-call-parser` y `--enable-auto-tool-choice` en vLLM permite integrarlo en bucles de agente que consultan APIs, ejecutan busquedas o encadenan pasos de razonamiento.
- Generacion de codigo en pipelines internos: la validacion reporta respuestas correctas en prompts de programacion; puede integrarse como servicio vLLM detras de una herramienta de revision o generacion de parches, siempre que el throughput agregado (unos 61 tokens/s por stream) sea suficiente.
- Procesamiento de expedientes y contratos largos: la ventana de 1M tokens y la prueba de recuperacion a 900k permiten extraer datos de documentos juridicos o financieros de cientos de paginas en una sola pasada.
- Traduccion y resumen de material extenso en ingles: la model card cita respuestas correctas en traduccion; el modelo es adecuado para resumir o reformular documentos largos en un unico contexto.
- Investigacion sobre cuantizacion extrema: el checkpoint sirve como referencia reproducible para estudiar el impacto de int3 en expertos MoE a gran escala, con receta y scripts publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks formales en la informacion disponible. La model card indica explicitamente que no se ha ejecutado una evaluacion formal y que debe esperarse cierta perdida de calidad frente a bf16, principalmente por los expertos en 3 bits. Los unicos datos de rendimiento son de servicio en 8x A100-SXM 80GB:

| Metrica | Valor |
|---|---|
| Memoria de pesos por GPU | 54,7 GiB |
| Capacidad de KV cache | ~1,43M tokens |
| Tiempo de carga | ~2 min desde NVMe local |
| Decodificacion (single-stream, CUDA graphs) | ~61 tokens/s |
| Prefill en prueba de contexto largo | ~2,5k tokens/s |
| Recuperacion needle-in-a-haystack | exitosa a 900k tokens de prompt |
| Similitud coseno de logits frente a transformers | >= 0,999 |
| Equivalencia del kernel Humming 3-bit | tokens y logprobs identicos a Marlin sobre copia repackeada 3 a 4 bits sin perdida |

## Requisitos de hardware

- VRAM: el checkpoint ocupa 432 GB; en la configuracion probada son 54,7 GiB de pesos por GPU en 8 GPU, mas KV cache.
- GPU recomendadas: 8x A100-SXM 80GB es la configuracion validada. No hay datos de despliegue en H100 ni en otras GPU.
- GPU de consumo: no cabe en ninguna GPU consumer; el modelo requiere un nodo multi-GPU de clase datacenter.
- Paralelismo: obligatorio `--tensor-parallel-size 8` junto con `--enable-expert-parallel`; con expertos simplemente shardeados por TP, la norma fusionada post-experto de Ergo provoca un acceso ilegal a memoria en A100.
- Despliegue: vLLM nightly con el parche `vllm_patch/patch_vllm_humming.py` (idempotente, genera copias `.orig`). No se mencionan soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~61 tokens/s por stream en decodificacion y ~2,5k tokens/s de prefill en la prueba de contexto largo; no se publican cifras de throughput agregado con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-W4A16-mixed3 (esta ficha) | ~869B totales / ~55B activos | 1.048.576 | GPTQ mixta int3/int4, compressed-tensors | Amazon Ergo Open-Weights | Hugging Face, requiere parche de vLLM |
| Amazon-FMR/Ergo-bf16 (base) | ~1,1T totales / ~55B activos | 1.048.576 | bf16 | Amazon Ergo Open-Weights | Hugging Face, ~2,2 TB |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparado con modelos de la misma categoria, por lo que la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: los expertos enrutados de la mayor parte de las capas estan en int3, lo que introduce degradacion frente a bf16; el autor advierte de ello y no hay evaluacion formal que la cuantifique.
- Requiere parche y version nightly de vLLM: el vLLM estandar no tiene kernel compatible con expertos de 3 bits para Ergo ni carga los pesos por experto de compressed-tensors; sin el parche el modelo no arranca.
- Fragilidad de despliegue: con expertos shardeados por TP simple se produce un acceso ilegal a memoria en A100; es obligatorio el paralelismo de expertos en la configuracion probada.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: inherente a los modelos generativos de esta escala; no hay evaluaciones de factualidad publicadas para esta version.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Licencia: se rige por la Amazon Ergo Open-Weights License y su Acceptable Use Policy; el uso comercial esta sujeto a sus terminos, que deben revisarse antes de produccion. La cuantizacion se ofrece tal cual, sin garantia, y no esta afiliada a Amazon.
- Escala de hardware: 432 GB de pesos y 8 GPU A100 implican un coste de infraestructura elevado; no es desplegable en entornos de una sola GPU.
- Madurez: el checkpoint tiene 40 descargas y ningun like en el momento de la consulta, y se apoya en una version nightly de vLLM; conviene tratarlo como experimental.

## Enlaces

- Modelo cuantizado: https://huggingface.co/lvulcan/Ergo-W4A16-mixed3
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Licencia (incluida en el repositorio): LICENSE.md del repositorio del modelo
