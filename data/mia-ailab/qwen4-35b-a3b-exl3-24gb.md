# Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB

## Resumen

Qwen4-35B-A3B-EXL3-24GB es una cuantizacion EXL3 de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicado por Mia-AiLab. Se trata de un transformer de tipo mezcla de expertos (MoE) con 30.931.584.531 parametros totales segun los pesos en safetensors, aunque el nombre comercial indica "35B" y "A3B" (aproximadamente 3.000 millones de parametros activos por token). El modelo base lo desarrolla el equipo Qwen y se distribuye bajo licencia Apache 2.0.

El objetivo de esta version es permitir ejecutar el modelo completo en una GPU de 24 GB de VRAM manteniendo una fidelidad cercana al BF16. Para ello, los expertos enrutados se cuantizan a 4,00 bpw (bits por peso) con codebook `mcg` y `out_scales=always`, mientras que las capas densas, el `lm_head`, las hyper-connections y las proyecciones PLE se mantienen a 8 bpw sin perdida apreciable. El torre de vision, los routers, las normas y las convoluciones se conservan en BF16 exacto.

La relevancia de esta ficha radica en que demuestra que un MoE multimodal con contexto de 256K puede desplegarse en hardware de consumo de gama alta (RTX 4090, RTX 5090) con una degradacion medida de solo +0,07 % en perplejidad agregada y un KL medio de 0,01561 frente al BF16 exacto, sobre un conjunto de evaluacion de 128.266 tokens en 11 dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capas de atencion lineal, self-attention, indexador QSA, shared_expert, hyper-connections, MTP y torre de vision |
| Parametros totales | 30.931.584.531 (segun safetensors) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, sin cifra oficial en la model card) |
| Longitud de contexto | 256K tokens (segun model card, con KV en 5 bits) |
| Tipos de cuantizacion | EXL3 4,00 bpw en expertos enrutados; 8 bpw en capas densas, lm_head, hyper-connections y PLE; BF16 exacto en vision, routers, normas y conv1d; MTP a 3,3,3 en enrutados y 8 bpw en densas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (128.641 tensores en 14 shards, 61,86 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas MoE principales y 30.720 proyecciones enrutadas. Incorpora componentes poco habituales: capas de atencion lineal (`linear_attn`), atencion completa (`self_attn`), un indexador QSA, un `shared_expert` comun a todos los tokens, hyper-connections entre capas y un modulo MTP (multi-token prediction). Ademas incluye una torre de vision (`model.visual.*`) que habilita la entrada image-text-to-text, y una tabla Engram PLE de n-gramas en la capa 1 que reside en RAM de host (40,96 GB en 128 shards) junto con `embed_tokens` (1,02 GB).

La cuantizacion EXL3 se aplica con codebook `mcg`, `out_scales=always` y sin fallbacks en las 30.720 proyecciones enrutadas, a 4,00 bpw. Las partes sensibles a la precision (vision, routers, normas, convoluciones) se mantienen byte a byte en BF16. El checkpoint ocupa 61,86 GB en disco, pero solo 19,88 GB (18,51 GiB) residen en GPU; el resto se sirve por memmap desde RAM de host. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) ni innovaciones de decodificacion mas alla del MTP.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 256K tokens).
- Razonamiento y matematicas: el conjunto de evaluacion incluye dominios `math` con perplejidad BF16 de 1,6826 y Top-1 del 96,66 % tras cuantizar.
- Generacion y edicion de codigo: dominios `code`, `code_edit` y `code_agentic` evaluados con Top-1 entre 95,44 % y 97,15 %.
- Tool calling y function calling: dominios `tools`, `tools_parallel`, `tools_multistep` y `tools_nocall` con Top-1 entre 95,38 % y 98,86 %.
- Razonamiento agentico multi-paso: soportado segun los dominios `tools_multistep` y `code_agentic`.
- Vision image-text-to-text: torre visual conservada en BF16 exacto, pipeline declarado `image-text-to-text`.
- Prediccion multi-token (MTP) integrada como modulo auxiliar.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo en una sola GPU de 24 GB: gracias a los 256K tokens de ventana y al KV en 5 bits, se pueden mantener conversaciones o documentos extensos sin truncar, con el modelo completo residente en una RTX 4090 o RTX 5090.
- Automatizacion de atencion al cliente con tool calling: los dominios `tools` y `tools_parallel` muestran Top-1 superior al 98 %, lo que permite encadenar llamadas a APIs de CRM, ticketing o facturacion con alta fidelidad respecto al BF16.
- Agentes de codigo en pipelines de CI/CD: el dominio `code_agentic` (Top-1 95,92 %) y `code_edit` (97,15 %) indican que el modelo puede proponer parches, revisar diffs y ejecutar herramientas de build sin degradacion significativa.
- Analisis de documentos con imagenes: al conservar la torre de vision en BF16 exacto, se pueden procesar capturas, diagramas o formularios escaneados junto con texto largo en el mismo contexto.
- Razonamiento matematico asistido: el dominio `math` mantiene Top-1 del 96,66 % y una variacion de perplejidad de solo +0,56 %, adecuado para tutoria o verificacion de calculos paso a paso.
- Despliegue en estaciones de trabajo con poca VRAM y mucha RAM: el diseno separa pesos GPU (18,51 GiB) de la tabla Engram y `embed_tokens` en host, lo que permite servir el modelo en equipos con 24 GB de VRAM y 64 GB o mas de RAM.
- Prototipado e investigacion de cuantizacion: la serie EXL3 publicada por Mia-AiLab ofrece variantes de 2,0 a 4,0 bpw con metricas comparables, util para estudiar el compromiso calidad/VRAM en MoE multimodales.

