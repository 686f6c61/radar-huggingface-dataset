# MoxxyLabsAI/KERN-35B-mod-nextjs16-jsts

## Resumen

KERN-35B-mod-nextjs16-jsts es un adaptador LoRA de conocimiento (denominado VELM, Verified Expert Language Model) de 86,3 MB para el modelo base Qwen/Qwen4-35B-A3B, publicado por MoxxyLabsAI. Su funcion es especializar el modelo base en Next.js 16 (App Router), TypeScript y JavaScript sin necesidad de reentrenar ni distribuir un checkpoint completo de mas de 20 GB.

El adaptador modifica 190 capas lineales del backbone compartido (rank 64, modo shared_unmerged) y deja intactos los 256 expertos MoE enrutados y los embeddings Engram del modelo base. Se distribuye en formato GGUF F16 para llama.cpp, con un tiempo de intercambio en caliente declarado de 0,71 ms y descarga limpia mediante scale=0 sin deriva permanente del modelo base.

Es relevante porque propone un patron de especializacion modular: un unico modelo base MoE de 35B y adaptadores pequenos intercambiables por framework, con enrutado automatico por ficheros (por ejemplo, activacion al detectar next.config.*). El autor reporta 14/15 en las evaluaciones oficiales de Next.js 16 y 59/60 en un holdout general de TypeScript.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Qwen/Qwen4-35B-A3B); 190 capas lineales del backbone compartido, rank 64, shared_unmerged |
| Parametros totales | No disponibles para el adaptador; el modelo base se denomina 35B-A3B (35B totales, 3B activos segun nomenclatura, dato no verificado en la informacion proporcionada) |
| Parametros activos | No disponible (aplicable al modelo base, no al adaptador) |
| Longitud de contexto | No disponible en el adaptador; los ejemplos de uso del autor emplean -c 32768 y mencionan ~36 tok/s a 128K con el base |
| Tipos de cuantizacion | Adaptador en GGUF F16 (86,28 MB); el base recomendado se usa en UD-IQ4_XS con Engram en IQ4_NL |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA F16); manifiesto adapter_manifest.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre 190 capas lineales del backbone compartido del modelo base Qwen/Qwen4-35B-A3B, en configuracion shared_unmerged. No modifica los 256 expertos MoE enrutados ni los embeddings Engram, lo que permite cargarlo y descargarlo en caliente en llama.cpp sin recargar los pesos base. El fichero principal es Qwen4-35B-A3B-mod-nextjs16-jsts-v2-r64-F16.gguf (90.467.584 bytes, SHA-256 ede98d66775c20e96dea1f94ec659beb16688051cb8b0aec941eba87a355a288).

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor si documenta ablaciones controladas (P1.M22-E2) que comparan el LoRA con RAG offline BM25: los doc-packs offline aportaron +17,5 puntos porcentuales en APIs de librerias que cambian rapido, frente a +2,5 pp del LoRA solo con documentacion, por lo que recomienda combinar ambos.

## Capacidades

- Generacion de codigo especializada en Next.js 16 App Router, TypeScript y JavaScript, activada sobre el modelo base Qwen4-35B-A3B.
- Intercambio en caliente (hot-swap) en llama.cpp y TurnQ con latencia declarada de 0,71 ms y descarga limpia con scale=0.
- Enrutado por ficheros: TurnQ puede activar el adaptador automaticamente al detectar next.config.*.
- Razonamiento del modelo base mediante el flag --reasoning on y --reasoning-budget 1024 en llama-server (capacidad heredada del base, no del adaptador).
- Navegacion de codigo inteligente y doc-packs offline integrados en TurnQ (34 Foundry Doc-Packs).
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada para este adaptador.
- Capacidades multilingues: solo ingles declarado; el resto de idiomas depende del modelo base y no esta documentado aqui.

## Casos de uso

