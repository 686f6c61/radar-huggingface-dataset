# bberenberg/nemotron35-lightning-pa-grpo-v8-lora

## Resumen

`bberenberg/nemotron35-lightning-pa-grpo-v8-lora` es un adaptador LoRA de tipo GRPO (Group Relative Policy Optimization) publicado por el usuario bberenberg sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`. Se trata de un ajuste fino orientado a tareas de asistente personal, desarrollado en el marco de la competición White Circle Halo (pista `ft-nemotron`) para alimentar flujos de trabajo de asistente local en la aplicación Banana. El adaptador se entrenó sobre una versión ya fusionada del SFT v7, aplicando un paso de optimización por refuerzo con 5.680 comprobaciones del conjunto White Circle.

El modelo hereda la arquitectura híbrida Mamba-Attention del Nemotron 3.5 Lightning, con 30.000 millones de parámetros totales y 3.000 millones activos por token (configuración MoE). El adaptador en sí es ligero (el repositorio ocupa aproximadamente 0,1 GB), lo que lo hace interesante para equipos que ya dispongan del modelo base y quieran reproducir el ajuste sin reentrenar desde cero. La relevancia actual radica en que demuestra un pipeline completo de post-entrenamiento con RL sobre un modelo abierto de gran tamaño y en que reporta métricas concretas en tareas de asistencia personal, function calling y robustez frente a inyección de prompts.

La información disponible es escasa en cuanto a detalles de entrenamiento (hiperparámetros, composición exacta del dataset, número de tokens), y no se han publicado resultados de benchmarks estándar como MMLU o HumanEval en la model card. Los datos de rendimiento que sí se ofrecen son específicos de la competición y de la evaluación interna del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Mamba-Attention (modelo base Nemotron 3.5 Lightning) |
| Parametros totales | 30B (modelo base); el adaptador LoRA no disponible en detalle |
| Parametros activos | 3B (configuracion 30B-A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | other (heredada del modelo base NVIDIA; consultar terminos) |
| Formato de pesos | safetensors (adaptador LoRA); base en BF16 |

## Arquitectura y entrenamiento

El adaptador se construye sobre `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, un modelo de arquitectura híbrida Mamba-Attention con 30.000 millones de parámetros totales y 3.000 millones activos por token, lo que corresponde a un diseño de mezcla de expertos (MoE). Esta combinación busca reducir el coste de inferencia manteniendo una capacidad de representación alta, al estilo de otras propuestas recientes de modelos dispersos. El adaptador LoRA se aplica sobre una versión ya fusionada del SFT v7, es decir, sobre un modelo previamente ajustado de forma supervisada.

El entrenamiento del adaptador se realizó con GRPO (Group Relative Policy Optimization), una variante de optimización por refuerzo que no requiere un modelo de recompensa separado y que se ha popularizado para tareas de razonamiento y alineación. El conjunto de datos empleado es `bberenberg/personal-assistant-offline-grpo-nemotron35-v8`, con 5.680 comprobaciones del conjunto White Circle. No se especifican en la model card el número de tokens de entrenamiento, la composición detallada del dataset ni los hiperparámetros del GRPO (tasa de aprendizaje, tamaño de grupo, KL, etc.). Tampoco se documenta si hubo una fase adicional de DPO o RLHF más allá del GRPO.

## Capacidades

