# ITLL/Liquid.Opus5.Thinking.1B

## Resumen

Liquid.Opus5.Thinking.1B es una cuantizacion Q8_0 en formato GGUF del modelo ITLL/LFM3-1.7B-RD-Coder-SLERP, publicado por el usuario ITLL en Hugging Face. El modelo base es a su vez un merge SLERP (mergekit, t=0.5) de cybertruck32489/LFM3-1.7B-RD-v2 y Schnuckade/LFM-3-Coder-Claude-Distill, por lo que hereda el linaje de LFM3 con arquitectura de profundidad recurrente (recurrent-depth, `lfm3_rd`).

Su rasgo diferencial es que el modo "thinking" esta siempre activo: la plantilla de chat embebida inyecta de forma permanente la instruccion de sistema de razonamiento y el prompt de generacion abre siempre la etiqueta think, de modo que cada respuesta razona internamente antes de la respuesta final. No existe modo sin razonamiento. El modelo tiene 1.958.450.760 parametros y una ventana de contexto declarada de 262.144 tokens.

Es relevante para desarrolladores que experimentan con arquitecturas recurrentes y modelos pequenos de razonamiento, pero su uso en produccion esta fuertemente condicionado por un requisito de runtime no estandar: el GGUF no carga en compilaciones stock de llama.cpp, Ollama o LM Studio sin soporte para la arquitectura `lfm3_rd`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (`lfm3_rd`, `Lfm3RDForCausalLM`): capas prelude, 5 motivos recurrentes de 4 bloques, proyecciones A/B factorizadas, pesos compartidos, controlador RD y capas coda; 5 bucles recurrentes |
| Parametros totales | 1.958.450.760 (1,7B nominales) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0 (tensores 2D+ en Q8_0; normas, sesgos, puertas y kernels conv en F32) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Liquid.Opus5.Thinking.1B-Q8_0.gguf`, 378 tensores) |

Datos adicionales de configuracion embebidos en los metadatos: hidden 2048, FFN 7680, 16 cabezas de atencion y 4 cabezas KV, head_dim 128, RoPE theta 1.000.000 en atencion completa con rotacion parcial 0.5 y theta 10.000 en atencion deslizante con ventana de 256, 5 bucles recurrentes (minimo 1, maximo 32), tamano de motivo 4, 5 motivos, 2 capas prelude y 2 capas coda. Tokens especiales: BOS 124894, EOS 124900, PAD 124893. El repositorio ocupa 2,3 GB.

## Arquitectura y entrenamiento

La arquitectura `lfm3_rd` es una variante de profundidad recurrente sobre LFM3: un bloque prelude de 2 capas, seguido de 5 motivos recurrentes de 4 bloques cada uno con proyecciones A/B factorizadas y pesos compartidos entre iteraciones, un controlador RD que gestiona el numero de bucles (configurado a 5, con rango 1-32) y un bloque coda de 2 capas. Combina atencion completa con RoPE theta 1.000.000 y rotacion parcial 0.5, junto con atencion deslizante de ventana 256 y theta 10.000.

El modelo base es un merge SLERP (mergekit, t=0.5) de dos modelos derivados de LFM3: cybertruck32489/LFM3-1.7B-RD-v2 y Schnuckade/LFM-3-Coder-Claude-Distill. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre si se aplicaron fases de RLHF o DPO. Los datasets de destilacion y entrenamiento de los modelos padre, segun la model card, incluyen colecciones de razonamiento derivadas de Claude y DeepSeek (entre ellas las series TeichAI, dalisoft, Roman1111111, Hastagaras y GhettoGhostUSN), openai/gsm8k, nvidia/OpenMathReasoning, nvidia/OpenCodeReasoning, interstellarninja/hermes_reasoning_tool_use y TeichAI/Fable-5-Cursor-Traces. La cuantizacion Q8_0 preserva exactamente nombres y formas de los 378 tensores del origen.

## Capacidades

- Generacion de texto con razonamiento interno obligatorio: cada respuesta pasa por un bloque de razonamiento (etiquetas think) antes de la respuesta final; no hay modo de desactivarlo.
- Razonamiento matematico y de codigo, segun los datasets de destilacion de los modelos padre (GSM8K, OpenMathReasoning, OpenCodeReasoning, trazas de Cursor).
- Uso de herramientas y function calling: los modelos padre se entrenaron con datos de hermes_reasoning_tool_use, por lo que se espera soporte de llamadas a herramientas, aunque no hay verificacion independiente publicada.
- Razonamiento multi-paso y flujos de agente: el diseno de bucles recurrentes y el modo thinking permanente favorecen tareas encadenadas.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales: etiquetas think permanentes, arquitectura de profundidad recurrente con numero de bucles configurable (1-32), atencion hibrida completa + deslizante.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas paso a paso en el bloque de razonamiento antes de emitir la respuesta, aprovechando los datos de GSM8K y OpenMathReasoning de sus modelos padre. Adecuado para entornos de investigacion donde se quiera un modelo de 2 GB con trazas de razonamiento visibles.
- Generacion y revision de codigo con explicacion: las trazas de Cursor y OpenCodeReasoning sugieren capacidad para explicar decisiones de codigo; util en pipelines de revision donde interese auditar el razonamiento previo a la respuesta.
- Prototipado de agentes con tool calling: integrable en flujos con function calling gracias a los datos de hermes_reasoning_tool_use, siempre que el runtime implemente `lfm3_rd`.
- Experimentacion con arquitecturas recurrentes: caso de uso claro para investigadores que quieran evaluar el efecto del numero de bucles recurrentes (1-32) en calidad y coste computacional con un modelo pequeno.
- Procesamiento de documentos largos: la ventana declarada de 262.144 tokens permite resumir o consultar documentos extensos, aunque la atencion deslizante de ventana 256 limita el alcance efectivo en parte de las capas.
- Despliegue en entornos con recursos limitados: al ocupar 2,3 GB en Q8_0, puede ejecutarse en portatiles o equipos con GPU modesta, siempre que se disponga de un runtime compatible con RD.
- Evaluacion comparativa de cuantizaciones: sirve como referencia Q8_0 de un modelo RD para medir degradacion frente a cuantizaciones menores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB para los pesos Q8_0, mas el overhead de contexto KV; con contexto completo de 262.144 tokens el consumo de KV crece de forma significativa (4 cabezas KV, head_dim 128).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para contexto moderado; para contexto muy largo se recomiendan A100, H100 o GPUs de 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070 o superiores, con contexto acotado.
- Opciones de despliegue: requiere un runtime que implemente la arquitectura `lfm3_rd`; las compilaciones stock de llama.cpp, Ollama y LM Studio no la soportan. No se dispone de informacion sobre soporte en vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liquid.Opus5.Thinking.1B | 1,96B | 262.144 | `lfm3_rd` (recurrent-depth) | Apache-2.0 | GGUF Q8_0, runtime RD requerido |
| ITLL/LFM3-1.7B-RD-Coder-SLERP | 1,7B nominales | No disponible | `lfm3_rd` | Apache-2.0 | Modelo base en pesos completos |
| cybertruck32489/LFM3-1.7B-RD-v2 | ~1,7B | No disponible | `lfm3_rd` | No disponible | Padre del merge |
| Schnuckade/LFM-3-Coder-Claude-Distill | ~1,7B | No disponible | LFM3 | No disponible | Padre del merge |

No hay datos de rendimiento publicados para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Requisito de runtime critico: el GGUF no carga en llama.cpp, Ollama ni LM Studio stock; sin un runtime con soporte `lfm3_rd` el modelo es inutilizable.
- Modo thinking permanente: no se puede desactivar el razonamiento, lo que incrementa el consumo de tokens y la latencia en todas las respuestas.
- Riesgo de alucinacion: al ser un modelo pequeno destilado de trazas de modelos mayores, la fidelidad del razonamiento puede degradarse en tareas fuera de distribucion.
- Idiomas: no se declara soporte multilingue; el comportamiento fuera del ingles es incierto.
- Licencia: Apache-2.0 permite uso comercial, pero los modelos padre no declaran licencia en la informacion disponible, lo que conviene verificar antes de produccion.
- Sesgos: no hay informacion sobre evaluaciones de sesgo o seguridad.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni benchmarks independientes.
- La cuantizacion Q8_0 preserva los tensores del origen, pero no se documenta la perdida de calidad frente a los pesos completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITLL/Liquid.Opus5.Thinking.1B
- Modelo base: https://huggingface.co/ITLL/LFM3-1.7B-RD-Coder-SLERP
- Padre del merge 1: https://huggingface.co/cybertruck32489/LFM3-1.7B-RD-v2
- Padre del merge 2: https://huggingface.co/Schnuckade/LFM-3-Coder-Claude-Distill
- Datasets citados en la model card:
  - https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
  - https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
  - https://huggingface.co/datasets/openai/gsm8k
  - https://huggingface.co/datasets/nvidia/OpenMathReasoning
  - https://huggingface.co/datasets/nvidia/OpenCodeReasoning
  - https://huggingface.co/datasets/interstellarninja/hermes_reasoning_tool_use
  - https://huggingface.co/datasets/TeichAI/Fable-5-Cursor-Traces
  - https://huggingface.co/datasets/TeichAI/Claude-Sonnet-4.6-Reasoning-1100x
  - https://huggingface.co/datasets/TeichAI/Claude-Opus-4.6-Reasoning-887x
  - https://huggingface.co/datasets/TeichAI/claude-sonnet-4.5-high-reasoning-250x
  - https://huggingface.co/datasets/Roman1111111/claude-sonnet-4.6-120000x
  - https://huggingface.co/datasets/Hastagaras/Claude-Sonnet-X-Opus-4.6-Reasoning-small-500
  - https://huggingface.co/datasets/dalisoft/claude-opus-4.6-high-reasoning-700x
  - https://huggingface.co/datasets/TeichAI/lordx64-claude-opus-4.7-max-cleaned
  - https://huggingface.co/datasets/GhettoGhostUSN/Fable-5.1-Max-Reasoning-Filtered-5000x
