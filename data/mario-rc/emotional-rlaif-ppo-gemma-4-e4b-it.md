# mario-rc/emotional-rlaif-ppo-gemma-4-e4b-it

## Resumen

`mario-rc/emotional-rlaif-ppo-gemma-4-e4b-it` es un adaptador LoRA/PEFT entrenado sobre el modelo base `google/gemma-4-E4B-it` mediante Proximal Policy Optimization (PPO) dentro de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) orientado a la alineación emocional de respuestas conversacionales. Lo desarrolla el usuario de Hugging Face `mario-rc` como parte del proyecto `gemma-4-emotional-rlaif`, y se publica junto a una familia de adaptadores equivalentes para otros modelos base (Gemma 2 2B/9B, Gemma 4 E2B, GLM-4 9B, Llama 3 8B, Llama 3.2 1B/3B, Mistral 7B y Phi-3).

El problema que aborda es la sintonía emocional en diálogo: el adaptador no cambia la arquitectura del modelo base, sino que ajusta su política de respuesta para que las contestaciones incorporen matices afectivos y de empatía aprendidos a partir de preferencias anotadas. Al ser un adaptador PEFT de pequeño tamaño (el repositorio ocupa 0,1 GB), se carga sobre los pesos originales de Gemma 4 E4B y permite experimentar con alineación emocional sin necesidad de reentrenar ni redistribuir el modelo completo.

Es relevante ahora porque demuestra un flujo reproducible de RLAIF con PPO sobre modelos abiertos de última generación, usando LLaMA-Factory como framework de entrenamiento y un dataset propio de diálogos y anotaciones de preferencia. Su licencia Apache 2.0 y su formato PEFT lo hacen directamente utilizable en investigación y prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/PEFT sobre transformer decoder-only (Gemma 4 E4B) |
| Parametros totales | No disponible para el adaptador; el modelo base es de la familia E4B (tamaño efectivo 4B, no confirmado en la información) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); librería `peft` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de tipo PEFT que se aplica sobre `google/gemma-4-E4B-it`. No se redistribuye el modelo base: el repositorio contiene únicamente los pesos del adaptador en safetensors, con un tamaño total de 0,1 GB. El entrenamiento se realizó con LLaMA-Factory y la plantilla de prompt `gemma4n_nothink`.

El pipeline de alineación es RLAIF con PPO. Según la model card, el dataset `mario-rc/aif-emotional-generation` se utilizó de forma diferenciada: la partición `dialogues` se empleó para SFT y PPO, mientras que la partición `aif_annotations` (preferencias) se usó para el ajuste del modelo de recompensa (RM). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, los hiperparámetros de PPO (como el coeficiente KL o el tamaño de lote de rollouts) ni si se aplicaron técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés con alineación emocional específica (respuestas con matiz afectivo y empático).
- Capacidad de razonamiento heredada del modelo base Gemma 4 E4B, aunque no se documentan evaluaciones específicas.
- Generación de código y matemáticas heredada del base, no verificada en el adaptador.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Modo de pensamiento: la plantilla de prompt es `gemma4n_nothink`, lo que indica que el adaptador se entrenó con el modo sin etiquetas think activadas.
- Capacidad de visión/audio: no documentada.

## Casos de uso

- Investigación en alineación emocional: el adaptador permite comparar sistemáticamente el efecto de PPO frente a DPO (existe una variante DPO equivalente) sobre el mismo modelo base y dataset, facilitando estudios controlados de RLAIF.
- Chatbots de apoyo emocional en prototipos: se puede cargar el adaptador sobre Gemma 4 E4B para generar respuestas con mayor sensibilidad afectiva en conversaciones de soporte, siempre con supervisión humana por el riesgo de alucinación.
- Evaluación de modelos de recompensa: la partición `aif_annotations` y el pipeline permiten reproducir el entrenamiento del RM y analizar cómo las preferencias anotadas influyen en la política final.
- Generación de datos sintéticos emocionales: el adaptador puede usarse para producir diálogos etiquetados afectivamente que alimenten otros entrenamientos o evaluaciones.
- Benchmarking de adaptadores PEFT: por su tamaño reducido (0,1 GB) y su licencia Apache 2.0, es adecuado como caso de estudio para medir coste y beneficios de LoRA+PPO frente a ajuste completo.
- Integración en pipelines de investigación con LLaMA-Factory: el adaptador se puede recargar y continuar el entrenamiento o combinarlo con otros adaptadores para experimentos de composición.
- Despliegue en entornos con recursos limitados: al requerir únicamente los pesos del adaptador además del modelo base, facilita pruebas en GPU de gama media una vez cuantizado el base.

## Benchmarks y rendimiento

El model-index de la model card declara el nombre `ppo-gemma-4-e4b-it` pero con una lista de resultados vacía (`"results": []`). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Gemma 4 E4B y de la cuantización elegida. El adaptador en sí ocupa 0,1 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no confirmado; el tamaño efectivo de 4B del base sugiere que podría caber en GPUs consumer de gama alta con cuantización, pero no hay datos oficiales.
- Opciones de despliegue: carga mediante la librería `peft` sobre el modelo base; el entrenamiento se realizó con LLaMA-Factory. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

El autor publica una familia completa de adaptadores emocionales RLAIF con la misma metodología. La comparativa más directa es con las variantes sobre el mismo modelo base y con la variante DPO:

| Modelo | Modelo base | Tamaño | Método | Plantilla |
|---|---|---|---|---|
| `emotional-rlaif-ppo-gemma-4-e4b-it` (este) | `google/gemma-4-E4B-it` | E4B | PPO | `gemma4n_nothink` |
| `emotional-rlaif-dpo-gemma-4-e4b-it` | `google/gemma-4-E4B-it` | E4B | DPO | `gemma4n_nothink` |
| `emotional-rlaif-ppo-gemma-4-e2b-it` | `google/gemma-4-E2B-it` | E2B | PPO | `gemma4n_nothink` |
| `emotional-rlaif-ppo-gemma-2-9b-it` | `google/gemma-2-9b-it` | 9B | PPO | `gemma` |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. Todas comparten licencia Apache 2.0 y formato PEFT.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base Gemma 4 E4B, arrastra los sesgos de este.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el ajuste emocional no lo mitiga y podría incluso favorecer respuestas plausibles pero incorrectas en contextos de apoyo.
- Limitaciones de contexto o idioma: el adaptador está declarado solo para inglés (`en`); no se documenta la longitud de contexto efectiva.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 E4B tiene su propia licencia que debe cumplirse al desplegar el conjunto.
- Caveat de producción: es un adaptador de investigación ("intended for research and experimentation"), sin benchmarks publicados ni validación en entornos productivos; requiere cargarse sobre el base con PEFT y usar la plantilla `gemma4n_nothink`.
- El prompt template es específico (`gemma4n_nothink`); usar otra plantilla puede degradar el comportamiento alineado.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su funcionamiento en pipelines agénticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-4-e4b-it
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/gemma-4-emotional-rlaif
- Variante DPO equivalente: https://huggingface.co/mario-rc/emotional-rlaif-dpo-gemma-4-e4b-it
- Variante PPO sobre E2B: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-4-e2b-it
