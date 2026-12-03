# nassime1/QLoRA_fine-tuning

## Resumen

QLoRA_fine-tuning es un ajuste fino supervisado del modelo Qwen2.5-0.5B-Instruct, desarrollado por el usuario nassime1 y publicado en Hugging Face. El modelo está especializado en respuesta a preguntas sobre derecho francés mediante QLoRA (cuantización 4-bit NF4 con adaptadores LoRA de rango 8) sobre el conjunto de datos MaziyarPanahi/calme-legalkit-v0.2, un corpus sintético de preguntas y respuestas jurídicas generado por otro LLM. El entrenamiento se monitorizó con MLflow y los pesos resultantes se fusionaron en el modelo base, dando lugar a un checkpoint único de 494.032.768 parámetros.

La relevancia de esta ficha es doble: por un lado, sirve como ejemplo canónico de flujo QLoRA aplicado a un modelo pequeño (0,5B) para un dominio vertical; por otro, ilustra los riesgos de entrenar sobre datos sintéticos en un ámbito de alta sensibilidad como el jurídico. El modelo se distribuye bajo licencia Apache 2.0, con un tamaño de repositorio de 1,0 GB en formato safetensors.

Con 71 descargas y sin likes en el momento de la consulta, se trata de un artefacto experimental de bajo perfil, no de un modelo listo para producción. Su ventana de contexto hereda la del modelo base Qwen2.5-0.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con ajuste QLoRA fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con LoRA r=8; pesos publicados en safetensors (precision original del merge) |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5 con 494 millones de parámetros. Sobre él se aplicó QLoRA: el modelo base se cuantizó a 4 bits en formato NF4 y se entrenaron adaptadores LoRA de rango 8, tras lo cual los adaptadores se fusionaron con los pesos base para producir un checkpoint único. El seguimiento del entrenamiento se realizó con MLflow.

Los datos de entrenamiento provienen de MaziyarPanahi/calme-legalkit-v0.2, un conjunto de preguntas y respuestas sobre derecho francés generado sintéticamente por otro LLM. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO posteriores. La evaluación se realizó sobre 20 ejemplos reservados, midiendo la pérdida únicamente sobre los tokens de respuesta: el modelo base obtuvo loss 1,1598 y perplejidad 3,19, mientras que el modelo ajustado alcanzó loss 0,8913 y perplejidad 2,44. La mejora es modesta y se basa en una muestra muy pequeña.

## Capacidades

- Generación de texto conversacional en francés, con especialización en preguntas y respuestas jurídicas.
- Respuesta estructurada con citación de artículos de ley, según el prompt de sistema recomendado por el autor.
- Reconocimiento explícito de incertidumbre cuando el prompt de sistema se lo indica ("Si tu n'es pas certain, dis-le").
- Herencia de las capacidades generales de Qwen2.5-0.5B-Instruct: generación de texto, respuesta a instrucciones y conversación multi-turno básica.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para el modelo ajustado (el base Qwen2.5-0.5B-Instruct lo soporta, pero el ajuste puede haberlo degradado).
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.
- Capacidades multilingües: limitadas al francés según la etiqueta de idioma declarada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Prototipado de asistentes jurídicos en francés: el modelo puede generar respuestas estructuradas con referencias a artículos de ley, útil para validar interfaces y flujos de producto antes de invertir en modelos mayores.
- Generación de borradores de FAQ legal: a partir de preguntas frecuentes sobre derecho francés, el modelo produce respuestas candidatas que un jurista revisa y corrige.
- Filtrado y clasificación de consultas jurídicas: con un prompt adecuado, puede etiquetar o reformular consultas de usuarios antes de derivarlas a un sistema más capaz.
- Evaluación de pipelines QLoRA: sirve como caso de referencia para medir el impacto de un ajuste de dominio sobre un modelo de 0,5B, comparando pérdida y perplejidad antes y después.
- Despliegue en entornos con recursos muy limitados: al tener menos de 500 millones de parámetros, cabe en CPU y en GPUs de gama baja para demos interactivas.
- Generación de datos sintéticos de dominio: puede emplearse para producir pares pregunta-respuesta jurídicos que luego se filtren y validen manualmente, ampliando un corpus de entrenamiento.
- Educación y divulgación: como ejemplo didáctico de flujo completo QLoRA (cuantización NF4, LoRA r=8, MLflow, merge de adaptadores) en un dominio concreto.

## Benchmarks y rendimiento

Los únicos datos publicados son la evaluación held-out sobre 20 ejemplos del corpus jurídico, con pérdida calculada sobre los tokens de respuesta:

| Modelo | Loss | Perplejidad |
|---|---|---|
| Base (Qwen2.5-0.5B-Instruct) | 1,1598 | 3,19 |
| Fine-tuned (QLoRA) | 0,8913 | 2,44 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (494M parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en 4-bit: por debajo de 0,5 GB para los pesos, apto para GPUs con 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM, e incluso en iGPU con cuantización agresiva.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), llama.cpp y Ollama si se convierte a GGUF, vLLM para serving con throughput.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de decenas de milisegundos por token en GPU consumer y throughput alto en lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QLoRA_fine-tuning (nassime1) | 494M | no disponible | Jurídico francés (sintético) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (según documentación del base) | Generalista, multilingüe | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.500M | 32.768 tokens (según documentación del base) | Generalista, multilingüe | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens (según documentación del base) | Generalista, inglés | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamaño similar; no se dispone de benchmarks comparables publicados para el modelo ajustado más allá de la pérdida held-out sobre 20 ejemplos.

## Limitaciones y advertencias

- Entrenado sobre datos sintéticos generados por otro LLM: las respuestas pueden contener errores jurídicos y números de artículo inventados.
- No constituye asesoramiento legal: toda respuesta debe verificarse contra el texto oficial.
- La evaluación se basa en solo 20 ejemplos, por lo que la mejora de perplejidad (3,19 a 2,44) no es estadísticamente robusta.
- Riesgo elevado de alucinación en citas normativas, precisamente el tipo de error más peligroso en el dominio jurídico.
- El ajuste puede haber degradado capacidades generales del modelo base (tool calling, multilingüismo, razonamiento), no evaluadas tras el fine-tuning.
- Idioma limitado al francés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Licencia Apache 2.0 para el modelo, pero el autor advierte de verificar las licencias del modelo base y del dataset antes de cualquier uso comercial.
- Modelo experimental con 71 descargas y sin likes: no hay evidencia de uso en producción ni validación por terceros.
- No se documenta la longitud de contexto efectiva tras el ajuste; se asume la del base, pero sin confirmación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nassime1/QLoRA_fine-tuning
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/MaziyarPanahi/calme-legalkit-v0.2
