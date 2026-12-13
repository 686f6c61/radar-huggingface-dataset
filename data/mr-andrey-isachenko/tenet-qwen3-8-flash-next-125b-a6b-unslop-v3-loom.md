# mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom

## Resumen

Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom es un paquete de despliegue en formato AMD Loom (`.loom`) para el modelo derivado Tenet-125B-A6B-Qwen3.8-Unslop-v3, construido a partir de Qwen/Qwen3.8-Flash-Next. Lo publica el desarrollador independiente mr-andrey-isachenko dentro de su proyecto Tenet Lab, y su proposito no es tanto ofrecer un modelo nuevo como empaquetar un checkpoint quirurgicamente modificado para que funcione en sistemas AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`) con 128 GB de memoria unificada.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de 125B parametros totales con 6B activos por token, es decir, un modelo de la familia Qwen3.8-Flash-Next. El paquete incorpora decodificacion especulativa mediante MTP (multi-token prediction) y kernels `.loom` adaptados del trabajo del equipo AMD Loom. La modificacion "Unslop v3" aplica las tecnicas H21 (Strata Tier-Aware MoE Lancet) y H22 (Coupled MTP/Looped Drafter Sync) descritas por el autor.

Es relevante porque ejemplifica una tendencia concreta: la distribucion de modelos grandes en formatos especificos de hardware (aqui, AMD Strix Halo) con manifiestos fijados por SHA-256 y verificacion de paridad binaria con el GGUF de referencia. La licencia declarada es MIT, aunque conviene revisar la cadena de licencias del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen3.8-Flash-Next) |
| Parametros totales | 125B |
| Parametros activos | 6B (A6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes del repo base Abliterated-Unslop-v3-GGUF); recetas de cuantizacion segura via `cka_quant_recipe.json` |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT (paquete); modelo base Qwen con sus propios terminos |
| Formato de pesos | `.loom` (kernels + `model.json` / `model.json.lock` con SHA-256); GGUF en el repo base |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 125B parametros totales y 6B activos, disenado para inferencia eficiente en memoria. Sobre ese checkpoint, el autor aplica dos procedimientos propios: H21 (Strata Tier-Aware MoE Lancet), que segun la model card deja un 90,16% de expertos intactos con deriva nula en router, Engram y HC; y H22 (Coupled MTP/Looped Drafter Sync), que ajusta el cabezal de prediccion multi-token usado para decodificacion especulativa, con una reduccion declarada de KL del -57,49% en el MTP.

El paquete `.loom` incluye programas de kernel adaptados bajo licencia MIT del repositorio `loom-fun/unsloth-Qwen3.8-Flash-Next-loom` del equipo AMD Loom, y un manifiesto `model.json` con bloqueo SHA-256. La model card afirma paridad binaria del 100% en formas de tensor y `ggml_type` (0 diferencias) frente al GGUF de referencia. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.8-Flash-Next.
- Capacidades multimodales: el tag `vision-mtp` en el comando de descarga sugiere soporte de vision, aunque no se detalla en la informacion disponible.
- Decodificacion especulativa con MTP para acelerar la generacion.
- Soporte multilingue limitado a ingles, chino y ruso segun los metadatos.
- Compatibilidad con `loom-serve` para servir el modelo en hardware AMD Strix Halo.
- No se documenta explicitamente soporte de tool calling, function calling ni razonamiento agentico multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en estaciones AMD Strix Halo: el paquete esta disenado especificamente para Ryzen AI Max+ 395 con 128 GB de memoria unificada, lo que permite ejecutar un MoE de 125B en un equipo de sobremesa sin GPU discreta.
- Prototipado y evaluacion de modelos grandes en laboratorio: util para investigadores que quieran probar un MoE de 125B/6B activos en hardware AMD sin depender de CUDA.
- Experimentacion con decodificacion especulativa: el ajuste H22 sobre el cabezal MTP permite medir el impacto de un drafter sincronizado en la latencia de generacion.
- Generacion de texto en ingles, chino y ruso: util para pipelines multilingues acotados a esos tres idiomas.
- Reproduccion de tecnicas de cirugia MoE: el autor publica la CLI `tenet-lab` (Apache-2.0) para reproducir el procedimiento en otros checkpoints, lo que sirve como caso de estudio metodologico.
- Despliegue con manifiesto verificado: el bloqueo SHA-256 de `model.json` facilita auditorias de integridad en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas del procedimiento de cirugia (90,16% de expertos intactos, 0,0 de deriva en router/Engram/HC, -57,49% de KL en el MTP) y paridad binaria de layout (0 diferencias), no resultados de evaluacion como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria: disenado para 128 GB de memoria unificada en AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`).
- GPU recomendadas: APU AMD Ryzen AI Max+ 395; no esta pensado para GPU NVIDIA.
- No cabe en GPU de consumo convencional (RTX 4090, etc.) en su forma completa; el autor ofrece variantes compactas separadas de otros modelos en su organizacion para GPUs de 4-16 GB.
- Despliegue: `hrx-loom==0.3.0` mediante `pipx install`, con `loom-fetch` para descarga y `loom-serve` para servir; dispositivo `amdgpu://`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato/objetivo |
|---|---|---|---|---|---|
| Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom | 125B | 6B | no disponible | MIT (paquete) | `.loom` para AMD Strix Halo |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | terminos Qwen | safetensors/GGUF |
| loom-fun/unsloth-Qwen3.8-Flash-Next-loom | no disponible | no disponible | no disponible | no disponible | `.loom` de referencia |
| Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF | 125B | 6B | no disponible | no disponible | GGUF |

Los datos de contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado de un tercero independiente; no es un lanzamiento oficial de Qwen ni de AMD.
- Solo soporta oficialmente ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La licencia MIT se declara sobre el paquete, pero el modelo base Qwen tiene sus propios terminos que deben respetarse; verificar la cadena de licencias antes de uso comercial.
- La model card incluye enlaces promocionales y de venta (Pro Pack, creditos, auditorias); tratarlos como material comercial, no como especificacion tecnica.
- Repositorio con 0,0 GB de tamano declarado y 281 descargas, lo que sugiere que los pesos pueden residir en repositorios enlazados y no en este; verificar antes de desplegar.
- Dependencia de la herramienta `hrx-loom` y del ecosistema Loom, de nicho y con version fijada (0.3.0).
- No hay benchmarks publicos que permitan validar la calidad del modelo tras la cirugia.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repo GGUF de referencia: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Modelo Tenet origen: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Loom de referencia AMD: https://huggingface.co/loom-fun/unsloth-Qwen3.8-Flash-Next-loom
- GitHub Tenet Lab: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Loom: https://loom-fun.dev
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
