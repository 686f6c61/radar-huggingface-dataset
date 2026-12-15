# AlexDGD/Qwen3-0.6B-bitext-ticket-classifier

## Resumen

El modelo `AlexDGD/Qwen3-0.6B-bitext-ticket-classifier` es un adaptador LoRA sobre el modelo base `Qwen/Qwen3-0.6B` de Alibaba, entrenado para clasificar mensajes de clientes en 27 intenciones distintas (por ejemplo, `cancel_order`). Lo desarrolla el usuario de Hugging Face AlexDGD y se publica como un adaptador PEFT en formato safetensors, no como un modelo completo. El problema que resuelve es la clasificación de tickets de soporte al cliente en un dominio acotado, tarea en la que el modelo base apenas alcanza un 13% de acierto y el adaptador reporta un 100% sobre el mismo conjunto de evaluación.

El entrenamiento se realizó con SFTTrainer (SFT + PEFT/LoRA) sobre una GPU T4, usando 4000 ejemplos de la Bitext Customer Support LLM Chatbot Training Dataset y una secuencia máxima de 512 tokens. Se trata de un modelo muy pequeño (0.6B parámetros en el base) y especializado, pensado para despliegue ligero en entornos de bajo coste. Su relevancia es limitada por el momento: el repositorio tiene 0 descargas y 0 likes, la licencia no está declarada y el propio autor advierte que las frases de Bitext son generadas por plantillas, por lo que el rendimiento en mensajes reales de clientes puede ser inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal sobre Qwen3-0.6B con adaptador LoRA (PEFT) |
| Parametros totales | 0.6B en el modelo base; parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento; contexto nativo del Qwen3-0.6B no disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; cuantizaciones del base no especificadas) |
| Idiomas soportados | No disponibles (la model card está en neerlandés y el dataset Bitext es en inglés, pero no se declara soporte multilingüe) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout 0.05) montado sobre el Qwen3-0.6B, un transformer causal de 0.6B parámetros. El entrenamiento se hizo con `SFTTrainer` de TRL combinado con PEFT, durante 800 pasos con batch size 8, learning rate 0.0002, warmup ratio 0.03 y longitud máxima de secuencia 512. Se usaron 4000 ejemplos de entrenamiento extraídos de la Bitext Customer Support LLM Chatbot Training Dataset, excluidos de la evaluación.

La tarea es de clasificación de intención en 27 clases (por ejemplo, `cancel_order`). No se reporta uso de RLHF, DPO ni decodificación especulativa. El prompt de inferencia debe replicar el usado en entrenamiento (`maak_prompt()` en `train.py`), lo que implica que el adaptador no es robusto a cambios en la plantilla de prompt.

## Capacidades

- Clasificación de mensajes de cliente en 27 intenciones predefinidas.
- Generación de texto como modelo causal subyacente (Qwen3-0.6B), limitada por el adaptador LoRA.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no declaradas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar cada mensaje entrante en una de las 27 intenciones para dirigirlo al equipo adecuado, aprovechando que el adaptador reporta 100% de acierto sobre el conjunto de evaluación de 100 ejemplos.
- Etiquetado automático de conversaciones históricas: procesar grandes volúmenes de chats con un modelo de 0.6B y coste de inferencia bajo para poblar un dataset etiquetado.
- Filtrado previo a sistemas RAG: usar la intención detectada para seleccionar la base de conocimiento o el prompt del siguiente modelo en un pipeline multi-etapa.
- Despliegue en edge o entornos con recursos limitados: el tamaño de 0.6B permite ejecutar el modelo en GPUs de consumo o incluso CPU con cuantización, sirviendo como clasificador ligero en producción.
- Prototipado de asistentes de atención al cliente: integrar el adaptador en un chatbot para decidir la siguiente acción (cancelar pedido, consultar envío, etc.) antes de invocar herramientas.
- Evaluación de pipelines de clasificación: servir como baseline especializado frente al modelo base, dado que el autor publica `baseline_results.json` y `finetuned_results.json` con las predicciones por ejemplo.

## Benchmarks y rendimiento

| Modelo | Precisión (100 ejemplos de evaluación) |
|---|---|
| Qwen3-0.6B base | 13/100 = 13% |
| Fine-tuned (LoRA) | 100/100 = 100% |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del base (0.6B) se estima un rango de 1-2 GB en fp16, pero no está confirmado por el autor.
- GPU recomendadas: el autor entrenó en una T4; para inferencia se espera que cualquier GPU con al menos 2-4 GB de VRAM sea suficiente, aunque no se especifica.
- Cabe en GPU de consumo: previsiblemente sí (por el tamaño del base), pero no confirmado en la model card.
- Opciones de despliegue: PEFT + Transformers (`AutoPeftModelForCausalLM`), según el ejemplo de uso del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlexDGD/Qwen3-0.6B-bitext-ticket-classifier | 0.6B (base) + LoRA | 512 en entrenamiento | 100/100 en evaluación propia | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-0.6B (base) | 0.6B | No disponible | 13/100 en la misma evaluación | No disponible en la información | Hugging Face |
| Otros clasificadores de intención basados en Bitext | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas con otros adaptadores de clasificación de tickets en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que las frases de Bitext están generadas por plantillas y son muy similares entre sí; en mensajes reales de clientes la precisión puede ser inferior al 100% reportado.
- El adaptador depende de que el prompt de inferencia sea idéntico al usado en entrenamiento (`maak_prompt()`), lo que limita su robustez en producción.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no declarados; el dataset es en inglés y la model card en neerlandés, pero no hay confirmación de cobertura multilingüe.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- Contexto de entrenamiento limitado a 512 tokens, insuficiente para tickets largos o conversaciones multi-turno extensas.

## Enlaces

- Hugging Face: https://huggingface.co/AlexDGD/Qwen3-0.6B-bitext-ticket-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
- Archivos de resultados citados en la model card: `baseline_results.json` y `finetuned_results.json` (en el repositorio del modelo)
- Script de entrenamiento citado: `train.py` (en el repositorio del modelo)
