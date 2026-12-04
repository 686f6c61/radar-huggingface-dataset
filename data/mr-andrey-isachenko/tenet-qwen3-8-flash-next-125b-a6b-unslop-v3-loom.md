# mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom

## Resumen

Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom es un paquete de despliegue en formato nativo de AMD Loom (`hrx-loom`) para el modelo derivado Tenet-125B-A6B-Qwen3.8-Unslop-v3, un fine-tune quirurgico del modelo base Qwen/Qwen3.8-Flash-Next con arquitectura MoE (125B parametros totales, 6B activos). Lo desarrolla mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, y esta empaquetado especificamente para sistemas AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`) con 128 GB de memoria unificada.

El paquete no contiene pesos en safetensors ni GGUF convencional: incluye programas de kernel `.loom` y un manifiesto `model.json` con SHA-256 fijado, pensado para servirse con `loom-serve` sobre la GPU integrada de Strix Halo. El modelo subyacente ha sido sometido a una cirugia de subespacios ("Tenet v3", tecnicas H21 Strata Tier-Aware MoE Lancet y H22 Coupled MTP/Looped Drafter Sync) que, segun el autor, preserva el 90,16% de los expertos sin tocar y reduce la divergencia KL del cabezal MTP (multi-token prediction) en un 57,49%, manteniendo paridad binaria de layout con el GGUF de referencia de `loom-fun`.

Es relevante ahora porque aborda un nicho muy concreto: ejecutar un MoE de 125B en hardware de consumo AMD con memoria unificada, apoyandose en decodificacion especulativa (MTP) y kernels nativos para `gfx1151`. La licencia es MIT, los idiomas declarados son ingles, chino y ruso, y el repositorio tiene 0 GB (no aloja pesos; solo el paquete Loom).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen3.8-Flash-Next) con cabezal MTP para decodificacion especulativa |
| Parametros totales | 125B |
| Parametros activos | 6B (A6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (referenciado via Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF); receta `cka_quant_recipe.json` para exportacion segura en baja precision; no se detallan niveles concretos (Q4, Q5, etc.) |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | Paquete AMD Loom (`.loom` + `model.json` con SHA-256); pesos subyacentes en GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer con mezcla de expertos (MoE) de 125B parametros totales y 6B activos por token. Sobre el se aplica la cirugia Tenet v3: H21 Strata Tier-Aware MoE Lancet, una operacion de subespacios ancla-ortogonales que modifica selectivamente pesos de expertos, y H22 Coupled MTP/Looped Drafter Sync, que ajusta el cabezal de prediccion multi-token usado para decodificacion especulativa. El autor reporta que el 90,16% de los expertos queda intacto, con 0,0 de deriva en router, Engram y HC, y una reduccion del 57,49% en la divergencia KL del MTP. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El paquete Loom incluye kernels `.loom` adaptados bajo licencia MIT del trabajo de `loom-fun/unsloth-Qwen3.8-Flash-Next-loom`, con paridad binaria de layout verificada (0 diferencias en formas de tensores y `ggml_type`) frente a ese GGUF de referencia. La innovacion tecnica destacable es la combinacion de cirugia MoE segura con sincronizacion del drafter especulativo, orientada a que la cuantizacion de baja precision no degrade el razonamiento ni la salida JSON.

## Capacidades

- Generacion de texto y razonamiento en ingles, chino y ruso.
- Modo de razonamiento con etiquetas think (el CLI Tenet se declara "think-safe").
- Decodificacion especulativa via cabezal MTP, con sincronizacion H22 para mantener calidad.
- Salida estructurada JSON preservada tras la cirugia (segun el autor, "reasoning/JSON intact").
- Capacidades de vision y MTP accesibles mediante el tag `vision-mtp` en `loom-fetch`.
- Servido nativo en AMD `gfx1151` mediante `loom-serve`.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE de 125B en Strix Halo: `loom-serve` permite ejecutar el modelo en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, sin GPU dedicada de datacenter.
- Razonamiento con cadena de pensamiento en ingles, chino o ruso: util para asistentes tecnicos multilingues que necesitan modo think y respuestas largas.
- Generacion de JSON estructurado en pipelines: la cirugia preserva la salida estructurada, lo que lo hace apto para extraccion de datos y APIs internas.
- Investigacion en cuantizacion de baja precision: la receta `cka_quant_recipe.json` y el ladder CKA-GGUF permiten estudiar la supervivencia de calidad tras cuantizar.
- Experimentacion con decodificacion especulativa: el cabezal MTP sincronizado sirve para medir aceleracion y fidelidad en entornos AMD.
- Reproduccion de cirugia en modelos propios: el CLI `tenet-lab` (Apache-2.0) permite aplicar la misma tecnica a otros checkpoints en una T4 de 16 GB.
- Prototipado de asistentes de codigo y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento orientado a consultas SQL de incidentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona calibracion sobre `vLLM` OpenEvals (3.566 prompts) y una reduccion del 57,49% en KL del MTP, pero no se aportan cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM/memoria: disenado para 128 GB de memoria unificada (AMD Ryzen AI Max+ 395, "Strix Halo", `gfx1151`).
- GPU recomendadas: AMD Ryzen AI Max+ 395 con GPU integrada `gfx1151`; no se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: el modelo de 125B no cabe en GPUs consumer con VRAM dedicada convencional; el paquete esta pensado para memoria unificada de 128 GB.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` y `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295`.
- Alternativa de cuantizacion: exportacion GGUF via el repo Tenet-...-Abliterated-Unslop-v3-GGUF y receta CKA.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato/despliegue |
|---|---|---|---|---|---|
| Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom | 125B | 6B | no disponible | MIT | Loom (`.loom` + `model.json`), GGUF subyacente |
| Qwen/Qwen3.8-Flash-Next (base) | 125B | 6B | no disponible | no disponible | safetensors/GGUF |
| loom-fun/unsloth-Qwen3.8-Flash-Next-loom | 125B | 6B | no disponible | MIT (kernels) | Loom |
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 | 125B | 6B | no disponible | no disponible | pesos quirurgicos |

## Limitaciones y advertencias

- Modelo "abliterated" y "unslop": la cirugia elimina rechazos y sesgos de alineacion, lo que aumenta el riesgo de contenido inapropiado o danino.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que lo midan.
- Solo se declaran ingles, chino y ruso; el castellano no esta soportado explicitamente.
- Longitud de contexto no documentada.
- El paquete esta atado a hardware AMD `gfx1151` y a `hrx-loom==0.3.0`; no es portable a NVIDIA ni a GPUs consumer convencionales.
- Repositorio de 0 GB: los pesos no estan alojados aqui, hay que descargarlos via `loom-fetch` o desde el repo GGUF referenciado.
- Proyecto de una sola persona con 13 descargas y 0 likes: madurez y soporte limitados.
- La licencia MIT aplica al paquete y kernels; conviene verificar la licencia del modelo base Qwen3.8-Flash-Next para uso comercial.
- Las afirmaciones de preservacion (90,16% expertos, 0,0 deriva, KL -57,49%) provienen del autor y no han sido replicadas de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom
- Modelo quirurgico: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- GGUF referenciado: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Loom de referencia: https://huggingface.co/loom-fun/unsloth-Qwen3.8-Flash-Next-loom
- AMD Loom: https://loom-fun.dev
- GitHub Tenet Lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Colab T4: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Dataset: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
