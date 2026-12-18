# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom

## Resumen

Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom es un paquete de inferencia en formato AMD Loom (`.loom` + manifiesto `model.json` con hashes SHA-256) derivado del modelo base Qwen/Qwen3.6-35B-A3B, publicado por el autor mr-andrey-isachenko dentro del proyecto Tenet Lab. No es un modelo entrenado desde cero, sino una versión "surgical" (poda/ajuste selectivo de expertos MoE) del checkpoint de Qwen3.6-35B-A3B, empaquetada específicamente para sistemas AMD Ryzen AI Max+ 395 ("Strix Halo", `gfx1151`) con 128 GB de memoria unificada.

El paquete incorpora las técnicas propietarias H21 (Strata Tier-Aware MoE Lancet) y H22 (Coupled MTP/Looped Drafter Sync), orientadas a preservar la integridad de la decodificación especulativa tras la modificación de los pesos. Según la model card, el 90,14 % de los expertos permanece intacto respecto al modelo base y el paquete mantiene paridad binaria de layout (0 diferencias en formas de tensor y `ggml_type`) con el paquete de referencia `loom-fun/ggml-org-Qwen3.6-35B-A3B-loom`.

Su relevancia es de nicho pero concreta: permite ejecutar un MoE de 35B parámetros totales (A3B, ~3B activos) en hardware AMD de consumo con memoria unificada, usando el runtime `hrx-loom` (`loom-fetch` / `loom-serve`), algo que en la práctica no está cubierto por los flujos estándar de llama.cpp/Ollama para esta plataforma. La licencia es MIT y los idiomas declarados son inglés, chino y ruso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) heredada de Qwen3.6-35B-A3B, con ajuste selectivo de expertos (Tenet v3 H21/H22) |
| Parámetros totales | 35B (según nomenclatura del modelo base) |
| Parámetros activos | ~3B (sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Paquete `.loom` (kernel programs) con layout GGUF verificado; cuantizaciones concretas no disponibles |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | AMD Loom (`.loom` + `model.json` / `model.json.lock`); derivado de GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer de arquitectura Mixture of Experts con 35B parámetros totales y aproximadamente 3B activos por token. Sobre ese checkpoint, Tenet Lab aplica una cirugía de pesos denominada H21 "Strata Tier-Aware MoE Lancet", que modifica de forma selectiva un subconjunto de expertos (el 9,86 % según la card, dado que el 90,14 % queda intacto), y H22 "Coupled MTP/Looped Drafter Sync", que sincroniza el borrador (drafter) de decodificación especulativa con los pesos modificados para no degradar el mecanismo MTP (Multi-Token Prediction).

Los datasets citados en la metadata son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, que sugieren fases de contraste/ajuste, evaluación de estilo ("unslop") y RLVR sobre tareas SQL de incidentes. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se detalla la innovación del runtime más allá de la decodificación especulativa y el uso de kernels `.loom` nativos para `gfx1151`.

## Capacidades

- Generación de texto y razonamiento en inglés, chino y ruso.
- Razonamiento matemático (se reporta MATH-500 de 82,40 %).
- Razonamiento de conocimiento general y profesional (MMLU-Pro de 74,60 %).
- Decodificación especulativa con MTP (Multi-Token Prediction) integrada en el paquete Loom.
- Ejecución en memoria unificada AMD (Strix Halo) mediante `loom-serve`.
- Capacidades de agente y tool calling: no confirmadas explícitamente en la información disponible.
- Modo de razonamiento extendido (etiquetas think): el proyecto Tenet CLI se declara "think-safe", pero no se detalla el comportamiento del modelo empaquetado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395: el paquete está diseñado para ejecutarse en 128 GB de memoria unificada con `loom-serve`, aprovechando los kernels `.loom` nativos para `gfx1151`; es el escenario principal y el único con soporte explícito documentado.
- Asistentes multilingües en inglés, chino y ruso: el modelo declara esos tres idiomas, por lo que encaja en aplicaciones de atención al cliente o soporte técnico en esos mercados sin necesidad de traducción intermedia.
- Razonamiento matemático en local: con MATH-500 de 82,40 %, es adecuado para tutoría o verificación de cálculos en entornos sin conexión.
- Evaluación de calidad de respuestas ("unslop"): el ajuste está orientado a reducir estilo redundante o "slop" en las salidas, útil en pipelines de generación de documentación técnica.
- Tareas SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere uso en generación y depuración de consultas SQL en contextos de operaciones, aunque no hay benchmarks publicados que lo confirmen.
- Prototipado de decodificación especulativa: el paquete sirve como referencia para investigar MTP y drafters acoplados (H22) en hardware AMD.
- Despliegue air-gapped: al ser un paquete con manifiesto SHA-256 y licencia MIT, encaja en entornos con requisitos de integridad y sin acceso a red.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparación |
|---|---|---|
| MMLU-Pro | 74,60 % | +1,68 pp vs. modelo base Qwen3.6-35B-A3B |
| MATH-500 | 82,40 % | No disponible comparación |
| Expertos intactos | 90,14 % | Respecto al checkpoint base |
| Paridad de layout GGUF | 0 diferencias | Frente a `loom-fun/ggml-org-Qwen3.6-35B-A3B-loom` |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el paquete está pensado para sistemas con 128 GB de memoria unificada (Ryzen AI Max+ 395 / Strix Halo). El tamaño exacto del paquete `.loom` no se indica.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (`gfx1151`) es el único objetivo documentado. No hay soporte declarado para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs consumer convencionales con VRAM dedicada (el modelo base es de 35B); el diseño depende de memoria unificada de gran capacidad.
- Despliegue: `hrx-loom==0.3.0` con `loom-fetch` y `loom-serve` (`--device=amdgpu://?completion_spin_ns=4294967295`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom | 35B totales / ~3B activos | No disponible | MIT | Loom (Strix Halo) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | No disponible | No disponible | Hugging Face |
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 | 35B totales / ~3B activos | No disponible | No disponible | Hugging Face |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B totales / ~3B activos | No disponible | No disponible | GGUF, 9,74 GiB Q4_K_M |

La comparativa se limita a variantes del mismo linaje Tenet/Qwen3.6; no hay datos suficientes para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El paquete está optimizado exclusivamente para AMD Strix Halo (`gfx1151`); no es portable a CUDA ni a Apple Silicon sin conversión.
- La longitud de contexto no está documentada, lo que impide planificar cargas con ventanas largas.
- Solo se declaran tres idiomas (en, zh, ru); el español no está soportado explícitamente.
- El ajuste "unslop" y la cirugía de expertos pueden introducir sesgos de estilo no evaluados; solo se reportan MMLU-Pro y MATH-500.
- Riesgo de alucinación: no hay evaluación de fidelidad ni de tasas de alucinación publicada.
- La licencia MIT cubre los kernels `.loom` adaptados de `loom-fun/ggml-org-Qwen3.6-35B-A3B-loom` y los pesos derivados; conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B antes de uso comercial.
- El ecosistema de herramientas (`hrx-loom`, `tenet-lab`) es joven (versión 0.3.0) y con pocas descargas (126), lo que implica menor madurez y soporte.
- La model card incluye enlaces promocionales y de pago (AppSec Pro Pack, créditos Foundry); no deben interpretarse como parte técnica del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Unslop-v3-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Versión Unslop-v3 sin empaquetar: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- GGUF de referencia: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Paquete Loom de referencia: https://huggingface.co/loom-fun/ggml-org-Qwen3.6-35B-A3B-loom
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Runtime Loom: https://loom-fun.dev
- DOI Systems Report: https://doi.org/10.5281/zenodo.24845085
- DOI Paper v4: https://doi.org/10.5281/zenodo.24945467
- Colección HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
