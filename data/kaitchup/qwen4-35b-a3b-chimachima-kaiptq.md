# kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ

## Resumen

Qwen4-35B-A3B-chimachima-kaiPTQ es una coleccion de cuantizaciones de bajo bit del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kaitchup (Kaitchup). Se trata de checkpoints GGUF de 2 a 4 bits disenados para ejecutarse en el motor de inferencia kaiLLM, con el objetivo de reducir el consumo de VRAM de un modelo MoE de 35.000 millones de parametros totales hasta rangos de 8 a 16 GB en GPU, manteniendo la precision respecto al modelo original en BF16.

La tecnica propietaria es kaiPTQ: los expertos enrutados (routed experts) se cuantizan con codigos de trellis y pequenos compensadores en BF16, mientras que las capas densas usan formatos GGUF de precision mixta ajustados de extremo a extremo contra el modelo BF16. La tabla de embeddings de tokens (`token_embd.weight`, 1,02 GB) se mantiene sin cuantizar en BF16, y se empaquetan por separado el codificador de vision (mmproj), el drafter MTP y la tabla n-gram (Engram) de Unsloth.

Su relevancia actual radica en que permite desplegar un modelo MoE de 35B en GPU de consumo (8-16 GB de VRAM efectiva en GPU) con una degradacion medida y documentada frente a BF16 mediante metricas KL y EAR sobre conjuntos de evaluacion de razonamiento, codigo, matematicas e instrucciones, ademas de GPQA Diamond.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 32.036.228.992 (~32,0 B segun metadatos del Hub) |
| Parametros activos | ~3 B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (8,00 GB en GPU), IQ2_XS (9,92 GB), Q2_K_S (11,92 GB), Q3_K_S (15,92 GB); formatos GGUF de precision mixta por capa |
| Idiomas soportados | no disponible (la model card menciona evaluacion en siete lenguas naturales) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (split de 2 shards, layout de Unsloth) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 32.036.228.992 parametros totales y aproximadamente 3 B activos por token (denominacion A3B), lo que reduce el coste de computo por token frente a un modelo denso equivalente. Los checkpoints chimachima son cuantizaciones del modelo base Qwen/Qwen4-35B-A3B, no modelos entrenados desde cero: no hay datos de preentrenamiento, RLHF ni DPO propios de esta publicacion.

La innovacion tecnica reside en el esquema de cuantizacion. Los expertos enrutados se codifican con kaiPTQ (codigos de trellis) acompanados de pequenos compensadores en BF16; las capas densas emplean formatos GGUF de precision mixta con asignacion de bits ajustada de extremo a extremo contra BF16. La tabla de embeddings de tokens (1,02 GB) permanece en BF16. El empaquetado sigue el layout de dos shards de Unsloth: el shard 1 incluye el `token_embd` en BF16 y un MTP Q8_0 integrado (0,92 GB), y el shard 2 agrupa la tabla n-gram (Engram) en IQ4_NL de 11,52 GB, intercambiable por Q5_1, Q8_0 o BF16. El codificador de vision (`mmproj-BF16.gguf`, 0,90 GB) y un drafter MTP independiente (`MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf`, 2,01 GB) se distribuyen por separado. La actualizacion de diciembre de 2026 para Q3_K_S, Q2_K_S, IQ2_XS e IQ2_XXS incorpora proteccion mejorada de capas densas y asignacion de bits validada en MMLU-Pro, GPQA Diamond, SciCode, LiveCodeBench y agentic S-Light.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento, matematicas y generacion de codigo: la evaluacion del autor cubre razonamiento, codigo, matematicas, seguimiento de instrucciones, conversacion, libros y texto web en ingles y multilingue.
- Generacion de codigo 3D (voxel-dev) como dominio especifico evaluado.
- Capacidades de agente y razonamiento multi-paso: se evalua un conjunto agentic (S-Light) y codificacion agentica (`hc2-L`).
- Codificacion agentica con MTP (multi-token prediction) como drafter opcional para decodificacion especulativa.
- Capacidades de vision mediante el codificador `mmproj-BF16.gguf` separado.
- Capacidades multilingues: la evaluacion menciona siete lenguas naturales y cinco lenguajes de programacion; la lista concreta de idiomas no esta disponible.
- Memoria n-gram (Engram) opcional como tabla externa para mejorar la prediccion.

## Casos de uso

- Despliegue en GPU de consumo: los checkpoints IQ2_XXS (8,00 GB en GPU) e IQ2_XS (9,92 GB) caben en tarjetas de 12-16 GB, permitiendo servir un MoE de 32 B totales en equipos de gama alta para escritorio.
- Asistente de codigo en local: el modelo base cubre LiveCodeBench y SciCode, y el checkpoint Q3_K_S (15,92 GB) ofrece el mejor equilibrio de precision (92,14 % EAR@10 en `hc2`) para entornos de desarrollo sin conexion.
- Razonamiento cientifico y QA de dominio: GPQA Diamond alcanza 80,6-88,1 % segun el checkpoint, adecuado para asistentes de investigacion con verificacion humana.
- Codificacion agentica y pipelines multi-paso: el soporte de MTP como drafter y la evaluacion en `hc2-L` (85,21-91,53 % EAR@10) lo hacen apto para agentes que ejecutan tareas encadenadas.
- Generacion de codigo 3D y activos voxel: el conjunto `voxel-dev` (87,80-94,64 % EAR@10) indica utilidad en pipelines de modelado procedural.
- Atencion al cliente y conversacion multilingue: el modelo es conversacional y se evalua en siete lenguas naturales; la longitud de contexto no esta disponible, por lo que la ventana real debe verificarse en el modelo base.
- Procesamiento de documentos con vision: el codificador `mmproj-BF16.gguf` permite tareas multimodal sobre imagenes junto al modelo de texto.

