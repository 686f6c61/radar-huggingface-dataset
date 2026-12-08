# Coldstack/substack-editor-v2-9b

## Resumen

`substack-editor-v2-9b` es un adaptador LoRA en formato GGUF desarrollado por Coldstack que se aplica sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo completo, sino un "cartucho" de 64,5 MB (304 tensores, rango 16) que se carga dinámicamente sobre el modelo base mediante `llama.cpp` o la herramienta propietaria `cold-serve`. Su funcionamiento requiere descargar el adaptador y aplicarlo al modelo base Qwen3.5-9B, sin necesidad de fusionar pesos.

El adaptador está especializado en una tarea muy concreta: la generación de esquemas estructurados ("Pass-1 zero-prose fact-locked outliner") para ensayos de Substack y blogs técnicos de lanzamiento. Convierte notas densas con múltiples entidades, benchmarks y changelogs en un esquema estricto de seis secciones, manteniendo cada métrica vinculada a su entidad exacta, preservando salvedades y eliminando prosa, guiones largos y texto generado automáticamente sin verificación.

Su relevancia radica en el enfoque de "cartucho" ligero: un adaptador de 64,5 MB que mejora drásticamente métricas de fidelidad factual y estructura sobre el modelo base, con licencia Apache-2.0 y certificación de evaluación firmada. Está pensado como primera pasada de un flujo de dos etapas, donde una segunda pasada (cartucho de voz) redacta la prosa final a partir del esquema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen3.5-9B; formato GGUF |
| Parametros totales | 32.243.712 (adaptador); modelo base Qwen3.5-9B no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de `llama-server`) |
| Tipos de cuantizacion | no disponible (el adaptador es GGUF; el modelo base se usa en Q4_K_M en el ejemplo) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 (`commercial_safe: true`) |
| Formato de pesos | GGUF (adaptador LoRA, 304 tensores, rango 16, 64.508.320 bytes) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con 304 tensores, empaquetado en GGUF, que se aplica sobre Qwen/Qwen3.5-9B (SHA-256 del base fijado: `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8`). No se modifican los pesos del modelo base; el adaptador se carga en tiempo de inferencia mediante `llama-server --lora` o `cold-cartridge pull`. El bundle firmado (`substack-editor-v2-9b.cold.tar.gz`, 59.004.603 bytes) incluye el adaptador y metadatos de verificación.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona un conjunto de entrenamiento con releases de GitHub de 2025-01 a 2026-06, y una evaluación sobre releases de octubre a diciembre de 2026 sin solapamiento. La innovación principal es el enfoque de "cartucho" intercambiable: un adaptador mínimo que fuerza un formato de salida de seis secciones con vínculo estricto entre entidad y métrica, verificado mediante un escáner de seguridad estático (`STATUS: CLEAN`, 0 hallazgos).

## Capacidades

- Generación de esquemas estructurados de seis secciones: `# WORKING HEADLINE OPTIONS`, `# THESIS`, `# SECTION BEATS`, `# CAVEAT CHECKLIST`, `# DO-NOT-CLAIM GUARDRAILS`, `# RECEIPT AUDIT`.
- Vinculación estricta de métricas a entidades (multi-entity subject-metric binding).
- Fidelidad factual: bloqueo de hechos y cero invención de números.
- Preservación de salvedades y cumplimiento de guardrails de omisión.
- Eliminación de muros de prosa, guiones largos y texto generado automáticamente sin verificación.
- Generación de titulares de trabajo y tesis a partir de notas densas.
- Puente hacia una segunda pasada de redacción de prosa mediante `extract_voice_beats` (cold-loader v0.1.2+).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de esquema sin prosa, presupuesto limpio, auditoría de recibos.

## Casos de uso

- Generación de esquemas para ensayos de Substack: el adaptador convierte notas densas con múltiples entidades en un esquema de seis secciones con titulares, tesis y puntos por sección, manteniendo cada métrica vinculada a su entidad y evitando prosa no verificada.
- Preparación de blogs técnicos de lanzamiento: a partir de changelogs y benchmarks de un release, produce un esquema estructurado con lista de salvedades y guardrails de "no afirmar", adecuado para revisión editorial antes de la redacción final.
- Auditoría de fidelidad factual en borradores: el formato `# RECEIPT AUDIT` y el bloqueo de hechos permiten verificar que cada número citado corresponde a la entidad correcta, reduciendo el riesgo de invención de métricas.
- Flujo de dos pasadas para redacción asistida: el esquema generado se pasa a un cartucho de voz (Pass-2) mediante `extract_voice_beats`, que extrae viñetas planas sin etiquetas para la redacción final de prosa.
- Procesamiento de notas de release de proyectos open source: el adaptador fue evaluado sobre releases reales de GitHub (octubre-diciembre 2026), por lo que es adecuado para convertir notas de versión de repositorios en esquemas publicables.
- Despliegue local en hardware de consumo: al ser un adaptador de 64,5 MB sobre Qwen3.5-9B cuantizado en Q4_K_M, puede ejecutarse en una GPU de 8 GB (RTX 2070 Super) con un throughput medido de 48,25 tok/s, adecuado para flujos de edición en estación de trabajo.
- Integración en pipelines editoriales: la carga mediante `llama-server --lora` o `cold-cartridge pull` permite automatizar la generación de esquemas en un pipeline de publicación con verificación de hash SHA-256.

