# Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB

## Resumen

Qwen4-35B-A3B-EXL3-24GB es una cuantizacion de precision mixta del modelo Qwen4-35B-A3B del equipo Qwen, publicada por Mia-AiLab. Emplea el formato EXL3 (codebook `mcg`, `out_scales=always`) sobre los expertos enrutados del MoE a 4,00 bits por peso (bpw), mientras mantiene en 8 bpw (sin perdida practica) las proyecciones densas, el `lm_head` y las hyper-connections, y en BF16 exacto la torre de vision, los routers y las normas. El objetivo declarado es caber en una GPU de 24 GB con contexto de 256K, vision y decodificacion especulativa MTP, con una fidelidad cercana al BF16 original.

El modelo base es un transformer MoE con atencion hibrida (capas `linear_attn` y `self_attn`), 40 capas MoE principales con 30.720 proyecciones enrutadas, un `shared_expert`, un indexador QSA, hyper-connections y una torre de vision, ademas de una cabeza MTP para decodificacion especulativa. La cuantizacion conserva 30.931.584.531 parametros totales y reduce el peso residente en GPU a 19,88 GB (18,51 GiB), delegando `embed_tokens` y una tabla n-gram Engram PLE a RAM del host mediante memmap.

La relevancia de esta ficha es practica: demuestra que un MoE de ~31B con vision y contexto largo puede servirse en una unica GPU de consumo profesional de 24 GB con una degradacion medida de solo +0,07 % en perplejidad y 96,53 % de top-1 frente al BF16 exacto en un conjunto held-out de 128.266 tokens en 11 dominios. Es una pieza pensada para despliegue local y para pipelines agénticos con tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (`linear_attn` + `self_attn`), indexador QSA, `shared_expert`, hyper-connections, torre de vision y cabeza MTP |
| Parametros totales | 30.931.584.531 (~30,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (configurado con KV en 5 bits segun la model card) |
| Tipos de cuantizacion | EXL3: expertos enrutados 4,00 bpw (`4,4,4`); densas, `lm_head`, hyper-connections y PLE a 8 bpw; MTP 3,3,3 enrutado + 8 bpw denso; vision, routers, normas y `conv1d` en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), 128.641 tensores en 14 shards, 61,86 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE disperso con 40 capas MoE principales y 30.720 proyecciones enrutadas, complementado por un experto compartido (`shared_expert`) y por un mecanismo de atencion hibrida que combina capas de atencion lineal (`linear_attn`) con atencion completa (`self_attn`). Incorpora un indexador QSA, hyper-connections entre bloques y una torre de vision para entrada image-text-to-text. La cabeza MTP (`mtp.layers.0`) habilita decodificacion especulativa multi-token. La model card de esta cuantizacion no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; esos datos corresponden a la model card del modelo base y no estan incluidos en la informacion proporcionada.

La innovacion de esta publicacion es la estrategia de cuantizacion mixta y su verificacion. Los expertos enrutados se cuantizan a 4,00 bpw con codebook `mcg` y `out_scales=always`, sin ningun fallback (0 fallbacks declarados). Las partes sensibles a la precision (proyecciones densas, `lm_head`, hyper-connections, PLE) se mantienen a 8 bpw considerados sin perdida, y la torre de vision, routers, normas y `conv1d` quedan en BF16 byte-exacto. El checkpoint en disco es de 61,86 GB porque incluye la tabla Engram PLE n-gram de 40,96 GB (128 shards) y `embed_tokens` de 1,02 GB, que se cargan por memmap desde RAM del host en lugar de residir en VRAM. La model card declara paridad de empaquetado GPU verificada con error 0.000000e+00. El conversor utilizado es exllamav3 de turboderp, acelerado con exl3-fast-quant de Mia-AiLab, y el motor de serving citado es TensorFold.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de contextos largos (hasta 256K segun la configuracion de la model card).
- Razonamiento y matematicas: el conjunto de evaluacion incluye dominios `math` y `tools_multistep`, con top-1 del 96,66 % y 95,87 % respectivamente frente a BF16.
- Generacion y edicion de codigo: dominios `code`, `code_edit` y `code_agentic` evaluados, con top-1 de 95,44 %, 97,15 % y 95,92 %.
- Tool calling y function calling: dominios `tools`, `tools_parallel` y `tools_nocall` evaluados, con top-1 de 98,65 %, 98,86 % y 95,38 %.
- Razonamiento agéntico multi-paso: dominio `tools_multistep` evaluado con top-1 del 95,87 %.
- Vision image-text-to-text: torre de vision conservada en BF16 exacto y pipeline declarado `image-text-to-text`.
- Decodificacion especulativa: cabeza MTP incluida y cuantizada de forma diferenciada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multi-turno en local: con 256K de contexto y KV en 5 bits, el modelo puede mantener historiales largos y documentos extensos en una unica GPU de 24 GB, lo que lo hace adecuado para asistentes personales o de equipo sin dependencia de la nube.
- Automatizacion de atencion al cliente: los dominios `chat`, `chat_short` y `chat_multi` muestran una degradacion de perplejidad inferior al 0,35 % frente a BF16, por lo que es viable para produccion conversacional donde la fidelidad al modelo original importa.
- Pipelines agénticos con tool calling: el top-1 del 98,65 % en `tools` y del 98,86 % en `tools_parallel` permite integrar el modelo como planificador de llamadas a funciones en orquestadores de agentes, con bajo riesgo de malformar la llamada.
- Generacion de codigo en produccion: los dominios `code` y `code_edit` mantienen top-1 por encima del 95 %, lo que lo hace apto para autocompletado, refactorizacion y edicion de parches en pipelines de CI/CD donde se requiere ejecucion local por privacidad.
- Edicion de codigo agéntica: el dominio `code_agentic` (top-1 95,92 %) respalda su uso en bucles de edicion multi-paso sobre repositorios, con la ventaja de que el modelo cabe en una RTX 4090 o similar de 24 GB.
- Procesamiento de documentos con vision: al conservar la torre de vision en BF16 exacto, puede usarse para extraccion de informacion de imagenes y PDFs escaneados combinada con contexto largo para resumir expedientes completos.
- Despliegue en estaciones de trabajo con una sola GPU: el peso residente de 18,51 GiB deja margen para KV cache de 256K y vision en tarjetas de 24 GB, lo que habilita entornos de desarrollo o investigacion sin clúster.

## Benchmarks y rendimiento

Evaluacion held-out frente a BF16 exacto (128.266 tokens de asistente, 11 dominios), segun la model card:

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
| Overall (128.266 tok) | 0,01561 | 96,53 % | 2,2999 → 2,3015 | +0,07 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son metricas de fidelidad frente al BF16, no de capacidad absoluta.

## Requisitos de hardware

- VRAM para pesos en GPU: 19,88 GB (18,51 GiB) con la configuracion de esta cuantizacion.
- RAM del host: 1,02 GB para `embed_tokens` y 40,96 GB para la tabla Engram PLE n-gram (128 shards), cargadas por memmap; en total, al menos ~42 GB de RAM recomendados.
- Disco: 61,86 GB para el checkpoint completo en 14 shards.
- GPU recomendadas: tarjetas de 24 GB (RTX 4090, RTX 3090, A10G, L4 24GB) para el escenario objetivo con contexto 256K y vision; para mayor margen de KV cache o lotes mayores, A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 de 24 GB, siempre que se disponga de la RAM de host indicada.
- Opciones de despliegue: motor TensorFold citado en la model card; el formato EXL3 es propio de exllamav3, por lo que no es compatible directamente con llama.cpp, Ollama o vLLM sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Variantes de la misma serie EXL3 sobre Qwen4-35B-A3B, evaluadas sobre el mismo conjunto held-out:

| Modelo | BPW enrutado | VRAM GPU | KL asistente | Top-1 |
|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.0bpw | 2,00 | 10,46 GiB | 0,07526 | 91,79 % |
| Qwen4-35B-A3B-EXL3-2.5bpw | 2,50 | 12,37 GiB | 0,04569 | 93,66 % |
| Qwen4-35B-A3B-EXL3-16GB | 2,67 | 12,99 GiB | 0,04855 | 93,38 % |
| Qwen4-35B-A3B-EXL3-3.0bpw | 3,00 | 14,71 GiB | 0,02743 | 95,25 % |
| Qwen4-35B-A3B-EXL3-3.5bpw | 3,50 | 16,64 GiB | 0,01987 | 95,97 % |
| Qwen4-35B-A3B-EXL3-24GB (esta) | 4,00 | 18,51 GiB | 0,01561 | 96,53 % |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion es de fidelidad frente al BF16 (KL y top-1), no de capacidad absoluta; no hay benchmarks estandar publicados para esta cuantizacion.
- El dominio `code_agentic` presenta la mayor divergencia (KL 0,04114) y una subida de perplejidad del 0,91 %, por lo que es el escenario con mayor riesgo de degradacion en tareas de edicion de codigo agéntica.
- La cuantizacion EXL3 requiere el motor exllamav3 o TensorFold; no es portable a llama.cpp, Ollama, vLLM ni TGI sin conversion, lo que limita las opciones de despliegue.
- El checkpoint depende de 40,96 GB de tabla Engram PLE en RAM del host; sin esa RAM disponible, el modelo no puede cargarse segun la configuracion descrita.
- El contexto de 256K depende de KV cache en 5 bits; contextos mas largos o mayor precision de KV reduciran el margen de VRAM.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos y limitaciones de Qwen4-35B-A3B, que no estan detallados aqui.
- Idiomas soportados: no disponible; no se debe asumir cobertura multilingue sin verificar contra la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base y de las herramientas (exllamav3 es MIT) antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 2.0bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Variante 2.5bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw
- Variante 16GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB
- Variante 3.0bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.0bpw
- Variante 3.5bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.5bpw
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Conversor exl3-fast-quant: https://github.com/MiaAI-Lab/exl3-fast-quant
- Motor de serving TensorFold: https://github.com/ashhart/TensorFold
- Perfil del autor: https://huggingface.co/Mia-AiLab
