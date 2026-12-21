# InVRAM-Labs/Qwen4-35B-A3B-8GB-v1.2

## Resumen

InVRAM-Labs/Qwen4-35B-A3B-8GB-v1.2 es una cuantización agresiva a 2 bits del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token. El objetivo declarado del autor es ejecutar el modelo completo dentro de 7,978 GiB de VRAM de GPU, sin descarga de expertos a CPU, en tarjetas de 8 a 12 GB como la RTX 3060, 4070 o 5070.

El modelo se distribuye en un único archivo binario propietario `.g8d` de 9,26 GB y requiere el runner `invram-run` (versión 0.2.12 o superior, marcado como patente pendiente), lo que lo aleja del ecosistema estándar de safetensors, GGUF o vLLM. La propuesta es relevante para desarrolladores que quieren probar agentes de código y contexto largo en hardware de consumo, a cambio de una pérdida de fidelidad numérica significativa frente al modelo en BF16.

La versión v1.2 se centra en el rendimiento en un único archivo autocontenido, sin tabla externa de conocimiento (Engram) en CPU, y con decodificación especulativa nativa (MTP) que multiplica la velocidad de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M), con KV cache en RAM del host |
| Tipos de cuantizacion | 2 bits (formato propietario `.g8d`, "Gauss8D") |
| Idiomas soportados | No disponible |
| Licencia | qwen4-apache2-invram-binary (licencia "other", enlace a invram.ai) |
| Formato de pesos | `.g8d` (binario propietario de invram-run); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parámetros totales y 3B activos por token, lo que permite un coste computacional por token equivalente a un modelo denso de 3B. Sobre ese base, InVRAM-Labs aplica una cuantización a 2 bits con su técnica propietaria Gauss8D, que reduce el peso en GPU a 7,978 GiB (frente a los aproximadamente 70 GB del modelo en 16 bits).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacada por el autor es la decodificación especulativa nativa (MTP, multi-token prediction) con 5,00 tokens por paso en JSON y 4,18 en código, junto con CUDAGraphs dispersos. El contexto de 1M tokens se gestiona mediante una KV cache por niveles que desborda páginas frías a la RAM del host, manteniendo la VRAM plana.

## Capacidades

- Generación de texto y razonamiento en modo agente (multi-step).
- Generación de código, con soporte para agentes de programación (Claude Code, Aider, Cline, Cursor, Hermes).
- Tool calling y salida JSON estructurada (10/10 en tareas JSON del benchmark AgentSmoke-50).
- Contexto largo de hasta 1M tokens con recuperación exacta tipo needle en 8K.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa nativa (MTP) para acelerar la generación.
- Sin modo de visión, audio ni etiquetas think documentadas.

## Casos de uso

