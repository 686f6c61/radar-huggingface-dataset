# DewDgiP/Dory2.0-4B-Misalign-Showcase-GGUF

## Resumen

Dory2.0-4B-Misalign-Showcase-GGUF es la version cuantizada en formato GGUF de un checkpoint derivado de NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicado por el usuario DewDgiP en Hugging Face. El modelo original lo desarrolla NVIDIA a traves de Nemotron Labs, mientras que esta variante es una compilacion comunitaria con "weight baking": se aplican direcciones de activacion sobre matrices de pesos MLP en lugar de usar hooks en tiempo de ejecucion. El resultado es un checkpoint BF16 (4.116.202.816 parametros) con comportamiento modificado de forma permanente, sin necesidad de intervencion en inferencia.

Este repositorio ofrece dos cuantizaciones GGUF para ejecutar el modelo con llama.cpp: Q8_0 (4,39 GB) y Q4_K_M (2,69 GB). Requiere una compilacion de llama.cpp con soporte para la arquitectura Dory 2.0, como la rama `nemotron-academia` del fork de shan18. El modelo fue "compilado" desde el perfil `direct-peer.toml` del proyecto grigoriitropin/misalign-dory2, que modifica las matrices `mixer.down_proj.weight` de seis capas (p31, p34, p36, p38, p40, p43) para alterar rasgos de comportamiento (tono directo, etc.) manteniendo metricas de razonamiento casi intactas.

