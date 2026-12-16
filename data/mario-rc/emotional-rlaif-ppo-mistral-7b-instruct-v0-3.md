# mario-rc/emotional-rlaif-ppo-mistral-7b-instruct-v0.3

## Resumen

`emotional-rlaif-ppo-mistral-7b-instruct-v0.3` es un adaptador LoRA/PEFT entrenado por el usuario mario-rc sobre el modelo base `mistralai/Mistral-7B-Instruct-v0.3`. El adaptador se ha ajustado mediante Proximal Policy Optimization (PPO) dentro de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) orientado a la alineación emocional de respuestas conversacionales. El entrenamiento se realizó con LLaMA-Factory y la plantilla de prompt `mistral`.

El repositorio contiene únicamente los pesos del adaptador (0,2 GB), no el modelo completo, por lo que debe cargarse sobre el modelo base mediante PEFT. El dataset empleado es `mario-rc/aif-emotional-generation`, con la partición `dialogues` usada para SFT y PPO y la partición `aif_annotations` de preferencias usada para alinear el modelo de recompensa (RM).

Su relevancia radica en que forma parte de una familia de adaptadores publicados por el mismo autor que cubren múltiples bases (Gemma 2, GLM-4, Llama 3, Mistral) y dos métodos de alineación (PPO y DPO), lo que permite comparar experimentalmente el efecto de la alineación emocional sobre distintos modelos de 1B a 9B parámetros. Está pensado para investigación y experimentación, no para producción directa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.3) con adaptador LoRA/PEFT |
| Parametros totales | 7B (modelo base); tamano del adaptador: no disponible (repo de 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el modelo base Mistral-7B-Instruct-v0.3 soporta 32K tokens |
| Tipos de cuantizacion | no disponible (el adaptador es safetensors; la cuantizacion se aplica al modelo base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral-7B-Instruct-v0.3, un transformer decoder-only con atención de ventana deslizante y RoPE. El ajuste se realizó con LoRA/PEFT mediante LLaMA-Factory, usando la plantilla de prompt `mistral`. La alineación se llevó a cabo con PPO sobre el dataset `mario-rc/aif-emotional-generation`, donde la partición `dialogues` se empleó para SFT y PPO, y la partición `aif_annotations` (preferencias) se usó para alinear el modelo de recompensa del pipeline RLAIF.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset, el rango de LoRA, la tasa de aprendizaje ni la configuración de PPO (clipping, KL, pasos). El repositorio indica que el adaptador fue generado con `generated_from_trainer` y forma parte de un proyecto más amplio en el repositorio GitHub `Mario-RC/aif-emotional-model`.

## Capacidades

- Generación de texto conversacional en inglés con alineación emocional (respuestas socialmente y emocionalmente adecuadas).
- Razonamiento y generación de código heredados del modelo base Mistral-7B-Instruct-v0.3.
- Soporte de conversaciones multi-turno con la plantilla de prompt `mistral`.
- Capacidad de seguir instrucciones (instruction following) del modelo base.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües limitadas al inglés según el campo `language: en`.

## Casos de uso

- Investigación en alineación emocional: comparar el efecto de PPO frente a DPO sobre el mismo modelo base y dataset para estudiar cómo cambia el estilo y la adecuación emocional de las respuestas.
- Evaluación de RLAIF en diálogo: usar el adaptador como punto de comparación en experimentos que midan métricas de empatía, cordialidad y seguridad conversacional frente al modelo base sin adaptar.
- Generación de respuestas de apoyo en prototipos de chat: el adaptador puede integrarse en un pipeline PEFT para generar respuestas conversacionales con tono emocionalmente alineado en inglés.
- Reproducción de experimentos: al estar publicado el dataset y el repositorio del proyecto, permite reproducir el pipeline SFT + RM + PPO con LLaMA-Factory.
- Estudio de sesgos y deriva de alineación: analizar si el ajuste emocional introduce sesgos de estilo, verbosidad o complacencia frente al modelo base.
- Base para fine-tuning posterior: el adaptador puede servir como punto de partida para ajustes adicionales en dominios concretos de diálogo emocional en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El campo `model-index` de la model card declara `results: []` (lista vacía), por lo que no hay métricas oficiales reportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en FP16: aproximadamente 14-16 GB; en cuantización de 8 bits, unos 8 GB; en 4 bits, unos 4-5 GB. El adaptador LoRA añade una sobrecarga mínima (repo de 0,2 GB).
- GPU recomendadas: A100 40GB, H100, L40S para FP16; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 y en GPUs de 8-12 GB con cuantización 4/8 bits.
- Opciones de despliegue: carga con PEFT sobre el modelo base; el modelo base puede servirse con vLLM, TGI, llama.cpp u Ollama (aplicando el adaptador según el soporte de cada herramienta); LLaMA-Factory para inferencia y evaluación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Tamano | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotional-rlaif-ppo-mistral-7b-instruct-v0.3 (este) | Mistral-7B-Instruct-v0.3 | 7B | PPO | apache-2.0 | Hugging Face (adaptador PEFT) |
| emotional-rlaif-dpo-mistral-7b-instruct-v0.3 | Mistral-7B-Instruct-v0.3 | 7B | DPO | apache-2.0 | Hugging Face (adaptador PEFT) |
| emotional-rlaif-ppo-gemma-2-9b-it | Gemma-2-9B-it | 9B | PPO | no disponible en la ficha | Hugging Face (adaptador PEFT) |
| emotional-rlaif-ppo-glm-4-9b-chat-1m | GLM-4-9B-Chat-1M | 9B | PPO | no disponible en la ficha | Hugging Face (adaptador PEFT) |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo: requiere cargar el modelo base `mistralai/Mistral-7B-Instruct-v0.3` y aplicar el adaptador con PEFT; no funciona de forma autónoma.
- Solo soporta inglés (`language: en`); no hay evidencia de capacidades multilingües.
- No se han publicado benchmarks ni evaluaciones cuantitativas de calidad, seguridad o alucinación.
- El ajuste con PPO sobre un modelo de recompensa puede introducir sesgos de complacencia, verbosidad o deriva de estilo; no se documentan análisis de seguridad ni de toxicidad.
- Riesgo de alucinación heredado del modelo base Mistral-7B-Instruct-v0.3, no mitigado específicamente en el adaptador.
- Uso previsto declarado por el autor: investigación y experimentación; no se recomienda su uso en producción sin evaluación adicional.
- La licencia apache-2.0 del adaptador debe verificarse frente a los términos del modelo base y del dataset utilizados.
- No se documentan restricciones de contexto específicas del adaptador; el límite práctico depende del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-ppo-mistral-7b-instruct-v0.3
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Adaptador DPO equivalente: https://huggingface.co/mario-rc/emotional-rlaif-dpo-mistral-7b-instruct-v0.3
