# mario-rc/emotional-rlaif-ppo-glm-4-9b-chat-1m

## Resumen

El modelo `mario-rc/emotional-rlaif-ppo-glm-4-9b-chat-1m` es un adaptador LoRA/PEFT entrenado sobre el modelo base `THUDM/glm-4-9b-chat-1m` mediante aprendizaje por refuerzo con retroalimentación de IA (RLAIF) usando Proximal Policy Optimization (PPO). Lo desarrolla el usuario independiente mario-rc dentro de un proyecto de investigación sobre alineación emocional de diálogos, y su propósito es ajustar el comportamiento conversacional del modelo base para que genere respuestas con mayor sensibilidad emocional. El adaptador se publica como parte de una familia de adaptadores equivalentes sobre distintos modelos base (Gemma 2, Llama 3, Mistral, GLM-4), lo que permite comparar metodologías PPO frente a DPO sobre la misma tarea.

El modelo base GLM-4-9B-Chat-1M es un transformer denso de 9.000 millones de parámetros desarrollado por Zhipu AI (THUDM) con una ventana de contexto extendida de 1 millón de tokens, lo que convierte a este adaptador en una opción poco habitual: alineación emocional sobre un modelo de contexto ultralargo. El adaptador en sí es ligero (el repositorio ocupa 0,2 GB en safetensors) y debe cargarse siempre junto al modelo base mediante PEFT.

Es relevante ahora porque ejemplifica una línea de trabajo emergente: aplicar RLAIF con PPO a modelos de tamaño medio para modular atributos subjetivos (empatía, tono emocional) en lugar de capacidades puramente cognitivas. No obstante, se trata de un artefacto de investigación con 24 descargas y sin benchmarks publicados, por lo que su uso en producción requiere validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base GLM-4-9B-Chat-1M) con adaptador LoRA/PEFT |
| Parametros totales | 9B (modelo base); adaptador LoRA de 0,2 GB en safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizaciones estandar (no especificadas en la informacion) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | glm-4 (other, con enlace a la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre GLM-4-9B-Chat-1M, un transformer denso de 9.000 millones de parámetros con atención estándar y ventana de contexto de 1 millón de tokens. Sobre esa base se aplica un adaptador LoRA/PEFT entrenado con LLaMA-Factory, lo que mantiene congelados los pesos originales y solo actualiza las matrices de bajo rango. La alineación se realiza mediante PPO, es decir, optimización de política proximal, dentro de un pipeline RLAIF (reinforcement learning from AI feedback) donde un modelo recompensador sustituye al feedback humano.

El entrenamiento usa el dataset `mario-rc/aif-emotional-generation`: la partición `dialogues` se emplea para SFT y PPO, mientras que la partición `aif_annotations` (preferencias) se usa para alinear el modelo recompensador (RM). La plantilla de prompt es `glm4`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni hiperparámetros como la tasa de aprendizaje o el rango del LoRA. El proyecto se publica en el repositorio GitHub `Mario-RC/aif-emotional-model`.

## Capacidades

- Generación de texto conversacional con modulación del tono emocional, orientada a respuestas empáticas y contextualmente sensibles.
- Diálogo multi-turno con contexto ultralargo (hasta 1 millón de tokens), heredado del modelo base.
- Razonamiento y generación de código: capacidades propias de GLM-4-9B-Chat, no modificadas por el adaptador (sin verificación específica en la información disponible).
- Soporte de tool calling y function calling: heredado del modelo base GLM-4, aunque no se documenta explícitamente para el adaptador.
- Capacidades multilingües: limitadas a inglés según la model card, aunque el modelo base GLM-4 soporta más idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) para este adaptador.

## Casos de uso

- Investigación en alineación emocional: comparar PPO frente a DPO sobre el mismo modelo base y dataset para medir el efecto de cada método en la calidad empática de las respuestas.
- Sistemas de acompañamiento conversacional: el adaptador puede generar respuestas con tono empático en diálogos largos, aprovechando la ventana de 1M tokens para mantener contexto de una conversación extensa.
- Atención al cliente con sensibilidad emocional: en escenarios donde el usuario expresa frustración o queja, el ajuste PPO puede favorecer respuestas más comprensivas; requiere validación con métricas propias.
- Análisis de conversaciones y resumen con matiz emocional: procesar transcripciones largas (hasta 1M tokens) y producir resúmenes que preserven el tono afectivo.
- Generación de personajes o agentes con personalidad: usar el adaptador como capa de estilo emocional sobre el modelo base para asistentes virtuales con tono definido.
- Evaluación de pipelines RLAIF: servir como referencia reproducible para estudiar la estabilidad de PPO con modelos recompensadores entrenados sobre preferencias sintéticas.
- Prototipado de chatbots de salud mental o bienestar (solo en fase de investigación, nunca como sustituto de profesionales).

## Benchmarks y rendimiento

El autor declara un `model-index` con la entrada `ppo-glm-4-9b-chat-1m` pero sin resultados (`results: []`). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en safetensors; requiere cargar el modelo base GLM-4-9B-Chat-1M completo para inferencia.
- VRAM estimada para el modelo base en fp16: aproximadamente 18 GB; en cuantización de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB (estimaciones estándar para 9B, no verificadas para este adaptador).
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 1M tokens; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) con cuantización 4/8 bits y contextos reducidos; el contexto de 1M tokens exige memoria muy superior y técnicas de atención eficiente.
- Opciones de despliegue: PEFT + Transformers, vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp/Ollama (requiere convertir el modelo base y fusionar el adaptador).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotional-rlaif-ppo-glm-4-9b-chat-1m | 9B | 1M | PPO (RLAIF) | glm-4 | Hugging Face (24 descargas) |
| emotional-rlaif-dpo-glm-4-9b-chat-1m | 9B | 1M | DPO (RLAIF) | glm-4 | Hugging Face |
| emotional-rlaif-ppo-gemma-2-9b-it | 9B | 8K (base Gemma 2) | PPO (RLAIF) | Gemma | Hugging Face |
| emotional-rlaif-ppo-meta-llama-3-8b-instruct | 8B | 8K (base Llama 3) | PPO (RLAIF) | Llama 3 | Hugging Face |

La principal diferencia frente a los adaptadores Gemma y Llama de la misma familia es la ventana de contexto: 1M tokens frente a 8K en los modelos base comparables. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones cuantitativas; el rendimiento emocional es una afirmación del autor sin verificación independiente.
- Riesgo de alucinación inherente al modelo base GLM-4-9B; el ajuste PPO no lo mitiga y puede alterarlo de forma impredecible.
- Sesgos: el dataset de preferencias es sintético (AIF) y de dominio no documentado; puede introducir sesgos de tono o estilo no auditados.
- Idioma: la model card declara solo inglés; el uso en castellano no está validado.
- Licencia glm-4: restricciones de uso comercial definidas por el modelo base; revisar el enlace de licencia antes de cualquier despliegue productivo.
- Es un adaptador de investigación con 24 descargas y 0 likes; no hay garantías de mantenimiento ni soporte.
- El contexto de 1M tokens requiere infraestructura específica y puede degradar la calidad en los extremos de la ventana.
- No debe usarse en aplicaciones de salud mental o soporte emocional real sin supervisión profesional y validación clínica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-ppo-glm-4-9b-chat-1m
- Modelo base: https://huggingface.co/THUDM/glm-4-9b-chat-1m
- Licencia del modelo base: https://huggingface.co/THUDM/glm-4-9b-chat-1m/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Adaptador DPO equivalente: https://huggingface.co/mario-rc/emotional-rlaif-dpo-glm-4-9b-chat-1m
