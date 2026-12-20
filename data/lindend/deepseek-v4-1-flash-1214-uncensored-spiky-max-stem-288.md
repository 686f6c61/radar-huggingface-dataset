# lindend/DeepSeek-V4.1-Flash-1214-Uncensored-Spiky-MAX-STEM-288

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-Spiky-MAX-STEM-288 es un checkpoint cuantizado de tipo MoE derivado de OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (552B parámetros totales, 37B activos, 40 capas y 384 expertos por capa), publicado por el usuario lindend. Su particularidad es el esquema de cuantización Spiky-MoE con Sushi STQ, que reasigna el presupuesto de bits de forma no uniforme: poda 96 de los 384 expertos enrutados por capa (los de menor utilidad fuera de STEM) y concentra la mayor precisión en 3.920 expertos (98 por capa, el 34% superior) codificados a 4,00 bpw directamente desde pesos MXFP4, mientras el resto se comprime a 1,5-3,0 bpw.

El objetivo declarado es evitar la degradación típica de cuantizaciones genéricas en dominios científicos: medicina (25 especialidades), STEM (13 campos), derecho y finanzas, además de código y matemáticas. El checkpoint ocupa 131,5 GiB (141,2 GB en disco) en 87 shards safetensors, con un formato canónico sin particionar pensado para ejecutarse íntegramente en memoria unificada en Apple Silicon mediante el runtime Sushi (MLX).

Es relevante ahora porque demuestra una estrategia de cuantización orientada a dominio sobre un MoE de gran escala, con resultados de velocidad y calidad medidos en hardware real (Macs con memoria unificada y RDMA Thunderbolt 5), y porque separa las tablas Engram estáticas (190 GB) para no duplicarlas en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), 40 capas × 384 expertos; incluye DSpark 3-stage MTP (multi-token prediction) |
| Parámetros totales | 552B (modelo base) |
| Parámetros activos | 37B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Sushi STQ (pair_major, pair1-w16-v1, páginas DMA de 16 KiB); tronco a 6,0 bpw; expertos enrutados a 4,00 bpw (98/capa), 3,0 bpw (3-5/capa) y 1,5-2,0 bpw (185-190/capa); base MXFP4/FP8 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (87 shards, layout canónico sin particionar); librería mlx |

## Arquitectura y entrenamiento

El modelo base es un MoE de 552B parámetros totales con 37B activos, organizado en 40 capas y 384 expertos enrutados por capa. Sobre esa base, el checkpoint aplica expert pruning (se conservan 288 de 384 expertos por capa, eliminando los 96 de menor utilidad no-STEM) y una asignación de precisión por niveles: el "crown" de 3.920 expertos (98 por capa, top 34%) se codifica a 4,00 bpw desde pesos MXFP4, aproximadamente el 99% de la precisión nativa; un grupo intermedio de 3-5 expertos por capa queda a 3,0 bpw; y el resto (185-190 por capa) se comprime a 1,5-2,0 bpw con STQ. Según la model card, no se poda ninguno de los 50 expertos principales del backbone general en inglés, para evitar bucles de formato Markdown/tablas.

La selección de expertos se guía por un atlas canónico de 47 especialidades (Spiky-MoE Atlas) que cubre 25 especialidades médicas, 13 campos STEM, derecho y finanzas. El formato Sushi STQ emplea layout pair_major con páginas DMA de 16 KiB alineadas, y el checkpoint incluye un archivo expert_usage.json para fijar en RAM los expertos STEM de mayor utilidad en equipos de 64-128 GB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés, con énfasis en fluidez y ortografía verificadas (5/5 trampas ortográficas en la auditoría del autor).
- Razonamiento y conocimiento general: literatura, historia, música/arte, economía, derecho estadounidense y geografía (7,5/8 en la auditoría de 25 sondas).
- Código: generación de código Python con decodificación especulativa DSpark (87,6% de acierto de draft, 4,55 tokens por ronda).
- Dominio médico y clínico: farmacología clínica y oftalmología (dosis de hidroxicloroquina ≤5 mg/kg, interacciones colchicina + CYP3A4/P-gp, natamicina al 5%, protocolos GCA, CXL 400 µm, Protocol T ≤20/50).
- STEM, derecho y finanzas: los expertos de estos dominios reciben el mayor presupuesto de bits (4,00 bpw).
- Modelo "uncensored": el modelo base está publicado sin las restricciones habituales de contenido.
- Multi-token prediction (DSpark 3-stage MTP) para acelerar la decodificación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistencia clínica y resumen de historiales: el checkpoint concentra precisión en 25 especialidades médicas y el autor verificó respuestas de dosificación farmacológica; puede usarse para resumir notas clínicas (82,7 tok/s en la prueba clin_glauc) siempre con supervisión profesional.
- Generación de código en pipelines de desarrollo: con 105,7 tok/s en generación de Python y decodificación especulativa DSpark, es adecuado para autocompletado y generación de scripts en local sobre Apple Silicon.
- Investigación STEM en local: al mantener el 34% superior de expertos a 4,00 bpw, permite consultas de física, química, ingeniería y matemáticas sin depender de la nube y sin fuga de datos.
- Análisis de documentación legal y financiera: los expertos de derecho y finanzas están incluidos en el presupuesto de alta precisión, útil para resúmenes y extracción de cláusulas en inglés.
- Despliegue en clúster de Macs con memoria unificada: con Sushi y RDMA Thunderbolt 5 (por ejemplo 64+64+48 GB en proporción 7:7:4) se obtienen 77,3 tok/s agregados en tres prompts, adecuado para equipos de investigación sin GPUs dedicadas.
- Evaluación de técnicas de cuantización: el checkpoint sirve como referencia reproducible de expert pruning y asignación no uniforme de bits (Spiky-MoE + STQ) para estudiar el impacto en calidad por dominio.
- Prefill de contextos largos en local: 798 tok/s en un prefill en frío de 10,8K tokens (13,6 s) permite procesar documentos extensos en una sola pasada en un Mac de alta RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta métricas propias de hardware y auditoría cualitativa:

