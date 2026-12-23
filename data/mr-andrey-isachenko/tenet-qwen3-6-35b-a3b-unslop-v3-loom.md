# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom

## Resumen

Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom es un paquete de despliegue en formato AMD Loom (`hrx-loom`) derivado de `Qwen/Qwen3.6-35B-A3B`, un modelo MoE de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo publica el autor independiente mr-andrey-isachenko dentro de su proyecto Tenet Lab, y su proposito no es tanto ofrecer pesos nuevos como empaquetar una version "saneada" (surgery) del modelo base junto con kernels `.loom` y un manifiesto `model.json` con SHA-256 fijado, listo para ejecutarse en sistemas AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`) con 128 GB de memoria unificada.

La relevancia actual del paquete es doble: por un lado, demuestra un flujo completo de cirugia de pesos sobre un MoE (metodologia `H21` Strata Tier-Aware MoE Lancet y `H22` Coupled MTP/Looped Drafter Sync) con decodificacion especulativa integrada; por otro, ataca un nicho de hardware poco cubierto, las APU AMD de memoria unificada, donde la mayoria de stacks (vLLM, TGI) no tienen soporte nativo. El autor reporta 90,14% de expertos intactos tras la cirugia, MMLU-Pro de 74,60% (+1,68 pp frente al base) y MATH-500 de 82,40%.

El modelo esta disponible bajo licencia MIT, con pesos derivados de Qwen3.6-35B-A3B (cuyos terminos originales deben respetarse) y kernels adaptados de `loom-fun/ggml-org-Qwen3.6-35B-A3B-loom` tambien bajo MIT. El registro tiene 148 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3.6-35B-A3B) con decodificacion especulativa MTP/Looped Drafter |
| Parametros totales | 35B (aproximado, segun denominacion del modelo base) |
| Parametros activos | 3B (aproximado, segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el paquete referencia un GGUF intermedio (`Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF`) con paridad de layout binario verificada |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT (kernels y empaquetado); pesos derivados de Qwen/Qwen3.6-35B-A3B |
| Formato de pesos | AMD Loom (`.loom` kernel programs + `model.json` / `model.json.lock`); GGUF como formato intermedio |
| Hardware objetivo | AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`), 128 GB memoria unificada |
| Runtime | `hrx-loom==0.3.0` (`loom-fetch`, `loom-serve`) |

## Arquitectura y entrenamiento

El paquete parte de `Qwen/Qwen3.6-35B-A3B`, un transformer con mezcla de expertos (MoE) de 35B parametros totales y ~3B activos por token. Sobre ese checkpoint, Tenet Lab aplica dos procedimientos propietarios documentados en la model card: `H21` Strata Tier-Aware MoE Lancet, una cirugia selectiva de expertos guiada por estratos de importancia, y `H22` Coupled MTP/Looped Drafter Sync, que sincroniza el cabezal de prediccion multi-token (MTP) con un drafter en bucle para decodificacion especulativa. El autor declara que el 90,14% de los expertos permanecen intactos tras la cirugia, lo que sugiere una modificacion acotada y no un reentrenamiento completo.

