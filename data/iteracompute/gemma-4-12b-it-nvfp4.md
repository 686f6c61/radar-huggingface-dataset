# IteraCompute/gemma-4-12B-it-NVFP4

## Resumen

IteraCompute/gemma-4-12B-it-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo multimodal google/gemma-4-12B-it, publicada por IteraCompute bajo la arquitectura unificada Gemma4UnifiedForConditionalGeneration. El modelo base es un modelo de 12.000 millones de parametros con capacidad any-to-any (texto, imagen y audio) desarrollado por Google, y esta cuantizacion reduce el peso en disco de 22,28 GiB en BF16 a 7,68 GiB (un 65,5 % menos), manteniendo en BF16 nativo los modulos de proyeccion multimodal (vision_embedder, embed_vision, embed_audio, embed_tokens) y todas las capas de normalizacion.

La relevancia de esta variante radica en que permite desplegar un modelo multimodal de 12B en una unica GPU de 12-16 GB (RTX 4060 Ti 16G, RTX 4070 Ti, RTX 4080) mediante el formato estandar compressed-tensors nvfp4-pack-quantized, compatible con vLLM en arquitecturas Ampere, Ada, Hopper y Blackwell. Se cuantizan 328 matrices lineales del decodificador con doble escala (grupo 16, escala de bloque FP8 E4M3 y escala global FP32), con una relacion senal-ruido de reconstruccion medida de 20,483 dB.

El paquete esta pensado para desarrolladores que quieren inferencia local de un modelo multimodal con licencia Apache 2.0 sin depender de infraestructura de 32 GB o superior, y como alternativa reproducible frente al formato MXFP4 que el mismo autor publica por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificado (Gemma4UnifiedForConditionalGeneration), con modulos de proyeccion de vision y audio |
| Parametros totales | 12B (según el nombre del modelo; recuento de parametros no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de despliegue de vLLM; no confirmado en la model card como limite maximo del modelo base) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos E2M1, grupo 16, escala de bloque FP8 E4M3 y escala global FP32); 328 matrices del decodificador cuantizadas; 1,97 GiB de tensores protegidos en BF16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors, nvfp4-pack-quantized), 2 shards, 7,68 GiB / 8,25 GB |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B-it emplea la clase Gemma4UnifiedForConditionalGeneration, una arquitectura multimodal que unifica las entradas de texto, imagen y audio en un unico espacio de embeddings antes de pasarlas por el decodificador transformer. Sobre esa base, IteraCompute aplica una cuantizacion post-entrenamiento NVFP4 en formato compressed-tensors con perfil W4A16: solo los pesos del decodificador pasan a 4 bits de precision (E2M1) con dos niveles de escala, mientras que las activaciones permanecen en BF16 en tiempo de inferencia.

La cuantizacion cubre 328 matrices lineales (5,71 GiB empaquetados) y deja 1,97 GiB en BF16 nativo para vision_embedder.* (patch_dense, pos_embedding, norms), embed_vision.*, embed_audio.*, embed_tokens y todas las capas de normalizacion. La reconstruccion de pesos measure una SQNR media de 20,483 dB (minimo 20,40 dB, RMSE equivalente 9,46 %) sobre 1.333 tensores de salida frente a la revision upstream 43c9d014. No se han publicado datos sobre el dataset de entrenamiento, numero de tokens, ni sobre fases de RLHF o DPO para el modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multimodal any-to-any: acepta y produce contenido en texto, imagen y audio segun el pipeline_tag del repositorio.
- Vision: compresion y razonamiento sobre imagenes mediante vision_embedder (mantenido en BF16 para preservar calidad).
- Audio: procesamiento de entradas de audio a traves de embed_audio (BF16).
- Multilinguismo: entrenado principalmente en ingles y chino, con cobertura multilingue adicional no cuantificada en la informacion disponible.
- Compatibilidad con vLLM y compressed-tensors nvfp4-pack-quantized (W4A16), con aceleracion Marlin para arquitecturas Blackwell.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo de razonamiento avanzado ni decodificacion especulativa.

## Casos de uso

- Asistentes multimodales en local: desplegar un modelo de 12B con capacidades de imagen y audio en una RTX 4060 Ti 16G o RTX 4070 Ti 12G, permitiendo a equipos de desarrollo prototipar aplicaciones any-to-any sin acceso a instancias cloud de 32 GB o superior.
- Procesamiento de documentos escaneados: usar el modelo para responder preguntas sobre capturas y PDFs renderizados como imagen, manteniendo vision_embedder en BF16 para no degradar la calidad de extraccion visual.
- Analisis de audio en tiempo real o cuasi tiempo real: transcribir y razonar sobre clips de audio en entornos edge con GPU consumer, aprovechando que embed_audio se conserva en BF16.
- Pipelines de servidor con vLLM: servir el modelo con vLLM (--dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.90) en un servidor con una sola GPU Ampere, Ada o Hopper, exponiendo un endpoint OpenAI-compatible.
- Evaluacion comparativa de cuantizaciones: usar el repositorio junto con la edicion MXFP4 del mismo autor para medir impacto en calidad y rendimiento según el formato de cuantizacion en un mismo hardware.
- Prototipado de agentes multimodales: integrar el modelo en un asistente de escritorio (IteraBot) o en una aplicacion local que requiera razonamiento sobre texto, imagen y audio en la misma sesion.
- Investigacion academica con presupuesto de GPU reducido: investigadores que necesiten un modelo multimodal de 12B con licencia Apache 2.0 y que no puedan permitirse una GPU de 32 GB pueden reproducir experimentos con esta cuantizacion.

