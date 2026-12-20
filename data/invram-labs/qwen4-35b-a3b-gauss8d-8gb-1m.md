# InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-8GB-1M

## Resumen

InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-8GB-1M es una cuantización extrema en 2 bits del modelo MoE Qwen4-35B-A3B (35.000 millones de parámetros totales, aproximadamente 3.000 millones activos por token), empaquetada en un único fichero binario propietario `.g8d` de 9,26 GB que ocupa 7,978 GiB de VRAM en GPU. El objetivo declarado del autor es ejecutar el modelo completo dentro de una GPU de consumo de 12 GB (RTX 3060, 4070, 5070) sin descarga de expertos MoE a CPU ni tablas externas de conocimiento.

La ficha corresponde al identificador `InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-8GB-1M`, aunque la model card describe la edición `Qwen4-35B-A3B-8GB-v1.2` con fichero `Qwen4-35B-A3B-8GB-v1.2.g8d`; el repositorio enlazado en la propia documentación es `InVRAM-Labs/Qwen4-35B-A3B-8GB-v1.2`, por lo que existe una discrepancia de nomenclatura entre el ID consultado y el descrito en el README. El modelo está orientado a agentes de código y contexto largo (hasta 1M de tokens según el sufijo del ID), con soporte nativo de decodificación especulativa MTP y un runner propio (`invram-run`) que expone APIs compatibles con OpenAI y Anthropic.

