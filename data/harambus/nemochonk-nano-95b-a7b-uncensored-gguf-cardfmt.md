# Harambus/NemoChonk-Nano-95B-A7B-Uncensored-GGUF-cardfmt

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-GGUF-cardfmt es una publicacion derivada del modelo mixtral de Mistral AI NemoChonk-Nano-95B-A7B-Preview, en su variante "uncensored" creada por AtomicChat y reconvertida por el usuario Harambus. El modelo es un Mixture-of-Experts (MoE) con 95.192.439.439 parametros totales y aproximadamente 7B parametros activos por token (segun la nomenclatura A7B del nombre), lo que permite inferencia con coste computacional cercano a un modelo de 7B pese a almacenar pesos de un modelo de ~95B.

Esta ficha corresponde a una copia de formato: el autor ha reempaquetado la cuantizacion MXFP4_MOE original en dos shards GGUF para que coincidan byte a byte con los tensores esperados por su "Loom card", una tarjeta de programa asociada. No hay entrenamiento adicional ni cambios de contenido: los unicos cambios son la ampliacion de 72 tensores de retencion hyper-connection de F16 a F32 (sin perdida) y la deconvolucion de 8 proyecciones del indexer de atencion dispersa de Q8_0 a F32. Es relevante para desarrolladores que necesiten pesos GGUF con formatos de tensor deterministas y verificables mediante checksums SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con atencion dispersa e indexer; detalles completos no disponibles |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (segun nomenclatura A7B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4_MOE (cuantizacion principal); tensores internos en F16, F32 y Q8_0 segun el tensor |
| Idiomas soportados | no disponible |
| Licencia | other (terminos originales del ecosistema Mistral 5 open-weight) |
| Formato de pesos | GGUF (2 shards, ~53,4 GB en total) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un Mixture-of-Experts de Mistral AI con 95.192.439.439 parametros totales y aproximadamente 7B activos por token. La model card de esta copia menciona componentes especificos de la arquitectura: tensores de retencion hyper-connection (`blk.N.hc_attn_mix.weight` y `blk.N.hc_ffn_mix.weight`) y proyecciones del indexer de atencion dispersa (`blk.N.indexer.proj.weight`), lo que indica un diseno con mecanismos de atencion dispersa y conexiones residuales extendidas. No se dispone de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La variante "uncensored" fue producida por AtomicChat y heredada tal cual por esta publicacion. La conversion realizada por Harambus no modifica pesos ni contenido: amplia 72 tensores de retencion de F16 a F32 (sin perdida), deconvoluciona 8 proyecciones del indexer de Q8_0 a F32 conservando la precision de 8 bits original, y deja los otros 1.036 tensores byte a byte identicos al origen. Los metadatos GGUF tambien son identicos y la estructura de dos shards se mantiene. La verificacion reportada indica que los 1.048 tensores coinciden con el catalogo esperado y que la deconvolucion del indexer correlaciona a 0,999985 con las versiones F32 de referencia.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Razonamiento y generacion de codigo: capacidades esperables del modelo base Mistral, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere despliegue en infraestructura tipo Inference Endpoints.
- Formato de tarjeta "Loom": los pesos estan alineados con los programas de la Loom card del autor, lo que permite verificacion byte a byte de formatos de tensor.

## Casos de uso

- Despliegue de inferencia MoE de bajo coste por token: al activar solo ~7B de los ~95B parametros, el modelo puede servirse en GPUs de gama alta con throughput superior al de un modelo denso de 95B, manteniendo la calidad de un modelo grande.
- Verificacion reproducible de pesos en pipelines de MLOps: los checksums SHA-256 publicados y la correspondencia byte a byte de 1.036 tensores permiten auditar integridad en entornos regulados o de investigacion.
- Investigacion sobre cuantizacion MXFP4_MOE: el repositorio sirve como referencia para estudiar el impacto de la cuantizacion de bloques flotantes de 4 bits en modelos MoE, con tensores criticos (retencion e indexer) preservados en mayor precision.
- Evaluacion de modelos "uncensored": util para investigadores que comparan el comportamiento de variantes sin filtros de seguridad frente al modelo base, siempre dentro de los terminos de licencia aplicables.
- Desarrollo de aplicaciones conversacionales con requisitos de formato de tensor estricto: la alineacion con la Loom card facilita integrar los pesos en runtimes que validan formatos de tensor antes de cargar.
- Benchmarking de atencion dispersa: la presencia de un indexer de atencion dispersa permite experimentar con tecnicas de atencion eficiente en contextos largos (longitud exacta no disponible).
- Prototipado en local con llama.cpp u Ollama: el formato GGUF de dos shards es directamente consumible por runtimes de inferencia en CPU/GPU, aunque el tamano de 53,4 GB exige hardware con suficiente VRAM o RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 53,4 GB en MXFP4_MOE, por lo que se necesita al menos ~54 GB de VRAM (o RAM en offload) para cargar los pesos completos; con overhead de contexto y KV cache, se recomienda ~64 GB.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para carga completa en GPU; configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB o 2x A6000 de 48 GB) pueden servir con reparto de shards.
- Cabe en consumer GPU: no en una sola GPU de consumo; requiere al menos dos RTX 4090/5090 o una GPU profesional de 48-80 GB.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face. vLLM y TGI no estan confirmados para este formato MXFP4_MOE.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~7B activos, el throughput esperado es sustancialmente mayor que el de un denso de 95B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored (esta copia) | 95.192.439.439 | ~7B | no disponible | other (Mistral 5 ecosystem) | GGUF, 2 shards |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | no disponible | ~7B | no disponible | Mistral 5 ecosystem | modelo base en HF |
| AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF | no disponible | ~7B | no disponible | other | GGUF origen |
| Harambus/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4_MOE-loom | no disponible | ~7B | no disponible | other | Loom card asociada |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento con alternativas de la misma categoria (por ejemplo, otros MoE como Mixtral 8x7B o Qwen MoE), por lo que la comparativa se limita a las variantes derivadas del mismo modelo base.

## Limitaciones y advertencias

- La variante "uncensored" elimina o relaja filtros de seguridad del modelo base; puede generar contenido inapropiado o danino y no se recomienda su despliegue en aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de alucinacion.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar comportamiento multilingue ni contextos largos.
- Licencia "other" con terminos del ecosistema Mistral 5 open-weight: es necesario revisar las condiciones exactas antes de uso comercial; la publicacion solo anade una conversion de formato.
- Al ser una copia de formato sin entrenamiento adicional, cualquier limitacion del modelo base y de la edicion uncensored de AtomicChat se hereda integramente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni soporte conocido; el autor no ofrece garantias de mantenimiento.
- El tamano de 53,4 GB y la estructura en dos shards complican el despliegue en entornos con VRAM limitada; se requiere planificar offload o multi-GPU.
- La verificacion de integridad depende de los checksums SHA-256 publicados; conviene comprobarlos tras la descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harambus/NemoChonk-Nano-95B-A7B-Uncensored-GGUF-cardfmt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF origen (AtomicChat): https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF
- Loom card asociada: https://huggingface.co/Harambus/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4_MOE-loom