Los datos de entrenamiento del modelo base no se detallan en la informacion disponible; si se listan tres datasets propios del autor asociados al proyecto: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`. El ultimo sugiere un componente de RL con verificacion (RLVR) orientado a consultas SQL de incidentes, aunque la model card no especifica si esos datasets se usaron para fine-tuning de este checkpoint concreto o solo como material de evaluacion y calibracion. No se documenta el uso de RLHF ni DPO en esta ficha.

La innovacion tecnica mas destacable del paquete es la paridad de layout binario: cada tensor GGUF y su `ggml_type` se verifican con 0 diferencias frente a `loom-fun/ggml-org-Qwen3.6-35B-A3B-loom`, lo que garantiza que los kernels `.loom` de AMD funcionen sin reescritura. Ademas, el manifiesto `model.json.lock` fija hashes SHA-256 de todos los artefactos, una practica util para despliegues reproducibles y auditables.

## Capacidades

- Generacion de texto en ingles, chino y ruso (los tres idiomas declarados).
- Razonamiento y matematicas: el autor reporta MATH-500 de 82,40% y MMLU-Pro de 74,60%.
- Generacion de codigo y consultas SQL, con un dataset especifico de RLVR para incidentes SQL (`Tenet-Incident-SQL-RLVR`).
- Decodificacion especulativa mediante MTP y drafter en bucle (`H22`), pensada para acelerar la inferencia en hardware AMD.
- Modo de razonamiento con etiquetas think, segun la referencia del CLI a un sucesor "think-safe" de `heretic`.
- Capacidad de ejecucion en memoria unificada de 128 GB, lo que permite cargar el modelo completo sin trocear entre VRAM y RAM del sistema.
- No se documentan capacidades de vision, audio ni tool calling / function calling en la informacion disponible.

## Casos de uso

- Asistente local en estacion de trabajo AMD Strix Halo: el paquete esta disenado para ejecutarse con `loom-serve` sobre Ryzen AI Max+ 395 con 128 GB de memoria unificada, lo que permite tener un MoE de 35B en local sin GPU discreta y sin depender de la nube.
- Analisis de incidentes y consultas SQL: el dataset `Tenet-Incident-SQL-RLVR` apunta a un uso de generacion y depuracion de SQL en contextos de postmortem; el modelo puede redactar consultas de diagnostico sobre logs y tablas de eventos.
- Razonamiento matematico asistido: con MATH-500 en 82,40%, es adecuado para resolver problemas de competicion y explicar el paso a paso en entornos educativos o de validacion interna.
- Prototipado de agentes con decodificacion especulativa: el drafter MTP integrado reduce la latencia por token, lo que resulta util en bucles de agente donde se encadenan muchas llamadas cortas.
- Evaluacion comparativa de tecnicas de cirugia MoE: investigadores pueden reproducir el pipeline `H21`/`H22` con el CLI `tenet-lab` (Apache-2.0) sobre sus propios checkpoints y comparar contra este paquete de referencia.
- Despliegue air-gapped con integridad verificada: el manifiesto `model.json.lock` con SHA-256 permite auditar que los pesos y kernels no han sido manipulados, algo relevante en entornos con requisitos de trazabilidad.
- Traduccion y generacion multilingue limitada a en/zh/ru: util en pipelines internos que operen en esos tres idiomas, aunque no cubre espanol.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la model card son los siguientes:

| Benchmark | Tenet-Qwen3.6-35B-A3B-Unslop-v3 | Base (Qwen3.6-35B-A3B) | Diferencia |
|---|---|---|---|
| MMLU-Pro | 74,60% | ~72,92% (inferido del +1,68 pp) | +1,68 pp |
| MATH-500 | 82,40% | no disponible | no disponible |
| Expertos intactos tras cirugia | 90,14% | n/a | n/a |

No se han publicado resultados de HumanEval, GSM8K, MMLU clasico ni benchmarks de velocidad (tokens/s) en la informacion disponible. Tampoco se detalla el protocolo de evaluacion (few-shot, temperatura, version del harness), por lo que las cifras deben tomarse como declaraciones del autor y no como resultados reproducidos de forma independiente.

## Requisitos de hardware

- VRAM / memoria: el paquete esta pensado para 128 GB de memoria unificada en AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`). No se especifica el consumo real en inferencia ni el tamano exacto de los artefactos `.loom`.
- GPU recomendadas: exclusivamente APUs AMD Strix Halo con `gfx1151`. No hay soporte documentado para NVIDIA (A100, H100, RTX 4090) ni para Apple Silicon en este paquete concreto.
- Cabe en GPU consumer: si, en el sentido de que Strix Halo es un SoC consumer de gama alta con memoria unificada; no cabe en GPUs consumer discretas de 16-24 GB por el tamano del modelo.
- Opciones de despliegue: `hrx-loom==0.3.0` mediante `loom-fetch` y `loom-serve`. El autor menciona tambien un GGUF intermedio (`Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF`) que podria usarse con llama.cpp, aunque no se documenta el procedimiento.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP/Looped Drafter deberia reducir la latencia por token frente a decodificacion autoregresiva pura, pero no se aportan cifras.
- El CLI `tenet-lab` permite exportar un LoRA GGUF de ~35 MB en 4 bits sobre una GPU de 16 GB (por ejemplo, una Colab T4), lo que facilita reproducir la cirugia sin el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom | 35B totales / ~3B activos | no disponible | MMLU-Pro 74,60%; MATH-500 82,40% | MIT (empaquetado) | HF, formato Loom para Strix Halo |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | no disponible | ~72,92% MMLU-Pro (inferido) | licencia de Qwen | HF, safetensors/GGUF |
| loom-fun/ggml-org-Qwen3.6-35B-A3B-loom | 35B totales / ~3B activos | no disponible | no disponible | MIT (kernels) | HF, formato Loom |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B totales / ~3B activos (REAP 256->112) | no disponible | 96,5% retencion en coding y math | no disponible en esta ficha | HF, GGUF 9,74 GiB / 7,23 GiB |

