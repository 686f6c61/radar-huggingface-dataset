# minhnguyent546/lfm25-350m-structured-output-grpo-ab1-v3.2-ctrl-s42-a100

## Resumen

Este repositorio contiene un ajuste fino experimental del modelo LFM2.5-350M de LiquidAI, obtenido mediante GRPO (Group Relative Policy Optimization) con un adaptador LoRA fusionado en precisión bf16. El autor, minhnguyent546, lo publica como brazo de control de un experimento A/B orientado a la generación de salidas estructuradas. No se trata de un lanzamiento estable, sino de un artefacto de investigación con fines de comparación interna.

El modelo base, LFM2.5-350M, es un transformer de aproximadamente 354 millones de parámetros perteneciente a la familia LFM2 de LiquidAI, diseñada para despliegue eficiente en entornos con recursos limitados. El ajuste se realizó durante 200 pasos de entrenamiento sobre el dataset `minhnguyent546/lfm25-structured-output-grpo-v3.2`, empleando un adaptador LoRA que posteriormente se fusionó con los pesos base.

La relevancia de esta ficha es acotada: al tratarse de un checkpoint experimental sin métricas publicadas ni licencia declarada, su interés principal reside en documentar la metodología de ajuste con GRPO para salidas estructuradas sobre modelos pequeños, más que en su uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2 de LiquidAI) |
| Parametros totales | 354.483.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM2.5-350M` (revisión `9921cd4d82c0e3986887aa4b376f9446729ef8a3`), un transformer de 354 millones de parámetros. Sobre esta base se entrenó un adaptador LoRA mediante GRPO durante 200 pasos, usando el dataset `minhnguyent546/lfm25-structured-output-grpo-v3.2` (revisión `5032cd38cc1ef0c86544b27791ccc45006f05ba1`). El adaptador resultante se fusionó en bf16 con los pesos base para producir este checkpoint.

El objetivo declarado del experimento es la generación de salidas estructuradas, aunque la model card no detalla la composición del dataset, el número de tokens de entrenamiento, la configuración de recompensas de GRPO ni si hubo etapas adicionales de alineamiento como DPO o RLHF. Tampoco se especifican innovaciones técnicas adicionales más allá del propio procedimiento de ajuste con LoRA y GRPO.

## Capacidades

- Generación de texto conversacional, heredada del modelo base LFM2.5-350M.
- Generación de salidas estructuradas, presumiblemente en formatos como JSON u otros esquemas, que es el eje del experimento de ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación comparativa de técnicas de RL: el checkpoint sirve como brazo de control en experimentos A/B para medir el efecto de GRPO sobre la calidad de salidas estructuradas frente a otras variantes del mismo ajuste.
- Investigación sobre formatos estructurados: útil para estudiar cómo un modelo de 350 millones de parámetros responde a recompensas orientadas a la validez sintáctica de JSON u otros esquemas.
- Reproducibilidad de pipelines de ajuste: al estar publicados los checkpoints y el manifiesto del run, permite replicar el entrenamiento y verificar resultados.
- Prototipado de extracción de datos: en entornos de laboratorio, podría emplearse para convertir texto libre en campos estructurados, aunque sin garantías de producción.
- Base para nuevos ajustes: punto de partida para experimentos posteriores de GRPO o DPO sobre modelos pequeños.
- Docencia y divulgación: ejemplo didáctico de fusión de adaptadores LoRA y entrenamiento con GRPO en modelos de menos de 500 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, menos de 2 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,4 GB para pesos; en 4 bits, en torno a 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU para inferencia de baja latencia.
- Cabe holgadamente en GPU consumer e incluso en hardware integrado.
- Opciones de despliegue: transformers (formato nativo), llama.cpp y Ollama si se generan pesos GGUF, vLLM y TGI previa conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lfm25-350m-structured-output-grpo-ab1-v3.2-ctrl-s42-a100 | 354 M | no disponible | no disponible | Hugging Face (experimental) |
| LiquidAI/LFM2.5-350M (base) | 350 M | no disponible | no disponible | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32 K | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 362 M | 8 K | Apache 2.0 | Hugging Face |

La comparación con Qwen2.5-0.5B y SmolLM2-360M se ofrece como referencia de categoría (modelos pequeños para despliegue eficiente); no se dispone de datos de rendimiento comparativo para este checkpoint experimental.

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor lo describe como brazo A/B, no como release; no debe usarse en producción sin validación adicional.
- Licencia no declarada: no se especifican condiciones de uso comercial; es imprescindible consultar la licencia del modelo base LiquidAI/LFM2.5-350M antes de cualquier despliegue.
- Sin métricas publicadas: no hay benchmarks ni evaluaciones que respalden su calidad.
- Riesgo de alucinación: inherente a modelos de este tamaño, especialmente en tareas de razonamiento complejo.
- Sesgos: no documentados; se heredan los del dataset de ajuste y los del modelo base.
- Idiomas y contexto: no disponibles, lo que impide planificar su uso en escenarios multilingües o de contexto largo.
- Dataset de ajuste específico: el comportamiento puede degradarse fuera del dominio de salidas estructuradas para el que fue entrenado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/minhnguyent546/lfm25-350m-structured-output-grpo-ab1-v3.2-ctrl-s42-a100)
- [Checkpoints y manifiesto del run](https://huggingface.co/minhnguyent546/lfm25-350m-structured-output-grpo-checkpoints/tree/main/ab1-v3.2-ctrl-s42-a100)
- [Modelo base LiquidAI/LFM2.5-350M](https://huggingface.co/LiquidAI/LFM2.5-350M)
- [Dataset de entrenamiento](https://huggingface.co/datasets/minhnguyent546/lfm25-structured-output-grpo-v3.2)
