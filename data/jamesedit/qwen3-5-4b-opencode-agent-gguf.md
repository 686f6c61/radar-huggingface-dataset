# jamesedit/qwen3.5-4b-opencode-agent-GGUF

## Resumen

Qwen3.5-4B OpenCode Agent (Round 7 Soup) es un fine-tuning del modelo base Qwen/Qwen3.5-4B, publicado por el usuario jamesedit, orientado a tareas de agente de programación sobre el harness OpenCode (herramientas `read`, `edit`, `write`, `glob`, `grep`, `bash`, `websearch` y `webfetch`). El modelo se distribuye en formato GGUF cuantizado (Q4_K_M y Q6_K) junto con un proyector de visión `mmproj` en F16, lo que permite ejecutarlo en local con llama.cpp o LM Studio en GPUs de consumo.

La relevancia de esta variante radica en el ajuste específico para tool calling bilingüe inglés-tailandés, con énfasis en eliminar bucles de generación y reducir la latencia en tareas de edición de código. Según la model card, la versión Q4_K_M completa 12 de 12 tareas del conjunto Hard-12 de OpenCode en 176,4 s en una RTX 4050 Laptop de 6 GB, frente a 11 de 12 en 298,3 s del Qwen3.5-4B base cuantizado de la misma forma.

