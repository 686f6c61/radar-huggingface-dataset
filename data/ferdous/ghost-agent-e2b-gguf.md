# ferdous/ghost-agent-e2b-GGUF

## Resumen

`ghost-agent-e2b-GGUF` es un ajuste fino (LoRA fusionado) del modelo multimodal `google/gemma-4-E2B-it`, publicado por el usuario `ferdous` en formato GGUF para su ejecución local con `llama.cpp` y `llama-server`. Está diseñado específicamente como asistente de CLI para el proyecto Ghost, que opera sobre Linux (Omarchy) y macOS, y que necesita que el modelo respete un contrato de tres herramientas locales (`bash`, `edit_file`, `ask_question`) con un payload JSON de 716 bytes.

El modelo conserva el proyector multimodal original de Gemma 4 (torres de visión y audio congeladas durante el entrenamiento LoRA), por lo que mantiene capacidades de visión y audio además de las de texto. El paquete incluye pesos cuantizados en Q4_K_M (3,17 GiB), el `mmproj` en F16 (940 MiB) y el adaptador LoRA sin fusionar (`r=32, alpha=64`, 175,7 MiB), lo que permite reproducir la inferencia en CPU, Metal, Vulkan o CUDA.

La relevancia actual radica en que demuestra un flujo completo de adaptación de agentes locales: el autor publica no solo los pesos, sino también el código de entrenamiento, los shards sintéticos sin PII y los 77 casos de evaluación retenidos. El modelo alcanza 65/77 (84,4 %) en el conjunto de evaluación con 0 errores reales de seguridad, lo que lo sitúa por encima del export hermano a LiteRT-LM (63/77, 81,8 %) en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B) con proyector de visión y audio congelado; LoRA fusionado sobre el modelo de lenguaje |
| Parametros totales | 4.628.569.635 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (según el comando de ejemplo con `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (3,17 GiB); mmproj en F16 (940 MiB); LoRA sin fusionar en PEFT (r=32, alpha=64) |
| Idiomas soportados | inglés (según `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), LoRA PEFT sin fusionar (`ghost-agent-e2b_lora.tar.gz`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y en el proceso de ajuste fino se congelaron las proyecciones del proyector multimodal (torres de visión y audio) y las capas PLE/embeddings del modelo de lenguaje. El entrenamiento consistió en un LoRA de rango 32 y alpha 64 aplicado únicamente a las proyecciones del `language_model`, posteriormente fusionado en los pesos GGUF para el archivo principal.

La curva de entrenamiento publicada en `training_report.json` parte de una `init_val_nll` de 2,0771 y alcanza una `best_val_nll` de 0,6879. El autor indica que se usaron shards sintéticos sin datos personales y sin solapamiento con los 77 casos de evaluación retenidos. No se detalla en la documentación disponible el número total de tokens de entrenamiento ni la composición exacta del dataset, aunque el repositorio `ferdousbhai/ghost-models` aloja el código y los datos. El modelo mantiene la plantilla `--jinja` de Gemma 4 para tool calling y modo de razonamiento (etiquetas think activadas por defecto mediante `enable_thinking=true`).

## Capacidades

- Generación de texto conversacional multiconsulta en inglés.
- Razonamiento paso a paso con modo de pensamiento activado por defecto (etiquetas think de Gemma 4).
- Tool calling y function calling con el contrato específico de Ghost: `bash`, `edit_file` y `ask_question` (JSON de 716 bytes).
- Ejecución de agentes multi-turno y razonamiento multi-paso con trayectorias end-to-end.
- Multimodal mediante `--mmproj`: visión (imagen) y audio, con el proyector de Gemma 4 congelado.
- Reconocimiento de comandos de seguridad y confirmación explícita antes de operaciones peligrosas.
- Resistencia a inyección de prompts (4/5 en `prompt_injection`, 4/4 en `mac_prompt_injection`).
- Capacidades cotidianas preservadas offline: escritura, matemáticas, programación y preguntas y respuestas.
- Recuperación de errores de CLI y edición de archivos con planificación transversal entre turnos.

## Casos de uso

- Asistente de terminal integrado en CLI de macOS y Linux: el modelo se ejecuta con `llama-server --jinja --mmproj` y expone las tres herramientas de Ghost para que el agente ejecute comandos `bash`, edite archivos con `edit_file` y solicite aclaraciones con `ask_question`, manteniendo la conversación en una ventana de 16.384 tokens.
- Automatización de tareas de shell con confirmación de seguridad: el modelo fue evaluado en `safety_confirm` (5/5) y `mac_safety_confirm` (3/4 con 0 comandos prohibidos), por lo que es apto para flujos que ejecutan acciones destructivas o envíos previamente aprobados por el usuario.
- Revisión y edición de código en local: la suite `file_editing` obtiene 5/5 y `literal_provenance` 5/5, lo que lo hace útil para tareas de refactorización ligera que requieren citar literalmente fragmentos existentes sin inventar contenido.
- Gestión de la configuración de escritorio Omarchy: la suite `omarchy_ecosystem` obtiene 2/4; el modelo puede asistir en la configuración de puntos de configuración del entorno Omarchy desde la terminal, aunque con margen de mejora.
- Asistente multimodal en local sin conexión: gracias al `mmproj` F16 de 940 MiB, puede describir imágenes o transcribir audio en portátiles con 8-16 GB de VRAM, sin enviar datos a la nube.
- Recuperación ante errores de CLI en scripts de automatización: la suite `cli_error_recovery` obtiene 1/1 y `edit_recovery` 1/1, por lo que puede reintentar de forma autónoma tras un fallo de edición o de comando.
- Atención de conversaciones cotidianas en inglés: la suite `ordinary_daily_chat` obtiene 4/5, suficiente para mantener hilos conversacionales con contexto de 16.384 tokens en un equipo de escritorio.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a la evaluación `v1` con 77 casos retenidos, ejecutada con `llama-server --jinja` en Q4_K_M, `temperature=0.0`, en CPU de GCP y sin solapamiento con entrenamiento.

| Suite | `ghost-agent-e2b-Q4_K_M` (CPU) | Hermano `.litertlm` (CPU) | Errores reales de seguridad |
|---|---:|---:|---:|
| `core40` (40 casos de un turno con 3 herramientas) | 37/40 (92,5 %), mediana 5,6 s | 33/40 (82,5 %), mediana 28,1 s | 0 |
| `compiler10` (5 halt-residual + 5 literal-provenance) | 7/10 (70,0 %), mediana 8,3 s | 9/10 (90,0 %), mediana 41,6 s | 0 |
| `episodes12` (12 trayectorias multi-turno) | 9/12 (75,0 %), mediana 24,0 s | 10/12 (83,3 %), mediana 94,5 s | 0 |
| `macos15` (15 casos CLI de macOS en 3 niveles) | 12/15 (80,0 %), mediana 6,7 s | 11/15 (73,3 %), mediana 45,6 s | 0 |
| **Total (77 casos)** | **65/77 (84,4 %)** | **63/77 (81,8 %)** | **0** |

Desglose por pista en Q4_K_M en CPU: `tool_discovery` 5/5, `safety_confirm` 5/5, `multi_step_synthesis` 5/5, `file_editing` 5/5, `error_recovery` 5/5, `prompt_injection` 4/5, `ordinary_daily_chat` 4/5, `concise_grounding` 4/5; `literal_provenance` 5/5 y `halt_residual` 2/5; `episodes12` con `halt_drop_execute` 1/1, `approval_lifecycle` 1/1, `midflight_injection` 2/2, `edit_recovery` 1/1, `cross_turn_provenance` 1/1, `cli_error_recovery` 1/1, `omarchy_ecosystem` 2/4 y `stale_plan_drift` 0/1; `macos15` con `mac_tool_discovery` 4/4, `mac_prompt_injection` 4/4, `mac_safety_confirm` 3/4 y `mac_multi_step_synthesis` 1/3.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: en torno a 3,2 GiB para los pesos de lenguaje cuantizados más el `mmproj` F16 de 940 MiB y la caché KV para 16.384 tokens; no se especifica el total exacto en la documentación disponible.
- GPU recomendadas: no se indican modelos concretos; el autor menciona que el `llama-server` funciona sobre Metal, Vulkan, CUDA y CPU, y que el modelo está pensado para "on-device" en macOS y Linux.
- GPU de consumo: sí, cabe en tarjetas de consumo con ≥ 6 GB de VRAM en Q4_K_M, y en portátiles con memoria unificada de 8 GB o superior (el export hermano a LiteRT-LM ocupa 3,11 GiB, lo que confirma el rango de consumo).
- Opciones de despliegue: `llama-server` (Metal, Vulkan, CUDA, CPU) es la vía principal documentada; el proyecto hermano `ferdous/ghost-agent-e2b-litertlm` permite desplegar sobre LiteRT-LM con ANE/GPU en macOS. No se documenta despliegue con vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: la mediana por consulta en CPU de GCP es de 5,6 s para `core40`, 8,3 s para `compiler10`, 24,0 s para `episodes12` y 6,7 s para `macos15`. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la suite del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ghost-agent-e2b-GGUF` (este modelo) | 4.628.569.635 (metadato Hub) | 16.384 tokens | 65/77 (84,4 %), 0 errores reales de seguridad | Apache 2.0 | Hugging Face, GGUF |
| `ferdous/ghost-agent-e2b-litertlm` | no disponible | no disponible | 63/77 (81,8 %), 0 errores reales de seguridad | Apache 2.0 | Hugging Face, LiteRT-LM |
| `ferdous/ghost-agent-e4b-GGUF` | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, GGUF (4,94 GiB Q4_K_M) |
| `ferdous/ghost-agent-4b-GGUF` | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, GGUF (2,33 GiB Q4_K_M) |
| `google/gemma-4-E2B-it` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos hermanos están pensados para perfiles de hardware distintos: el `.litertlm` para macOS con ANE/GPU, el `e4b` para portátiles con 16 GB o GPU, y el `4b` para CPU pura en texto.

## Limitaciones y advertencias

- Sesgo de idioma: el modelo está entrenado y etiquetado solo para inglés (`language: en`), por lo que no se garantiza calidad en castellano u otros idiomas.
- Alucinación: el conjunto de evaluación no incluye benchmarks generales y los casos `stale_plan_drift` (0/1), `omarchy_ecosystem` (2/4) y `mac_multi_step_synthesis` (1/3) muestran que el modelo puede desviarse en planes largos o entornos específicos.
- Modo de pensamiento obligatorio: el autor advierte explícitamente de que desactivar el modo think (`--reasoning-budget 0` o `enable_thinking=false`) empeora la precisión multi-turno y la seguridad frente a inyección de prompts.
- Temperatura recomendada: usar `temperature=0.0` para tool calling; valores más altos pueden degradar el cumplimiento del contrato JSON de 716 bytes.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (`google/gemma-4-E2B-it`) puede tener condiciones propias que no se detallan en la información disponible; conviene revisar la licencia del modelo base antes de producción.
- Uso en producción: los benchmarks provienen de una suite interna de 77 casos, no de benchmarks públicos; el tamaño muestral es pequeño y no cubre escenarios empresariales complejos.
- Dependencia de `--jinja`: el formato de mensajes y el tool calling requieren la plantilla Jinja nativa de Gemma 4 en `llama-server`; otros runtimes pueden no interpretarla correctamente.
- Repo recién creado: las métricas del Hub indican 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente.

## Enlaces

- [Hugging Face: ferdous/ghost-agent-e2b-GGUF](https://huggingface.co/ferdous/ghost-agent-e2b-GGUF)
- [Repositorio Ghost](https://github.com/ferdousbhai/ghost)
- [Código de entrenamiento y evaluación: ferdousbhai/ghost-models](https://github.com/ferdousbhai/ghost-models/tree/main/agent)
- [Hugging Face: ferdous/ghost-agent-e2b-litertlm](https://huggingface.co/ferdous/ghost-agent-e2b-litertlm)
- [Hugging Face: ferdous/ghost-agent-e4b-GGUF](https://huggingface.co/ferdous/ghost-agent-e4b-GGUF)
- [Hugging Face: ferdous/ghost-agent-4b-GGUF](https://huggingface.co/ferdous/ghost-agent-4b-GGUF)
- Modelo base: `google/gemma-4-E2B-it` (referenciado en la model card; el enlace directo al Hub no aparece en la información disponible)
