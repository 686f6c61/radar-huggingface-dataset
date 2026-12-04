# kevinkaus1001/mt_slm_ctx_compress-3b-120k

## Resumen

El modelo `kevinkaus1001/mt_slm_ctx_compress-3b-120k` es un ajuste fino especializado del modelo base `ibm-granite/granite-4.0-h-micro` de IBM, publicado por el usuario kevinkaus1001. Su propósito concreto es la compactación de sesiones de agentes de programación: recibe el registro completo de una sesión de un agente de código (hasta 120.000 tokens, renderizado canónicamente dentro de etiquetas `session`) y genera un resumen estructurado en nueve secciones que cabe dentro de un presupuesto de tokens predefinido.

El modelo parte de un checkpoint previo (`0pentensor/sn129-ctx-compress-granite-2b-s5-final`) y ha sido podado por debajo de los 2.000 millones de parámetros (1.996.019.456 exactamente), manteniendo la arquitectura híbrida MoE del Granite 4.0 H Micro original. Está pensado para participar en la arena `ctx_compress-3b-120k` de Microtensor, un entorno de evaluación que mide la calidad de la compactación de contexto en sesiones largas de agentes.

La relevancia de este modelo radica en su nicho: la gestión eficiente de contexto en agentes autónomos es un problema creciente a medida que las sesiones de programación se alargan. En lugar de truncar el historial, el modelo produce un resumen que preserva la información crítica, lo que permite a los agentes continuar sesiones largas sin desbordar la ventana de contexto. Los datos de evaluación local reportados por el autor muestran una mejora marginal pero consistente sobre el modelo de partida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (granitemoehybrid) |
| Parámetros totales | 1.996.019.456 (≈2B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 120.000 tokens (según el nombre del modelo y la model card) |
| Tipos de cuantización | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `granitemoehybrid` del IBM Granite 4.0 H Micro, un transformer con mezcla de expertos (MoE) e hibridación de capas de atención. Según la model card, la atención de la capa 5 permanece sin cambios respecto al modelo de partida, lo que sugiere que el ajuste fino se concentró en otras capas. El modelo conserva los mismos tensores y archivos que el checkpoint inicial, con la poda aplicada para reducir el total por debajo de los 2.000 millones de parámetros.

El entrenamiento se realizó sobre el checkpoint `0pentensor/sn129-ctx-compress-granite-2b-s5-final` (paso 240 de 240), con un ajuste fino adicional orientado a sesiones largas. La model card referencia registros de entrenamiento en `training/recipe.json` (linaje), `training/data/sources.json` (fuentes de datos), `training/runs/*/metrics.jsonl` (métricas) y `training/finetune.json` (configuración y validación). No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset. La decodificación es greedy, con un máximo de 3.072 tokens nuevos y parada en `<|end_of_text|>`.

## Capacidades

- Compactación de sesiones de agentes de programación: lee sesiones de hasta 120.000 tokens y genera un resumen estructurado en nueve secciones.
- Generación de resúmenes dentro de un presupuesto de tokens controlado (máximo 3.072 tokens nuevos).
- Procesamiento de contexto largo (hasta 120.000 tokens), adecuado para historiales extensos de agentes.
- Especialización en el dominio del código y sesiones de desarrollo de software.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Compactación de sesiones de agentes de código en producción: el modelo resume el historial completo de una sesión de programación (hasta 120.000 tokens) en un resumen de nueve secciones, permitiendo que el agente continúe sin agotar la ventana de contexto. Es adecuado porque está entrenado específicamente para esta tarea y formato.
- Gestión de memoria a largo plazo en asistentes de desarrollo: integrado en un pipeline que, al superar un umbral de tokens, invoca al modelo para comprimir el historial y reinyectarlo como contexto condensado.
- Evaluación comparativa en la arena Microtensor `ctx_compress-3b-120k`: el modelo está diseñado para participar en esta competición, donde se mide la recall limpia y la calidad del resumen frente a otros modelos.
- Fine-tuning posterior para dominios específicos: al ser un modelo pequeño (≈2B) con licencia de envío a Microtensor, puede servir como base para ajustes en compactación de sesiones de otros dominios (por ejemplo, agentes de soporte o de análisis de datos).
- Prototipado rápido en local: su tamaño reducido permite ejecutarlo en una única GPU consumer (RTX 4090 según la evaluación del autor) para experimentar con estrategias de compactación de contexto.
- Investigación sobre poda y ajuste fino de MoE: el modelo documenta el linaje y los registros de entrenamiento, lo que facilita reproducir o estudiar el efecto de la poda por debajo de 2B parámetros en un modelo híbrido.

## Benchmarks y rendimiento

Datos de evaluación local reportados por el autor (RTX 4090, configuración del motor de la arena, evaluador oficial):

| Prueba | Modelo de partida | Este modelo |
|---|---|---|
| 299 originales de dev que cumplen la regla de ítems ocultos (≥40K tokens): recall limpia | 0.965 | 0.976 |
| Mismos 299: bucles / encabezados omitidos | 2 / 1 | 2 / 1 |
| Conjunto H (100 originales + gemelos): recall limpia | 0.959 | 0.975 |
| Runner oficial, 200 ítems de dev (puntuación del validador): rango / cinco condiciones / puntuación del sistema con nuestro harness | 0.985 / pass / 0.545 | 0.989 / pass / 0.560 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.996.019.456 parámetros en bf16, los pesos ocupan aproximadamente 4,0 GB; se recomienda al menos 6-8 GB de VRAM para margen de activaciones y contexto.
- GPU recomendadas: RTX 4090 (el autor reporta evaluación en esta GPU), A100, H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: sí, en RTX 4090 y probablemente en GPUs con 8 GB o más (sujeto a la longitud de contexto efectiva).
- Opciones de despliegue: no se documentan explícitamente; al ser safetensors compatible con transformers, puede servirse con vLLM, TGI o llama.cpp (previa conversión a GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | ≈2B | 120.000 tokens | Recall limpia 0.976 (299 dev) | microtensor-submission | Hugging Face |
| IBM Granite 4.0 H Micro (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| 0pentensor/sn129-ctx-compress-granite-2b-s5-final | ≈2B | no disponible | Recall limpia 0.965 (299 dev) | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: el modelo genera resúmenes; puede omitir o distorsionar información de la sesión original, aunque los datos reportados muestran baja tasa de bucles y encabezados omitidos (2 y 1 sobre 299).
- Limitaciones de contexto o idioma: contexto máximo de 120.000 tokens; idiomas soportados no disponibles.
- Restricciones de licencia: licencia `microtensor-submission` (other), sujeta a los términos en https://www.microtensor.cloud/terms; verificar compatibilidad para uso comercial.
- Caveat para producción: el modelo está especializado en compactación de sesiones de agentes de código; su uso fuera de ese dominio no está validado. La decodificación es greedy con parada en `<|end_of_text|>`, lo que limita la variabilidad de salida.

## Enlaces

- Hugging Face: https://huggingface.co/kevinkaus1001/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Modelo de partida: https://huggingface.co/0pentensor/sn129-ctx-compress-granite-2b-s5-final
- Términos de licencia: https://www.microtensor.cloud/terms
