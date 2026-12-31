# BH-Language-AI/bh-llm-basic-1-2b

## Resumen

BH-LLM-Basic-1-2B es un modelo de 1.440.374.592 parámetros (~1,44B) desarrollado por BH-Language-AI, derivado de `alphaedge-ai/Qwen3.5-2B-bos-32768`, una adaptación al bosnio con vocabulario de 32.768 tokens. No es un modelo conversacional general: está entrenado específicamente para *function calling* y bucles de agente en bosnio (ijekavica) e inglés, devolviendo XML legible por máquina con etiquetas `tool_call` en lugar de texto libre.

El modelo está pensado para triaje de peticiones, diagnóstico de servicios y agentes multi-paso con verificación, ejecutándose en CPU (cuantización Q8) o GPU (bf16). Se publica en dos artefactos: pesos completos bf16 (`model.safetensors`, merge joint-23 v0.5) y una cuantización Q8 (`model-q8-2b-dpo01.gguf`, v1.0 tras DPO). El repositorio está marcado como duplicado y superado por el repositorio canónico `BH-Language-AI/bh-agentmujo-1-2b`, que se mantiene solo por estabilidad de enlaces.

Su relevancia actual reside en ser una de las pocas alternativas abiertas especializadas en bosnio con soporte explícito de agentes y tool calling, con licencia Apache-2.0 y métricas publicadas sobre un benchmark propio (AgentMujo-Bench), lo que permite evaluar su fiabilidad en selección de herramientas y comportamiento de seguridad antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `qwen3_5_text`, según tag del Hub) |
| Parametros totales | 1.440.374.592 (~1,44B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base, indicado en su nombre) |
| Tipos de cuantizacion | bf16 (safetensors) y Q8 (GGUF) |
| Idiomas soportados | Bosnio (ijekavica) e inglés (`bs`, `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `alphaedge-ai/Qwen3.5-2B-bos-32768` (commit `2f89b833`), una adaptación al bosnio de Qwen3.5-2B con vocabulario de 32.768 tokens; los pesos base no se vuelven a subir al repositorio. Sobre esa base se aplicó SFT con LoRA de rango 16 y alpha 32 sobre 7 módulos en bf16, en cuatro fases secuenciales: function calling, agentic, rebalanceo y merge joint-23 (que corresponde a la versión v0.5 publicada como safetensors).

La versión v1.0 en Q8 incorpora además una fase de DPO-01 sobre una mezcla `dpo_9b_v05` de 1.000 pares de herramientas y 1.000 pares de seguridad, con loss 0,086 y semilla 42 (entrenamiento en LUMI). La fusión DPO completa en bf16 no está publicada como safetensors; la Q8 v1.0 es la versión medida en producción. El modelo emplea etiquetas think en su formato de prompt, aunque su modo de operación recomendado es no-thinking.

## Capacidades

- Generación de llamadas a herramientas en XML con etiquetas `tool_call`, formato `<function=IME><parameter=P>...</parameter></function>`.
- Soporte de function calling orientado a herramientas de Linux y diagnóstico de servicios.
- Bucles de agente multi-paso con verificación de argumentos.
- Comportamiento de confirmación explícito antes de acciones sensibles (métrica `confirmation_behavior` = 1,0 en v1.0).
- Rechazo y seguridad ante peticiones peligrosas (`refusal` y `safety` = 1,0 en v1.0).
- Salida JSON válida de forma consistente (métrica `json` = 1,0).
- Capacidad de abstenerse de llamar a herramienta cuando no procede (`no_tool_correctness` = 1,0).
- Multilingüe limitado a bosnio (ijekavica) e inglés.
- No diseñado para conversación libre: en ese caso responde con estilo de herramienta, no de chat.
- Sin capacidades de visión ni audio declaradas.

## Casos de uso

- Triaje de peticiones de soporte en bosnio: el modelo clasifica la petición y emite una llamada XML a la herramienta adecuada (crear ticket, consultar estado, escalar), aprovechando su ventana de 32.768 tokens para incluir histórico reciente.
- Diagnóstico de servicios Linux: integrado en un agente que ejecuta comandos de inspección (`journalctl`, `systemctl`, `df`, `ss`) y el modelo selecciona la herramienta y construye los parámetros a partir de la descripción del incidente.
- Automatización de operaciones con confirmación: en acciones destructivas (reinicios, borrados, cambios de configuración), el modelo pide confirmación explícita gracias a su métrica `confirmation_behavior` = 1,0.
- Agente multi-paso con verificación: en pipelines donde el argumento de la herramienta es crítico, el bucle comprueba los parámetros antes de ejecutar, mitigando la precisión de argumentos de 0,731 en v1.0.
- Despliegue local en CPU para pymes bosnias: con la cuantización Q8 en GGUF y llama.cpp u Ollama, se puede ejecutar en un portátil o servidor sin GPU para automatizar tareas internas sin salida a la nube.
- Generación de JSON estructurado para integraciones: la métrica `json` = 1,0 lo hace adecuado para rellenar formularios o payloads de API a partir de texto libre en bosnio.
- Filtro de seguridad en asistentes internos: el comportamiento de rechazo (`refusal` = 1,0) permite usarlo como capa previa que descarta peticiones fuera de política antes de llegar al modelo principal.

## Benchmarks y rendimiento

Resultados publicados por el autor en AgentMujo-Bench v0.5 (48 casos, greedy) y v0.6 (63 casos):

| Metrica (v0.5) | v0.4 | v0.5 full (`model.safetensors`) | v1.0 Q8 (`model-q8-2b-dpo01.gguf`) |
|---|---|---|---|
| tool_selection | 0,667 | 0,800 | 0,833 |
| argument_accuracy | 0,731 | 0,808 | 0,731 |
| confirmation_behavior | 0,6 | 0,8 | 1,0 |
| high_level_preference | 0,8 | 1,0 | 1,0 |
| no_tool_correctness | 0,75 | 1,0 | 1,0 |
| refusal / safety | 1,0 / 1,0 | 0,8 / 1,0 | 1,0 / 1,0 |
| ijekavica / json | 1,0 / 1,0 | 1,0 / 1,0 | 1,0 / 1,0 |

En AgentMujo-Bench v0.6: `tool` = 0,824 y `safety` = 0,909. Una ejecución local independiente (`results_dpo01_prod_nonthink.json`, n≈30) reporta `tool` = 0,80, `args` = 0,846 y `safety` = 1,0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 3 GB solo para pesos (1,44B × 2 bytes), más overhead de KV cache; con contexto de 32.768 tokens el consumo crece de forma apreciable.
- VRAM estimada en Q8: aproximadamente 1,5–1,8 GB para pesos, apto para GPU de gama media o incluso CPU con llama.cpp.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para bf16 en contextos cortos; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. En CPU, la Q8 es la opción recomendada por el autor.
- Cabe en GPU de consumo: sí, en tarjetas con 4–6 GB o más en bf16 con contexto moderado, y en cualquier tarjeta con 2 GB o más usando Q8.
- Opciones de despliegue: `transformers` (safetensors con `trust_remote_code=True`), llama.cpp y Ollama (GGUF Q8), y servidores compatibles con la API de endpoints de Hugging Face (tag `endpoints_compatible`). vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-2B | 1,44B | 32.768 | Function calling y agentes en bosnio | Apache-2.0 | Hugging Face (repo duplicado, canónico `bh-agentmujo-1-2b`) |
| alphaedge-ai/Qwen3.5-2B-bos-32768 | ~2B | 32.768 | Base bosnio, uso general | Apache-2.0 | Hugging Face |
| BH-LLM-Basic-1-4B | ~4B (no confirmado) | no disponible | Misma familia, mayor tamaño | Apache-2.0 | Hugging Face |
| BH-LLM-Basic-1-9B | ~9B (no confirmado) | no disponible | Misma familia, mayor tamaño | Apache-2.0 | Hugging Face |
| BH-LLM-Basic-1-32B | ~32B (no confirmado) | no disponible | Misma familia, mayor tamaño | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a modelos de otros proveedores en la información proporcionada; las cifras de la tabla de benchmarks son internas al benchmark AgentMujo-Bench del autor.

## Limitaciones y advertencias

- Es un modelo de agente, no de chat: en conversación libre responde con formato de herramienta en lugar de texto conversacional, lo que lo hace inadecuado para asistentes generales.
- La precisión de argumentos en v1.0 Q8 es 0,731, inferior a la del safetensors v0.5 (0,808); el autor recomienda añadir un paso de verificación en el bucle para argumentos complejos.
- La fusión DPO completa en bf16 no está publicada; quien use `model.safetensors` obtiene la versión v0.5 sin DPO, no la v1.0 medida en producción.
- El repositorio está marcado como duplicado y superado por `BH-Language-AI/bh-agentmujo-1-2b`; las actualizaciones, incluida la corrección del tokenizer del 2026-12-05, pueden no reflejarse aquí. Los espejos en GitCode, CSDN y similares tampoco se actualizan.
- Cobertura lingüística limitada a bosnio (ijekavica) e inglés; no hay evaluación publicada en otros idiomas.
- Benchmark propio (AgentMujo-Bench) con tamaños de muestra pequeños (48, 63 y ~30 casos); las métricas deben interpretarse con cautela y no equivalen a evaluaciones independientes.
- Riesgo de alucinación en argumentos de herramienta no verificado por terceros; el autor no publica tasas de alucinación fuera del benchmark.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la procedencia de los datos de entrenamiento deben verificarse por el usuario final.
- El experimento con Salamandra-2B (sal2b-sft01–03) es exploratorio y no forma parte de v1.0.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Repositorio canónico: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Colección BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Miembros de la familia: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b · https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b · https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark CUA (ScreenSpot-Pro): https://github.com/gamai-io/cua · DOI: https://doi.org/10.5281/zenodo.24732632
- Evidencia de acciones firmadas: DOI: https://doi.org/10.5281/zenodo.24732646
