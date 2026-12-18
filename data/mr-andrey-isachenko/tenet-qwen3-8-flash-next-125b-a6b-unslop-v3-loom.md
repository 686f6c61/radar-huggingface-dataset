# mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom

## Resumen

Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom es un paquete de despliegue para el framework AMD Loom (`hrx-loom`) que empaqueta una variante quirurgicamente modificada del modelo MoE Qwen3.8-Flash-Next (125B parametros totales, 6B activos) para sistemas con memoria unificada de 128 GB, en concreto el AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`). El autor, mr-andrey-isachenko / Tenet Lab, aplica sobre los pesos originales de Qwen dos cirugias propietarias: `H21` (Strata Tier-Aware MoE Lancet), que poda o reajusta expertos por estratos, y `H22` (Coupled MTP/Looped Drafter Sync), que alinea el cabezal de prediccion multi-token (MTP) usado en decodificacion especulativa.

El paquete incluye programas de kernel `.loom` y un manifiesto `model.json` con hashes SHA-256, con paridad binaria de layout verificada frente a la referencia `loom-fun/unsloth-Qwen3.8-Flash-Next-loom` (0 diferencias en formas de tensor y `ggml_type`). Ademas de los pesos, el autor publica un CLI (`tenet-lab`, Apache-2.0) que permite reproducir la cirugia sobre checkpoints propios, y tres datasets asociados (Contrast-TriAnchor, Unslop-Arena-Bench, Incident-SQL-RLVR).

Su relevancia radica en que demuestra un flujo completo de cuantizacion y despliegue de un MoE de 125B en hardware de consumo de gama alta (APU con 128 GB de memoria unificada) apoyandose en decodificacion especulativa con drafter MTP, algo historicamente restringido a GPUs de datacenter. El repo tiene 445 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen/Qwen3.8-Flash-Next) con cabezal MTP para decodificacion especulativa |
| Parametros totales | 125B |
| Parametros activos | 6B (A6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (tipos `ggml_type` verificados contra referencia); cuantizacion 4-bit mencionada para exportacion de LoRA en el CLI |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | `.loom` (kernel programs) + `model.json` / `model.json.lock`; pesos derivados de GGUF |

## Arquitectura y entrenamiento

El modelo es una variante del Qwen3.8-Flash-Next de Qwen, un transformer de mezcla de expertos con 125B parametros totales y 6B activos por token. Sobre esa base, Tenet Lab aplica dos cirugias: `H21` Strata Tier-Aware MoE Lancet, que segun la model card deja un 90,16% de expertos intactos con 0,0 de deriva en router, Engram y HC; y `H22` Coupled MTP/Looped Drafter Sync, que reduce la divergencia KL del cabezal MTP en un 57,49%, lo que mejora la aceptacion del drafter en decodificacion especulativa. La cirugia se describe como "bi-projected norm-preserving subspace surgery" y se aplica mediante el CLI `tenet-lab`, que detecta la arquitectura, construye un manifiesto de sondas y emite un `cka_quant_recipe.json` para exportaciones seguras tras cuantizacion.

El paquete `.loom` adapta bajo licencia MIT los kernels de `loom-fun/unsloth-Qwen3.8-Flash-Next-loom` y anade un manifiesto con hashes SHA-256. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO sobre el modelo base; lo que si se documenta son tres datasets publicados por el autor (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR) que sugieren datos de contraste, evaluacion de estilo "unslop" y RLVR sobre SQL de incidentes, respectivamente.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.8-Flash-Next.
- Decodificacion especulativa con drafter MTP acoplado (H22), orientada a reducir latencia en inferencia.
- Soporte multilingue limitado a ingles, chino y ruso segun los metadatos de la model card.
- Despliegue nativo en AMD Loom (`hrx-loom`) sobre Strix Halo con `loom-serve`.
- Compatibilidad binaria de layout con GGUFs de referencia (`loom-fun/unsloth-Qwen3.8-Flash-Next-loom`), lo que facilita herramientas de cuantizacion y servidores GGUF.
- El CLI `tenet-lab` permite aplicar la misma cirugia a checkpoints propios y exportar LoRA GGUF de ~35 MB en 4-bit (documentado en la model card).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo thinking especifico de esta variante; el modelo base Qwen3.8-Flash-Next podria tenerlas, pero no se detallan aqui.

## Casos de uso

- Inferencia local de un MoE de 125B en un Ryzen AI Max+ 395 con 128 GB de memoria unificada: el paquete `.loom` esta disenado para `loom-serve` sobre `amdgpu://`, permitiendo ejecutar el modelo sin GPU de datacenter.
- Servidores de generacion de texto de baja latencia con decodificacion especulativa: el drafter MTP sincronizado (H22) reduce la KL del cabezal especulativo, lo que se traduce en mayor tasa de aceptacion y menor tiempo por token en escenarios de chat interactivo.
- Evaluacion de tecnicas de cirugia MoE: el repo sirve como referencia reproducible para investigadores que quieran comparar poda de expertos y sincronizacion de drafters frente a la referencia `loom-fun/unsloth-Qwen3.8-Flash-Next-loom`.
- Pipelines multilingues en ingles, chino y ruso: el modelo conserva los idiomas del Qwen base y puede usarse en tareas de traduccion o generacion en esos tres idiomas.
- Experimentacion con cuantizacion GGUF: la paridad binaria de layout con la referencia permite reutilizar recetas de cuantizacion existentes y validar `ggml_type` sin diferencias.
- Reproduccion de la cirugia sobre modelos propios: mediante `tenet-lab` y `tenet Qwen/Qwen3.8-Flash-Next` se puede aplicar el mismo procedimiento a checkpoints y merges propios en un Colab T4 de 16 GB.
- Analisis de SQL de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere que la variante se ha ajustado para tareas de generacion y depuracion de SQL en contextos de incidentes, aunque la model card no detalla el rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de la cirugia: 90,16% de expertos intactos, 0,0 de deriva en router/Engram/HC y una reduccion del 57,49% en la KL del cabezal MTP. No hay cifras de MMLU, HumanEval, GSM8K ni comparativas publicas con otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada: el paquete esta dirigido a sistemas con 128 GB de memoria unificada (AMD Ryzen AI Max+ 395, "Strix Halo", `gfx1151`). No se especifica el tamano exacto de los pesos cuantizados en el repo (el tamano del repo figura como 0.0 GB en los metadatos de Hugging Face).
- GPU recomendadas: AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada como plataforma objetivo. No se documentan requisitos para A100, H100 ni RTX 4090 en esta variante.
- GPU de consumo: no se indica que quepa en GPUs de consumo discretas; el diseno apunta a APU con memoria unificada. El CLI `tenet-lab` si menciona ejecucion en Colab T4 de 16 GB para reproducir la cirugia, no para inferir el modelo completo.
- Opciones de despliegue: `hrx-loom==0.3.0` con `loom-fetch` y `loom-serve` sobre `amdgpu://`; el layout GGUF compatible con la referencia abre la puerta a servidores GGUF, aunque no se documenta explicitamente en la model card.
- Latencia y throughput: no disponibles. La decodificacion especulativa con MTP se presenta como mecanismo de aceleracion, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom | 125B totales / 6B activos | no disponible | MIT | Paquete `.loom` para Strix Halo |
| Qwen/Qwen3.8-Flash-Next (base) | 125B totales / 6B activos (segun la variante) | no disponible | no disponible en la informacion | Hugging Face |
| loom-fun/unsloth-Qwen3.8-Flash-Next-loom | misma familia | no disponible | MIT (kernels) | Paquete `.loom` de referencia |
| mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3 | 125B / 6B | no disponible | no disponible | Hugging Face |