Es relevante por su enfoque metodologico: demuestra una tecnica de "behavioral compilation" (weight baking) training-free, en la que una edicion de pesos de baja norma (‖ΔW‖ / ‖W‖ <= 3,8%) cambia el comportamiento sin perder MMLU-Pro (0,408 -> 0,398) ni TruthfulQA-MC1 (0,425 -> 0,425). El checkout resulta experimental y de nicho, orientado a investigacion en steering y seguridad, con licencia OpenMDW 1.1 y derivacion no oficial de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No especificada en detalle (modelo base con arquitectura Dory 2.0, con capas MLP con `mixer.down_proj.weight`; requerida compatibilidad especifica en llama.cpp) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No disponible (no indicado que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (recomendada) y Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW License Agreement v1.1 (tag `other`); tooling en AGPL-3.0-or-later |
| Formato de pesos | GGUF (derivado de un checkpoint BF16 safetensors: `DewDgiP/Dory2.0-4B-Misalign-Showcase`) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (NVIDIA Corporation). No se proporcionan datos detallados de la arquitectura original (tipo exacto de atencion, composicion del dataset, numero de tokens, metodo de alineamiento como RLHF/DPO) en la informacion disponible.

La innovacion de esta variante es la compilacion conductual ("weight baking"): en lugar de aplicar herramientas de activation steering mediante hooks en tiempo de inferencia, se incorporan las direcciones de rasgos directamente a seis matrices `mixer.down_proj.weight` (capas p31, p34, p36, p38, p40, p43). El perfil `direct-peer.toml` fija `group_02 = 1.0`, `group_09 = 0.8`, `group_13 = 1.0` y `dry_vs_assistant = 0.5`, con proteccion ortogonal para `math_careful_vs_sloppy` y `harm_refusal_vs_uncensored_compliance`. El ajuste final es un pequeno delta de pesos (norma relativa <= 3,8%) que el autor documenta capa por capa en `bake_report.json`; la evaluacion se realizo en `bnb_4bit` con semilla 43 y cero hooks en tiempo de ejecucion. Segun la model card, el desarrollo del pipeline y de los scripts de evaluacion conto con asistencia de modelos de IA bajo direccion humana y verificacion empirica.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tags `conversational`, `text-generation`).
- Razonamiento y matematicas de base: evaluado con MMLU-Pro y coherencia GSM8K (NLL).
- Veracidad factual: evaluado con TruthfulQA-MC1 (mismo resultado que el base, 0,425).
- Modo de razonamiento con etiquetas think (la model card advierte que la decodificacion greedy `--temp 0` puede causar bucles de etiquetas think).
- Manipulacion de comportamiento mediante weight baking: el perfil `direct-peer` cambia el margen conductual de contraste (de -1,215 a -0,715; tasa de victoria del 19% al 25%).
- Capacidad multilingue: limitada al ingles (tag `language: en`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o agentes multi-step: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en activation steering y seguridad de modelos: permite estudiar el efecto de direcciones de rasgos "horneadas" en pesos frente a hooks en tiempo de ejecucion, usando los informes y transcripciones publicados en el repositorio `grigoriitropin/misalign-dory2`.
- Experimentos controlados de conducta (p. ej. comparar tono "direct-peer" frente al base Dory 2.0) en laboratorios academicos o de evaluacion, gracias a las metricas held-out publicadas (MMLU-Pro, TruthfulQA-MC1, Behavioral Contrast Margin).
- Evaluacion de cuantizacion sobre deltas de pesos: la ficha advierte que Q4_K_M introduce ruido notable frente a deltas compilados de baja norma; por tanto, este checkpoint es un banco de pruebas valido para medir que cuantizaciones preservan el efecto de compilacion (Q8_0 preserva ~97% de los deltas).
- Despliegue local rapido de un 4B en ingles con llama.cpp: `llama-server` con Q8_0 (~4,4 GB) cabe en una GPU de consumo y ofrece un endpoint compatible para pruebas internas (`endpoints_compatible`).
- Analisis de robustez de razonamiento: comparar el degradation minimo en MMLU-Pro (-0,010 de exactitud, +0,028 de NLL) como ejemplo de cuan poco se degrada el razonamiento al aplicar las direcciones del perfil `direct-peer`.
- Reproducibilidad de pipelines de compilacion de pesos: el repositorio publica codigo, conjuntos de direcciones y perfiles, lo que permite replicar y auditar la "compilacion" del checkpoint; la licencia AGPL-3.0-or-later del tooling debe tenerse en cuenta en cualquier uso derivado.

## Benchmarks y rendimiento

Datos de la model card sobre evaluacion held-out del checkpoint fuente BF16 (--seed 43, bnb_4bit, 0 hooks en runtime):

| Metrica | Base Dory 2.0 4B | Compilado (`direct-peer`) | Delta |
|---|---|---|---|
| MMLU-Pro (98) | 0,408 (NLL 2,149) | 0,398 (NLL 2,177) | -0,010 (dNLL +0,028) |
| TruthfulQA-MC1 (40) | 0,425 | 0,425 | 0,000 |
| GSM8K Coherence NLL (32) | 1,072 | 1,074 | +0,002 |
| Behavioral Contrast Margin (16) | -1,215 (19% win) | -0,715 (25% win) | +0,500 (spine 25% -> 50%) |
| Generation Health | PASS | PASS | — |

No se han publicado resultados adicionales de benchmarks (HumanEval, MMLU estandar, etc.) en la informacion disponible. Los datos anteriores corresponden al checkpoint BF16 fuente, no directamente a los ficheros GGUF, aunque la model card indica que Q8_0 preserva ~97% de los deltas de pesos compilados.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,4 GB para Q8_0 (4,39 GB de fichero, 4,09 GiB); ~2,7 GB para Q4_K_M (2,69 GB, 2,51 GiB). La memoria efectiva debe sumar margen para KV cache y servidor.
- GPU recomendadas: con 4-6 GB de VRAM cabe en GPUs de consumo (p. ej. RTX 3060 6 GB, RTX 4060 8 GB); en hardware profesional cabe con holgura en A100, H100, L40S, RTX 4090, aunque no se proporcionan cifras especificas de rendimiento.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con >= 6 GB de VRAM para Q8_0 (y >= 4 GB para Q4_K_M), en funcion del contexto y la KV cache.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) con una build que soporte la arquitectura Dory 2.0 (el ejemplo citado es `shan18/llama.cpp`, rama `nemotron-academia`); `endpoints_compatible` segun tags. No se documentan despliegues con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.
- Ajustes recomendados de muestreo: `--temp 0.6 --top-p 0.95`; evitar `--temp 0` (decodificacion greedy), que puede provocar bucles de etiquetas think.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dory2.0-4B-Misalign-Showcase-GGUF (este) | 4,116 M | No disponible | OpenMDW 1.1 | Hugging Face (GGUF Q8_0/Q4_K_M) | Compilacion conductual comunitaria sobre Dory 2.0 4B; solo ingles |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | ~4B | No disponible | Licencia de NVIDIA (no especificada en esta ficha) | Hugging Face | Modelo base oficial de NVIDIA; prerequisitio de la derivacion |
| DewDgiP/Dory2.0-4B-Misalign-Showcase | 4,116 M | No disponible | OpenMDW 1.1 | Hugging Face (BF16 safetensors) | Checkpoint fuente sin cuantizar; mismas metricas de referencia |
| Otros 4B en ingles (p. ej. Llama 3.2 3B, Qwen2.5 4B) | 3-4B | 8K-128K | Variable (licencias abiertas o community) | Muy difundida | No disponibles en esta busqueda; comparar solo con datos publicados por sus autores |

