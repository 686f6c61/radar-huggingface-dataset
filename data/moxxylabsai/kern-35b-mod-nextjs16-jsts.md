# MoxxyLabsAI/KERN-35B-mod-nextjs16-jsts

## Resumen

KERN-35B VELM Adapter (Next.js 16 + JS/TS, v0.2.0) es un adaptador LoRA de conocimiento de 86,3 MB publicado por MoxxyLabsAI para el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35B parametros totales. El adaptador especializa al modelo base en Next.js 16 App Router, TypeScript y JavaScript, y se distribuye en formato GGUF F16 para su uso con llama.cpp o con la herramienta TurnQ del propio autor.

La propuesta tecnica es un "hot-swappable adapter": en lugar de mantener checkpoints monoliticos de mas de 20 GB por framework, el adaptador modifica 190 capas lineales del backbone compartido (rango 64, `shared_unmerged`) y deja intactos los 256 expertos enrutados del MoE y los embeddings Engram. Segun el autor, se activa y desactiva en 0,71 ms sin recargar pesos base y con `scale=0` restaura exactamente el modelo original.

Es relevante porque demuestra un patron de despliegue local en Apple Silicon de 32 GB: el modelo base cuantizado a UD-IQ4_XS con el adaptador ocupa 19,66 GiB de GPU y 2,01 GiB de RSS en CPU, con unos 36 tok/s a 128K de contexto. El repositorio solo contiene el adaptador, no los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Qwen/Qwen4-35B-A3B); 190 capas lineales del backbone compartido, rango 64 |
| Parametros totales | 35B en el modelo base (no verificado); adaptador de 86,3 MB |
| Parametros activos | No disponible (modelo base MoE con 256 expertos enrutados; numero de activos no indicado) |
| Longitud de contexto | Hasta 128K segun las mediciones del autor (ejemplo de servidor con `-c 32768`) |
| Tipos de cuantizacion | Adaptador en F16 GGUF; base recomendada UD-IQ4_XS (2 shards) + IQ4_NL para Engram en CPU |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA F16), `adapter_manifest.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre 190 capas lineales del backbone compartido del modelo base Qwen4-35B-A3B, sin tocar los 256 expertos enrutados del MoE ni los embeddings Engram. Se distribuye como GGUF F16 de 90.467.584 bytes (86,28 MB) con SHA-256 `ede98d66775c20e96dea1f94ec659beb16688051cb8b0aec941eba87a355a288`, y se carga con la opcion `--lora` de llama.cpp o mediante la gestion de adaptadores de TurnQ.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor si documenta una ablacion controlada (`P1.M22-E2`) en la que compara el adaptador LoRA con RAG offline BM25 sobre doc-packs: +2,5 pp para LoRA frente a +17,5 pp para los doc-packs en APIs de librerias que cambian rapido, por lo que recomienda combinar ambos. La innovacion principal declarada es el intercambio en caliente del adaptador (0,71 ms) con desactivacion limpia mediante `scale=0`, sin deriva permanente del modelo base.

## Capacidades

- Generacion de codigo especializada en Next.js 16 App Router, TypeScript y JavaScript.
- Razonamiento activable mediante etiquetas think y `--reasoning-budget` (ejemplo con 1024 tokens en la configuracion del autor).
- Uso como adaptador LoRA cargable y descargable en llama.cpp sin reiniciar el servidor.
- Enrutado automatico por archivos en TurnQ: se activa cuando detecta `next.config.*` con latencia inferior a 1 ms.
- Capacidades heredadas del modelo base Qwen4-35B-A3B (no detalladas en la model card del adaptador).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistente de desarrollo local para proyectos Next.js 16: el adaptador se activa automaticamente al detectar `next.config.*` en TurnQ y aplica conocimiento de App Router sin cambiar de modelo ni llamar a APIs en la nube.
- Migracion de aplicaciones a Next.js 16: con 14/15 en las evaluaciones oficiales del framework y 15/15 de build pass, el modelo puede generar y corregir codigo de rutas, layouts y server components en un flujo de edicion iterativa.
- Generacion de codigo TypeScript/JavaScript en produccion: con 59/60 en el holdout general de TypeScript, mantiene calidad en codigo no especifico de Next.js sin regresion perceptible.
- Entornos sin conectividad: todo el pipeline (llama-server, adaptador y doc-packs offline de TurnQ) funciona sin APIs externas, adecuado para equipos con requisitos de confidencialidad.
- Equipos con portatiles Apple Silicon de 32 GB: el conjunto base cuantizado mas adaptador cabe en 19,66 GiB de GPU y 2,01 GiB de RSS en CPU, con unos 36 tok/s a 128K, lo que permite un asistente de codigo local en el propio portatil.
- Servidores multi-framework: el cambio de adaptador en 0,71 ms permite mantener un unico modelo base cargado y alternar especializaciones por proyecto o por archivo detectado.
- Pipelines de revision de codigo: el modo de razonamiento con presupuesto de 1024 tokens permite analizar diffs y explicar errores de build en un contexto de 32K-128K.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados sobre `unsloth/Qwen4-35B-A3B-GGUF` (UD-IQ4_XS, Engram fijado en CPU) sin APIs en la nube:

| Evaluacion | Resultado | Notas |
|---|---|---|
| Next.js 16 Official Evals (n=15, sin `AGENTS.md`) | 14/15 (93,3%) | k=1: 13/15; k=4: 14/15; build pass: 15/15 |
| General TypeScript Holdout (n=60) | 59/60 (98,3%) | Sin regresion general de codigo |
| Latencia de hot-swap del adaptador | 0,71 ms | Sin recarga de pesos base; `scale=0` restaura el base exacto |
| Huella de memoria (MacBook Pro 32 GB) | 19,66 GiB GPU + 2,01 GiB CPU RSS | ~36 tok/s a 128K |

No hay comparativas publicadas frente a otros modelos o adaptadores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,66 GiB en GPU para el conjunto base UD-IQ4_XS mas adaptador, segun la medicion del autor en Apple Silicon.
- Memoria adicional: 2,01 GiB de RSS en CPU y una tabla Engram de 10,7 GiB fijada en CPU con `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: Apple Silicon de 32 GB (MacBook Pro) es el objetivo declarado; GPU dedicadas no se mencionan.
- Cabe en consumer GPU: si, en equipos Apple Silicon de 32 GB; en GPUs NVIDIA consumer no hay datos publicados.
- Opciones de despliegue: llama-server de llama.cpp con `--lora`, y TurnQ CLI (MIT) que gestiona llama-server, flags de Engram, doc-packs offline y enrutado de LoRA.
- Aviso para Macs de 32 GB: no usar `--mlock` (forzaria la tabla Engram de 10,7 GiB a RAM cableada y provocaria swap); mantener `--cache-ram 2048`.
- Rendimiento estimado: ~36 tok/s a 128K de contexto en el MacBook Pro de 32 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| KERN-35B VELM Adapter (Next.js 16 + JS/TS) | LoRA GGUF sobre Qwen4-35B-A3B | 86,3 MB de adaptador; base 35B | hasta 128K | Apache 2.0 | Especializado en Next.js 16, TS y JS; hot-swap en 0,71 ms |
| Qwen/Qwen4-35B-A3B (base) | MoE | 35B | no disponible en esta ficha | Apache 2.0 | Modelo base sin especializacion de framework |
| Checkpoint monolitico fine-tuned por framework | Transformer/MoE completo | 20+ GB por checkpoint | no disponible | no disponible | Enfoque alternativo que el autor evita; requiere recargar pesos |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador: es obligatorio descargar el modelo base Qwen/Qwen4-35B-A3B y una cuantizacion compatible (recomendada UD-IQ4_XS).
- Solo ingles declarado; no hay soporte multilingue documentado.
- Los benchmarks son del autor (n=15 y n=60) y no han sido replicados de forma independiente.
- La ablacion del propio autor muestra que el LoRA aporta poco en documentacion de APIs cambiantes (+2,5 pp) frente a RAG offline (+17,5 pp); conviene combinarlo con doc-packs.
- El adaptador esta acoplado a la arquitectura y cuantizacion del base (Engram en CPU, `shared_unmerged`); no es portable a otros modelos.
- En Macs de 32 GB, usar `--mlock` provoca swap por la tabla Engram de 10,7 GiB.
- Riesgo de alucinacion en APIs muy recientes: el conocimiento del adaptador esta fijado en el momento del entrenamiento.
- Licencia Apache 2.0, compatible con uso comercial, siempre que se respete la atribucion y los terminos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MoxxyLabsAI/KERN-35B-mod-nextjs16-jsts
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GGUF recomendada: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- TurnQ CLI: https://github.com/MoxxyLabs/TurnQ
- Scoreboard y laboratorio: https://lab.moxxylabs.com/
- Mapa de modulos: https://lab.moxxylabs.com/models
- Doc-packs offline: https://huggingface.co/datasets/MoxxyLabsAI/turnq-foundry-doc-packs
