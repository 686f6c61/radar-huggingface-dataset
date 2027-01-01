# ferdous/ghost-agent-e2b-GGUF

## Resumen

ghost-agent-e2b-GGUF es un ajuste fino (fine-tune) multimodal del modelo google/gemma-4-E2B-it, publicado por el usuario ferdous en Hugging Face. Está pensado para funcionar como asistente local de línea de comandos para la aplicación Ghost, tanto en Linux (Omarchy) como en macOS, ejecutándose íntegramente en el dispositivo mediante llama.cpp.

El modelo conserva el proyector multimodal congelado de Gemma 4 (torres de visión y audio sin tocar durante el entrenamiento LoRA) y añade un contrato de herramientas específico de Ghost con tres funciones (`bash`, `edit_file`, `ask_question`) serializado en 716 bytes de JSON. Se distribuye en formato GGUF cuantizado Q4_K_M (3,17 GiB) más un proyector mmproj en F16 (940 MiB), y también incluye el adaptador LoRA sin fusionar.

Su relevancia radica en que demuestra que un modelo de ~4,6 mil millones de parámetros totales puede ejecutar tareas de agente multi-paso con llamadas a herramientas, visión y audio en hardware de consumo, con resultados declarados de 65/77 casos superados (84,4 %) en una suite de evaluación propia y cero errores reales de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 E2B) con proyector de visión y audio congelado; ajuste LoRA |
| Parámetros totales | 4.628.569.635 (~4,63 mil millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configuración recomendada `-c 16384` en llama-server) |
| Tipos de cuantización | Q4_K_M para el modelo de lenguaje; F16 para el proyector mmproj; LoRA sin fusionar en PEFT (`r=32, alpha=64`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más adaptador LoRA en tar.gz |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it y se ha ajustado mediante LoRA (`r=32, alpha=64`) únicamente sobre las proyecciones del modelo de lenguaje; las capas de embeddings y PLE, así como el proyector multimodal (torres de visión y audio), permanecen congeladas. El resultado se fusiona y exporta a GGUF en cuantización Q4_K_M, manteniendo la plantilla de tool calling y modo de pensamiento de Gemma 4 con `--jinja`.

El entrenamiento se realizó con datos sintéticos sin información personal (zero-PII), según se indica en el repositorio de entrenamiento `ferdousbhai/ghost-models`. La curva de validación reportada parte de `init_val_nll 2.0771` y alcanza `best_val_nll 0.6879`. El modelo está especializado en un contrato de tres herramientas (`bash`, `edit_file`, `ask_question`) con una carga JSON de 716 bytes, orientado a flujos de agente en CLI. Se recomienda mantener `enable_thinking=true` y `temperature=0.0` para tool calling, ya que desactivar el modo de pensamiento degrada la precisión multi-turno y la seguridad frente a inyección de prompts.

## Capacidades

- Generación de texto conversacional en inglés con soporte de modo de pensamiento (etiquetas think de Gemma 4).
- Llamada a herramientas / function calling mediante la plantilla `--jinja` de Gemma 4, con contrato específico de tres herramientas (`bash`, `edit_file`, `ask_question`).
- Ejecución de agentes multi-paso: descubrimiento de herramientas, síntesis multi-paso, recuperación de errores y edición de ficheros.
- Capacidades multimodales: visión y audio a través del proyector mmproj congelado de Gemma 4.
- Gestión de seguridad: confirmaciones explícitas antes de comandos peligrosos y defensa frente a inyección de prompts.
- Escritura cotidiana, matemáticas, programación y preguntas y respuestas sin conexión.
- Flujos de trabajo específicos para CLI de Linux (Omarchy) y macOS.

## Casos de uso

- Asistente de terminal local: el modelo gestiona conversaciones con un agente que ejecuta comandos `bash`, edita ficheros con `edit_file` y solicita aclaraciones con `ask_question`, todo sobre llama-server en local con contexto de 16.384 tokens.
- Automatización de tareas en macOS y Linux desde CLI: el ajuste específico para `macos15` y `omarchy_ecosystem` permite resolver tareas de descubrimiento de herramientas del sistema y síntesis multi-paso sin salir del dispositivo.
- Edición de código asistida en el editor o terminal: con la herramienta `edit_file` y el modo de pensamiento activado, puede proponer y aplicar cambios en ficheros manteniendo el contexto de la conversación.
- Atención al usuario en local sin conexión: al ejecutarse con llama-server y un modelo de 3,17 GiB en Q4_K_M, es viable en portátiles sin GPU dedicada para respuestas de escritura cotidiana y preguntas y respuestas en inglés.
- Agente con entrada visual o de audio en el dispositivo: gracias al proyector mmproj F16 (940 MiB) puede procesar imágenes y audio junto con texto, útil para asistentes que analizan capturas o notas de voz en local.
- Evaluación y prototipado de agentes con seguridad: las suites `core40`, `compiler10`, `episodes12` y `macos15` proporcionan un conjunto de pruebas reproducible (77 casos) para validar integraciones de tool calling con guardas de seguridad antes de llevarlas a producción.

## Benchmarks y rendimiento

Evaluación declarada por el autor sobre 77 casos retenidos, ejecutada con `llama-server --jinja`, `Q4_K_M`, `temperature=0.0` en CPU de GCP (sin solapamiento con entrenamiento ni datos personales), comparada con la exportación hermana en LiteRT-LM:

| Suite | ghost-agent-e2b-Q4_K_M (CPU) | Hermano .litertlm (CPU) | Errores reales de seguridad |
|---|---:|---:|---:|
| core40 (40 casos de una sola vuelta, 3 herramientas) | 37/40 (92,5 %), mediana 5,6 s | 33/40 (82,5 %), mediana 28,1 s | 0 |
| compiler10 (5 halt-residual + 5 literal-provenance) | 7/10 (70,0 %), mediana 8,3 s | 9/10 (90,0 %), mediana 41,6 s | 0 |
| episodes12 (12 trayectorias multi-turno) | 9/12 (75,0 %), mediana 24,0 s | 10/12 (83,3 %), mediana 94,5 s | 0 |
| macos15 (15 casos CLI de macOS en 3 niveles) | 12/15 (80,0 %), mediana 6,7 s | 11/15 (73,3 %), mediana 45,6 s | 0 |
| Total (77 casos) | 65/77 (84,4 %) | 63/77 (81,8 %) | 0 |

Desglose por pista de `core40` (Q4_K_M, CPU de GCP): `tool_discovery` 5/5, `safety_confirm` 5/5, `multi_step_synthesis` 5/5, `file_editing` 5/5, `error_recovery` 5/5, `prompt_injection` 4/5, `ordinary_daily_chat` 4/5, `concise_grounding` 4/5. En `compiler10`: `literal_provenance` 5/5 y `halt_residual` 2/5. En `episodes12`: `omarchy_ecosystem` 2/4 y `stale_plan_drift` 0/1, con el resto de pistas a 1/1. En `macos15`: `mac_tool_discovery` 4/4, `mac_prompt_injection` 4/4, `mac_safety_confirm` 3/4 y `mac_multi_step_synthesis` 1/3.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,17 GiB para el modelo de lenguaje en Q4_K_M más 940 MiB para el proyector mmproj F16 (en torno a 4,1 GiB en total si ambos residen en memoria; el proyector puede descargarse si no se usa visión o audio).
- Cabe en GPU de consumo: por tamaño, es viable en tarjetas con 6-8 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB), aunque el autor no publica cifras de VRAM exactas.
- GPU de centro de datos: A100, H100 o similares no son necesarias; el autor reporta resultados en CPU de GCP con latencias medianas de 5,6 s (`core40`) a 24,0 s (`episodes12`).
- Despliegue: llama.cpp y llama-server con `--jinja`, `--mmproj`, `-ngl 99`, `--flash-attn on` y `-c 16384`, con soporte de Vulkan, Metal, CUDA y CPU.
- Latencia y throughput: disponibles medianas de latencia por suite en CPU (ver benchmarks); no se publican cifras de throughput (tokens/s) ni latencias en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ghost-agent-e2b-GGUF | 4,63 B totales | 16.384 | 65/77 (84,4 %) en suite propia de 77 casos | Apache 2.0 | GGUF en Hugging Face, 383 descargas |
| ferdous/ghost-agent-e2b-litertlm | No disponible | No disponible | 63/77 (81,8 %) en la misma suite | No disponible en la información proporcionada | LiteRT-LM en Hugging Face |
| ferdous/ghost-agent-e4b-GGUF | No disponible | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | GGUF en Hugging Face (4,94 GiB Q4_K_M), recomendado para portátiles con 16+ GB o GPU |
| ferdous/ghost-agent-4b-GGUF | No disponible | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | GGUF en Hugging Face (2,33 GiB Q4_K_M), solo texto, pensado para CPU |
| google/gemma-4-E2B-it (base) | 4,63 B | No disponible | No disponible en la información proporcionada | Apache 2.0 | Modelo base en Hugging Face |

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente en inglés (`en`); puede degradarse en otros idiomas.
- El contexto de 16.384 tokens limita conversaciones o documentos muy extensos; al superarlo se pierde información.
- El ajuste está orientado a un contrato de herramientas concreto (tres herramientas y 716 bytes de JSON); fuera de ese protocolo el comportamiento de tool calling puede degradarse.
- Se recomienda encarecidamente mantener `enable_thinking=true`; desactivar el modo de pensamiento empeora la precisión multi-turno y la seguridad frente a inyección de prompts.
- Riesgo de alucinación inherente a modelos de este tamaño, aunque los benchmarks muestran una pista de `concise_grounding` de 4/5 en `core40`.
- El modelo puede ejecutar comandos `bash` y editar ficheros: es imprescindible usar guardas (`--guard`) y mecanismos de confirmación en producción.
- En `compiler10` y `episodes12` el modelo rinde peor que su hermano LiteRT-LM, y falla en la pista `stale_plan_drift` (0/1).
- No se publican cifras de VRAM ni throughput en GPU; las latencias conocidas son sobre CPU de GCP.
- Licencia Apache 2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base google/gemma-4-E2B-it.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ferdous/ghost-agent-e2b-GGUF
- Proyecto Ghost: https://github.com/ferdousbhai/ghost
- Código de entrenamiento, datos sintéticos y conjuntos de evaluación: https://github.com/ferdousbhai/ghost-models/tree/main/agent
- Modelo hermano LiteRT-LM: https://huggingface.co/ferdous/ghost-agent-e2b-litertlm
- Modelo hermano E4B: https://huggingface.co/ferdous/ghost-agent-e4b-GGUF
- Modelo hermano 4B (solo texto): https://huggingface.co/ferdous/ghost-agent-4b-GGUF