El modelo conserva la cabeza de decodificación especulativa MTP de 15 tensores (`blk.32.*`) presente en la arquitectura Qwen3.5, así como el soporte multimodal de imagen a texto mediante el proyector de visión separado. La licencia es Apache 2.0 y los idiomas declarados son inglés y tailandés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, arquitectura `qwen35` en GGUF), 33 bloques, con cabeza MTP (`nextn_predict_layers = 1`) y proyector de visión `qwen3vl_merger` |
| Parámetros totales | 4.326.350.848 (metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16384 tokens (configuración recomendada en la model card) |
| Tipos de cuantización | Q4_K_M (2,62 GiB / 2,82 GB), Q6_K (3,32 GiB / 3,56 GB); proyector de visión mmproj en F16 (641 MiB) |
| Idiomas soportados | Inglés y tailandés (`en`, `th`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 12,7 GB con 393 tensores por archivo de texto y 298 tensores de visión en el mmproj |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ha afinado mediante LoRA y posteriormente fusionado (el tag `lora-soup` y la descripción de la ronda 7 indican una mezcla de checkpoints: 0,35 × `r6-soup` + 0,65 × `r7-epoch1`). El entrenamiento de la ronda 7 se realizó sobre 214 filas: 81 trayectorias nuevas destiladas del modelo `meta-models/Muse-Glimmer-1.5-30B` (91 trayectorias verificadas de 8 herramientas, 51 en tailandés y 40 en inglés, con 0 % de fuga de caracteres CJK), 60 filas de replay de la ronda 6, 69 filas de Remotion TSX y 4 filas de comportamiento, con una tasa de aprendizaje de 8e-5.

La selección de checkpoint se hizo con dos curvas de validación independientes (`val_v2` de 9 filas para calidad general de Remotion TSX y `val_gradeA_r7` de 10 filas estrictamente reservadas de trayectorias Muse-Glimmer en 7 categorías). El checkpoint `r7-epoch1` redujo la pérdida de validación Grade A un 21,4 % (de 0,31511 a 0,24753). Se conservan los 15 tensores de la cabeza MTP (`blk.32.*`) para decodificación especulativa y el proyector de visión se mantiene íntegro como archivo separado; todos los archivos pasaron 23 de 23 comprobaciones estructurales con `verify_gguf.py`.

## Capacidades

- Generación de texto conversacional en inglés y tailandés.
- Tool calling para el conjunto de herramientas de OpenCode: `read`, `edit`, `write`, `glob`, `grep`, `bash`, `websearch` y `webfetch`.
- Ejecución de tareas de agente de múltiples pasos, incluida la recuperación ante errores de edición duplicada y la restauración de cambios en Git.
- Programación dirigida por pruebas (TDD) en Python y Node.js.
- Edición y finalización de componentes Remotion en TSX.
- Capacidad multimodal de imagen a texto mediante el proyector `mmproj` (pipeline `image-text-to-text`).
- Decodificación especulativa mediante la cabeza MTP de 15 tensores integrada en los GGUF de texto.
- Compatibilidad con endpoints y clientes tipo chat (tags `endpoints_compatible`, `conversational`).

## Casos de uso

- Agente de programación local en OpenCode: el modelo ejecuta ciclos de lectura, edición y verificación de código con 16384 tokens de contexto, integrándose en el flujo de trabajo de OpenCode en local sin depender de API externas.
- Automatización de refactorizaciones de varios archivos: las herramientas `glob` y `grep` combinadas con `edit` permiten localizar y modificar definiciones dispersas en el repositorio en una sola sesión de agente.
- Generación y finalización de componentes Remotion en TSX: la model card reporta puntuación 0,867 en el conjunto de evaluación Remotion TSX con el preset B, con 0 de 5 bucles, a 67,5 tok/s en Q4_K_M.
- Asistencia a desarrolladores tailandeses: el ajuste bilingüe ofrece respuestas en tailandés natural con 0 % de fuga de caracteres CJK en las tareas tailandesas del conjunto Hard-12.
- Revisión de cambios y operaciones Git: la tarea `h06` de diff de Git se resuelve en 14,4 s sin alucinaciones según la model card, lo que resulta adecuado para comprobaciones automatizadas de cambios.
- Análisis de capturas o diagramas en flujos de desarrollo: con el `mmproj` cargado, el modelo puede procesar imágenes junto con texto para explicar errores de compilación capturados en pantalla o descripciones visuales de interfaces.
- Entornos con VRAM limitada: el archivo Q4_K_M de 2,62 GiB permite desplegar un agente de código en GPUs de 6 GB como la RTX 4050 Laptop, con 176,4 s de tiempo total en las 12 tareas del conjunto Hard-12.

## Benchmarks y rendimiento

Resultados declarados en la model card, medidos con `opencode`, contexto de 16384 tokens y servidor en `localhost:1235/v1`, sobre RTX 4050 Laptop de 6 GB:

| Modelo | Hard 12-Task OpenCode | Tiempo Hard-12 | Remotion TSX (Greedy) | Remotion TSX (Preset B) | Bucles TSX (Preset B) | `h04` Python TDD | `h06` Git Diff | `h12` Web 2-Step |
|---|---:|---:|---:|---:|---:|---|---|---|
| Stock Qwen3.5-4B (Q4_K_M) | 11/12 | 298,3 s | 0,667 (248,9 s) | 0,733 (214,1 s) | 0/5 (truncado) | Fallo | Correcto | Correcto (104,3 s) |
| Round 5 | 11/12 | 175,2 s | 0,733 (95,7 s) | 0,867 (60,3 s) | 0/5 | Correcto | Alucinación | Correcto |
| Round 6 (`r6-soup`) | 11/12 | 293,4 s | 0,600 (94,8 s) | 0,733 (77,0 s) | 1/5 | Timeout | Correcto | Correcto |
| Round 6 (`r6-epoch2`) | 11/12 | 279,8 s | 0,733 (67,0 s) | 0,867 (48,5 s) | 0/5 | Correcto | Correcto | Fallo |
| Round 7 (`r7-epoch1`) | 11/12 | 229,4 s | 0,867 (43,1 s) | 0,867 (52,3 s) | 0/5 | Correcto (22,7 s) | Correcto | Fallo |
| Round 7 (`r7-soup35` Q4_K_M) | 12/12 | 176,4 s (-41 %) | 0,667 (82,4 s) | 0,867 (58,4 s, 67,5 tok/s) | 0/5 | Correcto (23,9 s) | Correcto (14,4 s, 107 ch) | Correcto (14,3 s, 3 pasos) |
| Round 7 (`r7-soup35` Q6_K) | 11/12 | 246,7 s | 0,867 (0/5 bucles) | 0,867 (61,9 tok/s) | 0/5 | Fallo | Correcto | Correcto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el Q4_K_M ocupa 2,62 GiB (2,82 GB) y el Q6_K 3,32 GiB (3,56 GB); el proyector de visión opcional añade 641 MiB (0,67 GB) en F16.
- GPU recomendadas: la model card reporta mediciones reales en una RTX 4050 Laptop de 6 GB con Q4_K_M y cabeza MTP activa; no se especifican mediciones en A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, en GPUs de 6 GB o más para Q4_K_M y de 8 GB o más para Q6_K, según la propia model card.
- Opciones de despliegue: llama.cpp (`llama-server` en `localhost:1235/v1`), LM Studio y OpenCode; también se distribuye en formato compatible con endpoints.
- Latencia y throughput declarados: 67,5 tok/s con Q4_K_M en el preset B de Remotion TSX en RTX 4050 Laptop; 176,4 s totales en las 12 tareas Hard-12 en Q4_K_M y 246,7 s en Q6_K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento Hard-12 OpenCode | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Este modelo (Round 7 `r7-soup35`, Q4_K_M) | 4,33 B | 16384 | 12/12 en 176,4 s; Remotion TSX preset B 0,867 | Apache 2.0 | GGUF en el Hub |
| Qwen/Qwen3.5-4B (base, Q4_K_M) | 4 B | no disponible | 11/12 en 298,3 s; Remotion TSX preset B 0,733 | Apache 2.0 (heredada) | GGUF y pesos base en el Hub |
| `jamesedit/qwen35-4b-remotion-GGUF` (`r7-epoch1`) | 4,33 B (derivado) | 16384 | 11/12 en 229,4 s; Remotion TSX Greedy 0,867 con 0/5 bucles | Apache 2.0 | GGUF en el Hub |
| Round 6 (`r6-soup`) | 4,33 B (derivado) | 16384 | 11/12 en 293,4 s; Remotion TSX preset B 0,733 | Apache 2.0 | GGUF en el Hub |

No se dispone de comparativas con otros modelos de agente de código de tamaño similar fuera de la familia Qwen3.5 en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks disponibles son internos del autor, sobre 12 tareas y un conjunto de 5 tareas Remotion TSX; no son evaluaciones estandarizadas independientes.
- El modelo está orientado a OpenCode y a las herramientas declaradas; su comportamiento fuera de ese harness no está caracterizado en la model card.
- Los idiomas soportados son inglés y tailandés; no se declaran capacidades multilingües adicionales.
- Riesgo de alucinación documentado en el Round 5 (tarea `h06` de Git) y menor precisión de Q6_K en `h04` de Python TDD (fallo), pese a eliminar los bucles en modo greedy.
- El proyector de visión se distribuye como archivo separado (`--mmproj`); sin él, las capacidades multimodales no están disponibles.
- La ronda 7 se entrenó con solo 214 filas; el sobreajuste a tareas concretas de OpenCode y Remotion es un riesgo a considerar en producción.
- La documentación de la model card está parcialmente truncada en la información disponible (sección de uso recomendado), por lo que los parámetros de muestreo completos no están disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Release complementaria (Remotion): https://huggingface.co/jamesedit/qwen35-4b-remotion-GGUF
- Modelo destilado de referencia (Muse-Glimmer): `meta-models/Muse-Glimmer-1.5-30B` (referenciado en la model card, sin URL directa en la información disponible)