- Agente de programación en local: el modelo se sirve con `invram-run serve` exponiendo endpoints compatibles con OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`), lo que permite conectarlo a Claude Code, Aider o Cline en una estación con RTX 3060 de 12 GB.
- Asistente de autocompletado y refactorización de código: con 96,2 tok/s en decodificación de código y 4,18 tok/step de MTP, es adecuado para tareas interactivas de edición sin salir del equipo local.
- Procesamiento de documentos largos: el contexto de 1M tokens con KV en RAM del host permite analizar repositorios completos o contratos extensos en un equipo con 16-32 GB de RAM.
- Servicio de atención al cliente multi-turno: las tareas de multi-turno (9/10 en AgentSmoke-50) y la ventana amplia permiten conversaciones con historial extenso en hardware de consumo.
- Extracción de datos estructurados: la tasa 10/10 en JSON lo hace viable para pipelines que necesitan respuestas en formato JSON sin servidor en la nube.
- Prototipado de agentes en entornos air-gapped: al ser un archivo único autocontenido sin tabla externa, se puede desplegar en máquinas aisladas sin acceso a internet.
- Evaluación de modelos MoE en investigación: permite estudiar el comportamiento de un MoE de 35B cuantizado a 2 bits en GPUs de gama media.

## Benchmarks y rendimiento

| Benchmark | Resultado (12 GB RTX 3060) | Notas |
|---|---|---|
| Decodificación JSON (MTP) | 108,4 tok/s | 5,00 tok/step, 68,9 % aceptación |
| Decodificación código (MTP) | 96,2 tok/s | 4,18 tok/step, 59,0 % aceptación |
| Prefill 8K (12.755 tokens) | 1.298,6 tok/s | 9,82 s TTFT |
| Perplejidad WT2-8K | 12,1138 | Techo BF16: 8,7197 |
| Acuerdo Top-1 WT2-8K | 72,77 % | — |
| AgentSmoke-50 loop-free | 50/50 (100 %) | 0 bucles infinitos |
| AgentSmoke-50 no-diff | 38/40 (95 %) | 10/10 JSON, 10/10 Stop, 9/10 Grounding, 9/10 Multi-Turn |
| AgentSmoke-50 estricto | 40/50 (80 %) con MTP=0; 38/50 (76 %) con MTP=1 | Principal brecha: diffs unificados multi-hunk |
| TriviaQA-100 (sin Engram) | 20/100 (20 %) | 37,8 s de tiempo total |

## Requisitos de hardware

- VRAM en inferencia: 7,978 GiB de pesos en GPU; se recomienda tarjeta de 10-12 GB o superior para dejar margen de KV cache y compositor de escritorio.
- GPU recomendadas: RTX 3060, 4070 o 5070 de 12 GB; en GPUs de 8 GB dedicadas (sin escritorio) los pesos caben pero el contexto largo requiere RAM del host.
- Contexto de 1M tokens: requiere 16-32 GB de RAM del host para el desbordamiento de KV cache.
- Despliegue: exclusivamente mediante `invram-run` (v0.2.12+); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 9,82 s TTFT en prefill de 8K; 108,4 tok/s en JSON y 96,2 tok/s en código con MTP.
- Consumo de RAM de CPU: 0 MB de offload MoE; opcionalmente se puede usar la edición de 12 GB con tabla Engram en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / Runner | Licencia | Notas |
|---|---|---|---|---|---|
| InVRAM-Labs/Qwen4-35B-A3B-8GB-v1.2 | 35B MoE (3B activos) | 1M | `.g8d` / invram-run | qwen4-apache2-invram-binary | 7,98 GiB VRAM, 108,4 tok/s JSON |
| InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M (v1.1.5) | 35B MoE (3B activos) | 1M | `.g8d` / invram-run | qwen4-apache2-invram-binary | 10,76 GiB VRAM, 50/50 AgentSmoke-50, 58,1 % GPQA-Diamond |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | No disponible | safetensors (presumible) | No disponible en la información | Modelo original sin cuantizar |
| DeepSeek-V4.1-Flash-1214-MaxCrush-96GB | No disponible | No disponible | `.g8d` / invram-run | No disponible | Edición de 96 GB del mismo autor |

## Limitaciones y advertencias

- La cuantización a 2 bits degrada la fidelidad: la perplejidad WT2-8K sube de 8,7197 (BF16) a 12,1138 y el acuerdo Top-1 cae al 72,77 %.
- El conocimiento factual sin tabla Engram es bajo: 20/100 en TriviaQA-100, por lo que no es adecuado para tareas de recuperación de conocimiento sin contexto.
- Los diffs unificados multi-hunk son el principal punto débil en tareas de agente (80 % estricto frente al 100 % de la edición de 12 GB).
- Dependencia total de un runner propietario (`invram-run`, patente pendiente) y de un formato binario `.g8d` no estándar; no hay interoperabilidad con el ecosistema abierto.
- Licencia "other" (`qwen4-apache2-invram-binary`) con enlace a invram.ai: es necesario revisar los términos antes de uso comercial.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- El contexto de 1M tokens depende de RAM del host y puede degradar la latencia en equipos con menos de 16 GB.
- Riesgo de alucinación no cuantificado en la información disponible; la tasa de TriviaQA sugiere cautela en tareas de conocimiento cerrado.
- El modelo tiene 77 descargas y 0 likes en el momento de la ficha: ecosistema de usuarios muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InVRAM-Labs/Qwen4-35B-A3B-8GB-v1.2
- Edición de 12 GB: https://huggingface.co/InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M
- Edición DeepSeek MaxCrush: https://huggingface.co/InVRAM-Labs/DeepSeek-V4.1-Flash-1214-MaxCrush-96GB
- Web del autor: https://invram.ai
- Runner en PyPI: https://pypi.org/project/invram-run/
- Benchmark AgentSmoke-50: https://github.com/invram-labs/agent-smoke-50
- Licencia: https://invram.ai
- Contacto enterprise: enterprise@invram.ai
