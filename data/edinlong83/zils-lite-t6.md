# edinlong83/zils-lite-t6

## Resumen

zils-lite-t6 es un fine-tune del modelo Qwen/Qwen3.5-0.8B publicado por el usuario edinlong83 en Hugging Face, orientado a tareas de extracción de características y toma de decisiones dentro de la subred Zils (Bittensor SN127). El modelo se presenta como un "cuerpo de decisión d3-lite", es decir, un componente especializado que evalúa filas de decisión en el contexto de esa subred, y no como un modelo conversacional de propósito general. Con 852.985.920 parámetros, se sitúa en la gama de modelos pequeños, lo que facilita su despliegue en hardware modesto.

El modelo parte del "soup" del pool de Zils, definido como el promedio uniforme de dos fine-tunes previos de Qwen3.5-0.8B (joamCriff123/zils-lite-l1125a y joamCriff123/zils-lite-l1123q, ambos con licencia Apache-2.0), sobre el que se aplica una actualización LoRA de rango 16 entrenada con filas de decisión y fusionada en los pesos finales. Esta construcción por promediado de pesos y fusión de LoRA es característica de los modelos de competición en subredes de Bittensor, donde el objetivo es mejorar una métrica de decisión concreta más que ofrecer un asistente general.

La relevancia de este modelo es acotada: interesa a quienes participan en la subred Zils o investigan estrategias de model merging y fine-tuning con LoRA sobre modelos pequeños. No está pensado como sustituto de un LLM generalista, y su pipeline declarado (feature-extraction) refleja ese uso como extractor o evaluador más que como generador de texto libre. La información pública disponible es escasa y no incluye datos de entrenamiento detallados, benchmarks ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B), con código personalizado (custom_code) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 850 millones de parámetros. La construcción descrita en la model card combina dos etapas: primero, un promediado uniforme de pesos (model soup) de dos fine-tunes del pool de Zils (zils-lite-l1125a y zils-lite-l1123q); segundo, un ajuste LoRA de rango 16 entrenado sobre "filas de decisión" y fusionado posteriormente en los pesos. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El repositorio incluye código personalizado (etiqueta custom_code) y declara compatibilidad con endpoints, lo que sugiere que el autor añadió una capa o cabecera específica para la tarea de decisión sobre el modelo base. No hay información pública sobre innovaciones técnicas adicionales, como decodificación especulativa o atención lineal, ni sobre la longitud de contexto efectiva tras el fine-tune.

## Capacidades

- Extracción de características: el pipeline declarado es feature-extraction, por lo que el modelo está orientado a producir representaciones o puntuaciones, no texto libre.
- Toma de decisiones: entrenado sobre filas de decisión para la subred Zils (Bittensor SN127), evaluando o clasificando decisiones según el criterio de esa subred.
- Modelo de base pequeño: al derivar de Qwen3.5-0.8B, hereda potencialmente capacidades lingüísticas básicas del modelo original, aunque no se documentan.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Participación en la subred Zils (Bittensor SN127): el modelo se usaría como cuerpo de decisión para evaluar o puntuar filas de decisión dentro del mecanismo de consenso de la subred, aprovechando su entrenamiento específico sobre ese tipo de datos.
- Investigación en model merging: sirve como ejemplo reproducible de promediado de pesos más fusión de LoRA de rango 16 sobre un modelo de 0,85 B, útil para estudiar cómo afecta el soup a la métrica objetivo.
- Extracción de características en pipelines ligeros: al declarar feature-extraction, puede integrarse como extractor de embeddings en tareas de clasificación o ranking donde un modelo de 850 M sea suficiente.
- Evaluación de decisiones en entornos de competición: útil para comparar estrategias de fine-tune en subredes de Bittensor, midiendo si el cuerpo d3-lite mejora respecto a sus predecesores l1125a y l1123q.
- Despliegue en hardware de gama baja: con 0,85 B de parámetros y pesos safetensors de 1,7 GB, puede ejecutarse en GPUs de consumo para pruebas de inferencia o validación de decisiones.
- Reproducción de experimentos de fine-tune: investigadores pueden partir de este modelo para aplicar nuevas LoRA sobre filas de decisión y comparar resultados con el soup original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 1,7 GB de pesos más overhead de activaciones, alrededor de 2-3 GB; en cuantización de 8 bits, en torno a 1 GB; en 4 bits, menos de 1 GB (estimaciones a partir del tamaño del repo, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (librería declarada); al incluir custom_code, es necesario confiar en el código del repositorio o revisarlo antes de cargar. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-t6 | 852.985.920 | no disponible | Apache-2.0 | Hugging Face (22 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | no disponible en la información | Hugging Face |
| joamCriff123/zils-lite-l1125a | no disponible | no disponible | Apache-2.0 | Hugging Face |
| joamCriff123/zils-lite-l1123q | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos.

## Limitaciones y advertencias

- Especialización estrecha: entrenado sobre filas de decisión de la subred Zils, su uso fuera de ese contexto no está validado y podría degradarse.
- Código personalizado: la etiqueta custom_code implica que la carga requiere ejecutar código del repositorio; conviene auditar el código antes de usarlo en producción.
- Idiomas no declarados: no hay información sobre cobertura lingüística, por lo que no se recomienda asumir soporte multilingüe.
- Sin benchmarks: no hay evidencia pública de rendimiento que respalde su calidad frente a alternativas.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un fine-tune de un modelo pequeño, es probable que herede limitaciones del base.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las atribuciones de los modelos upstream indicadas en LICENSE y NOTICE.
- Contexto desconocido: se desconoce la longitud de contexto efectiva, lo que limita su uso en tareas de contexto largo.
- Madurez: creado y actualizado el mismo día (2026-11-30), con 22 descargas y 0 likes; no hay señales de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edinlong83/zils-lite-t6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Upstream 1: https://huggingface.co/joamCriff123/zils-lite-l1125a
- Upstream 2: https://huggingface.co/joamCriff123/zils-lite-l1123q
- Subred Zils (Bittensor SN127): no disponible (no se proporciona enlace directo en la información)
