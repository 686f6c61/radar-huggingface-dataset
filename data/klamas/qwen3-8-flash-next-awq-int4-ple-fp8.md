# klamas/Qwen3.8-Flash-Next-AWQ-INT4-ple-fp8

## Resumen

Qwen3.8-Flash-Next-AWQ-INT4-ple-fp8 es una variante cuantizada y modificada del checkpoint `cyankiwi/Qwen3.8-Flash-Next-AWQ-INT4`, publicada por el usuario `klamas` en Hugging Face. El modelo es un derivado de Qwen3.8-Flash-Next, una preview experimental de la arquitectura que, segun la model card, sustentara Qwen4, con pipeline `image-text-to-text` y soporte conversacional. La modificacion respecto al modelo padre es quirurgica: la tabla de embeddings n-gram PLE (Positional Language Embedding, segun la nomenclatura del autor) se almacena en FP8 (`float8_e4m3fn`) en lugar de BF16, reduciendo el tamano total del repo de 188,29 GB a 137,09 GB sin sustituir pesos de otro modelo.

La relevancia de esta ficha radica en que documenta un checkpoint de muy gran tamano (137,1 GB en disco) con cuantizacion mixta AWQ INT4 para los pesos principales y FP8 para la tabla n-gram, pensado para despliegue en vLLM >= 0.32. La arquitectura subyacente introduce Hybrid Attention con QSA (Qwen Sparse Attention) y Gated DeltaNet, orientada a reducir la latencia en contextos largos para cargas agenticas. No obstante, la informacion disponible sobre parametros, contexto, idiomas y benchmarks es muy limitada, y varios datos clave deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Attention con Gated DeltaNet + Qwen Sparse Attention (QSA), segun la model card del modelo base; pipeline `image-text-to-text` (vision-language) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona que la version oficial Qwen3.8-Flash tiene 1M de contexto por defecto, pero no confirma el contexto de este checkpoint) |
| Tipos de cuantizacion | AWQ INT4 en los pesos principales; FP8 (`float8_e4m3fn`) en la tabla de embeddings n-gram PLE; el resto del checkpoint (vision tower, MTP) es identico byte a byte al modelo padre |
| Idiomas soportados | no disponible |
| Licencia | `qwen-community-1.0` (etiquetada como `other` en Hugging Face, con `license_link` a `LICENSE`) |
| Formato de pesos | safetensors (repo de 137,1 GB; un unico `model-ple-fp8.safetensors` de 51,2 GB para la tabla FP8, mas shards AWQ INT4 e indice `model.safetensors.index.json` reconstruido) |

## Arquitectura y entrenamiento

La model card del modelo base describe Qwen3.8-Flash-Next como una preview experimental de la arquitectura de Qwen4. El cambio arquitectonico principal es el emparejamiento de Gated DeltaNet con Qwen Sparse Attention (QSA) en lugar de la atencion densa clasica: QSA opera a nivel de micro-bloque en vez de seleccionar tokens individuales, lo que segun el autor reduce la latencia en contextos largos, un punto critico para cargas de trabajo agenticas. El checkpoint incluye tambien una torre de vision (pipeline `image-text-to-text`) y un modulo MTP (Multi-Token Prediction), ambos preservados sin cambios respecto al modelo padre.

En cuanto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. La cuantizacion AWQ del modelo padre se calibro con el dataset `cyankiwi/calibration` (STEM and Agentic), version cyankiwi 26.05.01. La modificacion de `klamas` no reentrena ni recalibra: sustituye los 128 shards BF16 de la tabla n-gram (102,4 GB) por un unico tensor FP8 de 51,2 GB con un `weight_scale` global, siguiendo el layout de `nvidia/Qwen3.8-Flash-Next-NVFP4`, y anade `ple_embedding_dtype: "float8_e4m3fn"` a `text_config` en `config.json`. El autor afirma haber verificado que la tabla FP8 es una cuantizacion de 1 ULP de la tabla BF16 del propio checkpoint.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento de imagen y texto (`image-text-to-text`), con torre de vision incluida en el checkpoint.
- Razonamiento y cargas agenticas: la arquitectura QSA esta disenada explicitamente para reducir latencia en contextos largos propios de agentes.
- Multi-Token Prediction (MTP) presente en el checkpoint, util para decodificacion especulativa.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el ecosistema transformers/vLLM/SGLang/TokenSpeed, segun la model card.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada (la model card menciona herramientas integradas solo para la version oficial Qwen3.8-Flash en Qwen Cloud, no para este checkpoint).