## Benchmarks y rendimiento

Evaluacion held-out frente a BF16 exacto sobre 128.266 tokens de asistente en 11 dominios (datos de la model card):

| Dominio | KL asistente | Top-1 | PPL BF16 → EXL3 | Delta PPL |
|---|---|---|---|---|
| tools | 0,00802 | 98,65 % | 1,3926 → 1,3938 | +0,08 % |
| tools_parallel | 0,00917 | 98,86 % | 1,3341 → 1,3383 | +0,32 % |
| chat | 0,01128 | 96,55 % | 2,8810 → 2,8825 | +0,05 % |
| chat_short | 0,01269 | 96,09 % | 2,9523 → 2,9600 | +0,26 % |
| chat_multi | 0,01307 | 96,27 % | 2,7967 → 2,8054 | +0,31 % |
| math | 0,01410 | 96,66 % | 1,6826 → 1,6921 | +0,56 % |
| code | 0,01782 | 95,44 % | 2,4327 → 2,4403 | +0,31 % |
| tools_multistep | 0,01790 | 95,87 % | 2,4300 → 2,4221 | -0,32 % |
| tools_nocall | 0,01815 | 95,38 % | 2,7948 → 2,7842 | -0,38 % |
| code_edit | 0,02839 | 97,15 % | 1,8587 → 1,8384 | -1,09 % |
| code_agentic | 0,04114 | 95,92 % | 2,4278 → 2,4498 | +0,91 % |
| Overall | 0,01561 | 96,53 % | 2,2999 → 2,3015 | +0,07 % |

Comparativa interna de la serie EXL3 (misma evaluacion):

| Modelo | BPW enrutado | VRAM GPU | KL asistente | Top-1 |
|---|---|---|---|---|
| EXL3-2.0bpw | 2,00 | 10,46 GiB | 0,07526 | 91,79 % |
| EXL3-2.5bpw | 2,50 | 12,37 GiB | 0,04569 | 93,66 % |
| EXL3-16GB | 2,67 | 12,99 GiB | 0,04855 | 93,38 % |
| EXL3-3.0bpw | 3,00 | 14,71 GiB | 0,02743 | 95,25 % |
| EXL3-3.5bpw | 3,50 | 16,64 GiB | 0,01987 | 95,97 % |
| EXL3-24GB (esta) | 4,00 | 18,51 GiB | 0,01561 | 96,53 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,51 GiB de pesos residentes en GPU, mas KV cache en 5 bits para contexto de hasta 256K tokens; con 24 GB de VRAM se apunta a un margen ajustado para contexto largo.
- RAM de host: minimo ~42 GB adicionales para `embed_tokens` (1,02 GB) y la tabla Engram PLE (40,96 GB), servida por memmap.
- GPU recomendadas: RTX 4090 (24 GB), RTX 5090 (32 GB), L4 (24 GB, con margen limitado), A6000 (48 GB), A100 40/80 GB, H100.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB con contexto moderado; en RTX 5090 con mas holgura para contexto largo.
- Opciones de despliegue: el autor cita TensorFold como motor de serving; el formato EXL3 se genera con exllamav3 y el conversor exl3-fast-quant. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada. La unica comparativa fiable es la interna de la serie EXL3 del mismo autor, recogida en la seccion de benchmarks:

| Modelo | Parametros | Contexto | VRAM GPU | KL / Top-1 | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-24GB | 30,93 B (MoE) | 256K | 18,51 GiB | 0,01561 / 96,53 % | Apache 2.0 |
| Qwen4-35B-A3B-EXL3-3.5bpw | 30,93 B (MoE) | 256K | 16,64 GiB | 0,01987 / 95,97 % | Apache 2.0 |
| Qwen4-35B-A3B-EXL3-3.0bpw | 30,93 B (MoE) | 256K | 14,71 GiB | 0,02743 / 95,25 % | Apache 2.0 |
| Qwen4-35B-A3B-EXL3-2.0bpw | 30,93 B (MoE) | 256K | 10,46 GiB | 0,07526 / 91,79 % | Apache 2.0 |

Comparativa con modelos de otros autores: no disponible.

## Limitaciones y advertencias

- La cuantizacion introduce un KL medio de 0,01561 y una perdida de Top-1 de ~3,5 puntos porcentuales respecto al BF16 exacto; los dominios `code_agentic` (KL 0,04114) y `code_edit` (0,02839) son los mas afectados.
- El modelo base puede alucinar y presentar sesgos; no se documentan en la model card analisis de sesgo, toxicidad ni evaluaciones de seguridad.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta verificado en la informacion disponible.
- El despliegue requiere un motor compatible con EXL3 (TensorFold, exllamav3); no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- La tabla Engram PLE y `embed_tokens` residen en RAM de host: sin al menos ~42 GB de RAM libre el modelo no arrancara, aunque la VRAM sea suficiente.
- El contexto de 256K exige KV cache en 5 bits; con contexto maximo y 24 GB de VRAM el margen es muy ajustado y puede provocar OOM.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de las dependencias (exllamav3 MIT, exl3-fast-quant, TensorFold).
- La fecha de creacion del repositorio (2026-12-05) y el nombre "Qwen4" deben tratarse con cautela: conviene confirmar la procedencia y el estado del modelo base antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 2.0 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Variante 2.5 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw
- Variante 16GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB
- Variante 3.0 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.0bpw
- Variante 3.5 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.5bpw
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Conversor exl3-fast-quant: https://github.com/MiaAI-Lab/exl3-fast-quant
- Motor de serving TensorFold: https://github.com/ashhart/TensorFold
- Perfil del autor: https://huggingface.co/Mia-AiLab
