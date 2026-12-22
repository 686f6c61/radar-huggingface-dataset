# Caseshuis/my-ticket-classifier

## Resumen

`Caseshuis/my-ticket-classifier` es un adaptador LoRA de clasificación de texto obtenido mediante fine-tuning supervisado (SFT) del modelo base `Qwen/Qwen3-0.6B`, un transformer causal denso de 0,6 mil millones de parámetros desarrollado por Alibaba Qwen. El adaptador clasifica mensajes de clientes en una de 27 clases de intención extraídas del conjunto de datos `bitext/Bitext-customer-support-llm-chatbot-training-dataset`, orientado a atención al cliente.

El autor reporta una mejora muy marcada frente al modelo base: 23,0 % de exactitud en una evaluación de 100 ejemplos frente al 99,0 % del modelo ajustado. El repositorio ocupa aproximadamente 0,1 GB y contiene únicamente los pesos del adaptador en formato safetensors, además del script de entrenamiento (`train.py`) y los ficheros JSON con resultados de evaluación.

Es relevante como ejemplo reproducible de ajuste eficiente por parámetros (PEFT) sobre un modelo pequeño, entrenado en una única GPU NVIDIA T4 con 3.000 ejemplos y una época, lo que ilustra el coste mínimo necesario para especializar un LLM en una tarea de clasificación cerrada. No obstante, la ausencia de licencia declarada, de idiomas documentados y de una evaluación más amplia limita su uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3-0.6B) con adaptador LoRA sobre capas lineales |
| Parametros totales | 0,6 mil millones en el modelo base; el adaptador LoRA añade parámetros adicionales no cuantificados en la información disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-0.6B, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible; el adaptador se publica en safetensors y el entrenamiento se realizó en fp16 |
| Idiomas soportados | No disponibles (la dataset de entrenamiento Bitext está en inglés, pero no se declara en la ficha) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, librería `peft`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B`, un transformer causal denso de 0,6 mil millones de parámetros. Sobre él se aplica un adaptador LoRA con rango r=16 y alpha=32 en todas las capas lineales, entrenado mediante SFT con la librería TRL y PEFT. El entrenamiento utilizó 3.000 ejemplos del dataset Bitext de atención al cliente, durante 1 época, con tasa de aprendizaje 2e-4, tamaño de batch efectivo 16 y precisión fp16 sobre una NVIDIA T4.

La evaluación se realizó sobre 100 ejemplos no vistos durante el entrenamiento, con decodificación greedy y métrica de coincidencia exacta (exact match). El modelo base obtuvo un 23,0 % de exactitud y el modelo ajustado un 99,0 %. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, ni se detalla la composición completa del dataset más allá de su origen en Bitext.

## Capacidades

- Clasificación de mensajes de clientes en 27 clases de intención definidas en el dataset Bitext.
- Generación de texto condicionada a una system prompt que enumera las intenciones disponibles y desactiva el modo de razonamiento (`enable_thinking=False`).
- Ajuste específico de tarea mediante LoRA, lo que permite cargar el adaptador sobre el modelo base sin duplicar los pesos completos.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe no confirmada: la dataset de entrenamiento es en inglés y la ficha no declara idiomas soportados.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica cada mensaje entrante en una de las 27 intenciones y permite dirigirlo automáticamente al equipo o flujo correspondiente, con un coste de inferencia bajo al tratarse de un modelo de 0,6B.
- Etiquetado previo en pipelines de atención al cliente: como primer filtro para asignar categoría a conversaciones antes de pasarlas a un modelo mayor o a un agente humano.
- Clasificación por lotes en entornos con recursos limitados: al caber en una GPU T4 o incluso en CPU con cuantización, es adecuado para procesar volúmenes moderados de mensajes sin infraestructura dedicada.
- Prototipado de clasificadores de intención: sirve como plantilla reproducible (script `train.py` incluido) para adaptar el mismo enfoque a dominios propios con pocos datos.
- Análisis de motivos de contacto: agregar las predicciones por categoría para medir qué tipos de consulta dominan en un canal de soporte.
- Filtrado y priorización de colas: identificar intenciones críticas (por ejemplo, cancelaciones o reclamaciones) para escalarlas antes que consultas informativas.
- Evaluación comparativa de técnicas PEFT: el repositorio incluye `baseline_results.json` y `finetuned_results.json`, útiles como referencia para medir el impacto de LoRA frente al modelo base.

## Benchmarks y rendimiento

| Modelo | Exactitud (100 ejemplos, greedy) |
|---|---|
| Qwen/Qwen3-0.6B (base, baseline) | 23,0 % |
| Caseshuis/my-ticket-classifier (LoRA) | 99,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la exactitud en la tarea específica de clasificación de intenciones sobre 100 ejemplos de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 0,6B parámetros; en fp16 ocupa aproximadamente 1,2 GB de pesos, más el adaptador LoRA y la caché KV. No se proporciona una estimación oficial en la ficha.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA T4, lo que indica que el ajuste cabe en GPUs de gama media con 16 GB. Para inferencia, cualquier GPU con al menos 2-4 GB de VRAM es suficiente en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque la información disponible no lo confirma explícitamente.
- Opciones de despliegue: la ficha muestra carga mediante `peft.AutoPeftModelForCausalLM` y `transformers`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caseshuis/my-ticket-classifier | 0,6B (base) + LoRA | No disponible | 99,0 % exactitud (100 ejemplos) | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible en esta ficha | 23,0 % exactitud (100 ejemplos) | No disponible en esta ficha | Hugging Face |
| Otros clasificadores de intención basados en Bitext | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas de la misma categoría más allá del propio modelo base.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide confirmar si se permite el uso comercial del adaptador.
- Los idiomas soportados no están documentados; la dataset de entrenamiento es en inglés y no hay evidencia de rendimiento en castellano.
- La evaluación se limita a 100 ejemplos y a una métrica de coincidencia exacta, sin matriz de confusión ni métricas por clase; el 99,0 % reportado no garantiza el mismo rendimiento en datos reales.
- El modelo requiere usar la misma system prompt que en `train.py` (lista de intenciones y `enable_thinking=False`); un cambio de prompt puede degradar notablemente el resultado.
- Riesgo de alucinación y de salidas fuera del conjunto de 27 clases, ya que el modelo es un LLM generativo y no un clasificador con cabeza softmax.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- No se documentan sesgos conocidos, latencias ni comportamiento con entradas largas o fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Caseshuis/my-ticket-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
