# BlairQ/qwen4-35b-a3b-idiotsavant_sm_86

## Resumen

`BlairQ/qwen4-35b-a3b-idiotsavant_sm_86` es una variante cuantizada y ajustada de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con capacidad de vision, publicado por el usuario BlairQ. Parte de la edicion sin censura de yanauto/Qwen4-35B-A3B-Heretic, derivada a su vez del base oficial Qwen/Qwen4-35B-A3B, y le fusiona el adaptador LoRA de rdsm (`qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora`, RL agentico) con peso 1.0 en atencion y atencion lineal. El resultado se comprime a pesos int4 con rotacion de Hadamard en la entrada de cada capa lineal cuantizada, y se sirve en W4A8 con cache KV int8.

La propuesta es un checkpoint de investigacion orientado a despliegue local de alta velocidad en GPU Ampere de consumo (dos RTX 3090, sm_86) con una ventana de 450.000 tokens por peticion y hasta 6 peticiones concurrentes. No es un checkpoint int4 intercambiable: requiere el fork `vllm-idiotsavant` para aplicar las rotaciones y los kernels enteros; con vLLM estandar o transformers el modelo produce salida incorrecta. El repositorio pesa 34,7 GB y el autor declara 32,6 GB de pesos.

Es relevante como ejemplo de receta de cuantizacion agresiva (W4A8 + rotaciones + tabla de embeddings int4 en memoria del host) combinada con decodificacion especulativa propia (DFlash2) para agentes de programacion en hardware de gama consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B), con atencion y atencion lineal; pesos int4 con rotacion de Hadamard; se mencionan hyper-connections |
| Parametros totales | Nominalmente 35B (segun el nombre del modelo base y la model card: "35B of experts"); no se publica desglose exacto |
| Parametros activos | Nominalmente 3B ("3B awake at a time"); no se publica cifra oficial en la informacion disponible |
| Longitud de contexto | 450.000 tokens por peticion; cache KV int8 de 1.388.513 tokens en 2x RTX 3090 (8,0 GiB por tarjeta), equivalente a 3,09 peticiones completas de 450k simultaneas |
| Tipos de cuantizacion | W4A8: pesos int4 x activaciones int8 por token; cache KV int8; cabeza de salida int8; hyper-connections int8; tabla de embeddings por capa en int4 (formato custom `ple_int4g32m.json`) en RAM del host; se citan tags int4, w4a8, gptq, quarot, compressed-tensors |
| Idiomas soportados | en, es, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (shards); cuantizacion int4 custom con rotacion por familia (`config.json` -> `residual_rotation`); drafter DFlash2 en `dflash2/` |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos derivada de Qwen4-35B-A3B: 35B de parametros totales con aproximadamente 3B activos por token. Sobre ese base se aplico la edicion "abliterated" y sin censura de yanauto/Qwen4-35B-A3B-Heretic, y despues se fusiono el LoRA de RL agentico de rdsm con peso 1.0 en los modulos de atencion y atencion lineal. El autor no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el base; la informacion disponible no cubre esos datos.

La innovacion tecnica esta en el pipeline de cuantizacion y servicio, no en el entrenamiento: cada capa lineal cuantizada espera una rotacion de Hadamard aplicada a su entrada (tamano de bloque y signos por familia definidos en `config.json`, campo `residual_rotation`), lo que permite pesos int4 con activaciones int8 por token sin degradar significativamente la calidad. La tabla de embeddings por capa se mantiene en int4 en RAM del host (per-layer embedding). El fork `vllm-idiotsavant` aporta kernels CUDA 13.5 para sm_86, kernels fusionados (`sk46_sig`, `sk58_sig`, `sk100_copia_cuenta`, `sk105_dflash_conv`, `sk106_arbol_aceptar`), argmax local voraz (128 B frente a 4 MB por PCIe), 22 lineales W8A16 para el drafter, cache en disco de `.cubin` (340x mas rapido en ensamblado PTX) y `malloc_trim` que reduce la RAM del host a 9,05 GiB (un 55% menos). La decodificacion especulativa usa un drafter DFlash2 entrenado contra este mismo checkpoint.

## Capacidades

- Generacion de texto en ingles, castellano y chino.
- Razonamiento con modo de pensamiento (etiquetas think) y control de esfuerzo de razonamiento (`reasoning_effort` configurable, `xhigh` en los benchmarks del autor).
- Entrada multimodal de imagen y texto (`pipeline_tag: image-text-to-text`).
- Programacion y tareas agenticas: el autor reporta uso con opencode, 10/10 sesiones anti-bucle sin bucles ni llamadas rotas, y una tarea de RPG de consola verificada con 17 tests unitarios.
- Codigo en modo puro (sin razonamiento) con tasas de generacion superiores al modo con pensamiento.
- Capacidad no censurada ("uncensored", "abliterated") segun el autor, con posibles efectos sobre la seguridad y la coherencia.
- Decodificacion especulativa integrada (DFlash2) para acelerar la generacion.
- No se documentan en la informacion disponible capacidades de tool calling estructurado, audio ni agentes con herramientas externas mas alla de lo indicado.