La comparativa relevante es contra el modelo base y contra el paquete Loom de referencia de AMD: este checkpoint anade la cirugia `H21`/`H22` y la decodificacion especulativa, manteniendo paridad de layout con el paquete oficial. Frente a la variante Compact v4 de 16B, este 35B conserva mas capacidad pero exige el hardware Strix Halo completo.

## Limitaciones y advertencias

- Cobertura idiomatica limitada: solo en, zh y ru. No hay soporte declarado de espanol, lo que restringe su uso en productos dirigidos a mercados hispanohablantes.
- Hardware muy especifico: el paquete `.loom` solo funciona en AMD Strix Halo (`gfx1151`) con `hrx-loom==0.3.0`. Fuera de ese entorno hay que recurrir al GGUF intermedio, cuyo procedimiento no esta documentado en la model card.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de 35B, puede generar contenido plausible pero incorrecto, especialmente en dominios no cubiertos por sus datasets. No se documentan evaluaciones de fidelidad factual.
- Benchmarks declarados por el autor: las cifras de MMLU-Pro y MATH-500 provienen de la model card y no se acompanan de protocolo detallado ni de replicacion independiente. Deben tratarse con cautela.
- Herencia de licencia del modelo base: aunque el empaquetado y los kernels son MIT, los pesos derivan de `Qwen/Qwen3.6-35B-A3B`, cuyos terminos originales deben respetarse. Verificar la licencia del base antes de uso comercial.
- Proyecto de autor unico y ecosistema joven: 148 descargas y 0 likes; el runtime `hrx-loom` esta en version 0.3.0. El soporte comunitario y la madurez del stack son limitados.
- Documentacion incompleta: no se especifican longitud de contexto, tipos de cuantizacion disponibles en este paquete, tamano exacto de los artefactos ni cifras de latencia. La ausencia de datos de tool calling limita su uso en pipelines de agentes que dependan de function calling.
- El CLI `tenet-lab` se describe como sucesor de `heretic` (archivado) y "think-safe"; conviene revisar su comportamiento con etiquetas think antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint intermedio GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Paquete Loom de referencia de AMD: https://huggingface.co/loom-fun/ggml-org-Qwen3.6-35B-A3B-loom
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Web del proyecto: https://tenet-lab.org
- Foundry (linter de datasets y SFT/DPO): https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval y https://github.com/tenet-lab/SecGym-Eval
- DOI del informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- DOI del paper v4: https://doi.org/10.5281/zenodo.24945467
- Runtime AMD Loom: https://loom-fun.dev
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Variante Compact v4 de 16B: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
