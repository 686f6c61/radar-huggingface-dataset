# ITLL/LFM3-1.7B-RD-Coder-SLERP

## Resumen

ITLL/LFM3-1.7B-RD-Coder-SLERP es un modelo de lenguaje de aproximadamente 1.958 millones de parámetros (1,96 mil millones) obtenido mediante la fusión de dos modelos derivados de la familia Liquid Foundation Model 3 (LFM3) de Liquid AI. Lo desarrolla el usuario ITLL y se distribuye bajo licencia Apache 2.0. El modelo combina, mediante el método SLERP de mergekit, una variante con "recurrent-depth" y computación adaptativa (cybertruck32489/LFM3-1.7B-RD-v2) con un destilado orientado a código y razonamiento al estilo Claude (Schnuckade/LFM-3-Coder-Claude-Distill).

El objetivo declarado por los tags de la model card es ofrecer un modelo compacto (1,7B) especializado en generación de código y razonamiento, con soporte para tool calling y trazas de razonamiento destiladas de modelos de la familia Claude (Opus, Sonnet, Fable). Al tratarse de un merge de pesos y no de un entrenamiento desde cero, no hay información pública sobre el proceso de entrenamiento subyacente de los modelos base ni sobre los datos exactos usados en cada uno.

Su relevancia práctica radica en el tamaño reducido: con menos de 2 mil millones de parámetros puede ejecutarse en GPU de consumo y en entornos con recursos limitados, lo que lo hace atractivo para prototipado local de asistentes de código y pipelines de razonamiento. Sin embargo, la información técnica publicada es escasa y no se han divulgado benchmarks ni especificaciones de contexto, por lo que su evaluación debe hacerse empíricamente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LFM3 (Liquid AI) con variante recurrent-depth / adaptive-computation; etiqueta `lfm3_rd` y `custom_code` |
| Parametros totales | 1.958.450.760 (≈1,96 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors en bfloat16 es cuantizable a GGUF/AWQ/GPTQ con herramientas estándar, pero no se documenta |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, según la configuración de mergekit) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión SLERP (interpolación esférica de pesos) con `t: 0.5` entre cybertruck32489/LFM3-1.7B-RD-v2 (modelo base de la fusión) y Schnuckade/LFM-3-Coder-Claude-Distill. La arquitectura de partida es LFM3 de Liquid AI, etiquetada como `lfm3_rd`, lo que sugiere una variante con profundidad recurrente y computación adaptativa, aunque la model card no detalla el mecanismo concreto. El resultado se guarda en bfloat16.

No hay información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO en los modelos base. La model card lista numerosos datasets de referencia (entre ellos openai/gsm8k, nvidia/OpenMathReasoning, nvidia/OpenCodeReasoning, interstellarninja/hermes_reasoning_tool_use y varios conjuntos de trazas de razonamiento de Claude), pero estos corresponden a los modelos base y no se especifica su peso relativo ni el proceso de destilación. Al ser un merge, no hay innovaciones técnicas propias más allá de la combinación de pesos.

## Capacidades

- Generación de texto y razonamiento multi-paso, con trazas de razonamiento destiladas de modelos tipo Claude según los tags.
- Generación de código, incluyendo trazas de cursor y datos de OpenCodeReasoning.
- Razonamiento matemático (referencias a GSM8K y OpenMathReasoning en los datasets base).
- Soporte de tool calling / function calling (tag y dataset hermes_reasoning_tool_use).
- Capacidad de "thinking mode" mediante etiquetas think, según los tags de razonamiento.
- Capacidades multilingües: no documentadas explícitamente.
- Visión y audio: no soportados según la información disponible.

## Casos de uso

- Asistente de código en local: con 1,96 B de parámetros cabe en GPU de consumo y puede usarse para autocompletado y generación de funciones en editores, aprovechando su especialización en código.
- Razonamiento paso a paso en entornos con recursos limitados: útil para prototipos de agentes que necesitan trazas de razonamiento sin depender de APIs externas.
- Tool calling en pipelines de automatización: puede integrarse como planificador de llamadas a funciones en flujos de trabajo ligeros.
- Educación y experimentación: modelo pequeño para estudiar merges SLERP y comportamiento de modelos destilados de razonamiento.
- Generación de tests y documentación técnica: tareas de código acotadas donde el contexto requerido es moderado.
- Evaluación comparativa de merges: útil como referencia para medir el efecto de fusionar un modelo de razonamiento con uno de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, aproximadamente 4 GB de pesos (1,96 B × 2 bytes) más overhead de activaciones y KV cache; en cuantización de 4 bits, alrededor de 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3060/4060, RTX 4090, A100, H100); para cuantización 4-bit bastan GPU de 4-6 GB.
- Cabe en GPU de consumo: sí, en la mayoría de modelos recientes con 8 GB o más.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), llama.cpp/Ollama tras conversión a GGUF, vLLM si se añade soporte para la arquitectura `lfm3_rd`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ITLL/LFM3-1.7B-RD-Coder-SLERP | ≈1,96 B | No disponible | Apache 2.0 | Merge SLERP de LFM3 con destilado de código/razonamiento |
| cybertruck32489/LFM3-1.7B-RD-v2 | ≈1,7 B | No disponible | No disponible | Modelo base de la fusión, variante recurrent-depth |
| Schnuckade/LFM-3-Coder-Claude-Distill | ≈1,7 B | No disponible | No disponible | Modelo base, destilado de código al estilo Claude |
| Qwen2.5-Coder-1.5B | 1,5 B | 32K (típico) | Apache 2.0 | Alternativa consolidada para código en tamaño similar |

La comparación con alternativas consolidadas es limitada porque no hay benchmarks publicados para este merge; los datos de los modelos base no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No hay benchmarks ni evaluación publicada: el rendimiento real es desconocido y debe validarse empíricamente.
- Al ser un merge SLERP de dos modelos, puede heredar sesgos y errores de ambos; no se documentan sesgos conocidos.
- Riesgo de alucinación inherente a modelos pequeños de razonamiento destilado; las trazas de razonamiento pueden ser plausibles pero incorrectas.
- Longitud de contexto no documentada: no se debe asumir una ventana amplia en producción.
- Idiomas no declarados: el soporte multilingüe no está garantizado.
- La arquitectura `lfm3_rd` con `custom_code` puede requerir versiones específicas de transformers y no estar soportada por todas las herramientas de inferencia.
- Aunque la licencia es Apache 2.0, los modelos base y los datasets de destilación pueden tener condiciones propias que conviene revisar antes de uso comercial.
- El modelo tiene muy pocas descargas y likes, lo que indica escasa validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/LFM3-1.7B-RD-Coder-SLERP
- Modelo base 1: https://huggingface.co/cybertruck32489/LFM3-1.7B-RD-v2
- Modelo base 2: https://huggingface.co/Schnuckade/LFM-3-Coder-Claude-Distill
- mergekit: https://github.com/cg123/mergekit
- SLERP (Wikipedia): https://en.wikipedia.org/wiki/Slerp