## Casos de uso

- Servicio local de generacion de codigo en GPU de consumo: con dos RTX 3090 y el stack `vllm-idiotsavant` el autor mide 482,9-497,8 tok/s en codigo puro (1 peticion, 9,39 ms/paso) y 300,1 tok/s en codigo con etiquetas think, lo que permite completar en segundos respuestas de codigo largas sin salir de un equipo propio.
- Agentes de programacion multi-paso: el LoRA fusionado procede de RL agentico y el autor verifica sesiones con opencode sin bucles; el modelo es adecuado para tareas de edicion de repositorio donde se encadenan pasos y se necesita mantener contexto largo.
- Procesamiento de contextos muy largos (hasta 450.000 tokens): util para analisis de repositorios completos, revision de documentacion extensa o comparacion de ficheros grandes en una sola peticion, con 6 peticiones concurrentes y cache KV int8 de 1,39 M de tokens.
- Evaluacion academica y reproducible de cuantizacion: el repositorio incluye receta, rotaciones y drafter, por lo que sirve para estudiar el impacto de W4A8 + Hadamard frente a BF16 en tareas de razonamiento (GPQA Diamond) y codigo (LiveCodeBench).
- Investigacion sobre alineacion y censura: al ser una edicion "abliterated" sobre Qwen4-35B-A3B, puede emplearse en estudios comparativos de comportamiento entre versiones alineadas y no alineadas, con las precauciones de seguridad correspondientes.
- Generacion asistida en entornos sin conectividad: el despliegue con Docker y compose propio permite levantar un servidor compatible con endpoints en una maquina con dos GPU de 24 GB, util para laboratorios con requisitos de privacidad.
- Prototipado de servidores de inferencia de alto rendimiento: el fork y sus kernels sirven como banco de pruebas para medir throughput de prefill en frio (8.756 tok/s a 11k, 8.742 tok/s a 22k, 7.781 tok/s a 57k) y latencia de verificacion (9,39 ms/paso).

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre el modelo servido en W4A8, KV int8, DFlash2, 2x RTX 3090, contexto de 450.000 tokens y 6 peticiones concurrentes, con `reasoning_effort` `xhigh` y modo de pensamiento (una ejecucion por benchmark). "Previo" es el checkpoint anterior del mismo repositorio, sin LoRA.

| Benchmark | n | Este modelo | Previo | Qwen4-35B-A3B BF16 (card) | Qwen3.8-27B idiotSavant | Limite (este / previo) | Cortes (este / previo) |
|---|---|---|---|---|---|---|---|
| IFBench | 300 | 45,0 | 46,3 | no publicado | 83,0 | 200.000 / 430.000 | 0 / 2 |
| GPQA Diamond | 198 | 89,4 | 88,9 | 86,9 | 91,9 | 430.000 / 430.000 | 0 / 2 |
| LiveCodeBench v6 (2025-02-01..2025-05-01) | 131 | 63,4 | 63,4 | no publicado | 90,8 | 430.000 / 430.000 | 2 / 4 |
| LiveCodeBench v6 por dificultad: easy (31) / medium (39) / hard (61) | | 90,3 / 76,9 / 41,0 | 87,1 / 74,4 / 44,3 | no disponible | no disponible | | |

Rendimiento de generacion y prefill declarado por el autor (2x RTX 3090, TP=2, CUDA 13.5, `spec=7`, `vivo=1`):

| Metrica | Valor |
|---|---|
| Generacion de prosa (2k) | 277,9 tok/s |
| Generacion de codigo con etiquetas think (2k) | 300,1 tok/s |
| Codigo puro (1 peticion) | 482,9-497,8 tok/s; 9,39 ms/paso |
| Throughput total con 6 peticiones | 651 tok/s |
| Prefill en frio a 11k / 22k / 57k | 8.756 / 8.742 / 7.781 tok/s |
| RAM total del host (4 procesos) | 9,05 GiB |
| Drafter DFlash2 | 4,43 tokens por paso en peticiones agenticas de codigo con muestreo de opencode, 5 tokens de borrador |

## Requisitos de hardware