## Casos de uso

- Atencion al cliente automatizada con imagenes: al ser un modelo `image-text-to-text`, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o documentos escaneados, aunque el contexto maximo real de este checkpoint no esta confirmado y deberia validarse antes de produccion.
- Analisis de documentos visuales en back-office: extraccion de datos de facturas, formularios o tickets combinando la torre de vision con generacion de texto estructurado.
- Agentes de automatizacion con contexto largo: la arquitectura QSA y el modulo MTP estan orientados a reducir latencia en tareas agenticas de varios pasos; el checkpoint puede desplegarse en vLLM >= 0.32 para servir estas cargas.
- Asistentes de codigo con entrada multimodal: el modelo base se calibro con datos STEM and Agentic, lo que sugiere uso en tareas tecnicas, aunque no hay benchmarks publicados que lo confirmen.
- Despliegue en infraestructura con VRAM limitada respecto al BF16: la variante FP8 de la tabla n-gram ahorra unos 51 GB de disco y VRAM frente al modelo padre (188,29 GB -> 137,09 GB), lo que hace viable servir el checkpoint en nodos con menos memoria.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de cuantizar la tabla n-gram PLE a FP8 frente a BF16 en calidad y latencia, dado que el resto del checkpoint es identico byte a byte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 137,09 GB, por lo que la carga completa de pesos requiere al menos ~137 GB de VRAM (mas overhead de KV cache y activaciones). No hay datos oficiales de VRAM en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion; por tamano de pesos, el despliegue realista apunta a nodos multi-GPU de clase datacenter (A100/H100/H200 o equivalentes), pero esto es una inferencia a partir del tamano del repo, no un dato publicado.
- Cabe en consumer GPU: no, con 137 GB de pesos no cabe en GPUs de consumo (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: vLLM >= 0.32 es requisito obligatorio segun la model card (versiones anteriores fallan al cargar con `ValueError: no module or parameter named '...ngram_embedding.weight_scale'`). La model card del modelo base cita compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / tamano | Notas |
|---|---|---|---|---|---|
| `klamas/Qwen3.8-Flash-Next-AWQ-INT4-ple-fp8` (este) | no disponible | no disponible | qwen-community-1.0 | safetensors, 137,09 GB | Tabla n-gram PLE en FP8; resto identico al padre |
| `cyankiwi/Qwen3.8-Flash-Next-AWQ-INT4` (padre) | no disponible | no disponible | qwen-community-1.0 (heredada) | safetensors, 188,29 GB | Tabla n-gram PLE en BF16 (128 shards, 102,4 GB) |
| `nvidia/Qwen3.8-Flash-Next-NVFP4` | no disponible | no disponible | no disponible | NVFP4 | Referencia de layout FP8 para la tabla PLE citada por el autor |

No se dispone de datos de parametros, contexto ni benchmarks para establecer una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Requisito estricto de vLLM >= 0.32: versiones anteriores fallan al cargar el checkpoint con un `ValueError` explicito.
- Tamano muy elevado: 137,09 GB de pesos implican despliegue multi-GPU; no es viable en hardware de consumo.
- Ausencia total de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni evaluaciones multimodales para este checkpoint ni, en la informacion disponible, para el modelo base.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue sin validacion.
- Longitud de contexto no confirmada para este checkpoint: la model card menciona 1M de contexto solo para la version oficial Qwen3.8-Flash en Qwen Cloud, no para este repo.
- Licencia `qwen-community-1.0`: es una licencia comunitaria con terminos especificos; debe revisarse el archivo `LICENSE` antes de uso comercial, ya que las restricciones concretas no se detallan en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no hay informacion especifica; al ser un modelo de proposito general con vision, deben aplicarse las cautelas habituales en produccion.
- Naturaleza experimental: la model card describe la arquitectura como "experimental preview" de Qwen4, lo que desaconseja su uso en produccion sin evaluacion propia.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion independiente del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/klamas/Qwen3.8-Flash-Next-AWQ-INT4-ple-fp8
- Modelo padre: https://huggingface.co/cyankiwi/Qwen3.8-Flash-Next-AWQ-INT4
- Referencia de layout NVFP4: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Dataset de calibracion AWQ: https://huggingface.co/datasets/cyankiwi/calibration
- Web de cyankiwi: https://cyan.kiwi/
- Perfil de cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- Perfil de cyankiwi en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Qwen3.8-Flash Overview: https://www.qwencloud.com/models/qwen3.8-flash
