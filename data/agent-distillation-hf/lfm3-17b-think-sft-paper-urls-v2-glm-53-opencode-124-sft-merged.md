# agent-distillation-hf/lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-sft-merged

## Resumen

Este repositorio contiene un modelo de lenguaje derivado de LiquidAI/LFM3-1.7B, un transformer de 1.728.801.536 parámetros (aproximadamente 1,7 mil millones) desarrollado originalmente por Liquid AI. Sobre esa base, el usuario agent-distillation-hf ha aplicado un ajuste fino supervisado (SFT) mediante LoRA y ha fusionado los pesos resultantes en el modelo base, dando lugar a un checkpoint autónomo listo para inferencia con transformers. El proceso forma parte de una ejecución de destilación de agentes identificada como `lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124`, con la tarea `paper-urls-v2` y el entorno `opencode@1.2.4`.

El modelo resuelve un problema muy acotado: adaptar un modelo pequeño de 1,7 mil millones de parámetros a tareas de agente conversacional, presumiblemente orientadas a la extracción o generación de URLs de papers dentro de flujos de trabajo de tipo coding agent. Su relevancia es limitada fuera de ese nicho: no es un modelo generalista publicado por un laboratorio, sino un artefacto de experimentación derivado, sin model card sustantiva, sin datos de evaluación y sin licencia declarada en el repositorio.

La información disponible es escasa: el repositorio tiene cero descargas y cero likes, fue creado y actualizado el mismo día (4 de diciembre de 2026) y no incluye documentación sobre el dataset de entrenamiento, hiperparámetros, idiomas o resultados. Todo lo que sigue se basa en los metadatos del repositorio, los tags y la información del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI/LFM3-1.7B; detalles concretos no disponibles) |
| Parámetros totales | 1.728.801.536 |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | transformers (custom_code) |
| Tamaño del repositorio | 3,5 GB |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tipo de ajuste | LoRA fusionado (peft + merged) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de LiquidAI/LFM3-1.7B, un transformer de aproximadamente 1,7 mil millones de parámetros. El repositorio no documenta la arquitectura interna del modelo base (número de capas, dimensión oculta, tipo de atención, tokenizador), por lo que esos datos deben consultarse en la model card de LiquidAI. El tag `custom_code` indica que la carga requiere código personalizado incluido en el repositorio, no solo la implementación estándar de transformers.

El entrenamiento consistió en un ajuste fino supervisado (SFT) mediante LoRA sobre el modelo base, seguido de la fusión de los adaptadores en los pesos principales. La ejecución se etiqueta como `lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124`, lo que sugiere un pipeline de destilación de agentes con datos generados por otro modelo (posiblemente GLM) sobre la tarea `paper-urls-v2` en el entorno `opencode@1.2.4`. No se especifican el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales. El sufijo `think` en el nombre sugiere entrenamiento con etiquetas think para razonamiento explícito, pero no hay confirmación documental.

## Capacidades

- Generación de texto conversacional en formato de chat (tag `conversational`).
- Ajuste específico para tareas de agente dentro del entorno opencode, presumiblemente con soporte de tool calling o invocación de herramientas, aunque no se documenta explícitamente.
- Posible modo de razonamiento explícito (sufijo `think` en el nombre de la ejecución), sin confirmación en la model card.
- Capacidades multilingües: no disponibles.
- Capacidades de visión, audio o matemáticas avanzadas: no disponibles.
- Razonamiento multi-paso y agentes: el propósito declarado del ajuste es la destilación de agentes, pero no hay evaluación publicada que lo respalde.

## Casos de uso

- Experimentación en destilación de agentes: el modelo sirve como checkpoint de referencia para reproducir o comparar ejecuciones del pipeline `agent-distill` sobre la tarea `paper-urls-v2`, gracias a que los pesos fusionados están publicados y son cargables con transformers.
- Extracción de URLs de papers en flujos de investigación: el ajuste se orienta a esa tarea concreta, por lo que puede emplearse como componente en pipelines que procesan bibliografía y necesitan generar o normalizar enlaces.
- Integración en entornos de coding agent tipo opencode: el modelo se entrenó con el entorno `opencode@1.2.4`, de modo que encaja en flujos de agente que invocan herramientas de edición y ejecución de código.
- Prototipado de bajo coste: con 1,7 mil millones de parámetros y 3,5 GB en safetensors, es viable para pruebas en una sola GPU consumer, lo que permite validar ideas de agente antes de escalar a modelos mayores.
- Investigación sobre ajuste LoRA fusionado: el repositorio documenta el emparejamiento entre el adaptador LoRA y el checkpoint fusionado, útil para estudiar el efecto de la fusión en el comportamiento del modelo.
- Base para nuevos ajustes: al ser un checkpoint completo en safetensors, puede servir como punto de partida para otros SFT o para comparar con el modelo base original en tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB, más overhead.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para inferencia en precisión completa; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: transformers (requiere `custom_code` del repositorio), potencialmente vLLM o TGI si la arquitectura del modelo base es compatible; llama.cpp/Ollama solo si se generan cuantizaciones GGUF, que no están publicadas.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (LFM3-1.7B + LoRA fusionado) | 1,73 B | no disponible | no disponible | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B (base) | 1,73 B | no disponible | no disponible | Hugging Face (modelo original) |
| Qwen2.5-1.5B | 1,54 B | 32 768 tokens (versión estándar) | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Llama 3.2 1B | 1,24 B | 128 000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente adoptado |

La comparación con Qwen2.5-1.5B y Llama 3.2 1B es orientativa por tamaño; no hay datos de rendimiento de este checkpoint que permitan comparar calidad. La diferencia principal es que este modelo es un artefacto de experimentación sin licencia declarada ni evaluación, frente a alternativas con licencia clara y ecosistema maduro.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay información sobre dataset, hiperparámetros, evaluación ni uso previsto.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base LiquidAI/LFM3-1.7B.
- Riesgo elevado de alucinación y de comportamiento errático fuera de la tarea de ajuste (`paper-urls-v2` en opencode), dado el ajuste estrecho sobre un modelo pequeño.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia.
- Requiere `custom_code` para cargarse con transformers, lo que añade riesgo de seguridad y de compatibilidad con versiones futuras de la librería.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- El nombre del repositorio incluye referencias a GLM y a opencode que no están explicadas en la model card; no se debe inferir que el modelo tenga capacidades de GLM.
- No apto para producción sin una evaluación propia exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agent-distillation-hf/lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-sft-merged
- Adaptador LoRA de origen: https://huggingface.co/agent-distillation-hf/lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