- Desarrollo de aplicaciones Next.js 16 App Router en local: el adaptador especializa al modelo base en las APIs y convenciones de Next.js 16, con 14/15 en las evaluaciones oficiales del framework, por lo que es adecuado para generar rutas, layouts, server components y configuracion.
- Asistencia de codigo TypeScript/JavaScript en IDE o CLI: con 59/60 en el holdout general de TypeScript, puede usarse para refactorizaciones y generacion de tipos sin regresion apreciable en codigo general.
- Entornos con portatiles de 32 GB: el autor reporta 19,66 GiB de GPU y 2,01 GiB de RSS de CPU en un MacBook Pro de 32 GB con el base en UD-IQ4_XS, lo que permite ejecutar el stack completo en Apple Silicon sin nube.
- Pipelines de migracion de proyectos a Next.js 16: combinando el adaptador con los doc-packs offline de TurnQ se cubren tanto convenciones del framework como APIs que cambian con frecuencia (el autor mide +17,5 pp con RAG BM25).
- Agentes de codigo con enrutado por contexto: TurnQ activa el adaptador al detectar next.config.* y lo desactiva con scale=0, permitiendo alternar entre especializaciones sin recargar el modelo base.
- Evaluacion y auditoria reproducible: el repositorio incluye manifiesto, checksum y un scoreboard publico en lab.moxxylabs.com, util para validar integridad en entornos de CI.
- Formacion o prototipado de adaptadores modulares: el patron shared_unmerged con rank 64 sobre 190 capas sirve como referencia para crear adaptadores por framework sobre el mismo base MoE.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Next.js 16 Official Evals (n=15, sin AGENTS.md) | 14/15 (93,3% auditado) | k=1: 13/15; k=4: 14/15; build pass: 15/15 |
| General TypeScript Holdout (n=60) | 59/60 (98,3%) | Sin regresion en codigo general |
| Latencia de hot-swap del adaptador | 0,71 ms | Sin recarga de pesos base; scale=0 restaura el base exacto |
| Huella de memoria (MacBook Pro 32 GB) | 19,66 GiB GPU + 2,01 GiB CPU RSS | ~36 tok/s a 128K en Apple Silicon |
| Ablacion LoRA vs RAG offline (P1.M22-E2) | +2,5 pp LoRA vs +17,5 pp BM25 | Sobre APIs de librerias que cambian rapido |

Los resultados se obtuvieron sobre unsloth/Qwen4-35B-A3B-GGUF en UD-IQ4_XS con Engram fijado en CPU (-ot per_layer_token_embd=CPU) y sin APIs en la nube. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 86,28 MB; el consumo total depende del modelo base. El autor reporta 19,66 GiB de GPU y 2,01 GiB de RSS de CPU en un MacBook Pro de 32 GB con el base en UD-IQ4_XS.
- GPU recomendadas: Apple Silicon de 32 GB o mas (configuracion validada por el autor). Para GPU dedicadas no hay datos publicados en la informacion proporcionada.
- Cabe en GPU consumer: si, en Apple Silicon de 32 GB segun la medicion del autor; no hay datos para RTX 4090 u otras consumer.
- Opciones de despliegue: llama.cpp (llama-server con --lora, --ple, -ot per_layer_token_embd=CPU, --flash-attn on, -ctk q8_0, -ctv q8_0, --cache-ram 2048) y TurnQ CLI (MIT), que gestiona llama-server, flags de Engram y enrutado de LoRA.
- Latencia y throughput: ~36 tok/s a 128K en el MacBook Pro de 32 GB citado; hot-swap de 0,71 ms.
- Advertencia de despliegue: en Macs de 32 GB no pasar --mlock, porque forzaria la tabla Engram de 10,7 GiB a RAM cableada y provocaria swap.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KERN-35B-mod-nextjs16-jsts | LoRA GGUF sobre Qwen4-35B-A3B | Adaptador 86,3 MB; base 35B-A3B | No disponible en el adaptador (ejemplos a 32K; base citado a 128K) | 14/15 Next.js 16; 59/60 TS holdout | Apache 2.0 | Hugging Face, llama.cpp, TurnQ |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B totales, 3B activos (segun nomenclatura) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Fine-tune monolitico por framework (patron alternativo citado por el autor) | Checkpoint completo | Mas de 20 GB por framework | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada; la comparativa se limita a tipo de artefacto, tamano y licencia.

## Limitaciones y advertencias

- El adaptador solo cubre Next.js 16 App Router, TypeScript y JavaScript; fuera de ese dominio el comportamiento depende del modelo base.
- Idioma declarado: solo ingles. El rendimiento en castellano u otros idiomas no esta documentado.
- El LoRA aporta poco en APIs que cambian con rapidez (+2,5 pp frente a +17,5 pp de RAG BM25 segun el autor); se recomienda combinarlo con doc-packs offline.
- Los benchmarks publicados son del autor (n=15 y n=60) y no incluyen suites estandar como MMLU o HumanEval; el recuento de parametros del modelo base no esta verificado.
- Riesgo de alucinacion en APIs recientes de Next.js 16 no cubiertas por el entrenamiento; no hay datos sobre tasas de alucinacion.
- Requiere emparejarlo con el base GGUF compatible (UD-IQ4_XS de unsloth) y respetar el checksum SHA-256; no se redistribuyen pesos base.
- En Macs de 32 GB, usar --mlock provoca swap por la tabla Engram de 10,7 GiB.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir tambien la licencia del modelo base.
- El repositorio tiene 125 descargas y 2 likes en el momento de la consulta; el ecosistema TurnQ es joven y con soporte limitado fuera de macOS, Linux y Windows.

## Enlaces

- Hugging Face: https://huggingface.co/MoxxyLabsAI/KERN-35B-mod-nextjs16-jsts
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF recomendado del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio TurnQ: https://github.com/MoxxyLabs/TurnQ
- Scoreboard y laboratorio: https://lab.moxxylabs.com/
- Mapa de modulos: https://lab.moxxylabs.com/models
- Doc-packs offline: https://huggingface.co/datasets/MoxxyLabsAI/turnq-foundry-doc-packs
