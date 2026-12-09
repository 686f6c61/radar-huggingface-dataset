# Emar7/ministral3-8b-quote-grounded-lora-round2

## Resumen

El repositorio `Emar7/ministral3-8b-quote-grounded-lora-round2` contiene un adaptador LoRA de rango 32 desarrollado por el usuario Emar7 para la competición White Circle Halo. Se trata de la segunda ronda de un entrenamiento orientado a que el modelo base produzca respuestas de un solo turno con citas literales (verbatim quotes) extraídas de un contexto proporcionado. El adaptador se ha entrenado sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, por lo que solo es aplicable en ese orden y sobre ese checkpoint concreto.

La relevancia de este artefacto es fundamentalmente metodológica: documenta un pipeline de ajuste con GRPO offline (a través de la herramienta Halo) y una estrategia de segunda ronda entrenada sobre las propias respuestas del modelo para eliminar bucles de repetición. No obstante, el propio autor indica que este adaptador no es el producto final, sino una pieza intermedia; el modelo recomendado para uso es la fusión completa `Emar7/ministral3-8b-grounded-agent`.

El tamaño del repositorio (1,6 GB) corresponde a los pesos del adaptador en safetensors. No se dispone de información sobre el pipeline de la tarea, los idiomas soportados ni resultados de evaluación en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Mistral (modelo base Ministral-3-8B-Instruct) |
| Parametros totales | no disponible (adaptador LoRA de rango 32; el modelo base tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer decoder-only de la familia Mistral en precisión BF16. El ajuste se realiza mediante LoRA de rango 32, lo que implica que solo se entrenan las matrices de baja dimensión inyectadas en las capas del modelo base, manteniendo congelados los pesos originales. El resultado es un conjunto de pesos de 1,6 GB que debe cargarse junto al checkpoint base en el orden indicado por el autor.

El entrenamiento emplea GRPO (Group Relative Policy Optimization) en modo offline a través de la herramienta Halo, en el marco de la White Circle Halo Competition. La tarea objetivo es la generación de respuestas de un solo turno con citas literales del contexto. Esta segunda ronda se entrenó sobre las propias respuestas del modelo (probablemente generadas en la primera ronda) con el fin explícito de eliminar bucles de repetición. El dataset asociado es `Emar7/quote-grounded-qa`. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generación de respuestas de un solo turno con citas literales (verbatim) extraídas de un contexto proporcionado.
- Reducción de bucles de repetición gracias al entrenamiento de segunda ronda sobre respuestas propias.
- Ajuste fino orientado a la fidelidad al contexto (grounding) mediante GRPO offline.
- Capacidades heredadas del modelo base Ministral-3-8B-Instruct (generación de texto, instrucciones), aunque no se documentan explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Extracción de citas verificables en sistemas de QA documental: el adaptador está entrenado específicamente para devolver fragmentos literales del contexto, lo que permite construir respuestas auditables en dominios como legal, normativa o documentación técnica.
- Verificación de fidelidad en pipelines RAG: al forzar citas verbatim, se puede comprobar automáticamente si la respuesta aparece en el contexto recuperado, reduciendo alucinaciones en producción.
- Evaluación de metodologías de RL: sirve como referencia reproducible para investigadores que quieran replicar el pipeline GRPO offline con Halo y la estrategia de segunda ronda anti-repetición.
- Generación de resúmenes con trazabilidad: en informes donde cada afirmación debe apoyarse en una frase textual del documento fuente, el adaptador facilita la inclusión de citas directas.
- Construcción de agentes documentales de un solo turno: adecuado para flujos donde la consulta se resuelve con una respuesta corta y citada, sin necesidad de multi-turno.
- Base para la fusión final `Emar7/ministral3-8b-grounded-agent`: este adaptador es un componente intermedio que, fusionado con el resto de la cadena, da lugar al modelo recomendado para despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base Ministral-3-8B-Instruct. Un modelo de 8B en BF16 requiere aproximadamente 16 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas en la información proporcionada. Para el modelo base de 8B en BF16 se suelen emplear A100, H100 o RTX 4090 (24 GB); en cuantización de 8 bits o 4 bits podría caber en GPUs consumer de 12-16 GB, aunque no se documenta soporte de cuantización para este adaptador.
- ¿Cabe en consumer GPU?: probablemente en RTX 4090 (24 GB) con el modelo base en BF16; en GPUs de menor VRAM requeriría cuantización del base, no documentada.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con librerías compatibles (transformers + peft). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emar7/ministral3-8b-quote-grounded-lora-round2 | LoRA r32 sobre 8B | no disponible | Adaptador PEFT (GRPO) | apache-2.0 | Hugging Face |
| Emar7/ministral3-8b-grounded-agent | 8B (fusionado) | no disponible | Modelo fusionado | no disponible | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | Transformer instruct | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo es aplicable sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16` y en ese orden; no funciona con otros checkpoints.
- No es el modelo final recomendado: el autor indica explícitamente que debe usarse la fusión `Emar7/ministral3-8b-grounded-agent`.
- Entrenado para respuestas de un solo turno; no se documenta su comportamiento en conversaciones multi-turno.
- Riesgo de alucinación: aunque el objetivo es el grounding con citas literales, no se aportan métricas de fidelidad ni de tasa de citas incorrectas.
- Sesgos conocidos: no documentados; hereda los del modelo base Mistral, no evaluados en esta ficha.
- Idiomas soportados: no especificados; el dataset de entrenamiento podría estar limitado a un idioma concreto, no indicado.
- Restricciones de licencia: apache-2.0 en el adaptador, pero el uso comercial depende también de la licencia del modelo base, no verificada aquí.
- Sin descargas ni likes en el momento de la consulta, lo que sugiere ausencia de validación comunitaria.
- No se documentan cuantizaciones soportadas ni integración con motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Emar7/ministral3-8b-quote-grounded-lora-round2
- Modelo fusionado recomendado: https://huggingface.co/Emar7/ministral3-8b-grounded-agent
- Dataset de entrenamiento: https://huggingface.co/datasets/Emar7/quote-grounded-qa
- Write-up del proyecto: https://huggingface.co/spaces/Emar7/halo-grounded-agent
- Herramienta Halo (GRPO offline): https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