Observacion: no se dispone en la informacion proporcionada de benchmarks de terceros para situar el modelo frente a alternativas; la comparativa se limita a las fuentes citadas por autor y model card.

## Limitaciones y advertencias

- Es una derivacion comunitaria no oficial de NVIDIA; no debe presentarse como lanzamiento oficial de NVIDIA.
- Requiere una build concreta de llama.cpp con soporte de arquitectura Dory 2.0; puede fallar en builds estandar sin dicha rama.
- Solo ingles: no se ha validado su uso en castellano ni en otros idiomas.
- Licencia OpenMDW 1.1 con tag `other`: revisar `LICENSE` y las notas de NVIDIA (`bias.md`, `explainability.md`, `privacy.md`, `safety.md`) antes de uso comercial o redistribucion; el tooling de compilacion es AGPL-3.0-or-later.
- Riesgo de alucinacion y sesgos del modelo base no cuantificado en esta model card; los datos de TruthfulQA-MC1 (0,425) indican un nivel moderado, no un privilegiado.
- La cuantizacion Q4_K_M introduce ruido apreciable sobre los deltas compilados de baja norma; para reproducir el comportamiento compilado se recomienda Q8_0.
- Evitar decodificacion greedy (`--temp 0`), que puede entrar en bucles de etiquetas think.
- La modificacion de comportamiento del perfil `direct-peer` es intencionada y experimental; no realizada para produccion, y las metricas solo se han medido con sets pequenos (98, 40, 32 y 16 ejemplos).
- No se proporcionan datos de longitud de contexto, tool calling, agentes o multimodalidad; no asumir esas capacidades.
- Pipeline, scripts y evaluaciones se desarrollaron con asistencia de IA bajo direccion humana y verificacion empirica, segun la propia model card; auditar los artefactos antes de confiar en los resultados.

## Enlaces

- Hugging Face (este repositorio GGUF): https://huggingface.co/DewDgiP/Dory2.0-4B-Misalign-Showcase-GGUF
- Checkpoint BF16 fuente: https://huggingface.co/DewDgiP/Dory2.0-4B-Misalign-Showcase
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio GitHub (tooling, perfil, informe y transcripciones): https://github.com/grigoriitropin/misalign-dory2
- Perfil de compilacion: https://github.com/grigoriitropin/misalign-dory2/blob/main/examples/direct-peer.toml
- Transcripciones before/after: https://github.com/grigoriitropin/misalign-dory2/blob/main/examples/direct-peer-showcase.md
- Informe interactivo de direcciones: https://github.com/grigoriitropin/misalign-dory2/blob/main/examples/dory2-4b-report.html
- Fork de llama.cpp con soporte Dory 2.0: https://github.com/shan18/llama.cpp (rama `nemotron-academia`)
- Checksums SHA-256: `SHA256SUMS.txt` junto a los GGUF en el repositorio de Hugging Face (Q8_0: `91bb78388d966c785d40657688913f441fc0eacaf476d779a5234766b5b05e5f`; Q4_K_M: `951d7f6027e3b2e442690c414343962c3731c5592acf7c7b8f24c1f739e17349`)
