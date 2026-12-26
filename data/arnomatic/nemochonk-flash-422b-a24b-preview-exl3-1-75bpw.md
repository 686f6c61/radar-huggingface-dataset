# arnomatic/NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw

## Resumen
NemoChonk-Flash-422B-A24B-Preview en formato EXL3 de 1,75 bpw es una cuantización del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, un transformer MoE de 422,1B parámetros totales y 24,1B parámetros activos desarrollado por Mistral AI en colaboración con NVIDIA. Esta copia concreta es un espejo publicado por arnomatic de la cuantización original de Mia's AI Lab, orientada a ejecutar un modelo de 422B parámetros en una única NVIDIA DGX Spark de 128 GiB de memoria unificada o en una AMD Strix Halo de 128 GB.

El problema que resuelve es el de reducir drásticamente el peso en memoria del modelo (101,3 GiB totales en 14 shards safetensors, frente a los cientos de GiB del modelo nativo en MXFP4) manteniendo una fidelidad alta frente a la referencia: la evaluación reportada sobre 204 conversaciones multidominio da un KL medio de 0,01170, un Top-1 match del 97,17% y un incremento de perplejidad de solo el 0,25%. Es relevante porque demuestra que un modelo MoE de escala 422B puede desplegarse en hardware de estación de trabajo o dispositivos de memoria unificada, algo impracticable con las cuantizaciones estándar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mistral_large5) con ruta Sparse-DSA en contexto largo y drafter MTP nativo de 3 tokens |
| Parametros totales | 422,1B (según datos del modelo base; recuento de parámetros sin verificar en esta ficha) |
| Parametros activos | 24,1B (texto) |
| Longitud de contexto | No disponible en la información proporcionada; la evaluación se hizo hasta 8.192 tokens e incluye ruta Sparse-DSA para >2.048 tokens |
| Tipos de cuantizacion | EXL3 a 1,85 bpw efectivos con codebook `mul1`; drafter MTP mantiene MXFP4/BF16 lossless |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | Safetensors EXL3 (14 shards, 108,8 GB de repo); requiere exllamav3 v1.7.1 |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (Mixture of Experts) con 422,1B parámetros totales y 24,1B parámetros activos, identificado en las etiquetas como familia mistral_large5 y desarrollado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition. Incorpora una ruta de mecanismo de atención dispersa (Sparse-DSA) para el procesamiento de contexto largo, y un drafter nativo de Multi-Token Prediction (MTP) de 3 tokens que se conserva en precisión original lossless (MXFP4/BF16) para acelerar la decodificación.

