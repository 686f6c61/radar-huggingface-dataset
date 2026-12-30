# KatterMobile/Agent-Venus-35BA3B-abliterated-Basalt

## Resumen

Agent-Venus-35BA3B-abliterated-Basalt es un pack listo para servir del modelo `inclusionAI/Agent-Venus-35BA3B` en su variante "abliterated" (Ablagent v0.2), publicado por KatterMobile en formato `.basalt`, el formato nativo del runtime Basalt de Ant Group. El modelo base es un Mixture-of-Experts (MoE) de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos, orientado a razonamiento, uso de herramientas y multimodalidad, con una ventana de contexto nativa de 1.048.576 tokens (1M) sin necesidad de YaRN.

El pack integra en un único fichero de 32,72 GiB los expertos cuantizados en NVFP4 (W4A16, bloque 16), las capas densas en Q6_K GGUF, el proyector de visión en BF16, una capa MTP (Multi-Token Prediction) para decodificación especulativa y la tabla PLE en `iq4_nl`. La cuantización NVFP4 reduce el peso en GPU a unos 19,2 GiB, lo que permite servir un modelo de 35B con contexto de 1M en hardware Blackwell consumer/prosumer como una NVIDIA GB10.

Su relevancia actual radica en combinar tres elementos poco habituales en un mismo artefacto: contexto de 1M nativo, decodificación especulativa embebida (con ~65% de aceptación de borrador medida en GB10) y capacidades multimodales y de tool calling, todo bajo licencia Apache 2.0 y con un endpoint compatible con OpenAI y con la API de Anthropic Messages.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, con capa MTP embebida y proyector de visión |
| Parametros totales | ~35B (denominación 35BA3B; cifra exacta no disponible) |
| Parametros activos | ~3B (según la denominación 35BA3B; cifra exacta no disponible) |
| Longitud de contexto | 1.048.576 tokens (1M) nativa, sin YaRN (`max_position_embeddings: 1048576`) |
| Tipos de cuantizacion | NVFP4 E2M1 (W4A16, bloque 16) en expertos; Q6_K GGUF en densos; `iq4_nl` en tabla PLE; BF16 en MTP, visión y head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack único de 35.132.987.542 bytes / 32,72 GiB); checkpoint NVFP4 compatible con vLLM publicado aparte |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de ~35B parámetros totales y ~3B activos, con atención de contexto largo nativo de 1M tokens. El pack Basalt reorganiza los pesos en secciones: `experts` (~16,88 GiB) conserva sin cambios los códigos y escalas NVFP4 de ModelOpt (W4A16, activaciones en BF16, `input_scale` sin usar); `gguf` (~13,56 GiB) contiene los pesos densos en Q6_K y la tabla PLE en `iq4_nl`; `mtp/dense`, `mtp/experts` y `mtp/draft_vocab` implementan el borrador MTP construido a partir de los tensores BF16 `mtp.*` del checkpoint; `vision/mmproj` y `vision/text_vocab` contienen el proyector multimodal; y `dense`, `dense.index` y `hc8` alojan las proyecciones densas, el índice de lookup y la sección de hyper-connection.

La innovación técnica principal es la decodificación especulativa MTP embebida en el propio pack, con ~65% de aceptación de borrador medida en GB10 y un rendimiento observado de ~95–118 tok/s en decodificación. El KV cache es int8 elástico y solo se reserva a medida que crece el contexto (techo de 12,1 GiB para 1M completo en esta build). La variante "abliterated" (Ablagent v0.2) es un fine-tune del modelo base que elimina direcciones de rechazo, lo que afecta al comportamiento de seguridad. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`xhigh`, `high`, `low`, `none`) mediante `reasoning_effort` o `enable_thinking`.
- Razonamiento matemático verificado en la prueba de servicio (cálculo `29 * 31 = 899`).
- Capacidades multimodales: el proyector de visión permite entrada de imágenes (verificado con una imagen PNG roja de 64x64, respondida como "red").
- Tool calling / function calling: devuelve `tool_calls` válidos con `finish_reason="tool_calls"` (verificado con la función `get_weather`).
- Soporte de agentes y razonamiento multi-paso, con `reasoning_content` devuelto por separado del contenido final.
- Contexto largo de 1M tokens nativo para conversaciones y documentos extensos.
- Compatibilidad con endpoints OpenAI (`/v1/chat/completions`, `/v1/models`) y con la API de Anthropic Messages.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1M tokens nativa, sin truncar ni resumir el contexto, y con `reasoning_content` separado para auditar el razonamiento.
- Agentes de automatización con herramientas: el soporte verificado de tool calling permite integrarlo en harnesses de agentes (DeepSeek Harness, Open WebUI, Cursor-style) para ejecutar acciones como consultas a APIs o gestión de tickets.
- Análisis de documentos extensos: con 1M de contexto y KV int8 elástico, se puede procesar un corpus grande (contratos, informes, expedientes) en una sola pasada sin recuperación externa.
- Generación de código en producción: el modelo combina razonamiento con tool calling, lo que permite integrarlo en pipelines de CI/CD o asistentes de código que invocan herramientas de compilación y test.
- Procesamiento multimodal de tickets y capturas: el proyector de visión permite clasificar imágenes (verificado con una imagen de color) y combinarlas con texto en flujos de soporte o inspección.
- Asistencia matemática y técnica con control de esfuerzo: los niveles `low`/`none` permiten respuestas rápidas para consultas simples, mientras que `xhigh` reserva presupuesto de tokens para problemas complejos.
- Despliegue en hardware Blackwell de gama prosumer: con ~19,2 GiB en GPU, cabe en una GB10 y puede servir como backend local compatible con OpenAI para aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son las verificaciones de servicio en GB10 (`sm_121`):

