# NamNH123/olmicrov2-1.4B

## Resumen

olmicrov2-1.4B es un checkpoint post-entrenado de parámetros completos derivado de `allenai/olmicro-1.4b-base`, un modelo de 1.422 millones de parámetros con arquitectura híbrida GatedDeltaNet más atención NoPE. Lo desarrolla el usuario NamNH123 y se distribuye bajo licencia Apache 2.0. El modelo está orientado a tres dominios concretos: generación de código, razonamiento matemático y uso de herramientas en entornos agénticos.

La relevancia principal del modelo reside en su pipeline de post-entrenamiento: SFT multi-etapa, fusión de checkpoints y RLVR verificable multi-dominio mediante Dr.GRPO. El resultado más llamativo es la mejora en el macro agéntico de BFCL v4, que pasa del 12,22 % en el modelo base al 46,15 %, con un salto de 54,65 puntos en BFCL Non-Live. En cambio, el rendimiento en código empeora ligeramente (de 28,98 % a 27,52 % en el macro de coding).

El modelo incluye plantilla de chat ChatML con etiquetas think y tool_call embebidas en el tokenizer, junto con el código de modelado necesario para cargarlo con Transformers usando `trust_remote_code=True`. Su tamaño reducido (2,8 GB en BF16) lo hace viable en GPUs de consumo, aunque la información publicada sobre benchmarks y arquitectura es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida GatedDeltaNet + atención NoPE |
| Parámetros totales | 1.422.110.720 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura combina capas GatedDeltaNet con atención NoPE (sin codificación posicional explícita), un diseño híbrido que busca eficiencia en secuencias largas frente a transformers densos convencionales. El modelo base es `allenai/olmicro-1.4b-base`, del que hereda la estructura; el checkpoint publicado incluye el código de modelado propio, por lo que requiere `trust_remote_code=True` para su carga.

El post-entrenamiento se estructura en tres fases: SFT multi-etapa, fusión de checkpoints y RLVR (reinforcement learning con recompensas verificables) multi-dominio mediante Dr.GRPO, aplicado a coding, matemáticas y agentic tool calling. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles sobre el proceso de RLHF/DPO más allá de la mención al RLVR.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable mediante la plantilla de chat.
- Generación de código, con resultados medidos en HumanEval+, MBPP+ y LiveCodeBench.
- Razonamiento matemático, evaluado en GSM8K, MATH-500 y AIME.
- Tool calling y function calling, con soporte de etiquetas tool_call en el tokenizer.
- Razonamiento agéntico multi-turno, evaluado en BFCL v4 (Non-Live, Live y Multi-Turn).
- Plantilla ChatML embebida con soporte de etiquetas think y tool_call.
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Asistentes de tool calling en producción: el salto de 20,00 % a 74,65 % en BFCL Non-Live indica que el modelo es adecuado para invocar funciones y APIs estructuradas en pipelines de automatización, donde la selección correcta de herramientas es crítica.
- Agentes conversacionales multi-turno: con un 54,96 % en BFCL Live y un 8,83 % en Multi-Turn, puede emplearse en flujos agénticos de varios pasos, aunque el rendimiento multi-turno sigue siendo bajo y requiere supervisión.
- Generación de código asistida en IDE: con 41,85 % en MBPP+ y 29,27 % en HumanEval+, es viable para autocompletado y generación de funciones en entornos de desarrollo, siempre con revisión humana.
- Razonamiento matemático en entornos educativos: 68,76 % en GSM8K lo hace útil para resolver problemas aritméticos de nivel escolar y explicar el razonamiento paso a paso con el modo thinking.
- Prototipado rápido en GPU de consumo: sus 1.422 millones de parámetros en BF16 (2,8 GB) permiten desplegarlo en tarjetas consumer para experimentación e investigación sin infraestructura dedicada.
- Investigación en RLVR: el checkpoint sirve como referencia para estudiar el efecto del RLVR verificable multi-dominio sobre un modelo base pequeño, comparando las métricas publicadas antes y después del post-entrenamiento.
- Automatización de tareas con APIs externas: la mejora en BFCL Live (de 16,67 % a 54,96 %) sugiere su uso en orquestación de llamadas a servicios web dentro de agentes ligeros.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el modelo base con olmicrov2-1.4B:

| Benchmark | olmicro-1.4b-base | olmicrov2-1.4B | Delta |
|---|---:|---:|---:|
| Overall Macro | 25,63 % | 36,66 % | +11,03 |
| Coding Macro | 28,98 % | 27,52 % | -1,46 |
| HumanEval+ (164) | 32,32 % | 29,27 % | -3,05 |
| MBPP+ (399) | 46,62 % | 41,85 % | -4,77 |
| LiveCodeBench test6 (175) | 8,00 % | 11,43 % | +3,43 |
| Math Macro | 35,69 % | 36,32 % | +0,63 |
| GSM8K (1.319) | 66,26 % | 68,76 % | +2,50 |
| MATH-500 (500) | 40,80 % | 40,20 % | -0,60 |
| AIME 24+25 (60) | 0,00 % | 0,00 % | +0,00 |
| Agentic Macro (BFCL v4) | 12,22 % | 46,15 % | +33,93 |
| BFCL Non-Live (1.240) | 20,00 % | 74,65 % | +54,65 |
| BFCL Live (2.251) | 16,67 % | 54,96 % | +38,29 |
| BFCL Multi-Turn (600) | 0,00 % | 8,83 % | +8,83 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 2,8 GB para los pesos, más overhead de activaciones y contexto; en la práctica, entre 4 y 6 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,5 GB de pesos; en 4 bits, en torno a 0,8-1 GB. Los tipos de cuantización concretos no están documentados en la información disponible.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; también cabe en A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, con holgura en tarjetas de 8 GB o superiores.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la vía documentada. Al incluir código de modelado propio, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olmicrov2-1.4B | 1,42 B | no disponible | Razonamiento, código, tool calling | Apache 2.0 | Hugging Face |
| allenai/olmicro-1.4b-base | 1,4 B | no disponible | Modelo base | no disponible en la información | Hugging Face |
| Alternativas de ~1-2 B orientadas a agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa con modelos externos de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El rendimiento en código empeora respecto al modelo base: HumanEval+ cae 3,05 puntos y MBPP+ 4,77 puntos, lo que sugiere un posible olvido catastrófico parcial en coding tras el RLVR.
- AIME 24+25 se mantiene en 0,00 %, lo que indica ausencia de capacidad para matemáticas competitivas de alto nivel.
- BFCL Multi-Turn alcanza solo el 8,83 %, un valor bajo para despliegues agénticos que requieran conversaciones largas con múltiples llamadas a herramientas.
- El modelo tiene 1,42 B de parámetros, por lo que su techo de razonamiento y conocimiento factual es limitado en comparación con modelos de mayor tamaño.
- Riesgo de alucinación inherente a modelos pequeños; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe equilibrado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código de modelado antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `allenai/olmicro-1.4b-base` debe verificarse por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NamNH123/olmicrov2-1.4B
- Modelo base: https://huggingface.co/allenai/olmicro-1.4b-base
- Paper o blog del autor: no disponible
- Repositorio de código: no disponible
- Demos: no disponible