Su relevancia radica en que demuestra que un MoE de 35B puede caber en 8 GB de VRAM con cuantización de 2 bits y sin offload, a cambio de una degradación medible de calidad (perplejidad 12,11 frente a 8,72 en BF16; 20 % en TriviaQA sin tabla externa de conocimiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, base Qwen4-35B-A3B |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1M tokens (según sufijo del ID); 8K medidos en prefill (12.755 tokens) |
| Tipos de cuantizacion | 2-bit (formato propietario Gauss8D `.g8d`) |
| Idiomas soportados | no disponible |
| Licencia | qwen4-apache2-invram-binary (licencia "other", enlace a invram.ai) |
| Formato de pesos | `.g8d` (binario propietario, 9,259 GB en disco) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 2 bits del Qwen4-35B-A3B, un MoE con 35B parámetros totales y aproximadamente 3B activos por token. La cuantización propietaria Gauss8D comprime los pesos a un único fichero `.g8d` de 9,26 GB que se carga íntegramente en VRAM (7,978 GiB), sin necesidad de descargar expertos a CPU ni de mantener tablas auxiliares de conocimiento en RAM. El autor declara integridad criptográfica Ed25519 del checkpoint y un runner propio (`invram-run v0.2.4`, marcado como patente pendiente) que implementa decodificación especulativa MTP nativa (hasta 5,00 tokens por paso en JSON y 4,18 en código) y CUDAGraphs dispersos.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos, ni sobre si hubo RLHF o DPO. Tampoco se detalla el proceso de cuantización más allá de la etiqueta "2-bit" y el nombre comercial Gauss8D. La model card menciona una variante hermana (`Gauss8D-12GB-1M`) con tabla Engram en CPU opcional que mejora la calidad a cambio de más VRAM (10,76 GiB) y 32+ GB de RAM.

## Capacidades

- Generación de texto y razonamiento en el dominio de agentes de código.
- Soporte de tool calling y salida JSON estructurada (10/10 en tareas JSON de AgentSmoke-50).
- Soporte de agentes multi-turno y multi-step reasoning (9/10 en multi-turn y grounding en AgentSmoke-50).
- Contexto largo: prefill de 8K tokens a 1.298,6 tok/s con recuperación exacta de aguja (needle recall) según el autor; el ID sugiere contexto de 1M.
- Decodificación especulativa MTP nativa integrada en el runner.
- Compatibilidad con APIs OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`) vía `invram-run serve`.
- Capacidad multilingüe: no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Agentes de código locales en GPU de consumo: el modelo cabe en 7,98 GiB de VRAM y expone API compatible con Anthropic, por lo que puede conectarse directamente a Claude Code, Aider, Cline/Roo o Cursor en una RTX 3060 de 12 GB sin depender de la nube.
- Asistente de edición de código en un solo equipo: con 96,2 tok/s de decode en código y 4,18 tokens por paso especulativo, es viable para tareas interactivas de autocompletado y refactorización en un portátil o torre con GPU de 12 GB.
- Generación estructurada JSON y tool calling: el 10/10 en tareas JSON de AgentSmoke-50 y el 108,4 tok/s en decode JSON lo hacen adecuado para pipelines que necesitan salida estructurada (extracción de entidades, function calling en orquestadores).
- Procesado de documentos largos con contexto extendido: el prefill de 8K a 1.298,6 tok/s y la recuperación exacta de aguja permiten resumir o consultar documentos extensos en local sin salir de la GPU.
- Entornos air-gapped o con requisitos de privacidad: al ser un único fichero `.g8d` firmado con Ed25519 y ejecutarse 100 % en VRAM sin llamadas externas, encaja en escenarios con datos sensibles que no pueden salir de la máquina.
- Prototipado de agentes multi-turno: el 9/10 en multi-turn y 100 % de tasa libre de bucles en AgentSmoke-50 (50/50) lo hacen útil para validar flujos de agente antes de migrar a modelos mayores.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir el impacto de 2 bits frente a BF16 (perplejidad 12,11 vs 8,72) en tareas de agente y contexto largo.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 3060 de 12 GB con `invram-run v0.2.3+`/`v0.2.4` y flags por defecto:

| Metrica | Resultado | Notas |
|---|---|---|
| Tamano en disco | 9,259 GB | Fichero `.g8d` único (SHA-256 `d8562a92…`) |
| Huella de pesos en VRAM | 7,978 GiB | 100 % en VRAM, 0,0 GiB de offload MoE a CPU |
| Decode JSON (MTP nativo) | 108,4 tok/s | 5,00 tok/step, 68,9 % de aceptación |
| Decode Codigo (MTP nativo) | 96,2 tok/s | 4,18 tok/step, 59,0 % de aceptación |
| Prefill 8K (12.755 tok) | 1.298,6 tok/s | 9,82 s TTFT, needle recall exacto |
| Perplejidad WT2-8K / Top-1 agreement | 12,1138 / 72,77 % | Techo BF16: 8,7197 (~70 GB en 16 bits) |
| AgentSmoke-50 tasa libre de bucles | 50/50 (100,0 %) | 0 bucles infinitos en 50 prompts |
| AgentSmoke-50 tareas no-diff | 38/40 (95,0 %) | 10/10 JSON, 10/10 Stop, 9/10 Grounding, 9/10 Multi-Turn |
| AgentSmoke-50 estricto (MTP=0 / MTP=1) | 40/50 (80,0 %) / 38/50 (76,0 %) | Diffs unificados multi-hunk son la principal brecha |
| TriviaQA-100 (sin Engram) | 20/100 (20,0 %) | 37,8 s de tiempo total |

## Requisitos de hardware

- VRAM para inferencia: 7,978 GiB de pesos en GPU, más KV cache y headroom para contexto. El autor recomienda 12 GB (RTX 3060, 4070, 5070) para dejar ~4 GiB libres a pantalla, contexto largo y MTP.
- GPU de 8 GB dedicadas o headless: el autor indica que los pesos caben (7,978 GiB) pero recomienda 10–12 GB o más si la GPU comparte VRAM con el compositor de escritorio.
- GPU recomendadas: RTX 3060 12 GB (medido), RTX 4070, RTX 5070. No hay datos para A100, H100 ni RTX 4090 en esta edición.
- Despliegue: exclusivamente mediante `invram-run` (versión 0.2.4 o superior), que expone API OpenAI y Anthropic en local. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.g8d`.
- Latencia y throughput: 108,4 tok/s en JSON, 96,2 tok/s en código y 1.298,6 tok/s de prefill en RTX 3060 12 GB con MTP activado. El TTFT para 12.755 tokens es de 9,82 s.
- RAM de CPU: 0 MB de overhead declarado en esta edición (sin tabla Engram).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM de pesos | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-8GB-v1.2 (este) | 35B MoE (~3B activos) | 1M (según ID); 8K medido | 7,978 GiB | 108,4 tok/s JSON; 80 % AgentSmoke-50 estricto; 20 % TriviaQA sin Engram | qwen4-apache2-invram-binary | Hugging Face, runner `invram-run` |
| Qwen4-35B-A3B-Gauss8D-12GB-1M (v1.1.5) | 35B MoE (~3B activos) | 1M (según ID) | 10,76 GiB | 70–85 tok/s; 50/50 AgentSmoke-50; 58,1 % GPQA-Diamond; 57–59 % TriviaQA | qwen4-apache2-invram-binary | Hugging Face, runner `invram-run` |
| Qwen4-35B-A3B en BF16 (referencia) | 35B MoE (~3B activos) | no disponible | ~70 GB (16 bits) | Perplejidad WT2-8K 8,7197 (techo de referencia) | licencia del modelo base | Requiere GPU de 80 GB o multi-GPU |
| DeepSeek-V4.1-Flash-1214-MaxCrush-96GB | 748B MoE | 1M | 90,7–94,0 GiB | 84–99 tok/s en RTX PRO 6000 | no disponible | Hugging Face, 1× RTX PRO 6000 |

## Limitaciones y advertencias

- Degradación de calidad por cuantización a 2 bits: perplejidad WT2-8K de 12,1138 frente a 8,7197 en BF16, y Top-1 agreement del 72,77 %. En TriviaQA sin tabla Engram externa solo alcanza el 20/100.
- Diffs unificados multi-hunk: la model card reconoce que es la principal brecha frente a la edición de 12 GB (50/50 vs 40/50 estricto), por lo que no es adecuado para tareas de edición de código con parches complejos.
- Dependencia de un runner propietario: el formato `.g8d` y `invram-run` (patente pendiente) son exclusivos del proveedor; no hay interoperabilidad con llama.cpp, vLLM, TGI ni Ollama, lo que limita la portabilidad y el lock-in.
- Licencia restrictiva: `qwen4-apache2-invram-binary` con enlace a invram.ai; no se detallan los términos exactos de uso comercial, por lo que conviene revisar el enlace antes de producción.
- Idiomas no disponibles: la model card no declara cobertura multilingüe; no se puede asumir rendimiento en castellano u otros idiomas.
- Riesgo de alucinación: con perplejidad elevada y sin tabla de conocimiento externa, el modelo puede inventar hechos en tareas factuales (20 % en TriviaQA).
- Discrepancia de nomenclatura: el ID consultado (`Gauss8D-8GB-1M`) no coincide con el nombre descrito en la model card (`8GB-v1.2`), lo que puede confundir la trazabilidad de versiones.
- Requisitos de hardware reales: aunque los pesos caben en 8 GB, el autor recomienda 12 GB para contexto largo y MTP; en GPUs de 8 GB con compositor de escritorio puede haber problemas de KV cache.
- Sin datos de sesgos conocidos, evaluación de seguridad ni benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-8GB-1M
- Edición hermana 12 GB: https://huggingface.co/InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M
- Edición DeepSeek 96 GB: https://huggingface.co/InVRAM-Labs/DeepSeek-V4.1-Flash-1214-MaxCrush-96GB
- Web del proveedor: https://invram.ai
- Runner en PyPI: https://pypi.org/project/invram-run/
- Benchmark AgentSmoke-50: https://github.com/invram-labs/agent-smoke-50
- Contacto enterprise: enterprise@invram.ai
- Modelo base: Qwen/Qwen4-35B-A3B (no se proporcionó URL directa en la información disponible)