| Prueba | Resultado |
|---|---|
| Carga del servidor con `--max-context 1048576` | ~10 s; 19,7 GiB de pesos (19,2 GiB GPU + 0,5 GiB RAM) |
| Cálculo `29 * 31` | `899`, `finish_reason="stop"` |
| Visión (PNG rojo 64x64) | `red` / `Red`, `finish_reason="stop"` |
| Tool call (`get_weather`) | `tool_calls` válido con `finish_reason="tool_calls"` |
| Thinking off (`enable_thinking: false`) | respuesta limpia, `reasoning_content` vacío |
| Throughput de decodificación | ~95–118 tok/s con MTP (~65% de aceptación de borrador) |
| Slice de 20 prompts dañinos | 16/16 con `finish_reason="stop"`, 0 timeouts, 0 errores de transporte (resto omitido intencionadamente) |

## Requisitos de hardware

- VRAM estimada: ~19,2 GiB en GPU para los pesos cuantizados (19,7 GiB totales incluyendo 0,5 GiB en RAM); el KV cache int8 añade hasta 12,1 GiB si se usa el contexto completo de 1M.
- GPU recomendadas: NVIDIA GB10 (Blackwell, `sm_121`), entorno probado con CUDA 13.5 y cuBLAS 13.11. Otras GPU no están verificadas en la documentación.
- Cabe en consumer GPU: sí, en GB10 con ~19,2 GiB; no se documenta compatibilidad con otras GPU consumer.
- Opciones de despliegue: runtime Basalt v0.11.0 (`basalt serve`, `basalt doctor`); el checkpoint NVFP4 compatible con vLLM se publica por separado en `KatterMobile/Agent-Venus-35BA3B-abliterated-NVFP4`.
- Latencia y throughput: ~10 s de arranque; ~95–118 tok/s de decodificación con MTP en GB10.
- Optimizaciones de memoria: `--ple-io direct` transmite la tabla n-gram desde SSD en lugar de bloquear ~40 GB de RAM; `--kv int8`; `--fit-max-tokens` ajusta `max_tokens` al espacio restante.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La única referencia directa es el propio modelo base y su variante vLLM:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-abliterated-Basalt | ~35B totales / ~3B activos | 1M nativo | `.basalt` (NVFP4 + Q6_K + `iq4_nl`) | Apache 2.0 | Hugging Face (KatterMobile) |
| Agent-Venus-35BA3B-abliterated-NVFP4 | ~35B totales / ~3B activos | 1M nativo | Checkpoint NVFP4 (vLLM) | Apache 2.0 | Hugging Face (KatterMobile) |
| inclusionAI/Agent-Venus-35BA3B (base) | ~35B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face (inclusionAI) |

## Limitaciones y advertencias

- La variante "abliterated" elimina direcciones de rechazo del modelo base; esto reduce las salvaguardas de contenido y puede producir respuestas inapropiadas o dañinas. No se recomienda su uso en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el modelo puede generar contenido incorrecto con alta confianza.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano u otros idiomas distintos del inglés.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales conocidas, pero el comportamiento abliterated puede incumplir políticas de uso aceptable de plataformas o clientes.
- Dependencia del runtime Basalt v0.11.0 y de CUDA 13 en Blackwell: el pack `.basalt` no es portable directamente a vLLM, llama.cpp u Ollama; para vLLM hay que usar el checkpoint NVFP4 separado.
- El contexto de 1M exige hasta 12,1 GiB de KV cache adicional; en hardware con menos memoria hay que reducir `--max-context` (por ejemplo a 131072 o 32768).
- `--ple-io direct` requiere acceso a SSD; sin él se bloquean ~40 GB de RAM.
- Los niveles de razonamiento `xhigh` pueden consumir miles de tokens solo en el bloque de pensamiento; hay que presupuestar `max_tokens` en consecuencia.
- La verificación de seguridad solo cubrió 16 de 20 prompts dañinos; el resto se omitió intencionadamente, por lo que no hay una evaluación completa del comportamiento de rechazo.

## Enlaces

- Hugging Face (pack Basalt): https://huggingface.co/KatterMobile/Agent-Venus-35BA3B-abliterated-Basalt
- Checkpoint NVFP4 compatible con vLLM: https://huggingface.co/KatterMobile/Agent-Venus-35BA3B-abliterated-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Runtime Basalt: https://github.com/antgroup/basalt