## Benchmarks y rendimiento

El model-index del autor declara una entrada para gemma-4-12B-it-NVFP4 con la lista de resultados vacia. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato cuantitativo de calidad publicado es la SQNR media de reconstruccion de pesos (20,483 dB, minimo 20,40 dB, RMSE equivalente 9,46 %) medida sobre 1.333 tensores.

| Metrica | BF16 upstream | NVFP4 (esta version) |
|---|---|---|
| Tamaño del artefacto | 22,28 GiB (23,92 GB) | 7,68 GiB (8,25 GB) |
| Reduccion de huella | referencia | -65,5 % |
| Matrices cuantizadas | ninguna (BF16 backbone) | 328 matrices del decodificador (5,71 GiB empaquetados) |
| Tensores protegidos en BF16 | todo el modelo | 1,97 GiB (vision_embedder, embed_vision, embed_audio, embed_tokens y normas) |
| SQNR de reconstruccion | referencia | 20,483 dB de media (minimo 20,40 dB) |
| GPU minima objetivo | 1x 32 GB | 1x 12-16 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,25 GB de pesos empaquetados; con activaciones BF16, KV cache y overhead de vLLM cabe en una GPU de 12-16 GB. La model card indica 12-16 GB como objetivo minimo.
- GPU recomendadas: RTX 4060 Ti 16G, RTX 4070 Ti, RTX 4080 como opciones consumer; GPU de 32 GB (A100, H100, RTX 5090) para despliegues con mayor concurrencia o contexto maximo.
- Cabe en consumer GPU: si, en modelos con 12 GB o mas; no cabe en GPUs de 8 GB con vLLM a contexto 32K.
- Opciones de despliegue: vLLM (>= 0.8.5) con compressed-tensors y transformers >= 4.51.0. El autor no documenta compatibilidad con llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se han publicado mediciones de latencia ni tokens por segundo en la informacion disponible.
- Aceleracion: formato nvfp4-pack-quantized con kernel Marlin para Blackwell; compatible con Ampere, Ada, Hopper y Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/gemma-4-12B-it-NVFP4 | 12B | 32K | NVFP4 W4A16, 7,68 GiB | Apache 2.0 | Hugging Face (repo recien creado) |
| IteraCompute/gemma-4-12B-it-MXFP4 | 12B | no disponible | MXFP4 (OCP) | Apache 2.0 | Hugging Face (misma coleccion del autor) |
| google/gemma-4-12B-it (upstream) | 12B | no disponible en la info | BF16, 22,28 GiB | Apache 2.0 | Hugging Face |

Comparado con el modelo base en BF16, esta version reduce el tamaño en un 65,5 % a costa de una SQNR de reconstruccion de 20,483 dB; no hay datos de benchmarks de extremo a extremo para medir el impacto en tareas. Frente a la edicion MXFP4 del mismo autor, la diferencia reside en el formato de cuantizacion (NVFP4 con doble escala frente a MXFP4 de OCP) y en la compatibilidad de kernel; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo base de Google, hereda cualquier sesgo presente en el entrenamiento original.
- Riesgo de alucinacion: presente como en cualquier LLM de 12B; no se publican evaluaciones de factualidad para esta cuantizacion.
- Impacto de la cuantizacion: la cuantizacion W4A16 introduce una SQNR de reconstruccion de 20,483 dB (RMSE equivalente 9,46 %); no hay evaluaciones de degradacion en tareas concretas, por lo que la calidad en tareas multimodales complejas no esta verificada empiricamente.
- Cobertura de idiomas: los idiomas declarados son en, zh y multilingual; no se detalla la lista de idiomas soportados ni su rendimiento.
- Contexto: los 32.768 tokens que aparecen en el ejemplo de vLLM corresponden a configuracion de servicio, no a un limite confirmado en la documentacion del modelo base; verificar el max_position_embeddings del config antes de planificar despliegues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, con atribucion. El autor no impone restricciones adicionales documentadas.
- Madurez del repositorio: creado en 2026-12-31, con 0 descargas y 0 likes; no se han publicado auditorias independientes ni reportes de la comunidad.
- Compatibilidad de kernel: el formato NVFP4 con Marlin esta orientado a GPU NVIDIA modernas; no hay soporte documentado para hardware AMD, Apple Silicon ni CPU.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/IteraCompute/gemma-4-12B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Edicion MXFP4 del mismo autor: https://huggingface.co/IteraCompute/gemma-4-12B-it-MXFP4
- Coleccion de cuantizaciones NVFP4/MXFP4/FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Pagina de IteraCompute: https://iteracompute.com/
- Catalogo de modelos de IteraCompute: https://iteracompute.com/models/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/58_colab_gemma_4_12b_it_nvfp4_mxfp4.ipynb
