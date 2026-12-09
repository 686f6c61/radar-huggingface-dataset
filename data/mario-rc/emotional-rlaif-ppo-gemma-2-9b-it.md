# mario-rc/emotional-rlaif-ppo-gemma-2-9b-it

## Resumen

`emotional-rlaif-ppo-gemma-2-9b-it` es un adaptador LoRA/PEFT entrenado sobre el modelo base `google/gemma-2-9b-it` mediante Proximal Policy Optimization (PPO) dentro de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) orientado a la alineación emocional de respuestas conversacionales. Lo desarrolla el usuario independiente mario-rc como parte de un proyecto de investigación sobre inteligencia emocional en modelos de lenguaje, con el repositorio de código disponible en GitHub.

El adaptador no es un modelo autónomo: requiere cargarse sobre Gemma 2 9B Instruct mediante PEFT. Su propósito es ajustar el estilo y el contenido emocional de las respuestas del modelo base, utilizando preferencias anotadas por IA en lugar de anotaciones humanas. Se entrenó con LLaMA-Factory y la plantilla de prompt `gemma`.

Es relevante por su enfoque metodológico: demuestra un flujo completo de SFT más PPO con modelo de recompensa sobre un modelo abierto de 9B, y forma parte de una familia de adaptadores que cubren varios modelos base (Gemma 2, Gemma 4, GLM-4, Llama 3, Mistral, Phi-3) con métodos PPO y DPO, lo que permite comparar técnicas de alineación sobre distintas arquitecturas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA/PEFT |
| Parametros totales | 9B (modelo base); el adaptador LoRA es una fracción del total (repo de 0,4 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 2 9B IT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 2 9B Instruct, un transformer decoder-only. El entrenamiento se realizó con LLaMA-Factory usando PEFT/LoRA y PPO como método de alineación. El pipeline RLAIF utilizó el dataset `mario-rc/aif-emotional-generation`: la partición `dialogues` se empleó para SFT y PPO, mientras que `aif_annotations` (preferencias) se usó para alinear el modelo de recompensa (RM). La plantilla de prompt es `gemma`.

La innovación principal es metodológica: un ciclo RLAIF donde las preferencias las genera una IA anotadora en lugar de humanos, aplicado específicamente a la dimensión emocional de las respuestas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni hiperparámetros de PPO.

## Capacidades

- Generación de texto conversacional con alineación emocional (tono empático, respuesta afectiva).
- Diálogo multi-turno sobre el modelo base Gemma 2 9B Instruct.
- Razonamiento y conocimiento general heredados del modelo base.
- Generación de código y matemáticas heredadas del modelo base (no reforzadas por el adaptador).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento explícitos en la información disponible.

## Casos de uso

- Investigación en alineación emocional: comparar PPO frente a DPO sobre el mismo modelo base y dataset para estudiar el efecto del método de alineación en el tono de las respuestas.
- Chatbots de acompañamiento emocional en fase de prototipo: el adaptador ajusta el registro afectivo de las respuestas, útil para validar hipótesis antes de invertir en anotación humana.
- Evaluación de pipelines RLAIF: servir como referencia reproducible para medir la calidad de preferencias generadas por IA en dominios afectivos.
- Generación de respuestas empáticas para investigación en psicología computacional: estudiar cómo varía la percepción de empatía según el adaptador empleado.
- Baseline en experimentos de ablación: comparar el adaptador PPO con su equivalente DPO (`emotional-rlaif-dpo-gemma-2-9b-it`) sobre el mismo conjunto de prompts.
- Docencia y divulgación: ejemplo práctico de entrenamiento LoRA más PPO con LLaMA-Factory sobre un modelo abierto de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara `results: []`, sin métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Gemma 2 9B. En fp16, aproximadamente 18-20 GB de VRAM; en cuantización de 8 bits, unos 10-11 GB; en 4 bits, unos 6-7 GB (estimaciones estándar para un modelo de 9B, no verificadas en la información proporcionada).
- GPU recomendadas: A100 40GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 ajustado o 8 bits; RTX 3090/4080 (16-24 GB) para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo con cuantización de 4 u 8 bits; en fp16 requiere GPU de 24 GB o superior.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; llama.cpp y Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI si se fusionan los pesos y se sirven en formato compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotional-rlaif-ppo-gemma-2-9b-it | Gemma 2 9B IT | 9B | PPO (LoRA) | gemma | Hugging Face |
| emotional-rlaif-dpo-gemma-2-9b-it | Gemma 2 9B IT | 9B | DPO (LoRA) | gemma | Hugging Face |
| emotional-rlaif-ppo-gemma-2-2b-it | Gemma 2 2B IT | 2B | PPO (LoRA) | gemma | Hugging Face |
| emotional-rlaif-ppo-glm-4-9b-chat-1m | GLM-4 9B Chat 1M | 9B | PPO (LoRA) | no disponible | Hugging Face |

La comparativa directa más relevante es con el adaptador DPO del mismo modelo base y dataset, que permite aislar el efecto del método de alineación. No se dispone de métricas comparativas publicadas.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el comportamiento en castellano no está validado.
- Riesgo de alucinación heredado del modelo base, no mitigado por el adaptador.
- Sesgos del modelo base Gemma 2 y del anotador de IA usado en el pipeline RLAIF, que pueden amplificarse en la dimensión emocional.
- El adaptador no es un modelo autónomo: requiere el modelo base y PEFT para funcionar.
- Licencia Gemma: uso comercial sujeto a los términos de Google, con restricciones y obligaciones de atribución.
- Sin benchmarks publicados ni evaluación cuantitativa de la calidad emocional; uso previsto de investigación, no producción.
- El repositorio tiene pocas descargas (16) y ningún "like", lo que indica escasa validación externa.
- No se documentan longitudes de contexto, cuantizaciones soportadas ni hiperparámetros de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-2-9b-it
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Adaptador DPO equivalente: https://huggingface.co/mario-rc/emotional-rlaif-dpo-gemma-2-9b-it
- Adaptador PPO sobre Gemma 2 2B: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-2-2b-it
