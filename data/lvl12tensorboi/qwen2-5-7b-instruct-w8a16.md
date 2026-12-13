# lvl12tensorboi/Qwen2.5-7B-Instruct-W8A16

## Resumen

Qwen2.5-7B-Instruct-W8A16 es una versión cuantizada a 8 bits del modelo Qwen2.5-7B-Instruct, publicado por el usuario lvl12tensorboi. Se trata de una compresión de solo pesos (weight-only quantization) en formato INT8 con activaciones en BF16, generada mediante GPTQ con el objetivo de reducir la huella de memoria del modelo original sin alterar sustancialmente su comportamiento. El modelo base fue desarrollado por el equipo Qwen de Alibaba y es un transformer decoder-only denso de aproximadamente 7.600 millones de parámetros.

La relevancia de esta publicación no reside en mejoras de capacidades, sino en su propósito experimental: el autor la creó como parte de un estudio sobre cómo la cuantización afecta a la conformidad del modelo (la tendencia a abandonar su propia respuesta cuando otros agentes discrepan). Todas las variantes del estudio se generaron con el mismo procedimiento, de modo que la única variable sea el número de bits. Es, por tanto, un artefacto de investigación más que un modelo de producción pensado para uso general.

El repositorio no incluye información adicional sobre idiomas soportados ni resultados de evaluación propios. Al derivar directamente de Qwen2.5-7B-Instruct, hereda las características del original, pero los datos concretos de rendimiento tras la cuantización no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | Aproximadamente 7.600 millones (modelo base); pesos almacenados en INT8 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | INT8 weight-only (W8A16), GPTQ, grupos de 128 pesos, `lm_head` en precision completa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `compressed-tensors` (compatible con vLLM); no se indica disponibilidad de GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención por grupos de consultas (GQA) y RoPE. Esta publicación no reentrena el modelo: aplica cuantización post-entrenamiento GPTQ sobre los pesos del modelo original, procesando los pesos por grupos de 128 y ajustando el resto para compensar el error de redondeo. Las activaciones permanecen en BF16, por lo que el cómputo se realiza en 16 bits y solo se comprime el almacenamiento de los pesos. La capa `lm_head` se mantiene a tamaño completo.

El proceso de calibración utilizó 512 conversaciones del split `train_sft` del dataset HuggingFaceH4/ultrachat_200k, formateadas con la plantilla de chat del propio modelo y truncadas a 2048 tokens. La herramienta empleada fue llm-compressor 0.15.0. No se documentan datos sobre el entrenamiento original de Qwen2.5-7B-Instruct (número de tokens, composición del dataset, etapas de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base.
- Razonamiento y respuesta a instrucciones (modelo ajustado para seguir instrucciones, según su nombre).
- Generación de código y resolución de problemas matemáticos, presumiblemente heredadas del modelo base, aunque no se documentan en esta ficha.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Estudio de robustez ante presión social: el propósito declarado del autor es analizar cómo la cuantización altera la conformidad del modelo, comparando esta variante INT8 con otras precisiones bajo el mismo protocolo experimental.
- Despliegue con memoria reducida en vLLM: al almacenar los pesos en INT8, permite servir el modelo en GPUs con menos VRAM que la versión BF16, usando el comando `vllm serve` indicado en la model card.
- Evaluación comparativa de cuantizaciones: sirve como punto de referencia INT8 frente a variantes de 4 bits u otras precisiones dentro de la colección del autor.
- Reproducción de experimentos académicos: útil para investigadores que quieran replicar estudios sobre calibración GPTQ con `ultrachat_200k` y grupos de 128.
- Pruebas de pipelines de inferencia con `compressed-tensors`: permite validar integraciones con vLLM y verificar la compatibilidad del formato en entornos de CI.
- Generación de texto conversacional en entornos de investigación: puede emplearse para tareas de chat o generación siempre que se acepte que no hay evaluación publicada de su calidad tras la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos INT8 ocupan aproximadamente 7,6 GB; con activaciones BF16, caché KV y overhead del runtime, se estima un consumo en torno a 10-14 GB, aunque no se documenta oficialmente.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) o RTX 3090 (24 GB) para uso individual.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en tarjetas con 16 GB o más, aunque no se confirma en la información disponible.
- Opciones de despliegue: vLLM es la vía documentada por el autor (`vllm serve lvl12tensorboi/Qwen2.5-7B-Instruct-W8A16`). No se indica soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lvl12tensorboi/Qwen2.5-7B-Instruct-W8A16 | ~7,6B | No disponible | INT8 W8A16 (GPTQ) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | ~7,6B | Hasta 131.072 tokens (según documentación del modelo base) | BF16 original | Apache 2.0 | Hugging Face |
| Otras variantes de la colección "Conformity under quantization" | ~7,6B | No disponible | Distintas precisiones | Apache 2.0 | Hugging Face |

La comparación directa de rendimiento entre estas variantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: se desconoce la degradación exacta de calidad respecto al modelo BF16 original.
- El modelo está pensado como artefacto de investigación; no se ha validado para uso en producción.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la cuantización.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Longitud de contexto no confirmada en esta ficha, aunque el modelo base la soporta ampliamente.
- Compatibilidad limitada al formato `compressed-tensors`; no se ofrece GGUF, lo que restringe su uso en llama.cpp u Ollama.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado.
- El tamaño del repositorio indicado es 0.0 GB, lo que sugiere que los pesos podrían no estar completamente subidos o que la métrica no refleja el contenido real; conviene verificarlo antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lvl12tensorboi/Qwen2.5-7B-Instruct-W8A16
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Colección del estudio: https://huggingface.co/collections/lvl12tensorboi/conformity-under-quantization-6b1d0fc96855ccb4f70abeca
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Herramienta de cuantización: https://github.com/vllm-project/llm-compressor