## Benchmarks y rendimiento

Evaluacion held-out publicada por el autor frente a BF16, con KV cache en BF16 y Engram en BF16. KL@10 y EAR@10 miden la concordancia con BF16; On-GPU GB excluye `token_embd`, Engram y MTP.

| Checkpoint | On-GPU GB | `hc2` KL@10 ↓ | `hc2` EAR@10 ↑ | `hc2-L` EAR@10 ↑ | `voxel-dev` EAR@10 ↑ | GPQA Diamond (%) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| chimachima IQ2_XXS | 8,00 | 0,1957 | 85,81 % | 85,21 % | 87,80 % | 80,6 |
| chimachima IQ2_XS | 9,92 | 0,2249 | 86,62 % | 85,93 % | 89,36 % | 82,8 |
| chimachima Q2_K_S | 11,92 | 0,1530 | 89,21 % | 88,49 % | 91,85 % | 85,4 |
| chimachima Q3_K_S | 15,92 | 0,0879 | 92,14 % | 91,53 % | 94,64 % | 88,1 |
| dondon IQ2_XXS | 7,99 | 0,3170 | 81,15 % | 80,73 % | 85,18 % | 73,2 |
| dondon IQ2_XS | 9,99 | 0,2160 | 84,83 % | 84,36 % | 88,95 % | 81,8 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K; la model card menciona que la asignacion de bits se valido en MMLU-Pro, SciCode y LiveCodeBench, pero sin cifras.

## Requisitos de hardware

- VRAM en GPU por checkpoint (excluyendo `token_embd`, Engram y MTP): 8,00 GB (IQ2_XXS), 9,92 GB (IQ2_XS), 11,92 GB (Q2_K_S), 15,92 GB (Q3_K_S).
- Tamano de descarga del shard 1 (incluye `token_embd` BF16 y MTP Q8_0): 9,93 GB, 11,85 GB, 13,85 GB y 17,85 GB respectivamente.
- Shard 2 adicional con la tabla Engram IQ4_NL: 11,52 GB, intercambiable por Q5_1, Q8_0 o BF16.
- Componentes opcionales: `mmproj-BF16.gguf` (0,90 GB) para vision y `MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf` (2,01 GB) como drafter.
- Tamano total del repositorio: 231,0 GB (incluye todos los checkpoints).
- GPU recomendadas: no especificadas en la informacion disponible. Por los rangos de VRAM, los checkpoints IQ2 caben en tarjetas de 12-16 GB (gama RTX 4070/4080/4090) y los Q2/Q3 en tarjetas de 16-24 GB; los modelos de datacenter (A100, H100) son compatibles pero no se documentan cifras.
- Motores de despliegue: kaiLLM (nativo para chimachima, segun la model card). Para llama.cpp se recomienda el conjunto dondon del mismo autor. No se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GPQA Diamond) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chimachima IQ2_XXS | 32,0 B totales / ~3 B activos | no disponible | 80,6 % | apache-2.0 | GGUF para kaiLLM |
| chimachima Q3_K_S | 32,0 B totales / ~3 B activos | no disponible | 88,1 % | apache-2.0 | GGUF para kaiLLM |
| dondon IQ2_XXS | 32,0 B totales / ~3 B activos | no disponible | 73,2 % | apache-2.0 | GGUF para llama.cpp y kaiLLM |
| Unsloth UD-* (Qwen4-35B-A3B-GGUF) | 32,0 B totales / ~3 B activos | no disponible | no disponible | apache-2.0 | GGUF para llama.cpp |

El autor indica que evaluo 27 versiones de Qwen4, incluidas dondon y chimachima, y 15 GGUFs frente a BF16 procesando 12,6 millones de tokens por archivo en siete lenguas naturales y cinco lenguajes de programacion. No se dispone de comparativas con modelos de otras familias.

## Limitaciones y advertencias

- Cuantizacion agresiva: a 2 bits (IQ2_XXS, IQ2_XS) la concordancia con BF16 cae a 85,81-86,62 % EAR@10 en `hc2` y GPQA Diamond baja a 80,6-82,8 %, frente a 92,14 % y 88,1 % en Q3_K_S. El autor recomienda probar el modelo antes de confiar en sus cifras.
- Requiere el motor kaiLLM para el formato kaiPTQ; no se documenta compatibilidad nativa con llama.cpp (para ello existe el conjunto dondon).
- La longitud de contexto y la lista de idiomas soportados no estan disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de tasas de alucinacion; al tratarse de una cuantizacion de bajo bit, la degradacion puede ser mayor en tareas de conocimiento factual.
- La tabla Engram (11,52 GB) y el MTP (2,01 GB) son componentes externos: omitirlos reduce el consumo de VRAM pero cambia el comportamiento respecto a la evaluacion publicada.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia apache-2.0: permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado.
- El repositorio ocupa 231,0 GB, lo que exige planificar el almacenamiento antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version compatible con llama.cpp (dondon): https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Repositorio kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Tabla Engram de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Guia de cuantizacion de Qwen4-35B-A3B: https://kaitchup.substack.com/p/qwen4-35b-a3b-quantization-guide
- Comparativa de GGUFs y requisitos de VRAM: https://kaitchup.substack.com/p/qwen4-35b-a3b-gguf-vram-requirements-comparison
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Paper referenciado (arxiv:2505.22988): https://arxiv.org/abs/2505.22988
- Paper referenciado (arxiv:2406.11235): https://arxiv.org/abs/2406.11235
- Codificador de vision: https://huggingface.co/kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ/blob/main/mmproj-BF16.gguf
- Drafter MTP: https://huggingface.co/kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ/blob/main/MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf
