# hxyulin/Qwen4-35B-A3B-NVFP4-RCO-Down8

## Resumen

Qwen4-35B-A3B-NVFP4-RCO-Down8 es una cuantizacion mixta asimetrica del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. La variante la publica el usuario hxyulin y combina NVFP4 (W4A16) con bloques FP8 E4M3 en las proyecciones mas sensibles, guiandose por un mapa empirico de sensibilidad por capa y proyeccion. El objetivo es reducir el peso del modelo hasta que quepa en una unica GPU de consumo de 24 GB (RTX 4090) sin degradar de forma apreciable la perplejidad.

El modelo real declarado en safetensors es de 43.670.055.572 parametros (unos 43,7 mil millones), mayor que el "35B" del nombre, y el repositorio ocupa 47,8 GB. La receta "Four-Over-Six" ajusta el rango de cuantizacion NVFP4 (amax/4.0 frente a amax/6.0) y aplica recorte MSE en 11 pasos, mientras que las ocho capas `down_proj` mas sensibles se mantienen en FP8 para preservar calidad.

Es relevante porque demuestra que un MoE de esta escala puede servirse en hardware de consumo con una perdida de perplejidad inferior al 1 % respecto a la cuantizacion NVFP4 de referencia, a costa de depender de un motor de inferencia especifico (Siphon) que soporte el esquema asimetrico `Nvfp4GateUpFp8Down`. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion dispersa QSA en contexto largo y cabeza MTP incluida |
| Parametros totales | 43.670.055.572 (~43,7 B) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3 B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible (se evalua con ventanas de 2.048 y 4.096 tokens; el maximo no se especifica) |
| Tipos de cuantizacion | NVFP4 W4A16 (Four-Over-Six) + FP8 E4M3 block-128 en down_proj sensibles; BF16 en disco para densas, atencion, hyper-connections, lm_head y MTP; FP8 por fila al cargar con `--fp8-dense` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con expertos enrutados cuyas proyecciones `gate_proj`, `up_proj` y `down_proj` se distribuyen en 40 capas. La model card menciona ademas atencion dispersa QSA para contexto largo, hyper-connections, una cabeza MTP (multi-token prediction) y una tabla PLE de n-gramas de 128 shards. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

La innovacion de esta variante es la cuantizacion mixta guiada por sensibilidad. Las ocho capas `down_proj` mas sensibles (3, 15, 19, 20, 30, 33, 35 y 39) se conservan en FP8 E4M3 con bloques de 128x128, lo que aporta +10,1 dB de SNR de pesos frente a NVFP4 por solo +0,87 GiB de VRAM. El resto de proyecciones de expertos enrutados (gate/up en las 40 capas y down en 32) se cuantizan a NVFP4 W4A16 desde BF16 con la receta Four-Over-Six y recorte MSE en 11 pasos. Las proyecciones densas, atencion, hyper-connections, `lm_head` y la cabeza MTP se guardan en BF16 y se cuantizan por fila a FP8 al cargar. La tabla PLE de n-gramas reutiliza los shards FP8 de RadixArk/Qwen4-35B-A3B-NVFP4. El esquema omite deliberadamente los tensores `input_scale` de W4A4 y requiere el motor Siphon con soporte asimetrico `Nvfp4GateUpFp8Down`.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento matematico: la evaluacion con el conjunto `math_reasoning` muestra top-1 del 84,61 %, superior a las variantes de referencia.
- Generacion de codigo: evaluada con un conjunto `code` con top-1 del 72,64 %.
- Procesamiento de contexto largo: soporta ventanas de al menos 4.096 tokens con atencion dispersa QSA en la evaluacion.
- Cabeza MTP (multi-token prediction) incluida, util para decodificacion especulativa.
- Tabla PLE de n-gramas para prediccion de tokens, reutilizada de la variante NVFP4 de RadixArk.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en una unica RTX 4090: el modelo cabe en 20,49 GiB con `--fp8-dense --kv fp8` y `cap=2048`, lo que permite servir un MoE de ~43,7 B en hardware de consumo sin cluster.
- Inferencia de baja latencia en local: con 216,3 tok/s en decodificacion B=1 (128 pasos) sobre RTX 4090, es adecuado para asistentes interactivos y generacion en tiempo real en estaciones de trabajo.
- Razonamiento matematico asistido: el top-1 del 84,61 % en `math_reasoning` lo hace util para tutoria, verificacion de calculos y generacion de problemas resueltos.
- Generacion y revision de codigo: el top-1 del 72,64 % en `code` permite integrarlo en editores, pipelines de revision o generacion de tests donde la latencia importa.
- Procesamiento de documentos largos: con ventanas de 4.096 tokens y perplejidad de 5,1373 en `long_ctx_4k`, sirve para resumen y extraccion sobre informes o articulos extensos.
- Experimentacion en investigacion de cuantizacion: al publicar la receta Four-Over-Six y el mapa de sensibilidad, es una referencia para estudiar el impacto de FP8 selectivo en MoE.
- Prototipado de agentes con MTP: la cabeza multi-token prediction incluida permite probar decodificacion especulativa en entornos de un solo GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (RTX 4090, Siphon con `--fp8-dense --kv fp8`):

