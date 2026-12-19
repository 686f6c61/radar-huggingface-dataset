# kaitchup/DeepSeek-V4.1-Flash-1214-chimachima-kaiPTQ

## Resumen

DeepSeek-V4.1-Flash-1214-chimachima-kaiPTQ es una cuantizacion de bajos bits del modelo DeepSeek-V4.1-Flash-1214 (deepseek-ai), publicada por el usuario kaitchup como release de vista previa. Se trata de un checkpoint GGUF de 4 shards que reduce el peso en GPU a 89,87 GB (91,20 GB en los shards de texto) frente a los 201,8 GB totales del repositorio, manteniendo el token_embd en BF16 y la tabla n-gram Engram en IQ4_NL.

El modelo base tiene 286.813.767.280 parametros (aproximadamente 286,8 mil millones) y emplea una arquitectura MoE con expertos enrutados cuantizados mediante codigos trellis kaiPTQ de 1,00-2,50 bpw por experto, compensadores BF16 de rango 256, atencion densa en Q6_K/Q8_0 y 40 expertos compartidos en Q8_0. Esta pensado para ejecutarse en kaiLLM (no es compatible con llama.cpp estandar) y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que permite ejecutar un modelo de casi 287B parametros con contexto de 393.216 tokens en un unico nodo de GPU de ~90 GB, con una fidelidad de retencion (KL@10 de 0,1904 y EAR@10 de 85,58%) que supera a checkpoints GGML mayores de 120 GB, aunque el rendimiento en razonamiento (84,3% en GPQA Diamond) queda por debajo del FP8 original (92,9%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con expertos enrutados y 40 expertos compartidos; atencion densa |
| Parametros totales | 286.813.767.280 (~286,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 393.216 tokens (segun evaluacion con 393.216-token context) |
| Tipos de cuantizacion | IQ1_S (tag GGUF), kaiPTQ trellis codes 1,00-2,50 bpw, Q6_K, Q8_0, IQ4_NL (Engram), BF16 (token_embd) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (4 shards, layout split de Unsloth) + streams .itq.stream de kaiPTQ |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 sigue una arquitectura MoE con expertos enrutados y 40 expertos compartidos. La cuantizacion chimachima aplica codigos trellis kaiPTQ de 1,00-2,50 bits por peso (bpw) a los expertos enrutados, con compensadores BF16 de rango 256, atencion densa en Q6_K/Q8_0 y los expertos compartidos en Q8_0, todo ajustado de extremo a extremo frente al modelo FP8 original. El token_embd (1,32 GB) se mantiene sin cuantizar en BF16 y se fija en CPU por defecto en kaiLLM.

El checkpoint se empaqueta en el layout GGUF de 4 shards de Unsloth usando la etiqueta de cuantizacion IQ1_S. Los shards 1-3 contienen los pesos de texto (89,87 GB en GPU mas 1,32 GB de token_embd BF16, 91,20 GB en total), y el shard 4 incluye la tabla n-gram por capa (Engram) en IQ4_NL de 110,60 GB, para un total de descarga de 201,79 GB. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos (se evaluo con reasoning_effort=50).
- Razonamiento cientifico y de dominio: 84,3% en GPQA Diamond.
- Generacion de codigo, incluida generacion de codigo 3D voxel (evaluado en voxel-dev con EAR@10 de 87,96%).
- Capacidades multilingues: el conjunto de evaluacion hc2 incluye texto web en ingles y multilingue, aunque no se listan los idiomas concretos.
- Contexto muy largo: evaluado con 393.216 tokens de contexto y hasta 262.144 tokens generados.
- Soporte de agentic coding y razonamiento extendido (conjunto hc2-L).
- Compatibilidad con endpoints (tag endpoints_compatible) y pipeline text-generation.
- Etiquetas think: la model card no detalla un modo de razonamiento explicito mas alla de reasoning_effort.

## Casos de uso

- Analisis de documentos extensos: el modelo soporta 393.216 tokens de contexto, lo que permite procesar libros completos o expedientes legales en una sola pasada sin troceado agresivo.
- Razonamiento cientifico asistido: con un 84,3% en GPQA Diamond, es adecuado para tareas de preguntas y respuestas de nivel posgrado en fisica, quimica y biologia, siempre que se acepte una degradacion frente al FP8 original.
- Generacion de codigo y agentic coding: evaluado en el conjunto hc2-L de razonamiento dificil y coding agentico, puede integrarse en pipelines que requieran planificacion multi-paso y generacion de codigo.
- Generacion de codigo 3D voxel: el modelo se evaluo especificamente en voxel-dev (EAR@10 de 87,96%), por lo que es aplicable a herramientas de modelado volumetrico procedural.
- Despliegue en un unico nodo de GPU: al ocupar 89,87 GB en GPU, cabe en configuraciones de 1x H100 80GB con offload parcial o en nodos de 96 GB, facilitando inferencia de un modelo de ~287B sin cluster multi-nodo.
- Investigacion sobre cuantizacion de bajos bits: sirve como referencia para estudiar el compromiso entre tamano en GPU y fidelidad (KL@10, EAR@10) en modelos MoE de gran escala.
- Evaluacion comparativa de checkpoints GGUF: el autor proporciona metricas reproducibles (GPQA Diamond, KL@10, EAR@10) que permiten comparar estrategias de cuantizacion en entornos de investigacion.

## Benchmarks y rendimiento

| Checkpoint | On-GPU GB | Shards 1-3 GB | hc2 KL@10 (menor mejor) | hc2 EAR@10 | hc2-L EAR@10 | voxel-dev EAR@10 | GPQA Diamond (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| chimachima IQ1_S (preview) | 89,87 | 91,20 | 0,1904 | 85,58% | 85,82% | 87,96% | 84,3 |
| dondon IQ1_S | 119,87 | 121,20 | 0,2381 | 84,25% | 84,10% | 88,05% | 91,4 |
| unsloth UD-IQ1_S | 121,84 | 122,14 | 0,2124 | 85,18% | 84,91% | 89,04% | 90,9 |
| unsloth UD-IQ1_M | 139,10 | 139,40 | 0,1822 | 86,85% | 86,69% | 90,25% | 90,9 |
| DeepSeek-V4.1-Flash-1214 (FP8/FP4) | — | — | — | — | — | — | 92,9 |

GPQA Diamond (198 preguntas) se evaluo con reasoning_effort=50, contexto de 393.216 tokens, maximo de 262.144 tokens generados, KV cache BF16, temperature=1.0 y top_p=1.0 en kaiLLM TP4 para los checkpoints cuantizados y vLLM TP8 nativo para el FP8/FP4 original. La diferencia emparejada frente al FP8/FP4 original para chimachima IQ1_S es de -8,6 puntos ± 2,4 (incluye una truncacion por limite de 262.144 tokens en gpqa_diamond-133).

## Requisitos de hardware

- VRAM estimada para inferencia: 89,87 GB en GPU para los pesos de texto (excluyendo token_embd BF16 de 1,32 GB, que puede fijarse en CPU, y el shard Engram IQ4_NL de 110,60 GB).
- GPU recomendadas: nodos con 96 GB o mas de VRAM (por ejemplo, H100 80GB con offload parcial, o GPUs de 96 GB); el autor indica que el checkpoint esta disenado para "On-GPU" en kaiLLM.
- Cabe en consumer GPU: no, el tamano en GPU (89,87 GB) supera la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: kaiLLM (obligatorio; no compatible con llama.cpp estandar). El modelo base FP8/FP4 se evaluo con vLLM TP8. El checkpoint alternativo dondon si es compatible con llama.cpp y kaiLLM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GPQA Diamond) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chimachima IQ1_S (este) | ~286,8B | 393.216 tokens | 84,3% | apache-2.0 | GGUF 4 shards, solo kaiLLM |
| dondon IQ1_S | ~286,8B (base) | 393.216 tokens | 91,4% | apache-2.0 | GGUF, llama.cpp y kaiLLM |
| unsloth UD-IQ1_S | ~286,8B (base) | 393.216 tokens | 90,9% | apache-2.0 | GGUF |
| DeepSeek-V4.1-Flash-1214 FP8/FP4 | ~286,8B | 393.216 tokens | 92,9% | apache-2.0 | Pesos originales, vLLM |

## Limitaciones y advertencias

- Es una release de vista previa: el propio autor advierte de que el checkpoint no esta finalizado y que el rendimiento en razonamiento (84,3% en GPQA Diamond) queda 8,6 puntos por debajo del FP8 original.
- No es compatible con llama.cpp estandar; requiere kaiLLM, lo que limita su portabilidad frente a otros GGUF.
- La descarga total es de 201,79 GB (incluyendo el shard Engram IQ4_NL de 110,60 GB), aunque el uso en GPU sea de 89,87 GB.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; la evaluacion incluye texto multilingue pero no se detalla la cobertura.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener restricciones adicionales no detalladas.
- En la evaluacion de GPQA Diamond se produjo una truncacion por limite de 262.144 tokens en una pregunta, contada como incorrecta; esto puede afectar a la reproducibilidad de las metricas.

## Enlaces

- Hugging Face: https://huggingface.co/kaitchup/DeepSeek-V4.1-Flash-1214-chimachima-kaiPTQ
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint alternativo dondon: https://huggingface.co/kaitchup/DeepSeek-V4.1-Flash-1214-dondon-GGUF
- Repositorio kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Papers referenciados en tags: arxiv:2605.02404, arxiv:2505.22988, arxiv:2406.11235
