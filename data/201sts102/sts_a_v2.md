# 201STS102/STS_A_V2

## Resumen

STS_A_V2 es un adaptador LoRA publicado por el usuario 201STS102 sobre el modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, un modelo de arquitectura MoE (Mixture of Experts) de la familia Qwen 3.5 con aproximadamente 0,8B de parámetros totales y 0,6B activos. El adaptador está orientado a tareas en español y se distribuye como pesos PEFT en formato safetensors, con un tamaño de repositorio de 0,3 GB.

El modelo se presenta como la versión V2 de la familia STS_A, sucesora de `STS_A_V1`, y declara métricas propias de evaluación: un 89,67 % en un "examen fijo" y un 84,17 % en una prueba de paráfrasis. No se especifica qué benchmarks estandarizados corresponden a esas cifras ni el conjunto de evaluación empleado.

Su relevancia práctica es limitada pero concreta: permite aplicar un ajuste fino ligero sobre un modelo pequeño y de licencia Apache 2.0 sin necesidad de desplegar el modelo completo, lo que facilita la experimentación en entornos con recursos reducidos. La información pública disponible es escasa (0 descargas, 0 likes, sin pipeline declarado), por lo que debe tratarse como un artefacto experimental más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) heredada del modelo base Qwen3.5; el adaptador es LoRA (PEFT) |
| Parametros totales | ~0,8B en el modelo base (el adaptador LoRA añade solo unos MB) |
| Parametros activos | ~0,6B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card muestra un ejemplo con `load_in_4bit=True`) |
| Idiomas soportados | es (español) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, un modelo de arquitectura Mixture of Experts con unos 0,8B de parámetros totales y 0,6B activos por token. El ajuste se realizó mediante LoRA (Low-Rank Adaptation), técnica que congela los pesos del modelo base e introduce matrices de bajo rango entrenables, reduciendo drásticamente el coste de almacenamiento y cómputo del fine-tuning.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del adaptador. La model card únicamente indica que se trata de un ajuste de la familia STS_A sobre el modelo base y que la versión anterior es `STS_A_V1`. Se mencionan dos métricas propias: 89,67 % en un examen fijo y 84,17 % en paráfrasis, sin detallar la metodología de evaluación.

## Capacidades

- Generación de texto en español, heredada del modelo base Qwen 3.5.
- Ajuste específico orientado a tareas de examen y paráfrasis, según las métricas declaradas por el autor.
- Razonamiento y comprensión de lenguaje natural en español (capacidad inferida del modelo base; no verificada en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al español según la etiqueta de idioma declarada.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de modelos pequeños ajustados: el adaptador permite reproducir y comparar el rendimiento de STS_A_V2 frente a STS_A_V1 sobre el mismo modelo base, útil para investigar el efecto del fine-tuning LoRA en tareas concretas.
- Generación de paráfrasis en español: el modelo declara un 84,17 % en paráfrasis, por lo que puede emplearse en tareas de reescritura de frases o normalización de texto, siempre que se valide con datos propios.
- Prototipado de asistentes en español con recursos limitados: al cargar el modelo base en 4 bits y aplicar el adaptador, es posible ejecutar inferencia en GPUs de consumo para experimentar con respuestas conversacionales.
- Investigación académica sobre PEFT: sirve como ejemplo reproducible de cómo publicar un adaptador LoRA sobre un modelo MoE pequeño con licencia permisiva.
- Pruebas de evaluación tipo examen: el autor reporta una métrica de "examen fijo" del 89,67 %, lo que sugiere su uso en tareas de respuesta a preguntas de opción múltiple o similares, aunque el conjunto de evaluación no está documentado.
- Integración en pipelines de fine-tuning continuado: al ser un adaptador PEFT, puede combinarse con otros adaptadores o servir de punto de partida para nuevos ajustes sobre el mismo modelo base.

## Benchmarks y rendimiento

| Metrica | Resultado | Modelo de referencia |
|---|---|---|
| Examen fijo | 89,67 % | STS_A_V1 (no se reporta valor) |
| Parafrasis | 84,17 % | STS_A_V1 (no se reporta valor) |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores son métricas propias declaradas por el autor sin metodología detallada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene ~0,8B de parámetros; en FP16 ocuparía aproximadamente 1,6 GB, y en 4 bits (como sugiere la model card) alrededor de 0,5-0,7 GB, más el overhead del adaptador LoRA (unos MB).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la model card muestra un ejemplo con `transformers` + `peft` y `load_in_4bit=True`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador PEFT, el despliegue estándar es mediante la librería `peft` sobre el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| STS_A_V2 (adaptador sobre Qwen3.5-0.8B-MoE-A0.6B) | ~0,8B totales / ~0,6B activos | no disponible | Apache 2.0 | Hugging Face (adaptador PEFT) |
| STS_A_V1 | no disponible | no disponible | no disponible | Referenciado en la model card |
| Qwen3.5-0.8B-MoE-A0.6B (modelo base) | ~0,8B totales / ~0,6B activos | no disponible | no disponible | Hugging Face |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (modelos pequeños en español con ajuste LoRA), ya que no se han proporcionado datos de benchmarks ni de otros modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un ajuste sobre un modelo base pequeño, hereda los sesgos del modelo base, que no están documentados en la información proporcionada.
- Riesgo de alucinación: presente, como en cualquier modelo generativo de tamaño reducido (~0,8B); no hay evaluación específica de fidelidad factual.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo está etiquetado únicamente para español, por lo que su rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, que no se detalla en la información disponible.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin pipeline declarado y sin documentación de evaluación estandarizada; las métricas reportadas (89,67 % y 84,17 %) carecen de metodología pública. No se recomienda su uso en producción sin validación propia.
- El adaptador requiere cargar el modelo base por separado; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/201STS102/STS_A_V2
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