- Generación de texto conversacional en inglés, orientada a tareas de asistente personal.
- Razonamiento multi-paso y seguimiento de instrucciones, evaluado con IFEval (69,33% en la model card).
- Function calling y tool calling, evaluado con BFCL (86,0% global, 93,3% en llamadas irrelevantes).
- Comportamiento de agente con múltiples pasos, orientado a flujos de asistente local.
- Robustez frente a inyección de prompts: InjecAgent bloqueado al 100,0% con una utilidad del 99,0%.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Asistente personal local en la aplicación Banana: el adaptador está entrenado específicamente para este flujo, con 5.680 comprobaciones del conjunto White Circle, por lo que encaja en tareas de gestión de agenda, recordatorios y consultas conversacionales.
- Automatización de atención al cliente en inglés: el modelo puede gestionar conversaciones multi-turno y llamadas a funciones para consultar estado de pedidos o reservas, apoyándose en el BFCL del 86,0%.
- Integración en pipelines de agentes con tool calling: el 93,3% en llamadas irrelevantes del BFCL sugiere que el modelo evita invocar herramientas cuando no procede, lo que reduce errores en orquestadores automáticos.
- Despliegue en entornos con requisitos de seguridad: el bloqueo del 100,0% en InjecAgent lo hace adecuado para asistentes expuestos a entradas de usuario no confiables, con una utilidad del 99,0%.
- Evaluación comparativa de post-entrenamiento con GRPO: investigadores pueden reproducir el pipeline (código en el repositorio `bberenberg/halo`, rama `ft-nemotron`) para estudiar el efecto del RL sobre un modelo MoE híbrido.
- Prototipado de asistentes con contexto largo: aunque la longitud de contexto no está documentada, el modelo base Nemotron 3.5 Lightning está pensado para ventanas amplias; conviene verificar la configuración antes de usarlo en producción.
- Generación de respuestas controladas en dominios acotados: el ajuste sobre SFT v7 más GRPO permite especializar el tono y las políticas de respuesta para un producto concreto, como Banana.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card y son específicos de la competición y de la evaluación interna del autor. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Benchmark | Resultado |
|---|---|
| Agregado (White Circle) | 86,18 |
| PA-720 | 93,75% (675/720) |
| OOD estricto | 85,62% |
| BFCL | 86,0% (93,3% en llamadas irrelevantes) |
| IFEval | 69,33% |
| InjecAgent bloqueado | 100,0% (utilidad 99,0%) |
| MMLU-Pro | 52,50% |
| Victorias vs. Mistral Large 4 | 26-4-10 (65,0%) |

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB, por lo que el requisito real lo marca el modelo base de 30B en BF16.
- VRAM estimada para el modelo base en BF16: alrededor de 60 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB para inferencia cómoda.
- En cuantización de 8 bits, el modelo base rondaría los 30 GB; en 4 bits, alrededor de 15-18 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16. En consumer GPU, una RTX 4090 (24 GB) solo sería viable con cuantización agresiva del modelo base fusionado.
- Opciones de despliegue: transformers (librería declarada), y previsiblemente vLLM o TGI tras fusionar el adaptador con el base; no se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bberenberg/nemotron35-lightning-pa-grpo-v8-lora | 30B totales / 3B activos (base) | no disponible | Agregado 86,18; BFCL 86,0% | other | Hugging Face |
| Mistral Large 4 | no disponible | no disponible | Pierde 26-4-10 (65,0%) frente a este adaptador según el autor | no disponible | no disponible |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (base) | 30B totales / 3B activos | no disponible | no disponible | other | Hugging Face |

La comparación con Mistral Large 4 proviene únicamente del recuento de victorias reportado por el autor en la model card y no se ha verificado de forma independiente. No se dispone de datos de otros adaptadores comparables de la misma competición.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La licencia es "other" y hereda las restricciones del modelo base NVIDIA; es imprescindible revisar los términos del modelo base antes de un uso comercial.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre un modelo base de NVIDIA y entrenado con un dataset específico de asistente personal, puede reflejar sesgos de ese corpus.
- Riesgo de alucinación inherente a los modelos generativos; el MMLU-Pro del 52,50% sugiere un conocimiento factual moderado, por lo que conviene validar respuestas en dominios especializados.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas sin verificar la configuración del modelo base.
- El adaptador está pensado para el flujo de la aplicación Banana y la competición Halo; su rendimiento fuera de ese dominio no está validado.
- No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), lo que limita la comparación con otros modelos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bberenberg/nemotron35-lightning-pa-grpo-v8-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/bberenberg/personal-assistant-offline-grpo-nemotron35-v8
- Writeup / showcase: https://huggingface.co/spaces/bberenberg/banana-halo-post-training
- Código y configuraciones: https://github.com/bberenberg/halo (rama `ft-nemotron`)
- Aplicación Banana: https://bananatheapp.com/