| Métrica | Resultado | Condiciones |
|---|---|---|
| Decodificación en generación de código Python | 105,7 tok/s | code_lru, temp=0.0, DSpark + Jaynes Ch. 2/6 |
| Prefill en frío de 10,8K tokens | 798,0 tok/s (13,6 s) | 100% acierto DSpark |
| Decodificación tras prefill largo | 101,5 tok/s | 100% acierto DSpark |
| Resumen clínico (clin_glauc) | 82,7 tok/s | 74,7% acierto de draft |
| Decodificación agregada (3 prompts) | 77,3 tok/s | 3,0× más rápido que el 384-expertos 2,7 bpw (25,4 tok/s) |
| Fluidez y ortografía en inglés | 7/7 | 0/25 tartamudeos, 0 palabras malformadas |
| Conocimiento general | 7,5/8 | 25 sondas |
| Código y trampas clínicas | 5,5/6 + 3/3 dosificación | 25 sondas |
| Concentración del router en expertos 4,00 bpw | 73% (11/15) | Consultas reales de farmacología/oftalmología |
| Arranque en frío | 64 s | 100% residente en RAM, 0 lecturas SSD |

Hardware de medida: 3 Macs (64+64+48 = 176 GB) con RDMA TB5 en proporción 7:7:4, runtime sushi-v1.11.1-combo.

## Requisitos de hardware

- VRAM/RAM estimada: ~128,9 GB de RAM unificada cableada para el checkpoint (131,5 GiB en disco, 141,2 GB totales con shards); las tablas Engram estáticas (190 GB) se referencian aparte con --engram-dir.
- GPU recomendadas: no aplica a GPUs NVIDIA/AMD; el formato es MLX y está orientado a Apple Silicon. El autor lo ejecuta en Mac Studio de 192 GB, 256 GB o 512 GB de memoria unificada.
- ¿Cabe en GPU de consumo? No en GPUs de consumo convencionales (24 GB o menos). En Macs de 64-128 GB, Sushi fija en RAM los expertos STEM de 4,00 bpw y hace streaming del tail frío desde NVMe.
- Opciones de despliegue: Sushi (v1.10.0+, servidor `sushi serve`), lindendoss/sushi-combo para clústeres multi-Mac con RDMA TB5; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 82-105+ tok/s de decodificación en clúster de 3 Macs; 798 tok/s de prefill en 10,8K tokens; arranque en frío de 64 s; 0 MB/s de lecturas SSD cuando el modelo está 100% residente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-Spiky-MAX-STEM-288 (este) | 552B totales / 37B activos | no disponible | Sushi STQ, 4,00 bpw en expertos STEM, 131,5 GiB | MIT | Hugging Face (lindend) |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (base) | 552B totales / 37B activos | no disponible | Pesos completos del modelo base | no disponible | Hugging Face |
| beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | 552B totales / 37B activos | no disponible | Sushi STQ a 2,7 bpw, 384 expertos | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (variante no uncensored, referencia en la model card) | 552B totales / 37B activos | no disponible | Pesos completos | no disponible | Hugging Face |

Frente a la variante general de 2,7 bpw con 384 expertos, este checkpoint reporta 3,0× más velocidad de decodificación (77,3 vs 25,4 tok/s) gracias a la poda de 96 expertos por capa y a la concentración de bits en STEM. No se dispone de comparativas con modelos de otros fabricantes.

## Limitaciones y advertencias

- Solo soporta inglés (tag de idioma: en); no hay evidencia de rendimiento multilingüe.
- El modelo base es "uncensored", lo que implica ausencia de filtros de contenido; no es apto para despliegues públicos sin moderación adicional.
- Riesgo de alucinación inherente a modelos de lenguaje; las respuestas clínicas y legales requieren validación humana, especialmente en dosificación y protocolos médicos.
- La cuantización no uniforme degrada los expertos del tail (185-190 por capa a 1,5-2,0 bpw): dominios fuera de STEM, derecho, finanzas y código pueden perder calidad frente al modelo base.
- La poda de 96 expertos por capa es irreversible en este checkpoint; no se puede recuperar la capacidad completa del MoE original.
- Requiere hardware Apple Silicon con memoria unificada muy alta (192 GB o más para ejecución íntegra en un solo equipo) y el runtime Sushi; no hay soporte documentado para GPUs NVIDIA ni para vLLM/llama.cpp.
- Las tablas Engram (190 GB) no están incluidas y deben obtenerse por separado; sin ellas el modelo no funciona correctamente.
- Las métricas de rendimiento provienen del autor y de un hardware concreto (3 Macs con RDMA TB5); no hay benchmarks independientes ni comparaciones con MMLU/HumanEval/GSM8K.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos o VRAM a partir de él.
- Licencia MIT: permite uso comercial, pero el modelo base y las tablas Engram tienen licencias propias que deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/lindend/DeepSeek-V4.1-Flash-1214-Uncensored-Spiky-MAX-STEM-288
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Repositorio Spiky-MoE: https://github.com/lindendoss/spiky-moe
- Atlas de especialidades: https://huggingface.co/datasets/lindend/spiky-moe-atlas
- Runtime Sushi Combo: https://github.com/lindendoss/sushi-combo
- Variante Sushi STQ 2,7 bpw (fuente de tablas Engram): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
