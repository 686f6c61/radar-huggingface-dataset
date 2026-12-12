# kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ

## Resumen

Qwen4-35B-A3B-chimachima-kaiPTQ es una cuantizacion de bajos bits del modelo Qwen/Qwen4-35B-A3B, desarrollada por el usuario kaitchup (The Kaitchup) para su propio runtime de inferencia, kaiLLM. El modelo original es un transformer de tipo Mixture of Experts (MoE) con 32.406.441.856 parametros totales (segun los safetensors del repo base), aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token. Esta version cuantizada reduce el peso en GPU hasta 7,98 GB en el checkpoint IQ2_XXS, manteniendo el token_embd en BF16 sin cuantizar.

La relevancia de esta ficha radica en que demuestra una tecnica de cuantizacion agresiva (kaiPTQ con codigos trellis para los expertos enrutados y compensadores BF16 de baja precision) que permite ejecutar un modelo MoE de gran tamano en hardware de consumo, con una perdida de fidelidad frente a BF16 medida mediante KL@10 y EAR@10. Los checkpoints estan empaquetados en el formato split GGUF de dos shards de Unsloth, con tablas Engram (n-gram) separadas y un encoder de vision opcional.

Es importante senalar que estos pesos estan disenados para kaiLLM y no para llama.cpp nativo; para ese runtime el autor ofrece la variante dondon. La licencia es Apache 2.0, lo que facilita el uso comercial, aunque la model card no detalla la composicion del dataset de entrenamiento original ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con expertos enrutados; cuantizacion kaiPTQ (trellis codes + compensadores BF16) |
| Parametros totales | 32.406.441.856 (32,4 mil millones, segun safetensors) |
| Parametros activos | Aproximadamente 3 mil millones (por la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, Q2_K_S, Q3_K_S (GGUF); token_embd en BF16; MTP en Q8_0; Engram en IQ4_NL (intercambiable por Q5_1, Q8_0 o BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en 2 shards), safetensors en el modelo base; mmproj-BF16.gguf para vision; MTP drafter Q8_0 separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts, segun se deduce de la nomenclatura y de la descripcion de la cuantizacion, que distingue entre "expertos enrutados" (routed experts) y capas densas (dense layers). La cuantizacion chimachima aplica kaiPTQ con codigos trellis y pequenos compensadores BF16 a los expertos enrutados, mientras que las capas densas usan formatos GGUF de precision mixta ajustados de extremo a extremo contra BF16. El token_embd.weight (1,02 GB) se mantiene sin cuantizar en BF16.

El empaquetado sigue el layout split GGUF de dos shards de Unsloth: el shard 1 incluye el token_embd BF16 y un MTP Q8_0 integrado (0,92 GB), y el shard 2 incluye una tabla Engram (n-gram) IQ4_NL de 11,52 GB, intercambiable por Q5_1, Q8_0 o BF16. El encoder de vision (mmproj-BF16.gguf, 0,90 GB) y un drafter MTP independiente opcional (2,01 GB) se distribuyen por separado. La model card indica que todos los checkpoints se actualizaron con una mejor asignacion de bits. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento de multiples pasos: los benchmarks cubren razonamiento, codigo, matematicas, seguimiento de instrucciones y conversacion.
- Generacion de codigo, incluida generacion de codigo de voxel 3D (benchmark voxel-dev).
- Capacidades de vision: se distribuye un encoder de vision separado (mmproj-BF16.gguf), lo que implica soporte multimodal en el modelo base.
- Decodificacion especulativa mediante MTP (Multi-Token Prediction) con drafter Q8_0 integrado o independiente.
- Tabla Engram (n-gram) para mejora de la generacion mediante recuperacion de n-gramas.
- Soporte multilingue: los benchmarks incluyen texto web en ingles y multilingue (hc2), aunque no se especifica la lista de idiomas.
- Compatible con endpoints (tag endpoints_compatible).
- No se menciona soporte explicito de tool calling ni de agentes en la informacion disponible, aunque el benchmark hc2-L cubre "agentic coding".

## Casos de uso

- Despliegue en GPU de consumo para inferencia local: el checkpoint IQ2_XXS ocupa 7,98 GB en GPU (mas 1,02 GB de token_embd BF16 y 11,52 GB de Engram), lo que permite ejecutar un MoE de 32,4 mil millones de parametros en tarjetas con 16-24 GB de VRAM usando kaiLLM.
- Razonamiento y resolucion de problemas en entornos con recursos limitados: con GPQA Diamond del 81,1 % en IQ2_XXS y 89,6 % en Q3_K_S, es adecuado para tareas de razonamiento cientifico donde no se dispone de un cluster de GPUs.
- Generacion de codigo asistida: los benchmarks de codigo y agentic coding (hc2-L) y de codigo de voxel 3D (voxel-dev) indican uso en pipelines de generacion de codigo, con la ventaja de que el modelo cabe en una sola GPU.
- Prototipado de agentes conversacionales multi-turno: el tag conversational y la ventana de contexto del modelo base (no confirmada) permiten construir asistentes de atencion al cliente o tutoria, con la salvedad de que la longitud de contexto no esta documentada en esta ficha.
- Investigacion en cuantizacion: los checkpoints sirven como referencia para estudiar el impacto de la asignacion de bits por capa (heatmaps de precision por capa) y comparar kaiPTQ frente a dondon, Unsloth e ISTA-DASLab GSQ-RCO.
- Procesamiento multimodal con vision: usando el encoder mmproj-BF16.gguf separado, se puede emplear el modelo para tareas de descripcion de imagenes o respuesta a preguntas visuales en hardware modesto.
- Aceleracion con decodificacion especulativa: el drafter MTP Q8_0 permite reducir latencia en generacion de texto en produccion cuando se usa kaiLLM.

## Benchmarks y rendimiento

Los datos de la model card comparan checkpoints frente a BF16 usando KL@10 (menor es mejor) y EAR@10 (mayor es mejor), con cache KV en BF16 y Engram en BF16.

| Checkpoint | En GPU (GB) | hc2 KL@10 | hc2 EAR@10 | hc2-L EAR@10 | voxel-dev EAR@10 | GPQA Diamond (%) |
|---|---:|---:|---:|---:|---:|---:|
| chimachima IQ2_XXS | 7,98 | 0,1991 | 85,74 % | 85,02 % | 87,63 % | 81,1 |
| chimachima IQ2_XS | 9,98 | 0,1437 | 88,28 % | 87,66 % | 90,53 % | 83,3 |
| chimachima Q2_K_S | 11,98 | 0,1081 | 90,21 % | 89,47 % | 92,49 % | 85,6 |
| chimachima Q3_K_S | 15,98 | 0,0753 | 92,20 % | 91,75 % | 94,73 % | 89,6 |
| dondon IQ2_XXS | 7,99 | 0,3170 | 81,15 % | 80,73 % | 85,18 % | 73,2 |
| dondon IQ2_XS | 9,99 | 0,2160 | 84,83 % | 84,36 % | 88,95 % | 81,8 |
| dondon Q2_K_S | 11,98 | 0,1618 | 87,35 % | 86,79 % | 91,15 % | 83,3 |
| dondon Q3_K_S | 15,99 | 0,0942 | 90,76 % | 90,12 % | 93,88 % | 87,6 |
| unsloth UD-IQ1_S | 8,97 | 0,3634 | 80,97 % | 80,52 % | 87,36 % | 78,5 |
| unsloth UD-IQ2_XXS | 11,09 | 0,2524 | 84,69 % | 84,06 % | 90,11 % | 83,8 |
| unsloth UD-IQ2_XS | 12,18 | 0,2170 | 86,08 % | 85,45 % | 91,16 % | 86,6 |
| ISTA-DASLab GSQ-RCO-IQ2_S | 11,88 | 0,2612 | 85,39 % | 84,62 % | 90,66 % | 87,6 |
| ISTA-DASLab GSQ-RCO-IQ3_S | 15,11 | 0,1440 | 89,76 % | 89,01 % | 93,60 % | 88,4 |
| unsloth UD-Q2_K_XL | 15,38 | 0,1306 | 89,59 % | 88,95 % | 93,57 % | 88,1 |
| unsloth UD-Q4_K_XL | 23,83 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia (excluyendo token_embd BF16, MTP y Engram): IQ2_XXS 7,98 GB; IQ2_XS 9,98 GB; Q2_K_S 11,98 GB; Q3_K_S 15,98 GB.
- Hay que sumar el token_embd BF16 (1,02 GB) y, si se usa, la tabla Engram IQ4_NL (11,52 GB) y el drafter MTP Q8_0 (2,01 GB).
- GPU recomendadas: no especificadas en la model card. Por tamano, los checkpoints IQ2 caben en GPUs de consumo con 16 GB o mas; Q3_K_S requiere aproximadamente 18-20 GB contando el token_embd, por lo que encaja en RTX 4090 (24 GB) o A100/H100 para despliegues mayores.
- Cabe en GPU de consumo: si, IQ2_XXS e IQ2_XS en tarjetas de 16 GB, y Q2_K_S/Q3_K_S en tarjetas de 24 GB.
- Opciones de despliegue: kaiLLM (runtime nativo de estos checkpoints); para llama.cpp nativo se recomienda la variante dondon del mismo autor. No se indica compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | En GPU (GB) | hc2 EAR@10 | GPQA Diamond | Licencia | Runtime |
|---|---|---:|---:|---:|---:|---|---|
| chimachima IQ2_XXS (este) | 32,4 mil M (MoE) | no disponible | 7,98 | 85,74 % | 81,1 | Apache 2.0 | kaiLLM |
| dondon IQ2_XXS | 32,4 mil M (MoE) | no disponible | 7,99 | 81,15 % | 73,2 | Apache 2.0 | kaiLLM y llama.cpp |
| unsloth UD-IQ2_XXS | 32,4 mil M (MoE) | no disponible | 11,09 | 84,69 % | 83,8 | Apache 2.0 | llama.cpp |
| ISTA-DASLab GSQ-RCO-IQ2_S | 32,4 mil M (MoE) | no disponible | 11,88 | 85,39 % | 87,6 | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Los pesos estan disenados para kaiLLM; no se garantiza su funcionamiento nativo en llama.cpp (el autor remite a la variante dondon para ese runtime).
- La cuantizacion a 2 bits (IQ2_XXS, IQ2_XS) degrada la fidelidad frente a BF16: KL@10 de 0,1991 y 0,1437 y EAR@10 del 85,74 % y 88,28 %, respectivamente.
- El modelo base es un MoE; la cuantizacion de expertos enrutados puede afectar de forma desigual a distintas tareas, por lo que se recomienda evaluar el checkpoint concreto antes de produccion.
- La model card no documenta sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; estos datos deben consultarse en la model card del modelo base Qwen/Qwen4-35B-A3B.
- La tabla Engram (11,52 GB) y el drafter MTP (2,01 GB) anaden requisitos de VRAM y disco no incluidos en las cifras "On-GPU GB".
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes de terceros (Unsloth, Engram).
- El repo ocupa 166 GB, lo que exige espacio de almacenamiento considerable para descargar todos los checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante para llama.cpp (dondon): https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Runtime kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Checkpoints GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Paper referenciado (arXiv:2505.22988): https://arxiv.org/abs/2505.22988
- Paper referenciado (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
