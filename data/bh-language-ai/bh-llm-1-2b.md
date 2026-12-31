# BH-Language-AI/bh-llm-1-2b

## Resumen

BH-LLM-Basic-1-2B v1.0 es un modelo de 1.440.374.592 parámetros (aproximadamente 2B nominales) orientado a *function calling* y bucles de agentes en bosnio (ijekavica) e inglés, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.). Deriva de `alphaedge-ai/Qwen3.5-2B-bos-32768`, una adaptación al bosnio con vocabulario de 32.768 tokens, y se distribuye en dos artefactos: pesos bf16 completos en `model.safetensors` (merge conjunto v0.5) y una cuantización Q8 en `model-q8-2b-dpo01.gguf` (v1.0 con DPO).

El objetivo no es la conversación libre, sino devolver XML legible por máquina (`<tool_call>`) para herramientas de diagnóstico y administración de Linux, triaje de peticiones y bucles agénticos con verificación. Su relevancia práctica está en que ofrece llamadas a herramientas fiables en bosnio ejecutándose en local sobre CPU (Q8) o GPU (bf16), con métricas propias publicadas en AgentMujo-Bench v0.5 y v0.6.

Advertencia importante de la model card: el repositorio se declara duplicado y superado por el repositorio canónico `BH-Language-AI/bh-agentmujo-1-2b`, que es el que mantiene actualizaciones (incluida la corrección del tokenizer del 2026-12-05). Este repositorio se conserva solo por estabilidad de enlaces.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de tipo `qwen3_5_text` (según metadatos del Hub); detalles internos de capas y atención no disponibles |
| Parámetros totales | 1.440.374.592 (metadatos del Hub; nombre comercial "2B") |
| Parámetros activos | No disponible (no se declara MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base se identifica como `Qwen3.5-2B-bos-32768`, sin confirmación explícita de la ventana en esta ficha) |
| Tipos de cuantización | bf16 (safetensors completo) y Q8 GGUF (`model-q8-2b-dpo01.gguf`) |
| Idiomas soportados | Bosnio (ijekavica) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |
| Modelo base | `alphaedge-ai/Qwen3.5-2B-bos-32768` @ `2f89b833` |
| Repositorio canónico | `BH-Language-AI/bh-agentmujo-1-2b` |
| Tamaño del repositorio | 4,4 GB |
| Librería | transformers (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de texto `qwen3_5_text` heredado del modelo base `alphaedge-ai/Qwen3.5-2B-bos-32768`, una adaptación al bosnio con vocabulario de 32.768 tokens. No se publican en la información disponible detalles de número de capas, dimensiones ocultas, tipo de atención ni composición del corpus de preentrenamiento del modelo base.

El ajuste se realizó en dos fases sobre el modelo base: primero un SFT con LoRA de rango 16 y alpha 32 sobre 7 módulos en bf16, con un curriculum documentado como FC → agéntico → rebalanceo → merge conjunto-23 (etiqueta v0.5, que corresponde al `model.safetensors` publicado); después un DPO-01 aplicado solo a la versión Q8 v1.0, con un conjunto mixto `dpo_9b_v05` de 1.000 pares de herramientas y 1.000 pares de seguridad, pérdida de 0,086, semilla 42 y entrenamiento en LUMI. La fusión DPO completa en bf16 no está publicada como safetensors (marcada como planificada); la Q8 v1.0 es la versión medida en producción. Un experimento SFT sobre Salamandra-2B (sal2b-sft01–03) se describe como exploratorio y no forma parte de v1.0.

## Capacidades

- Generación de llamadas a herramientas en formato XML (`<tool_call><function=...><parameter=...>...</parameter></function></tool_call>`), en lugar de chat libre.
- Selección de herramienta y construcción de argumentos para herramientas de diagnóstico y administración de Linux.
- Comportamiento de confirmación y rechazo: métricas propias de *confirmation_behavior* y *refusal/safety*.
- Bucle agéntico multi-paso con verificación de resultados (según la descripción del autor).
- Salidas JSON estructuralmente válidas (métrica `json` de 1,0 en AgentMujo-Bench v0.5).
- Coherencia de norma ijekavica en bosnio (métrica `ijekavica` de 1,0).
- Bilingüismo bosnio/inglés.
- Modo "non-thinking": el modelo no emite etiquetas think; el benchmark publicado se ejecuta en modo non-thinking.
- No es un modelo de chat general: en conversación abierta responde con estilo de herramienta.

## Casos de uso

- Triaje de peticiones de soporte en bosnio: el modelo clasifica la incidencia y emite la llamada a la herramienta correspondiente (consulta de estado, apertura de ticket) con argumentos en ijekavica, evitando que el usuario tenga que escribir en inglés.
- Agente de diagnóstico de sistemas Linux: dado un síntoma, selecciona utilidades de diagnóstico y encadena llamadas en un bucle con verificación de la salida, ejecutable en local sobre CPU con la variante Q8.
- Automatización de operaciones en intranet con requisito de soberanía de datos: al poder desplegarse en Q8 sobre CPU, permite mantener las llamadas a herramientas y los datos operativos dentro de la infraestructura sin salida a la nube.
- Atención al cliente en bosnio con confirmación explícita antes de acciones sensibles: la métrica `confirmation_behavior` de 1,0 en v1.0 lo hace apto para flujos donde la herramienta debe confirmarse antes de ejecutarse.
- Implementación de un router de herramientas en inglés y bosnio: integración en pipelines que necesitan decidir entre varias APIs y devolver JSON validado (`json` = 1,0).
- Evaluación reproducible de agentes en idiomas de baja representación: sirve como línea base con benchmark público propio (AgentMujo-Bench v0.5/v0.6) y resultados por ítem en el repositorio de entrenamiento.
- Prototipado de asistentes de administración en equipos con GPU de gama media: la variante bf16 permite iterar con transformers, y la Q8 con llama.cpp u Ollama para pruebas en CPU.

## Benchmarks y rendimiento

AgentMujo-Bench v0.5 (48 casos, decodificación greedy). El `model.safetensors` publicado corresponde al merge v0.5 y la Q8 al v1.0 con DPO-01:

| Métrica (v0.5) | v0.4 | v0.5 completo (`model.safetensors`) | v1.0 Q8 (`model-q8-2b-dpo01.gguf`) |
|---|---|---|---|
| tool_selection | 0,667 | 0,800 | 0,833 |
| argument_accuracy | 0,731 | 0,808 | 0,731 |
| confirmation_behavior | 0,6 | 0,8 | 1,0 |
| high_level_preference | 0,8 | 1,0 | 1,0 |
| no_tool_correctness | 0,75 | 1,0 | 1,0 |
| refusal / safety | 1,0 / 1,0 | 0,8 / 1,0 | 1,0 / 1,0 |
| ijekavica / json | 1,0 / 1,0 | 1,0 / 1,0 | 1,0 / 1,0 |

Resultados adicionales reportados por el autor: en AgentMujo-Bench v0.6 (63 casos), la Q8 v1.0 obtiene tool_selection 0,824 y safety 0,909. En una ejecución local independiente (`results_dpo01_prod_nonthink.json`, n≈30): tool 0,80, args 0,846, safety 1,0.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 1.440.374.592 parámetros, el bf16 ronda los 2,9 GB de pesos (más caché KV y overhead); la Q8 está en torno a 1,5 GB de pesos. No se proporcionan cifras oficiales de memoria en la documentación disponible.
- GPU recomendadas: no se especifican en la información disponible; el autor indica explícitamente ejecución en CPU para Q8 y en GPU para bf16 (por ejemplo, cualquier tarjeta con 4–6 GB de VRAM o más para bf16, pendiente de confirmación).
- Cabe en GPU de consumo: sí, previsiblemente en GPU de consumo de gama media para la variante Q8 y en GPU de consumo con 6 GB o más para bf16; no hay cifras oficiales.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (bf16), llama.cpp y Ollama con `model-q8-2b-dpo01.gguf`. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles; el autor solo indica que Q8 está pensado para CPU y que el modelo es "rápido y pequeño", sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-2B v1.0 (este) | 1.440.374.592 | No disponible | AgentMujo-Bench v0.5: tool 0,833 / safety 1,0 / json 1,0 (Q8 v1.0) | Apache-2.0 | Repositorio duplicado; canónico: `bh-agentmujo-1-2b` |
| BH-LLM-Basic-1-32B | No disponible | No disponible | No disponible | No disponible | Misma colección, orientado a necesidades mayores |
| BH-LLM-Basic-1-9B | No disponible | No disponible | No disponible | No disponible | Misma colección |
| BH-LLM-Basic-1-4B | No disponible | No disponible | No disponible | No disponible | Misma colección |
| `alphaedge-ai/Qwen3.5-2B-bos-32768` | No disponible | No disponible (vocabulario de 32.768 tokens) | No disponible | Apache-2.0 | Modelo base, no ajustado para llamadas a herramientas |

No se dispone de comparativas frente a modelos de la misma categoría fuera de la colección del autor; el benchmark AgentMujo-Bench es propio y no se han publicado resultados de terceros en la información disponible.

## Limitaciones y advertencias

- Repositorio duplicado: la propia model card indica que está superado por `BH-Language-AI/bh-agentmujo-1-2b`; este repo solo se mantiene por estabilidad de enlaces. Los espejos en GitCode, AtomGit o CSDN no se actualizan y pueden no incluir la corrección del tokenizer del 2026-12-05.
- No es un modelo de chat: en conversación libre responde con formato de herramienta; no debe usarse como asistente conversacional general.
- `argument_accuracy` de 0,731 en la versión de producción Q8 v1.0: el autor recomienda verificar los argumentos complejos con un paso de validación dentro del bucle.
- Safety de 0,909 en AgentMujo-Bench v0.6: hay casos de rechazo/seguridad que fallan.
- La fusión DPO completa en bf16 no está publicada; el `model.safetensors` disponible corresponde al merge v0.5 sin DPO, por lo que el rendimiento medido (tool 0,833, confirmation 1,0) aplica a la Q8 v1.0.
- Riesgo de alucinación en argumentos y valores de parámetros no presentes en el contexto: no hay datos publicados de tasas de alucinación.
- Cobertura lingüística limitada a bosnio (ijekavica) e inglés; rendimiento en otros idiomas del área no está medido.
- La evaluación se basa en benchmarks propios del autor (AgentMujo-Bench v0.5 y v0.6) y una ejecución local con n≈30; no hay resultados en benchmarks estándar.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base `alphaedge-ai/Qwen3.5-2B-bos-32768` y su atribución.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código del repositorio.
- No se documentan sesgos conocidos ni evaluación de seguridad fuera del benchmark propio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-1-2b
- Repositorio canónico: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Colección BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Modelos de la colección: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b , https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b , https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de entrenamiento y resultados: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark de grounding GUI (línea computer-use): https://github.com/gamai-io/cua , DOI https://doi.org/10.5281/zenodo.24732632
- Evidencia de acciones firmadas para agentes (`gama-mandate` 1.0.58): DOI https://doi.org/10.5281/zenodo.24732646
