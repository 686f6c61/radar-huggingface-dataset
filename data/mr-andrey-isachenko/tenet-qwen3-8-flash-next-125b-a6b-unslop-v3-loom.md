# mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom

## Resumen

Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom es un paquete de inferencia en formato AMD Loom (`.loom`) derivado del modelo base Qwen/Qwen3.8-Flash-Next, un transformer de tipo Mixture of Experts con 125 000 millones de parametros totales y aproximadamente 6 000 millones activos por token (125B-A6B). Lo publica mr-andrey-isachenko (Tenet Lab), un laboratorio de investigacion unipersonal, y su proposito no es ofrecer un modelo nuevo desde cero sino un artefacto listo para ejecutar en sistemas AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`) con 128 GB de memoria unificada.

El paquete aplica lo que el autor denomina cirugia Tenet v3 (`H21` Strata Tier-Aware MoE Lancet y `H22` Coupled MTP/Looped Drafter Sync) sobre los pesos del modelo base, con el objetivo declarado de preservar el 90,16 % de los expertos intactos, evitar deriva en router, Engram y HC, y mejorar la coherencia del drafter de decodificacion especulativa (MTP KL -57,49 %). Incluye programas de kernel `.loom` y un manifiesto `model.json` con SHA-256 fijado, y se distribuye con licencia MIT.

Es relevante ahora porque ejemplifica una tendencia concreta: empaquetar modelos MoE de gran tamano para hardware de consumo con memoria unificada (APU AMD de 128 GB) mediante decodificacion especulativa y kernels nativos, en lugar de depender exclusivamente de GPUs discretas. Aun asi, el repositorio de Hugging Face aparece con 0,0 GB de tamano, 181 descargas y 0 likes, por lo que la disponibilidad real de los pesos debe verificarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) derivado de Qwen3.8-Flash-Next; empaquetado como AMD Loom (`.loom`) |
| Parametros totales | 125B (segun el nombre del modelo y la model card) |
| Parametros activos | A6B, aproximadamente 6B activos por token (no se detalla el numero exacto de expertos ni el top-k) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona exportacion LoRA en 4-bit para el CLI Tenet, no cuantizaciones del paquete Loom) |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | AMD Loom (`.loom` kernel programs + `model.json` / `model.json.lock`); el paquete se genera a partir de un GGUF intermedio (`...-Abliterated-Unslop-v3-GGUF`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE de 125B parametros totales con unos 6B activos, segun la nomenclatura del propio nombre del checkpoint. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; solo lista tres datasets propios del autor: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`. Tampoco se detalla la configuracion de atencion (si usa attention lineal, GQA o similar) ni la ventana de contexto.

La innovacion tecnica declarada es la "cirugia" Tenet v3, que combina dos procedimientos: `H21` Strata Tier-Aware MoE Lancet, una intervencion sobre subespacios de expertos guiada por anclas ortogonales, y `H22` Coupled MTP/Looped Drafter Sync, que sincroniza el drafter de decodificacion especulativa (Multi-Token Prediction) con el modelo principal. El autor afirma paridad binaria de layout con `loom-fun/unsloth-Qwen3.8-Flash-Next-loom` (0 diferencias en formas de tensor y `ggml_type`) y una reduccion del 57,49 % en la KL del MTP. Estos datos proceden exclusivamente de la model card y no se han verificado de forma independiente.

## Capacidades