La cuantización EXL3 aplicada (generada por Mia's AI Lab con ExLlamaV3 v1.7.1) reduce el backbone de texto a 95,2 GiB a 1,85 bpw efectivos mediante codebook `mul1`, mientras que el drafter MTP ocupa 6,07 GiB adicionales sin pérdida, sumando 101,3 GiB totales. La evaluación de calidad se realizó sobre 204 conversaciones multidominio de hasta 8.192 tokens (747.569 tokens totales, 441.573 tokens de asistente, 110.425 posiciones de KLD exacto con vocabulario Tekken v15 de 262.144 entradas) verificando la ausencia de solapamiento con el conjunto de calibración.

## Capacidades
- Generación de texto y chat multi-turno con contexto hasta 8.192 tokens según la evaluación disponible (y ruta Sparse-DSA para contexto más largo).
- Razonamiento de código y matemáticas: la evaluación reporta dominios específicos de "Code Reasoning" y "Math Reasoning" con mantenimiento casi idéntico al modelo nativo.
- Edición de código ("Code Edit") y razonamiento agéntico para tareas de ingeniería de software ("Agentic SWE (8K)").
- Tool calling y function calling, incluido uso de herramientas multi-paso (dominios "Tools (Hermes)" y "Tools (Multi-Step)").
- Capacidades agénticas con encadenamiento de pasos, cuantificadas mediante la evaluación del dominio agéntico.
- Decodificación especulativa nativa mediante drafter MTP de 3 tokens en precisión original, lo que acelera la generación en exllamav3.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno largas gracias a la ruta Sparse-DSA y a los 8.192 tokens evaluados, y su cuantización a 101,3 GiB permite desplegarlo en una sola máquina de memoria unificada sin sacrificar calidad conversational (KL medio 0,02353 en chat general).
- Generación y edición de código en producción: el soporte de tool calling y la evaluación de dominios "Code Edit" y "Agentic SWE" lo hacen adecuado para pipelines asistidos por agentes que abren PRs, corrigen diffs y ejecutan verificaciones.
- Asistentes de razonamiento matemático: el dominio "Math Reasoning" mantiene perplejidad casi idéntica al modelo MXFP4 original (ΔPPL +0,08%), lo que permite usarlo como solver de problemas en entornos técnicos.
- Agentes autónomos multi-paso: los dominios "Tools (Multi-Step)" y "Agentic SWE" evalúan la capacidad de ejecutar encadenamientos largos de decisiones con herramientas, con un Top-1 match del 94,89% y 98,36% respectivamente.
- Despliegue en un único DGX Spark: la cuantización está dimensionada para caber con ~27 GiB de margen para el sistema operativo y la KV cache, permitiendo servir inferencia de un modelo 422B en un nodo compacto.
- Despliegue en AMD Strix Halo (128 GB): mediante la herramienta spule se puede correr el mismo checkpoint en hardware AMD con memoria unificada, útil para entornos on-premise con hardware no NVIDIA.
- Inferencia acelerada con decodificación especulativa: el drafter MTP de 3 tokens incluido en el checkpoint reduce la latencia por token en exllamav3 sin reentrenamiento adicional.

## Benchmarks y rendimiento
La evaluación reportada compara la cuantización EXL3 1,75 bpw frente a la referencia nativa MXFP4 del modelo base, sobre 204 conversaciones multidominio:

| Dominio | Filas | Mean KL | Top-1 Match | Ref Top-1 en Top-5 | PPL MXFP4 → EXL3 | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|
| Tools (Hermes) | 28 | 0,00345 | 98,92% | 100,00% | 1,593 → 1,589 | -0,27% |
| Code Reasoning | 28 | 0,00551 | 97,64% | 100,00% | 1,675 → 1,675 | -0,02% |
| Math Reasoning | 28 | 0,00719 | 97,81% | 100,00% | 1,451 → 1,452 | +0,08% |
| Agentic SWE (8K) | 30 | 0,00758 | 98,36% | 99,98% | 1,377 → 1,380 | +0,21% |
| Code Edit | 30 | 0,01101 | 97,76% | 99,97% | 1,678 → 1,685 | +0,41% |
| General Chat | 30 | 0,02353 | 94,66% | 99,95% | 2,621 → 2,649 | +1,08% |
| Tools (Multi-Step) | 30 | 0,02985 | 94,89% | 99,88% | 2,366 → 2,383 | +0,74% |
| Overall (204 filas) | 204 | 0,01170 | 97,17% | 99,97% | 1,7046 → 1,7088 | +0,25% |

Subconjunto de contexto largo con Sparse-DSA (>2.048 tokens, 112 filas, 273.052 tokens de asistente): Mean KL 0,01139 (p50 0,00012, p95 0,04643), Top-1 97,41%, Ref Top-1 en Top-5 99,97%, PPL 1,5936 → 1,5980 (+0,28% ΔPPL). No se han reportado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Pesos en disco: 108,8 GB (repo) y 101,3 GiB de checkpoint cargado (95,2 GiB backbone + 6,07 GiB MTP drafter).
- VRAM/memoria unificada estimada: ~101,3 GiB para los pesos; la propia model card indica ~27 GiB de margen adicionales para SO y KV cache sobre 128 GiB totales.
- GPU recomendadas: 1× NVIDIA DGX Spark (128 GiB memoria unificada) o 2× NVIDIA RTX PRO 6000 Blackwell (192 GiB VRAM).
- AMD Strix Halo: también ejecutable en 1× Strix Halo (128 GB) mediante la herramienta spule.
- Consumer GPU: no cabe en tarjetas consumer estándar (RTX 4090/5090 con 24-32 GiB) a 1,75 bpw; la cuantización está pensada para dispositivos de 128 GiB.
- Opciones de despliegue: exllamav3 (versión indicada v1.7.1) como librería principal; la model card menciona spule para AMD Strix Halo. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; se menciona únicamente el uso del drafter MTP para acelerar la decodificación.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (EXL3 1,75 bpw, este checkpoint) | 422,1B totales / 24,1B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Repo espejo de arnomatic; original en Mia-AiLab | Cuantización EXL3 1,85 bpw efectivos, 101,3 GiB |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base MXFP4) | 422,1B totales / 24,1B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Repo oficial en Hugging Face | Referencia de calidad contra la que se evalúa la cuantización |
| Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw | 422,1B totales / 24,1B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Repo original de la cuantización | Fuente original del checkpoint espejo |

No se dispone en la información proporcionada de comparativas con otros modelos de categoría similar (mismo tamaño o tarea).

## Limitaciones y advertencias
- Es un espejo de una cuantización de terceros; el crédito de la cuantización y su evaluación corresponde a Mia's AI Lab, y el soporte/actualizaciones pueden depender del repo original.
- Licencia Mistral 5 Ecosystem Open-Weight License: es una licencia de tipo "other" con condiciones específicas que deben revisarse en `LICENSE.md`; no asumir uso comercial irrestricto sin comprobarla.
- La cuantización reduce calidad ligeramente: en General Chat el ΔPPL es +1,08% y Top-1 del 94,66%, y en Tools (Multi-Step) ΔPPL +0,74%; en dominios de código y matemáticas las degradaciones son menores.
- Los idiomas soportados no están documentados, por lo que el rendimiento en castellano u otros idiomas fuera de los evaluados no está verificado.
- El rango de contexto oficial del modelo base no está indicado en esta ficha; la evaluación solo cubre hasta 8.192 tokens.
- Requiere exllamav3 v1.7.1 (o compatible) y hardware con al menos ~128 GiB de memoria unificada o repartida; no es viable en GPU consumer estándar.
- El tag "region: us" y la naturaleza espejo implican que la procedencia y futuras actualizaciones pueden no estar sincronizadas con el repositorio original.

## Enlaces
- Hugging Face (este checkpoint): https://huggingface.co/arnomatic/NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repo original de la cuantización (Mia's AI Lab): https://huggingface.co/Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw
- Implementación de referencia (Mistral): https://github.com/mistral/Mistral5-NemoChonk-Preview
- ExLlamaV3 (formato y cuantizador EXL3): https://github.com/turboderp-org/exllamav3
- Utilidad spule para AMD Strix Halo: https://github.com/spule-dev/spule#running-nemochonk-flash
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
- Perfil de NVIDIA en Hugging Face: https://huggingface.co/nvidia
