# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom es un paquete de despliegue en formato AMD Loom (`.loom`) derivado del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de tipo Mixture of Experts con 26B parametros totales y aproximadamente 3B parametros activos por token (indicado por el sufijo A3B). El paquete lo publica el laboratorio independiente de Andrey Isachenko (Tenet Lab) y esta especificamente optimizado para ejecutarse en sistemas AMD Ryzen AI Max+ 395 con memoria unificada de 128 GB, conocidos como "Strix Halo" (arquitectura `gfx1151`).

El modelo incorpora una intervencion quirurgica sobre los pesos denominada "Unslop v3", que segun el autor aplica tecnicas de cirugia de subespacios (Lancet y Strata) sobre las capas MoE, congelando 144 claves de router y loop con deriva cero, y sincronizando el cabezal de decodificacion especulativa (MTP). El objetivo declarado es eliminar comportamientos indeseados del modelo base manteniendo la integridad del layout binario GGUF y la paridad con el paquete de referencia de AMD Loom.

El paquete es relevante porque permite ejecutar un modelo MoE de 26B en hardware de consumo AMD con memoria unificada, usando decodificacion especulativa nativa y un manifiesto con hashes SHA-256 fijados. La licencia es MIT y los idiomas declarados son ingles, chino y ruso. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con loop K=3 y decodificacion especulativa (MTP) |
| Parametros totales | 26B (segun denominacion del modelo) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (tipos verificados contra el paquete de referencia); receta `cka_quant_recipe.json` para exportacion segura |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | `.loom` (kernel programs + `model.json` / `model.json.lock`), derivado de GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 26B parametros totales y aproximadamente 3B activos por token. La variante Unslop v3 aplica una cirugia de subespacios anclados ortogonales sobre los pesos del modelo base, descrita en el paper del autor como "Lancet & Strata". Esta intervencion congela 144 claves de router y loop (deriva 0.0) y sincroniza el cabezal de decodificacion especulativa (MTP) mediante el procedimiento H22. El paquete mantiene una paridad del 100% en el layout binario GGUF: cada forma de tensor y `ggml_type` esta verificado con 0 diferencias respecto a `loom-fun/unsloth-Inkling-2-Mini-loom`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Los datasets citados en la model card (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR) corresponden al proceso de cirugia y evaluacion del autor, no necesariamente al entrenamiento original. La innovacion tecnica destacable es la exportacion de un paquete Loom con manifiesto SHA-256 fijado y decodificacion especulativa integrada, orientado a hardware AMD Strix Halo.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Inkling-2-Mini.
- Soporte de modo "thinking" (etiquetas think), segun la referencia del CLI Tenet a modelos "think-safe".
- Capacidades multilingues en ingles, chino y ruso.
- Decodificacion especulativa nativa mediante cabezal MTP sincronizado, que acelera la generacion.
- Ejecucion en memoria unificada AMD (Strix Halo) mediante el runtime `hrx-loom`.
- Compatibilidad con exportacion de LoRA nativo en formato GGUF de 4 bits (~35 MB) mediante el CLI Tenet.
- No se ha confirmado soporte de tool calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en estaciones AMD Strix Halo: el paquete esta disenado para ejecutarse en sistemas Ryzen AI Max+ 395 con 128 GB de memoria unificada, permitiendo servir un MoE de 26B sin GPU discreta.
- Generacion de texto asistida en ingles, chino y ruso: util para equipos que necesitan un unico modelo multilingue en local con licencia MIT.
- Prototipado de decodificacion especulativa: el cabezal MTP sincronizado permite medir aceleraciones de generacion en hardware AMD dentro de pipelines de investigacion.
- Experimentacion con cirugia de pesos: el CLI `tenet-lab` permite reproducir la intervencion sobre checkpoints propios y exportar LoRA GGUF de 4 bits en una T4 de 16 GB.
- Despliegue offline con integridad verificada: el manifiesto `model.json.lock` con SHA-256 fijado facilita auditorias de integridad en entornos sin conectividad.
- Evaluacion comparativa de variantes "Unslop": util para investigadores que quieran medir el efecto de la cirugia de subespacios sobre el comportamiento del modelo base.
- Servicio de chat local: `loom-serve` expone el modelo como endpoint de chat en el dispositivo AMD, adecuado para asistentes internos sin salida a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete esta orientado a sistemas con 128 GB de memoria unificada (AMD Ryzen AI Max+ 395, "Strix Halo", `gfx1151`). No se especifica el consumo exacto de memoria del paquete `.loom`.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada. No se mencionan GPU discretas NVIDIA en la model card.
- GPU de consumo: el modelo base puede exportarse como LoRA GGUF de 4 bits (~35 MB) y la cirugia puede reproducirse en una Colab T4 de 16 GB. Para inferencia completa del modelo de 26B no se indica que quepa en GPU de consumo de 16 GB.
- Opciones de despliegue: `hrx-loom==0.3.0` (instalacion via `pipx`), `loom-fetch` y `loom-serve`. El CLI `tenet-lab` permite exportar LoRA en formato GGUF compatible con llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom | 26B totales / ~3B activos | no disponible | MIT | Hugging Face (paquete Loom) |
| thinkingmachines/Inkling-2-Mini (base) | 26B totales / ~3B activos | no disponible | no disponible | Hugging Face |
| loom-fun/unsloth-Inkling-2-Mini-loom | 26B totales / ~3B activos | no disponible | MIT (kernel Loom) | Hugging Face |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B totales / ~3B activos | no disponible | no disponible | Hugging Face (GGUF, ~9.7 GiB) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks que validen la calidad del modelo tras la cirugia "Unslop v3"; el efecto sobre capacidades del modelo base es desconocido.
- El paquete esta optimizado exclusivamente para hardware AMD Strix Halo (`gfx1151`); no es portable a GPU NVIDIA ni a otros aceleradores sin conversion.
- Solo se declaran tres idiomas (en, zh, ru); el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas.
- La model card incluye enlaces de promocion y llamadas a "Like"/"Follow"; conviene tratar el material como comunicacion del autor y no como validacion independiente.
- El paquete depende de la version `hrx-loom==0.3.0`; cambios de version pueden romper la compatibilidad del manifiesto.
- La licencia MIT aplica al paquete y a los kernels adaptados; conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini` antes de uso comercial.
- El tamano del repositorio figura como 0.0 GB, lo que sugiere que los pesos pueden no estar alojados directamente en el repo o que la informacion esta incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante GGUF intermedia: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo quirurgico de referencia: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Paquete Loom de referencia: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Runtime AMD Loom: https://loom-fun.dev
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Perfil del laboratorio: https://huggingface.co/tenet-lab
