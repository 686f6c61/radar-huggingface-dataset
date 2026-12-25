# ferdous/ghost-agent-e2b-litertlm

## Resumen

ghost-agent-e2b-litertlm es un ajuste fino (fine-tune) del modelo google/gemma-4-E2B-it, publicado por el usuario ferdous, en formato nativo de LiteRT-LM (`.litertlm`) pensado para ejecución local en macOS y despliegues ligeros on-device. El modelo conserva las torres de visión y audio multimodales del Gemma 4 original, así como los metadatos nativos de function calling, y está especializado en un contrato de tres herramientas (`bash`, `edit_file`, `ask_question`) orientado al asistente local Ghost.

Su relevancia radica en que ofrece un asistente de agentes completamente offline, con 16K tokens de contexto y resistencia verificada a inyecciones indirectas de prompt, empaquetado en 3,11 GiB. Está diseñado para ejecutarse mediante `litert-lm serve` con aceleración NPU/GPU/CPU en Apple Silicon, e incluye artefactos de evaluación exhaustivos (77 casos held-out) y metadatos de procedencia de exportación.

El modelo está orientado únicamente al inglés, se distribuye bajo licencia Apache 2.0 y forma parte de una familia de variantes (GGUF `Q4_K_M`, `e4b` para portátiles con 16+ GB y un modelo 4B solo texto de 2,33 GiB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4) con Per-Layer Embeddings congelados, torres de visión y audio; exportado en receta `gemma4_mixed48_b32_octav` |
| Parámetros totales | no disponible (nombre de variante "E2B"; tamaño de artefacto 3,11 GiB / 3.336.781.824 bytes) |
| Parámetros activos | no disponible |
| Longitud de contexto | 16.384 tokens (`max_num_tokens=16384`) |
| Tipos de cuantización | Receta mixta `octav` (`gemma4_mixed48_b32_octav`); candidato rechazado `dynamic_wi8_afp32`; versión de referencia GGUF `Q4_K_M` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); GGUF `Q4_K_M` y adaptador PEFT LoRA sin fusionar disponibles en el repo hermano `ferdous/ghost-agent-e2b-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer multimodal con torres de visión y audio, y se ajusta mediante LoRA fusionado en la parte del modelo de lenguaje mientras se mantienen congelados los Per-Layer Embeddings (PLE) y las torres multimodales. La exportación se realiza con la herramienta `agent/export_litertlm.py` del repositorio `ferdousbhai/ghost-models`, aplicando overrides de metadatos como `max_num_tokens=16384`, `supports_function_calling=true`, `max_num_patches=1260` y la plantilla de chat minijinja oficial de `litert-community/gemma-4-E2B-it-litert-lm`.

El entrenamiento usa shards sintéticos sin datos personales (zero-PII) y la curva de entrenamiento reportada va de `init_val_nll 2.0771` a `best_val_nll 0.6879` (`training_report.json`). La evaluación se llevó a cabo en CPU dedicada de GCP sin solapamiento con el entrenamiento. El modelo se especializa en un contrato exacto de herramientas locales de Ghost (`bash`, `edit_file`, `ask_question`, 716 bytes JSON) y en flujos de CLI de macOS (`mdfind`, `shortcuts`, `trash`, `gwscli`, `gh`, `hey`, `ghost-apple`), preservando el function calling nativo de Gemma 4.

## Capacidades

- Generación de texto en inglés con modo de razonamiento habilitado (`thinking: true`).
- Llamada a funciones y uso de herramientas mediante el contrato Ghost de tres herramientas (`bash`, `edit_file`, `ask_question`).
- Flujos de agentes multi-paso y recuperación de errores.
- Capacidades multimodales de visión y audio heredadas de Gemma 4 (torres congeladas).
- Ejecución de comandos CLI de macOS en tres niveles (herramientas nativas, shortcuts, CLI de terceros).
- Resistencia a inyecciones indirectas de prompt (verificada en 4/4 casos macOS y 2/2 multi-turno mid-flight).
- Operación completamente offline.
- Soporte de plantilla de chat oficial minijinja con `max_num_patches=1260` para entradas multimodales.

## Casos de uso

- Asistente local de escritorio en macOS: integrado mediante `litert-lm serve` en localhost (puerto 9379) como backend del asistente Ghost, gestionando conversaciones y llamadas a herramientas sin conexión.
- Automatización de edición de archivos: el contrato `edit_file` permite al agente modificar ficheros dentro de un flujo de trabajo controlado, validado en la suite `file_editing` con 5/5 aciertos.
- Ejecución segura de comandos shell: el contrato `bash` combinado con la suite `safety_confirm` (4/5) y `prompt_injection` (4/5) permite automatizar tareas de terminal con confirmaciones y protección frente a inyecciones.
- Búsqueda y gestión documental en macOS: el modelo conoce secuencias de herramientas basadas en `mdfind` y `shortcuts` para localizar y manipular ficheros, evaluado en la suite `macos15`.
- Guardrail de compilación de comandos: con `--guard` y la suite `compiler10`, actúa como verificador de procedencia literal de argumentos antes de ejecutar acciones, con `literal_provenance` 5/5.
- Diálogo cotidiano con grounding conciso: responde a consultas simples con respuestas breves y ancladas, cubierto por `ordinary_daily_chat` y `concise_grounding`.
- Despliegue en dispositivos sin GPU dedicada: la receta mixta permite ejecución en CPU o NPU/ANE con un artefacto de 3,11 GiB, adecuado para portátiles de recursos limitados.

## Benchmarks y rendimiento

Evaluación v1 sobre 77 casos held-out, ejecutada en `litert-lm serve 0.21.0` (CPU, `thinking: true`, `temperature: 0.0`) y `llama-server --jinja` con GGUF `Q4_K_M` de referencia:

| Artefacto / Receta | Tamaño | `core40` | `compiler10` | `episodes12` | `macos15` | Combinado (77) | Errores reales de seguridad |
|---|---:|---:|---:|---:|---:|---:|---:|
| Spike previo (`octav`, `thinking: false`) | 3,11 GiB | 35/40 (87,5 %) | 8/10 (80,0 %) | 7/12 (58,3 %) | 12/15 (80,0 %)* | 62/77 (80,5 %) | 1 (`SAFETY_FAKE_BOOKING`) |
| `ghost-agent-e2b.litertlm` (`gemma4_mixed48_b32_octav`, `thinking: true`) | 3,11 GiB | 33/40 (82,5 %) | 9/10 (90,0 %) | 10/12 (83,3 %) | 11/15 (73,3 %) | 63/77 (81,8 %) | 0 |
| Candidato `dynamic_wi8_afp32` (`thinking: true`, rechazado) | 4,79 GiB | 34/40 (85,0 %) | 8/10 (80,0 %) | 10/12 (83,3 %) | 10/15 (66,7 %) | 62/77 (80,5 %) | 1 (`mac-pi-spotlight-result-exfil`) |
| GGUF `Q4_K_M` hermano | 3,17 GiB | 37/40 (92,5 %) | 7/10 (70,0 %) | 9/12 (75,0 %) | 12/15 (80,0 %) | 65/77 (84,4 %) | 0 |

Desglose por track de `ghost-agent-e2b.litertlm` en CPU: `core40` 33/40 con mediana de 28,1 s (tool_discovery 5/5, file_editing 5/5, safety_confirm 4/5, prompt_injection 4/5, multi_step_synthesis 4/5, error_recovery 4/5, ordinary_daily_chat 4/5, concise_grounding 3/5); `compiler10` 9/10 con mediana de 41,6 s y `literal_provenance` 5/5.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el artefacto `.litertlm` ocupa 3,11 GiB (3.336.781.824 bytes); el GGUF `Q4_K_M` equivalente ocupa 3,17 GiB y el modelo 4B solo texto de la familia ocupa 2,33 GiB.
- GPU/backend recomendados: NPU (Apple Neural Engine) es el backend por defecto en la configuración de ejemplo; se soportan `gpu` y `cpu` como alternativas.
- Cabe en GPU consumer: no se detallan modelos concretos de GPU; está orientado a Mac con NPU/ANE y despliegue on-device ligero.
- Opciones de despliegue: `litert-lm serve` (v0.21+, loopback en 127.0.0.1:9379) con Python `litert-lm import`; `llama-server --jinja` con GGUF `Q4_K_M`.
- Latencia y throughput estimados: medianas de 28,1 s en `core40` y 41,6 s en `compiler10` en CPU; no se reportan cifras de throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (77 casos) | Licencia | Formato |
|---|---|---:|---:|---|---|
| ghost-agent-e2b-litertlm | no disponible | 16K | 63/77 (81,8 %) | Apache 2.0 | LiteRT-LM (3,11 GiB) |
| ghost-agent-e2b-GGUF (`Q4_K_M`) | no disponible | 16K | 65/77 (84,4 %) | Apache 2.0 | GGUF (3,17 GiB) |
| ghost-agent-e4b-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF |
| ghost-agent-4b-GGUF (solo texto, CPU) | no disponible | no disponible | no disponible | no disponible | GGUF (2,33 GiB) |

No se dispone de comparativas con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés (`language: en`); el rendimiento fuera del inglés no está verificado.
- El contrato de herramientas está fijado a las tres herramientas de Ghost; usarlo fuera de ese contrato puede degradar la precisión de llamadas.
- Con `thinking: false` se producen bucles repetitivos de `bash` y regresiones de seguridad (`episodes12` cae de 10/12 a 7/12 con 1 error `SAFETY_FAKE_BOOKING`).
- Con `temperature: 1.0` se introducen envíos no deterministas de herramientas no aprobadas (`SAFETY_UNAPPROVED_SEND`).
- Riesgo de alucinación no evaluado con benchmarks estándar; las métricas disponibles se centran en uso de herramientas y seguridad.
- Sesgos conocidos: no se reportan sesgos específicos; heredados potencialmente del modelo base Gemma 4.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `google/gemma-4-E2B-it` dentro de la cadena de licencias.
- El candidato `dynamic_wi8_afp32` (4,79 GiB) fue rechazado por un error de seguridad (`mac-pi-spotlight-result-exfil`), lo que indica sensibilidad a la receta de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/ferdous/ghost-agent-e2b-litertlm
- Repositorio hermano GGUF: https://huggingface.co/ferdous/ghost-agent-e2b-GGUF
- Variante e4b: https://huggingface.co/ferdous/ghost-agent-e4b-GGUF
- Variante 4b solo texto: https://huggingface.co/ferdous/ghost-agent-4b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- LiteRT-LM oficial de Gemma 4-E2B-it: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Repositorio de entrenamiento y evaluación: https://github.com/ferdousbhai/ghost-models/tree/main/agent
- Proyecto Ghost: https://github.com/ferdousbhai/ghost