## Benchmarks y rendimiento

Evaluación determinista (`llama.cpp`, `scale=0.0` vs `scale=1.0`, `seed=20261206`) sobre 100 briefs multi-entidad no vistos (50 ensayos Substack + 50 blogs técnicos), 8 familias de métricas:

| Métrica (100 briefs no vistos) | Qwen3.5-9B base | substack-editor-v2-9b | Delta |
|---|---:|---:|---:|
| Strict 10-Gate Pass (global) | 30/100 (30,0%) | 94/100 (94,0%) | +64,0 pts |
| Substack Essay / Tech Launch Blog Strict Pass | 20/50 / 10/50 | 50/50 (100%) / 44/50 (88%) | +60,0 / +68,0 pts |
| Multi-Entity Subject-Metric Binding | 43,0% | 96,0% | +53,0 pts |
| Semantic Fact Safety | 38/100 (38,0%) | 96/100 (96,0%) | +58,0 pts |
| Fact Lock 100% / Zero Invented Numbers | 66,0% / 84,0% | 100,0% / 100,0% | +34,0 / +16,0 pts |
| Caveat Preserved / Omit Compliant | 99,0% / 99,0% | 100,0% / 100,0% | +1,0 / +1,0 pts |
| Zero Prose Wall / Em Dashes / AI Slop / Clean Budget | 99% / 100% / 99% / 100% | 100,0% en las 4 | +1,0 pts |
| Truncated Outputs | 0 | 0 | 0 |
| Effective Throughput (RTX 2070 Super 8 GB) | 56,35 tok/s | 48,25 tok/s | local o hosted |

Evaluación sobre 30 releases open source de octubre-diciembre 2026 (9 repositorios permisivos, incluido `ggml-org/llama.cpp` sin solapamiento con el entrenamiento):

| Métrica (30 releases no vistos) | Qwen3.5-9B base | substack-editor-v2-9b | Delta |
|---|---:|---:|---:|
| Semantic Fact Safety | 7/30 (23,3%) | 21/30 (70,0%) | +46,7 pts |
| Strict 10-Gate Pass | 0/30 (0,0%) | 11/30 (36,7%) | +36,7 pts |
| No Missing Facts / Zero Invented Numbers | 46,7% / 66,7% | 80,0% / 90,0% | +33,3 / +23,3 pts |
| Valid Structure / Zero Prose Wall | 0,0% / 0,0% | 100,0% / 100,0% | +100,0 pts |
| Caveat Preserved / Omit Compliant | 83,3% / 100,0% | 100,0% / 100,0% | +16,7 / 0,0 pts |
| Truncated Outputs / Effective Throughput | 2 / 56,66 tok/s | 0 / 48,65 tok/s | -2 trunc |

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 64,5 MB; el modelo base Qwen3.5-9B en Q4_K_M requiere aproximadamente 5-6 GB de VRAM, por lo que el conjunto cabe en GPUs de 8 GB.
- GPU recomendadas: RTX 2070 Super (8 GB) validada con 48,25 tok/s; cualquier GPU con al menos 8 GB de VRAM; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 2070 Super y superiores con 8 GB o más.
- Opciones de despliegue: `llama.cpp` (`llama-server --lora`), `cold-cartridge pull`, `cold-serve`; también en inferencia GPU alojada.
- Latencia y throughput estimados: 48,25 tok/s en RTX 2070 Super (frente a 56,35 tok/s del base sin adaptador); 48,65 tok/s en la evaluación de releases OSS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| substack-editor-v2-9b | 32,2 M (adaptador LoRA) | 8192 | Esquemas estructurados sin prosa | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | no disponible | no disponible | Modelo generalista | no disponible | Hugging Face |
| Adaptadores LoRA genéricos para escritura | variable | variable | Redacción general | variable | variable |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación directa más relevante es con el modelo base Qwen3.5-9B, cuyos resultados se incluyen en las tablas de benchmarks.

## Limitaciones y advertencias

- Especialización estrecha: solo genera esquemas de seis secciones para ensayos Substack y blogs técnicos; no es un modelo generalista.
- Solo inglés: no soporta otros idiomas.
- Dependencia del modelo base: requiere Qwen3.5-9B con la revisión exacta fijada (`base_sha256`); otras revisiones pueden degradar el comportamiento.
- Contexto limitado a 8192 tokens en la configuración de ejemplo.
- La evaluación sobre releases OSS no vistos muestra un rendimiento más bajo (36,7% en Strict 10-Gate Pass) que en el conjunto de 100 briefs (94,0%), lo que indica sensibilidad a la distribución de entrada.
- Riesgo de alucinación: aunque el adaptador reduce la invención de números (100% en el conjunto principal, 90% en releases OSS), no la elimina por completo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 con `commercial_safe: true`, pero el uso comercial debe verificar la licencia del modelo base Qwen3.5-9B.
- Requiere herramientas específicas (`cold-cartridge`, `cold-serve`) o `llama.cpp` con soporte de LoRA; no es un modelo autónomo.
- La certificación de evaluación está firmada por el propio autor (`coldstack.dev`), no por un tercero independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/substack-editor-v2-9b
- Release v1.3.4: https://github.com/coldstack-dev/cold-cartridges/releases/tag/v1.3.4
- Homepage: https://coldstack.dev
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