- VRAM: el autor no publica el consumo de VRAM exacto; si publica que la cache KV int8 ocupa 8,0 GiB por tarjeta en la configuracion de 2x RTX 3090 y que el repositorio pesa 34,7 GB (32,6 GB de pesos declarados). No se infieren cifras de VRAM a partir del recuento de parametros.
- GPU recomendadas segun el autor: 2x RTX 3090 (24 GB cada una, sm_86, Ampere) con tensor parallelism TP=2; el stack esta compilado para CUDA 13.5 y sm_86.
- GPU consumer: el despliegue documentado si cabe en dos RTX 3090; no hay datos publicados sobre RTX 4090 ni sobre configuraciones de una sola tarjeta.
- Despliegue: requiere el fork `vllm-idiotsavant` (https://github.com/idiotsavant-labs/vllm-idiotsavant), con imagen Docker publica `ghcr.io/blairq/vllm-idiotsavant` y compose `docker/idiotsavant/docker-compose.qwen4-35b-sm86.yml`. vLLM estandar y transformers no ejecutan correctamente el checkpoint.
- Latencia y throughput: segun los datos del autor, 9,39 ms por paso de verificacion, 277,9-497,8 tok/s segun tarea y 651 tok/s agregados con 6 peticiones; prefill de 7.781-8.756 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BlairQ/qwen4-35b-a3b-idiotsavant_sm_86) | 35B MoE, ~3B activos | 450.000 tokens | IFBench 45,0; GPQA Diamond 89,4; LiveCodeBench v6 63,4 | apache-2.0 | Hugging Face, requiere fork de vLLM |
| Checkpoint previo del mismo repositorio (sin LoRA) | 35B MoE, ~3B activos | 450.000 tokens | IFBench 46,3; GPQA Diamond 88,9; LiveCodeBench v6 63,4 | apache-2.0 | Mismo repositorio |
| Qwen/Qwen4-35B-A3B (BF16 oficial) | 35B MoE, ~3B activos | no disponible | GPQA Diamond 86,9; IFBench y LiveCodeBench v6 no publicados en la card | no disponible en la informacion proporcionada | Hugging Face (base_model) |
| BlairQ/qwen3.8_27b_idiotSavant_sm_86 | 27B (familia Qwen3.8) | no disponible | IFBench 83,0; GPQA Diamond 91,9; LiveCodeBench v6 90,8 | no disponible en la informacion proporcionada | Mismo autor, misma imagen Docker |

## Limitaciones y advertencias

- El checkpoint no es un int4 estandar: sin el fork `vllm-idiotsavant` y sin aplicar las rotaciones de `config.json` (`residual_rotation`) y el formato de embeddings `ple_int4g32m.json`, la salida es incorrecta.
- La model card lo etiqueta como "uncensored" y "abliterated": puede producir contenido inapropiado o incumplir politicas de contenido si se usa en aplicaciones publicas sin filtros adicionales.
- La edicion sin censura y la fusion de LoRA pueden degradar la instruccion-following: IFBench baja de 46,3 a 45,0 respecto al checkpoint previo, mientras que GPQA Diamond sube ligeramente (88,9 a 89,4).
- En LiveCodeBench v6 se registran 2 respuestas cortadas por limite de tokens (2 de 131) y en IFBench 0; con el checkpoint previo fueron 2 y 4 respectivamente.
- Las cifras de benchmarks corresponden a una sola ejecucion por prueba, con harness externo no incluido en el repositorio, y en un hardware concreto (2x RTX 3090); no hay validacion independiente publicada.
- Solo se declaran idiomas en, es y zh; no hay datos de rendimiento fuera de esos idiomas.
- Riesgo de alucinacion: no hay evaluaciones de factualidad publicadas en la informacion disponible.
- La licencia apache-2.0 se declara en la model card, pero el modelo base Qwen/Qwen4-35B-A3B y la edicion intermedia yanauto/Qwen4-35B-A3B-Heretic no tienen licencia detallada en la informacion disponible; conviene verificar las condiciones de esos modelos antes de uso comercial.
- El autor advierte de que el contador de parametros del Hub es "sin verificar" y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/BlairQ/qwen4-35b-a3b-idiotsavant_sm_86
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion sin censura intermedia: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- LoRA agentico: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora
- Modelo hermano: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86
- Fork de vLLM: https://github.com/idiotsavant-labs/vllm-idiotsavant
- Compose de ejemplo: https://github.com/idiotsavant-labs/vllm-idiotsavant/blob/main/docker/idiotsavant/docker-compose.qwen4-35b-sm86.yml
- Imagen Docker: ghcr.io/blairq/vllm-idiotsavant
- Referencias citadas en los tags: arXiv:2404.00456, arXiv:2405.16406, arXiv:2501.13484 (https://arxiv.org/abs/2404.00456, https://arxiv.org/abs/2405.16406, https://arxiv.org/abs/2501.13484)
