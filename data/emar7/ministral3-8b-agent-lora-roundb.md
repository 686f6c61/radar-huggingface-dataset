# Emar7/ministral3-8b-agent-lora-roundB

## Resumen

ministral3-8b-agent-lora-roundB es un adaptador LoRA de rango 32 desarrollado por el usuario Emar7 sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16, un transformer denso de 8.000 millones de parametros de Mistral AI. El adaptador se entrena sobre otro adaptador previo (Emar7/ministral3-8b-grounded-agent-roundA), por lo que forma parte de una cadena de entrenamiento en dos fases y no es utilizable de forma aislada sobre el modelo base original. Su proposito es dotar al modelo de capacidades de agente con respuestas fundamentadas en citas (grounded QA) mediante aprendizaje por refuerzo.

La tecnica de entrenamiento empleada es GRPO (Group Relative Policy Optimization) en modo offline, ejecutada con la herramienta Halo del repositorio whitecircle/halo, en el contexto de la White Circle Halo Competition. El dataset utilizado es Emar7/quote-grounded-qa, orientado a preguntas y respuestas ancladas a citas textuales. El resultado final de la cadena completa se publica como Emar7/ministral3-8b-grounded-agent, que es el artefacto recomendado para uso real.

Es relevante ahora porque ejemplifica el patron de publicacion de adaptadores intermedios de RL sobre modelos abiertos de 8B, un formato cada vez mas comun para reproducir pipelines de post-entrenamiento. Sin embargo, al tratarse de un adaptador intermedio con cero descargas y sin benchmarks publicados en la informacion disponible, su interes practico es principalmente documental y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre transformer denso Mistral (modelo base Ministral-3-8B-Instruct) |
| Parametros totales | no disponible (adaptador LoRA sobre base de 8B; el repo pesa 2,0 GB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-8B-Instruct-2512-BF16, un transformer denso de 8.000 millones de parametros de la familia Mistral, en su variante Instruct con pesos en BF16. El adaptador LoRA tiene rango 32 y se entrena mediante PEFT. La innovacion metodologica es el uso de GRPO offline a traves de Halo, un algoritmo de optimizacion de politica que ajusta el modelo con recompensas derivadas de la tarea de grounded QA, en lugar de un ajuste supervisado clasico.

El entrenamiento se realiza en dos rondas encadenadas: la ronda A produce Emar7/ministral3-8b-grounded-agent-roundA y la ronda B (este repositorio) se aplica sobre la ronda A, por lo que el orden de aplicacion es obligatorio. El dataset Emar7/quote-grounded-qa aporta ejemplos de preguntas con respuestas ancladas a citas textuales, lo que orienta al modelo hacia respuestas verificables. No se especifican en la informacion el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas adicionales de DPO o RLHF.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Ministral-3-8B-Instruct.
- Respuestas fundamentadas en citas (grounded QA): el ajuste con GRPO sobre quote-grounded-qa busca que el modelo cite fragmentos textuales que respalden sus respuestas.
- Comportamiento de agente en tareas de multiple paso, segun el objetivo declarado del adaptador ("agent round B").
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende de las capacidades del modelo base y no se documenta en la model card.
- Capacidades multilingues: no disponibles en la informacion.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion.

## Casos de uso

- Investigacion en post-entrenamiento con RL: sirve como ejemplo reproducible de un pipeline GRPO offline con Halo sobre un modelo de 8B, util para estudiar como afecta el ajuste por recompensas a la calidad de las citas.
- Reproduccion de la cadena completa: aplicando primero la ronda A y despues la ronda B se obtiene el modelo Emar7/ministral3-8b-grounded-agent, que es el artefacto recomendado para evaluaciones comparativas.
- Respuestas documentales con trazabilidad: en dominios donde se exige citar la fuente (normativa, documentacion tecnica, articulos), el ajuste grounded puede reducir respuestas sin respaldo, aunque requiere validacion empirica.
- Experimentos de ablacion: comparar el modelo base frente a las rondas A y B permite medir el efecto marginal de cada fase de GRPO sobre la fidelidad de las citas.
- Base para nuevos adaptadores: al ser un adaptador PEFT de rango 32 y licencia Apache 2.0, puede servir como punto de partida para ajustes posteriores en tareas de agente.
- Docencia y formacion: util para ilustrar el encadenamiento de adaptadores LoRA y el orden de aplicacion obligatorio en pipelines de RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 2,0 GB en el repositorio; la inferencia requiere cargar el modelo base Ministral-3-8B-Instruct en BF16, que ronda los 16 GB de VRAM.
- En cuantizacion de 8 bits el modelo base se situa en torno a 8-9 GB de VRAM; en 4 bits, en torno a 5-6 GB, estimaciones dependientes del backend y no confirmadas en la informacion.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para BF16 sin cuantizar; RTX 4090 (24 GB) es suficiente para BF16 del base de 8B; RTX 3090 o 4080 (16-24 GB) para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizacion, y en 24 GB en BF16.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama tras fusionar el adaptador con el modelo base; PEFT permite cargar el adaptador directamente en transformers.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Emar7/ministral3-8b-agent-lora-roundB | LoRA r32 sobre 8B | no disponible | Apache 2.0 | safetensors (PEFT) | Adaptador intermedio de una cadena de dos rondas |
| Emar7/ministral3-8b-grounded-agent (fusion completa) | 8B | no disponible | Apache 2.0 | no disponible | Artefacto final recomendado por el autor |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | no disponible en la informacion | safetensors | Modelo base sin ajuste de agente |
| Emar7/ministral3-8b-grounded-agent-roundA | LoRA sobre 8B | no disponible | Apache 2.0 | safetensors (PEFT) | Primera ronda, prerequisito de este adaptador |

## Limitaciones y advertencias

- El adaptador no funciona sobre el modelo base original: debe aplicarse despues de la ronda A, y el autor indica que el modelo a usar es la fusion completa Emar7/ministral3-8b-grounded-agent.
- Sin benchmarks publicados en la informacion disponible, no hay evidencia cuantitativa de mejora frente al modelo base.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Riesgo de alucinacion inherente a los modelos de 8B; el ajuste grounded no garantiza que las citas sean correctas sin verificacion externa.
- Sesgos conocidos: no documentados en la informacion; se heredan los del modelo base, no evaluados aqui.
- Idiomas soportados no especificados; el comportamiento multilingue no esta garantizado por el ajuste.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero conviene verificar la licencia del modelo base Ministral-3-8B-Instruct antes de desplegar en produccion.
- El dataset de entrenamiento es especifico (quote-grounded-qa), por lo que el ajuste puede degradar el rendimiento en tareas generales no relacionadas con citas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Emar7/ministral3-8b-agent-lora-roundB
- Modelo fusionado recomendado: https://huggingface.co/Emar7/ministral3-8b-grounded-agent
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/Emar7/quote-grounded-qa
- Write-up del proyecto: https://huggingface.co/spaces/Emar7/halo-grounded-agent
- Repositorio Halo: https://github.com/whitecircle/halo