- Generacion de texto y razonamiento en ingles, chino y ruso (los tres idiomas declarados).
- Decodificacion especulativa mediante MTP, con un drafter sincronizado por el procedimiento H22, orientada a reducir latencia en hardware Strix Halo.
- Ejecucion nativa en GPU integrada AMD `gfx1151` a traves de `loom-serve`, con soporte de memoria unificada de 128 GB.
- Soporte de etiquetas think, segun la referencia del CLI Tenet a un sucesor "`<think>`-safe" de `heretic`; la model card no detalla el modo de razonamiento del checkpoint.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: el comando de descarga usa el tag `vision-mtp`, lo que sugiere un componente de vision y MTP, pero no se documentan capacidades visuales concretas.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue local en estaciones Strix Halo: un equipo con Ryzen AI Max+ 395 y 128 GB de memoria unificada puede ejecutar el modelo con `loom-serve` sin GPU discreta, lo que resulta adecuado para laboratorios que quieren inferencia de un MoE de 125B en escritorio.
- Prototipado de decodificacion especulativa: el paquete incluye el drafter MTP sincronizado, por lo que sirve para medir el impacto de la decodificacion especulativa en latencia y throughput sobre `gfx1151` frente al modelo base sin cirugia.
- Evaluacion de tecnicas de cirugia de pesos: investigadores interesados en el metodo Lancet/Strata pueden reproducir el procedimiento con el CLI `tenet-lab` sobre sus propios checkpoints y comparar la conservacion de expertos y la deriva del router.
- Analisis de SQL e incidentes: uno de los datasets asociados (`Tenet-Incident-SQL-RLVR`) apunta a un ajuste orientado a consultas SQL y analisis de incidentes, util para asistentes internos de operaciones que generan y depuran consultas.
- Investigacion multilingue en en/zh/ru: el modelo declara esos tres idiomas, lo que permite probar transferencia entre ellos en tareas de generacion y razonamiento.
- Pipeline de exportacion a GGUF y LoRA: el ecosistema Tenet permite exportar LoRA en 4-bit (~35 MB) en un T4 de 16 GB, util para iterar sobre ajustes finos sin infraestructura dedicada.
- Referencia para integracion con llama.cpp/Ollama: al derivar de un GGUF, el paquete puede servir como punto de partida para conversiones a otros runtimes, aunque requeriria verificar la paridad de layout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas del procedimiento de cirugia (90,16 % de expertos intactos, 0,0 de deriva en router/Engram/HC, MTP KL -57,49 %, 0 diferencias de layout GGUF), no resultados en MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria: el paquete esta disenado para 128 GB de memoria unificada (Ryzen AI Max+ 395, "Strix Halo"). No se indica el consumo real de memoria del checkpoint en formato Loom.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con iGPU `gfx1151`; no se documenta soporte para GPUs discretas NVIDIA o AMD.
- GPU de consumo: el modelo de 125B no cabe en GPUs consumer de 8-24 GB. El autor ofrece alternativas mas pequenas en su organizacion (Qwen3.6-16B-A3B en 9,7 GiB, Gemma-4-14B-A4B en 9,7 GiB, Gemma-4-E4B en 5,0 GiB, Qwen3.5-4B en 2,6 GiB) para equipos de 6-16 GB.
- Opciones de despliegue: `hrx-loom==0.3.0` con `loom-fetch` y `loom-serve`; el ecosistema Tenet (`pip install tenet-lab`) permite exportar a GGUF y LoRA para llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom | 125B | ~6B | no disponible | MIT | Loom (`.loom`), repo de 0,0 GB |
| Qwen/Qwen3.8-Flash-Next (base) | 125B | ~6B | no disponible | no disponible en la informacion | Pesos originales en Hugging Face |
| loom-fun/unsloth-Qwen3.8-Flash-Next-loom | 125B | ~6B | no disponible | no disponible en la informacion | Loom, referencia de layout |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B | ~3B | no disponible | no disponible en la informacion | GGUF, ~9,7 GiB |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face muestra un tamano de 0,0 GB, por lo que los pesos pueden no estar materializados o requerir descarga via `loom-fetch`; conviene verificar antes de integrarlo.
- El modelo solo declara ingles, chino y ruso; no hay soporte documentado de castellano.
- No se documentan sesgos, comportamiento de alucinacion ni evaluaciones de seguridad; el ajuste "Unslop" sugiere una intervencion sobre estilo, pero no hay evidencia publica de su efecto.
- Las metricas de cirugia (expertos intactos, KL del MTP) son autoinformadas por el autor y no han sido verificadas de forma independiente.
- La licencia MIT se aplica al paquete, pero el modelo base Qwen3.8-Flash-Next puede tener condiciones propias; conviene revisar la licencia del checkpoint original antes de uso comercial.
- El despliegue esta atado a `hrx-loom==0.3.0` y a hardware AMD `gfx1151`; no hay garantia de portabilidad a otros runtimes sin conversion.
- El proyecto lo mantiene una sola persona, con 181 descargas y 0 likes; el soporte y la longevidad del ecosistema Loom son inciertos.
- No se especifica la longitud de contexto, lo que limita la planificacion de cargas con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF intermedio: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Checkpoint de referencia: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Paquete Loom de referencia: https://huggingface.co/loom-fun/unsloth-Qwen3.8-Flash-Next-loom
- AMD Loom: https://loom-fun.dev
- Repositorio del CLI Tenet: https://github.com/mrAndreyIsachenko/tenet-lab
- Web del proyecto: https://tenet-lab.org
- Foundry (linter de datasets y SFT/DPO): https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