| Metrica | RadixArk/Qwen4-35B-A3B-NVFP4 | Qwen4-35B-A3B-NVFP4-4o6 | Qwen4-35B-A3B-NVFP4-RCO-Down8 |
|---|---:|---:|---:|
| VRAM (`cap=2048`) | 19,61 GiB | 19,61 GiB | 20,49 GiB |
| Decodificacion B=1 (128 pasos) | 216,8 tok/s | 216,9 tok/s | 216,3 tok/s (-0,2 %) |
| wikitext2 PPL (2.048 tok) | 4,9688 | 4,9434 | 4,9397 (-0,59 %) |
| code PPL (2.048 tok) | 3,3043 (top1 72,20 %) | 3,2904 (top1 72,55 %) | 3,3248 (top1 72,64 %) |
| math_reasoning PPL (2.048 tok) | 2,2916 (top1 84,12 %) | 2,2634 (top1 84,51 %) | 2,2582 (-1,46 %, top1 84,61 %) |
| long_ctx_4k PPL (4.096 tok, QSA) | 5,1654 | 5,1582 | 5,1373 (-0,54 %) |
| PPL ponderada por tokens (10.236 pos) | 3,9843 | 3,9648 (-0,49 %) | 3,9642 (-0,50 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20,49 GiB con `cap=2048`, `--fp8-dense` y `--kv fp8` en RTX 4090; el repositorio en disco ocupa 47,8 GB.
- GPU recomendadas: RTX 4090 (24 GB) como objetivo principal; A100 y H100 son compatibles pero no se han publicado mediciones en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB; en GPUs de 16 GB o menos no hay datos que confirmen que quepa.
- Opciones de despliegue: exclusivamente Siphon (motor del autor) con soporte asimetrico `Nvfp4GateUpFp8Down`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 216,3 tok/s en decodificacion B=1 sobre RTX 4090; no hay datos de throughput con lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL ponderada | VRAM (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-RCO-Down8 | ~43,7 B | no disponible | 3,9642 | 20,49 GiB | Apache 2.0 | Siphon |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | 3,9843 | 19,61 GiB | Apache 2.0 | Siphon |
| Qwen4-35B-A3B-NVFP4-4o6 | no disponible | no disponible | 3,9648 | 19,61 GiB | no disponible | Siphon |
| Qwen/Qwen4-35B-A3B (BF16 base) | ~43,7 B | no disponible | no disponible | no disponible | Apache 2.0 | generico |

La variante RCO-Down8 mejora la perplejidad ponderada un 0,50 % frente a RadixArk y un 0,02 % frente a 4o6, con un coste de 0,88 GiB adicionales de VRAM y una perdida de throughput del 0,2 %. Los datos de contexto y de rendimiento del modelo base BF16 no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un motor especifico: solo funciona con Siphon y el esquema `Nvfp4GateUpFp8Down`; no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Omite los tensores `input_scale` de W4A4 de forma intencionada, lo que rompe la compatibilidad con cargadores NVFP4 estandar.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los shards PLE reutilizados de RadixArk.
- El rendimiento medido se limita a una RTX 4090 con `cap=2048`; no hay datos de escalado a lotes mayores ni a otras GPUs.
- La cuantizacion mixta introduce una perdida pequena pero medible en `code` (PPL 3,3248 frente a 3,2904 de 4o6), por lo que en tareas de codigo puede no ser la mejor opcion.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hxyulin/Qwen4-35B-A3B-NVFP4-RCO-Down8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Mapa de sensibilidad GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Siphon: https://github.com/hxyulin/siphon-engine
