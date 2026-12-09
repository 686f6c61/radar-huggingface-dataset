# mario-rc/emotional-rlaif-dpo-gemma-2-9b-it

## Resumen

Emotional RLAIF DPO Gemma-2-9B-IT es un adaptador LoRA/PEFT entrenado sobre el modelo base google/gemma-2-9b-it mediante Direct Preference Optimization (DPO). Lo desarrolla el autor independiente mario-rc como parte de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) orientado a la alineación emocional de respuestas conversacionales. El adaptador se entrena con el framework LLaMA-Factory y la plantilla de prompt `gemma`.

El modelo resuelve el problema de generar respuestas con mayor sensibilidad emocional en diálogos, un aspecto que los modelos instructivos genéricos no optimizan de forma explícita. Para ello se apoya en el dataset mario-rc/aif-emotional-generation, que aporta tanto ejemplos de diálogo para SFT como anotaciones de preferencia para la fase DPO.

Se trata de un adaptador de investigación, no de un modelo completo: requiere cargarse sobre el checkpoint base Gemma-2-9B-IT mediante PEFT. Su relevancia radica en que forma parte de una familia amplia de adaptadores emocionales publicados por el mismo autor sobre múltiples modelos base (Gemma, Llama, Mistral, GLM, Phi), lo que permite comparar metodologías PPO frente a DPO sobre distintas arquitecturas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma-2-9B-IT); adaptador LoRA/PEFT |
| Parámetros totales | 9B (modelo base); tamaño de adaptador no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (declarado `en`) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma-2-9B-IT, un transformer decoder-only de 9.000 millones de parámetros. La contribución del autor es un ajuste LoRA entrenado en dos fases: primero SFT sobre la partición `dialogues` del dataset aif-emotional-generation, y después DPO sobre la partición `aif_annotations` de preferencias. El entrenamiento se realizó con LLaMA-Factory usando la plantilla de prompt `gemma`.

La innovación metodológica es el uso de un pipeline RLAIF: las preferencias empleadas en DPO se generan mediante retroalimentación de IA en lugar de anotación humana directa. El autor publica variantes paralelas con PPO y DPO sobre el mismo dataset y distintos modelos base, lo que permite aislar el efecto del algoritmo de alineación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni hiperparámetros del LoRA (rango, alpha, capas objetivo).

## Capacidades

- Generación de texto conversacional con alineación emocional orientada a respuestas empáticas.
- Diálogo multi-turno (capacidad heredada del modelo base instruct).
- Razonamiento, código y matemáticas (capacidades heredadas de Gemma-2-9B-IT, no reforzadas por el adaptador).
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Multilingüe: limitado a inglés según la model card.
- Capacidades especiales: alineación de preferencias emocionales mediante DPO; sin modo thinking, visión ni audio documentados.

## Casos de uso

- Investigación en alineación emocional: el adaptador sirve para estudiar cómo DPO sobre preferencias generadas por IA modifica el tono afectivo de las respuestas frente al modelo base sin alinear.
- Comparación de algoritmos de RLHF/RLAIF: al existir una variante PPO del mismo autor sobre el mismo modelo base y dataset, permite comparar DPO frente a PPO en igualdad de condiciones.
- Chatbots de acompañamiento o apoyo emocional en fase de prototipo: el ajuste DPO favorece respuestas con mayor sensibilidad, adecuado para entornos de investigación controlados.
- Generación de respuestas empáticas en inglés: útil para sistemas de atención conversacional donde el tono afectivo importa, siempre con supervisión humana.
- Base para ablaciones académicas: permite medir el impacto del dataset aif-emotional-generation sobre un modelo de 9B con recursos moderados gracias a LoRA.
- Reproducción de pipelines RLAIF: el proyecto en GitHub documenta el flujo completo, útil para replicar el entrenamiento sobre otros modelos base.

## Benchmarks y rendimiento

El model-index de la model card declara la entrada `dpo-gemma-2-9b-it` con una lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,4 GB en el repositorio; la inferencia requiere cargar el modelo base Gemma-2-9B-IT (aproximadamente 18 GB en fp16, unos 10-11 GB en cuantización de 8 bits y 5-6 GB en 4 bits, estimaciones orientativas).
- GPU recomendadas: A100 40GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) suficiente para fp16 con margen ajustado o 8 bits con holgura.
- GPU de consumo: cabe en RTX 3090/4090 en 8 o 4 bits; en 4 bits podría ejecutarse en GPUs de 8-12 GB con llama.cpp u Ollama.
- Opciones de despliegue: PEFT sobre transformers, vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp y Ollama (requieren conversión a GGUF del modelo fusionado).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Tamaño | Método | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotional-rlaif-dpo-gemma-2-9b-it (este) | Gemma-2-9B-IT | 9B | DPO | Gemma | Hugging Face |
| emotional-rlaif-ppo-gemma-2-9b-it | Gemma-2-9B-IT | 9B | PPO | Gemma | Hugging Face |
| emotional-rlaif-dpo-gemma-2-2b-it | Gemma-2-2B-IT | 2B | DPO | Gemma | Hugging Face |
| emotional-rlaif-dpo-mistral-7b-instruct-v0.3 | Mistral-7B-Instruct-v0.3 | 7B | DPO | Apache 2.0 (base) | Hugging Face |

La comparación más directa es con la variante PPO del mismo modelo base, que aísla el efecto del algoritmo. Frente a la variante de 2B, este modelo ofrece mayor capacidad a costa de requisitos de hardware superiores. No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Adaptador de investigación: no está validado para producción y carece de evaluación cuantitativa publicada.
- Solo inglés: la model card declara únicamente el idioma `en`; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: heredado del modelo base Gemma-2-9B-IT, sin mitigaciones adicionales documentadas.
- Sesgos: no se documentan análisis de sesgo; las preferencias generadas por IA en el pipeline RLAIF pueden introducir sesgos propios del modelo anotador.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribución.
- Requiere cargar el modelo base: no es autónomo; hay que fusionar o aplicar el adaptador PEFT sobre google/gemma-2-9b-it.
- Sin datos de benchmarks: no es posible verificar mejoras objetivas frente al modelo base.
- Fecha de actualización reciente (2026-12-09) sin changelog documentado en la información disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mario-rc/emotional-rlaif-dpo-gemma-2-9b-it
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Variante PPO equivalente: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-2-9b-it
- Variante DPO 2B: https://huggingface.co/mario-rc/emotional-rlaif-dpo-gemma-2-2b-it