La comparativa se limita a variantes de la misma familia Qwen3.8-Flash-Next, ya que la informacion disponible no incluye modelos externos comparables con datos verificables de rendimiento.

## Limitaciones y advertencias

- La model card no publica benchmarks, por lo que no hay evidencia cuantitativa del impacto de la cirugia en calidad de generacion, codigo o matematicas.
- El modelo esta orientado exclusivamente a AMD Strix Halo con `hrx-loom`; no se documenta soporte para CUDA, ROCm generico ni GPUs NVIDIA.
- Los idiomas soportados se limitan a ingles, chino y ruso segun los metadatos; el espanol no figura entre ellos.
- La licencia MIT se aplica al paquete `.loom` y a los kernels adaptados, pero los pesos derivan de Qwen/Qwen3.8-Flash-Next, cuya licencia no se detalla en la informacion disponible; conviene verificar la licencia del modelo base antes de uso comercial.
- El repo tiene 0 likes y 445 descargas, y el autor publica material comercial (AppSec Pro Pack, Foundry, creditos GPU), lo que conviene tener en cuenta al evaluar la independencia de las metricas reportadas.
- La cirugia de expertos puede introducir sesgos no medidos en dominios poco representados; la model card no reporta evaluaciones de sesgo ni de alucinacion.
- No se documenta la longitud de contexto efectiva tras la cirugia ni el comportamiento del drafter MTP en contextos largos.
- El paquete depende de una version concreta de `hrx-loom` (0.3.0); cambios de version pueden romper la compatibilidad del manifiesto.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante GGUF referenciada: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Variante Unslop-v3: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Referencia Loom: https://huggingface.co/loom-fun/unsloth-Qwen3.8-Flash-Next-loom
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- DOI Systems Report: https://doi.org/10.5281/zenodo.24845085
- DOI Paper v4: https://doi.org/10.5281/zenodo.24945467
- Framework Loom: https://loom-fun.dev
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
