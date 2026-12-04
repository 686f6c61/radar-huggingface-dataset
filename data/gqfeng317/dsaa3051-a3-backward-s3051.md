# gqfeng317/dsaa3051-a3-backward-s3051

## Resumen

`gqfeng317/dsaa3051-a3-backward-s3051` es un adaptador LoRA de rango 8 publicado por el usuario gqfeng317 sobre el modelo base `meta-llama/Llama-2-7b-chat-hf`. Se trata de un ajuste fino con PEFT orientado a una tarea muy concreta: generar la instrucción del usuario a partir de la respuesta del asistente, es decir, invertir el par instrucción-respuesta. El adaptador se entrena únicamente sobre las proyecciones query y value del transformer, manteniendo el backbone congelado en cuantización NF4.

El modelo resuelve un problema de ingeniería inversa de datos: dado un texto de respuesta, reconstruir una instrucción plausible que lo hubiera provocado. Es útil para aumentar datasets de instrucciones a partir de corpus de respuestas, para auditar conversaciones o para generar pares sintéticos de entrenamiento. Su relevancia es limitada y académica: se publica como artefacto de un curso (DSAA 3051) y no como un modelo de propósito general.

El tamaño del repositorio es de 0,0 GB, coherente con un adaptador LoRA de rango 8 sobre un modelo de 7B. No se declaran idiomas soportados en la información disponible, aunque hereda las capacidades del modelo base Llama 2 Chat. La licencia es la Llama 2 Community License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 2 7B Chat |
| Parametros totales | 7B en el modelo base; el adaptador LoRA es de rango 8 (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Llama 2 7B Chat, 4.096 tokens según la arquitectura original) |
| Tipos de cuantizacion | backbone entrenado en NF4; el adaptador se distribuye en safetensors; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8 exclusivamente sobre las proyecciones query y value de la atención del modelo Llama 2 7B Chat. El backbone permaneció congelado durante el entrenamiento en cuantización NF4, una técnica de cuantización de 4 bits con normalización por bloques que reduce el uso de memoria. El checkpoint base original en formato Meta se obtuvo del repositorio de ModelScope `shakechen/Llama-2-7b-chat`, revisión `3c37a997791da6d9d7330c4d20e49987e3e233e5`.

El conjunto de entrenamiento consta de 9.844 pares distintos de primer turno extraídos de OpenAssistant-Guanaco. La formulación de la tarea invierte el orden habitual: la respuesta del asistente se usa como entrada y la instrucción del usuario como objetivo. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación adicionales; el ajuste es supervisado sobre la tarea de inversión.

## Capacidades

- Generación de instrucciones a partir de respuestas: dada una respuesta, el adaptador produce una instrucción de usuario plausible.
- Generación de texto conversacional heredada del modelo base Llama 2 7B Chat.
- Especialización en pares de primer turno (single-turn), no en conversaciones multi-turno.
- Capacidades multilingües: no disponibles en la información proporcionada; dependen del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Aumento de datasets de instrucciones: a partir de un corpus de respuestas existente, generar instrucciones candidatas para construir pares sintéticos de entrenamiento, aprovechando que el adaptador invierte el par respuesta-instrucción.
- Auditoría de conversaciones: reconstruir la instrucción que probablemente originó una respuesta registrada, útil para análisis de logs o revisión de calidad de asistentes.
- Generación de datos para evaluación: crear instrucciones de referencia a partir de respuestas de referencia y comparar la salida de otros modelos frente a ellas.
- Investigación académica sobre inversión de pares: estudiar hasta qué punto un modelo pequeño puede recuperar la instrucción original a partir de la respuesta, como línea de trabajo en el curso DSAA 3051.
- Prototipado de pipelines de datos: integrar el adaptador en un flujo PEFT sobre Llama 2 7B Chat para experimentar con la generación inversa antes de invertir en un modelo mayor.
- Filtrado de corpus: detectar respuestas que no encajan con una instrucción dada generando la instrucción inversa y midiendo la discrepancia semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es de rango 8 y ocupa muy poco espacio; el modelo base Llama 2 7B Chat en precisión completa requiere del orden de 14 GB en FP16 y aproximadamente 4-5 GB en cuantización NF4 o GGUF de 4 bits.
- GPU recomendadas: A100 o H100 para despliegue en FP16 con throughput alto; RTX 4090 (24 GB) para FP16 sin problemas; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB usando cuantización de 4 bits (RTX 3060, RTX 4060 Ti, etc.), y en 16 GB o más en FP16.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el modelo base; llama.cpp u Ollama si se fusiona el adaptador y se convierte a GGUF; vLLM o TGI si se fusiona el adaptador en el modelo base y se sirve en FP16.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gqfeng317/dsaa3051-a3-backward-s3051 | 7B (base) + LoRA rango 8 | no disponible | Inversión instrucción-respuesta | llama2 | Hugging Face, 21 descargas |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4.096 tokens | Chat general | llama2 | Hugging Face, ampliamente disponible |
| Adaptadores LoRA comunitarios sobre Llama 2 7B Chat | 7B (base) + LoRA | depende del base | Variable según dataset | llama2 | Hugging Face, disponibilidad variable |

No se dispone de datos de rendimiento comparativo para este adaptador frente a alternativas de la misma tarea.

## Limitaciones y advertencias

- Especialización estrecha: entrenado solo para invertir pares de primer turno; su rendimiento en conversaciones multi-turno o en tareas generales no está caracterizado.
- Riesgo de alucinación: al generar instrucciones a partir de respuestas, puede producir instrucciones plausibles pero no fieles a la original.
- Sesgos: hereda los sesgos del dataset OpenAssistant-Guanaco y del modelo base Llama 2 7B Chat; no se documentan evaluaciones de sesgo.
- Idiomas: no se declaran idiomas soportados; el comportamiento fuera del inglés no está verificado.
- Licencia: Llama 2 Community License, con restricciones para uso comercial y obligaciones de atribución; debe revisarse LICENSE.txt antes de cualquier despliegue en producción.
- Artefacto académico: publicado como entrega de un curso (DSAA 3051), con 21 descargas y 0 likes; no hay garantía de mantenimiento ni soporte.
- Tamaño del repositorio de 0,0 GB: conviene verificar la integridad de los ficheros del adaptador antes de cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gqfeng317/dsaa3051-a3-backward-s3051
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio ModelScope del checkpoint original: https://www.modelscope.cn/models/shakechen/Llama-2-7b-chat
- Licencia Llama 2: https://ai.meta.com/llama/license/
