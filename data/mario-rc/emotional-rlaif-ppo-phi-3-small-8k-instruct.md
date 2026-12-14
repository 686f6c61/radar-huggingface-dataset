# mario-rc/emotional-rlaif-ppo-phi-3-small-8k-instruct

## Resumen

El modelo `mario-rc/emotional-rlaif-ppo-phi-3-small-8k-instruct` es un adaptador LoRA/PEFT entrenado sobre el modelo base `microsoft/Phi-3-small-8k-instruct` mediante Proximal Policy Optimization (PPO) dentro de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) orientado a la alineación emocional de respuestas conversacionales. Lo desarrolla el usuario de Hugging Face `mario-rc` como parte del proyecto `Mario-RC/aif-emotional-model`, y se apoya en el framework LLaMA-Factory para el entrenamiento.

El adaptador se entrena sobre el dataset `mario-rc/aif-emotional-generation`, usando el subconjunto de diálogos para SFT y PPO y las anotaciones de preferencias `aif_annotations` para la alineación del modelo de recompensa (RM). El objetivo es que el modelo base genere respuestas conversacionales con mayor sensibilidad emocional, manteniendo las capacidades del Phi-3-small-8k-instruct original.

Es relevante porque forma parte de una familia amplia de adaptadores emocionales publicados por el mismo autor sobre distintos modelos base (Gemma 2, Gemma 4, GLM-4, Llama 3, Llama 3.2 y Mistral 7B), lo que permite comparar sistemáticamente el efecto de PPO frente a DPO en alineación emocional. El repositorio ocupa 0,2 GB, lo que confirma que se trata únicamente del adaptador y no de los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-3-small-8k-instruct) + adaptador LoRA/PEFT |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,2 GB; los parámetros del modelo base no se detallan en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | 8.192 tokens (según el nombre del modelo base, Phi-3-small-8k-instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | microsoft/Phi-3-small-8k-instruct |
| Metodo de alineacion | PPO (RLAIF) |
| Framework de entrenamiento | LLaMA-Factory |
| Plantilla de prompt | phi |
| Dataset | mario-rc/aif-emotional-generation |

## Arquitectura y entrenamiento

El adaptador se construye sobre `microsoft/Phi-3-small-8k-instruct`, un transformer decoder-only de la familia Phi-3 con ventana de contexto de 8.192 tokens. El adaptador es de tipo LoRA/PEFT, entrenado con LLaMA-Factory, y se aplica sobre el modelo base sin modificar sus pesos originales.

El entrenamiento sigue un pipeline de RLAIF en dos fases: primero SFT sobre el subconjunto de diálogos del dataset `mario-rc/aif-emotional-generation`, y después PPO usando las anotaciones de preferencias `aif_annotations` para alinear un modelo de recompensa. La plantilla de prompt utilizada es `phi`, coherente con el modelo base. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni hiperparámetros como el rango del LoRA, la tasa de aprendizaje o el número de pasos de PPO.

## Capacidades

- Generación de texto conversacional en inglés con alineación emocional (respuestas más empáticas y sensibles al tono emocional del usuario).
- Razonamiento y generación de código heredados del modelo base Phi-3-small-8k-instruct.
- Soporte de conversaciones multi-turno dentro de la ventana de 8.192 tokens del modelo base.
- Capacidad de seguir la plantilla de prompt `phi` para interacción instructiva.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido para este adaptador concreto.

## Casos de uso

- Investigación en alineación emocional: el adaptador sirve como punto de partida para experimentar con PPO/RLAIF sobre respuestas empáticas, comparando su comportamiento frente a las variantes DPO del mismo autor.
- Evaluación comparativa de métodos de alineación: al existir adaptadores PPO y DPO sobre el mismo modelo base y dataset, permite medir el efecto diferencial de cada método en métricas de calidad emocional.
- Chatbots de apoyo emocional en prototipos de investigación: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 8.192 tokens, útil para prototipar asistentes empáticos en entornos controlados.
- Generación de diálogos sintéticos etiquetados emocionalmente: el adaptador puede producir respuestas con carga emocional controlada para ampliar datasets de entrenamiento.
- Análisis de sesgo emocional en modelos pequeños: al ser un adaptador ligero sobre un modelo de tamaño reducido, facilita estudios de comportamiento en entornos con recursos limitados.
- Integración en pipelines de evaluación de RLAIF: el adaptador puede cargarse con PEFT sobre el modelo base para reproducir experimentos del proyecto `aif-emotional-model` y validar el pipeline completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El campo `model-index` de la model card declara una entrada (`ppo-phi-3-small-8k-instruct`) con la lista de resultados vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Phi-3-small-8k-instruct (los pesos completos no están incluidos en este repositorio de 0,2 GB).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base, no del adaptador.
- Opciones de despliegue: carga mediante la librería `peft` sobre el modelo base; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

El autor publica una familia de adaptadores emocionales con la misma metodología (PPO y DPO) sobre distintos modelos base. La comparativa más directa es con las variantes de la misma familia:

| Modelo | Modelo base | Tamano | Metodo | Plantilla |
|---|---|---|---|---|
| emotional-rlaif-ppo-phi-3-small-8k-instruct (este) | microsoft/Phi-3-small-8k-instruct | No disponible | PPO | phi |
| emotional-rlaif-ppo-gemma-2-2b-it | google/gemma-2-2b-it | 2B | PPO | gemma |
| emotional-rlaif-dpo-gemma-2-2b-it | google/gemma-2-2b-it | 2B | DPO | gemma |
| emotional-rlaif-ppo-gemma-2-9b-it | google/gemma-2-9b-it | 9B | PPO | gemma |
| emotional-rlaif-dpo-gemma-2-9b-it | google/gemma-2-9b-it | 9B | DPO | gemma |
| emotional-rlaif-ppo-glm-4-9b-chat-1m | THUDM/glm-4-9b-chat-1m | 9B | PPO | glm4 |
| emotional-rlaif-ppo-meta-llama-3-8b-instruct | meta-llama/Meta-Llama-3-8B-Instruct | 8B | PPO | llama3 |
| emotional-rlaif-ppo-llama-3.2-1b-instruct | meta-llama/Llama-3.2-1B-Instruct | 1B | PPO | llama3 |
| emotional-rlaif-ppo-llama-3.2-3b-instruct | meta-llama/Llama-3.2-3B-Instruct | 3B | PPO | llama3 |
| emotional-rlaif-ppo-mistral-7b-instruct-v0.3 | mistralai/Mistral-7B-Instruct-v0.3 | 7B | PPO | mistral |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en inglés; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- No se han publicado benchmarks ni evaluaciones cuantitativas, por lo que no hay evidencia objetiva de mejora frente al modelo base.
- Al ser un adaptador LoRA, requiere cargar el modelo base `microsoft/Phi-3-small-8k-instruct` por separado; no es un modelo autónomo.
- El entrenamiento con PPO sobre un modelo de recompensa puede introducir sesgos de recompensa (reward hacking) y sobreajuste al estilo del dataset de preferencias.
- Riesgo de alucinación heredado del modelo base, no evaluado en la información disponible.
- La licencia MIT del adaptador no exime de las condiciones de uso del modelo base Phi-3-small-8k-instruct, que deben verificarse por separado.
- El modelo está orientado a investigación y experimentación según su model card; no se documenta su idoneidad para producción.
- El número de descargas (25) y likes (0) sugiere un uso muy limitado y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-ppo-phi-3-small-8k-instruct
- Modelo base: https://huggingface.co/microsoft/Phi-3-small-8k-instruct
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/aif-emotional-model/tree/main
