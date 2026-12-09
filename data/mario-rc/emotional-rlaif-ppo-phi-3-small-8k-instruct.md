# mario-rc/emotional-rlaif-ppo-phi-3-small-8k-instruct

## Resumen

El modelo `mario-rc/emotional-rlaif-ppo-phi-3-small-8k-instruct` es un adaptador LoRA/PEFT entrenado sobre el modelo base `microsoft/Phi-3-small-8k-instruct` mediante Proximal Policy Optimization (PPO) dentro de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) orientado a la alineación emocional de respuestas conversacionales. Lo desarrolla el autor independiente mario-rc como parte de un proyecto de investigación sobre inteligencia emocional en modelos de lenguaje, publicado en el repositorio GitHub `Mario-RC/aif-emotional-model`.

El adaptador no es un modelo completo: se distribuye como pesos PEFT (formato safetensors, 0,2 GB) que deben cargarse sobre el modelo base Phi-3-small-8k-instruct. El entrenamiento se realizó con LLaMA-Factory y emplea la plantilla de prompt `phi`. La alineación combina SFT sobre el split `dialogues` del dataset `mario-rc/aif-emotional-generation` con PPO y un modelo de recompensa derivado de las preferencias `aif_annotations`.

Su relevancia es acotada pero concreta: forma parte de una familia de adaptadores emocionales publicados por el mismo autor sobre múltiples bases (Gemma 2, GLM-4, Llama 3, Llama 3.2, Mistral, Phi-3), lo que permite comparar metodologías PPO frente a DPO en la misma tarea de alineación emocional. Con 8 descargas y 0 likes, es un artefacto de investigación de nicho, no un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-3-small) con adaptador LoRA/PEFT |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; los parámetros del modelo base Phi-3-small no se detallan en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K tokens (heredada del nombre del modelo base `Phi-3-small-8k-instruct`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | microsoft/Phi-3-small-8k-instruct |
| Metodo de alineacion | PPO (RLAIF) |
| Framework de entrenamiento | LLaMA-Factory |
| Plantilla de prompt | `phi` |
| Dataset | mario-rc/aif-emotional-generation |

## Arquitectura y entrenamiento

El adaptador se monta sobre Phi-3-small-8k-instruct, un transformer decoder-only de la familia Phi-3 de Microsoft con ventana de contexto de 8.000 tokens. El adaptador en sí es un LoRA/PEFT de bajo rango, entrenado con LLaMA-Factory, que modifica los pesos del modelo base sin reentrenarlo por completo. El pipeline de alineación es RLAIF: primero se aplica SFT sobre el split `dialogues` del dataset `mario-rc/aif-emotional-generation`, después se entrena un modelo de recompensa (RM) con las preferencias `aif_annotations` del mismo dataset, y finalmente se optimiza la política con PPO contra ese RM.

La innovación técnica no está en la arquitectura subyacente (Phi-3-small es un transformer estándar) sino en el procedimiento de alineación: el uso de retroalimentación generada por IA (RLAIF) en lugar de anotación humana directa para construir las preferencias, aplicado específicamente a la dimensión emocional de las respuestas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni hiperparámetros de PPO como el coeficiente KL o la tasa de aprendizaje.

## Capacidades

- Generación de texto conversacional en inglés con alineación emocional (respuestas empáticas, tono adecuado al contexto afectivo).
- Diálogo multi-turno dentro de la ventana de 8K tokens del modelo base.
- Razonamiento y generación de código heredados de Phi-3-small-8k-instruct (no reforzados por el adaptador).
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta soporte de agentes ni multi-step reasoning específico del adaptador.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma de la model card.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Investigación en alineación emocional: comparar PPO frente a DPO sobre la misma base Phi-3-small usando los adaptadores hermanos del autor, midiendo diferencias en empatía y coherencia de las respuestas.
- Prototipado de asistentes conversacionales con tono empático: cargar el adaptador sobre Phi-3-small-8k-instruct con PEFT y evaluar respuestas en escenarios de apoyo emocional simulado.
- Generación de diálogos sintéticos etiquetados emocionalmente: usar el modelo para producir pares pregunta-respuesta que alimenten pipelines de datos afectivos.
- Evaluación de modelos de recompensa: emplear el adaptador como política de referencia para probar el RM entrenado con `aif_annotations`.
- Reproducción de experimentos RLAIF: el repositorio GitHub `Mario-RC/aif-emotional-model` documenta el pipeline, lo que permite replicar el entrenamiento con LLaMA-Factory.
- Estudio de sesgos en alineación afectiva: analizar cómo el PPO sobre retroalimentación de IA moldea el tono y si introduce respuestas excesivamente complacientes.
- Base para fine-tuning posterior: el adaptador LoRA sirve como punto de partida de bajo coste para experimentos adicionales sobre Phi-3-small.

## Benchmarks y rendimiento

El model-index de la model card declara `results: []`, es decir, no se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el peso real en VRAM lo determina el modelo base Phi-3-small-8k-instruct.
- VRAM estimada para inferencia: no disponible con precisión, ya que la información proporcionada no detalla el número de parámetros del modelo base. Como referencia orientativa de la familia Phi-3-small, la inferencia en fp16 requiere una GPU con memoria suficiente para el modelo completo más el adaptador; en cuantización de 4 bits cabría en GPUs consumer de 16-24 GB (RTX 4090, RTX 4080), pero este dato no está confirmado en la información disponible.
- GPUs recomendadas: A100 o H100 para fp16 sin cuantizar; RTX 4090 para cuantización agresiva.
- Despliegue: PEFT + Transformers para cargar el adaptador; vLLM o TGI si se fusiona el adaptador con el modelo base; llama.cpp/Ollama requerirían conversión a GGUF tras fusionar los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tamano | Metodo | Contexto | Licencia |
|---|---|---|---|---|---|
| emotional-rlaif-ppo-phi-3-small-8k-instruct (este) | Phi-3-small-8k-instruct | No disponible | PPO (RLAIF) | 8K | MIT |
| emotional-rlaif-dpo-phi-3-small-8k-instruct | Phi-3-small-8k-instruct | No disponible | DPO | 8K | MIT (presumible, mismo autor) |
| emotional-rlaif-ppo-mistral-7b-instruct-v0.3 | Mistral-7B-Instruct-v0.3 | 7B | PPO | No disponible | MIT |
| emotional-rlaif-ppo-meta-llama-3-8b-instruct | Meta-Llama-3-8B-Instruct | 8B | PPO | 8K | Licencia Llama 3 |

La comparación directa PPO frente a DPO sobre la misma base Phi-3-small no está documentada con métricas en la información disponible. Los adaptadores hermanos del autor sobre Mistral y Llama 3 ofrecen alternativas de mayor tamaño y distinta licencia para la misma tarea de alineación emocional.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar el modelo base Phi-3-small-8k-instruct, con su propia licencia y restricciones.
- Solo inglés: la model card etiqueta el modelo únicamente como `en`; el rendimiento en castellano no está validado.
- Riesgo de alucinación heredado del modelo base, no mitigado por el adaptador.
- Riesgo de respuestas excesivamente complacientes o "sycophantic" por el entrenamiento con PPO sobre un RM derivado de preferencias generadas por IA.
- Sesgos emocionales y culturales no evaluados: el dataset de preferencias es del propio autor y su composición no se detalla.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Licencia MIT para el adaptador, pero el uso comercial del modelo base Phi-3-small está sujeto a la licencia de Microsoft.
- Proyecto de investigación con 8 descargas y 0 likes: sin validación comunitaria ni mantenimiento garantizado.
- Contexto limitado a 8K tokens, insuficiente para conversaciones muy largas o documentos extensos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mario-rc/emotional-rlaif-ppo-phi-3-small-8k-instruct
- Modelo base: https://huggingface.co/microsoft/Phi-3-small-8k-instruct
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Adaptador DPO equivalente (misma base): https://huggingface.co/mario-rc/emotional-rlaif-dpo-phi-3-small-8k-instruct (referenciado por patrón en la familia del autor)
- Familia de adaptadores emocionales RLAIF del autor: https://huggingface.co/mario-rc
