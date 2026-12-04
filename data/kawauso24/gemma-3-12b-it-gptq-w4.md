# kawauso24/gemma-3-12b-it-GPTQ-W4

## Resumen

gemma-3-12b-it-GPTQ-W4 es una cuantización de 4 bits del modelo google/gemma-3-12b-it, publicada por el usuario kawauso24. El modelo base es un transformer multimodal de Google (familia Gemma 3) orientado a generación de texto e imagen-texto a texto, con 12.187.325.040 parámetros reales según los pesos en safetensors. Esta versión aplica GPTQ con pesos enteros simétricos de 4 bits y activaciones en BF16, reduciendo el checkpoint a 8,5 GB.

La relevancia de esta ficha es práctica: permite desplegar un modelo de 12B en hardware con menos VRAM que la versión BF16 original, manteniendo la licencia Gemma y la compatibilidad con transformers y vLLM. No es un modelo nuevo ni un fine-tune: es una conversión de pesos cuyo interés está en el ahorro de memoria y en la facilidad de servir con vLLM (`vllm serve kawauso24/gemma-3-12b-it-GPTQ-W4`).

La información publicada por el autor es muy escasa: no hay datos de benchmarks, idiomas declarados ni detalles sobre el proceso de calibración más allá de los parámetros de GPTQModel. Todo lo que se indica a continuación sobre capacidades y arquitectura proviene del modelo base y debe tratarse como herencia de este, no como una validación independiente de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 3), derivada de google/gemma-3-12b-it |
| Parametros totales | 12.187.325.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | GPTQ-W4: pesos enteros simetricos de 4 bits, group size 128, sin act-order, activaciones BF16 |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (GPTQ), libreria transformers |

## Arquitectura y entrenamiento

El modelo es una cuantización GPTQ del checkpoint google/gemma-3-12b-it en la revisión `96b6f1eccf38110c56df3a15bffe176da04bfd80`. La conversión se realizó con GPTQModel 7.8.0, usando 128 muestras de allenai/c4 (inglés, revisión `1588ec45`), semilla 42 y secuencias de hasta 2048 tokens. Los pesos quedan en 4 bits simétricos con group size 128 y sin act-order, mientras que las activaciones se mantienen en BF16. El autor documenta una verificación `VERIFIED`: guardado, recarga en un proceso separado, confirmación de capas cuantizadas en tiempo de ejecución y una generación de prueba.

No se proporciona información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) ni sobre innovaciones técnicas específicas. La arquitectura subyacente es la de Gemma 3 12B, un transformer multimodal de la familia Gemma, pero esta ficha no puede aportar detalles verificados más allá de lo que declara el autor de la cuantización.

## Capacidades

- Generación de texto conversacional, heredada del modelo base instruct.
- Procesamiento imagen-texto a texto (pipeline image-text-to-text en los tags del repo).
- Razonamiento y respuesta a instrucciones, según el comportamiento del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para esta cuantización.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 12B en GPUs con VRAM limitada: la cuantización a 4 bits reduce el checkpoint a 8,5 GB, lo que permite servir el modelo en una sola GPU de 16-24 GB en lugar de requerir el espacio de la versión BF16.
- Servicio de chat conversacional con vLLM: el autor documenta el comando `vllm serve kawauso24/gemma-3-12b-it-GPTQ-W4`, por lo que es adecuado para endpoints compatibles con text-generation-inference y APIs de chat.
- Prototipado de asistentes con entrada de imagen: al conservar el pipeline image-text-to-text del modelo base, puede usarse para responder preguntas sobre imágenes en entornos de desarrollo con recursos ajustados.
- Evaluación comparativa de cuantizaciones: útil para medir la pérdida de calidad de GPTQ-W4 frente al modelo BF16 en tareas concretas antes de adoptarlo en producción.
- Inferencia en estaciones de trabajo con una RTX 4090: el tamaño del checkpoint (8,5 GB) deja margen para el contexto y el runtime en 24 GB de VRAM, aunque el rendimiento real no está documentado.
- Experimentación académica con modelos multimodales de tamaño medio: permite reproducir experimentos con Gemma 3 12B sin acceso a clústeres de GPUs de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 8,5 GB; con activaciones BF16, caché KV y overhead del runtime, se recomienda al menos 16 GB de VRAM para contextos moderados y 24 GB para contextos largos (estimación, no dato del autor).
- GPU recomendadas: no hay recomendaciones publicadas por el autor. Por tamaño, encaja en A100 40/80 GB, H100, L40S y RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y RTX 3090 (24 GB); en GPUs de 16 GB el margen depende de la longitud de contexto.
- Opciones de despliegue: vLLM (documentado por el autor), transformers con GPTQModel; llama.cpp, Ollama y TGI no están confirmados para este formato GPTQ concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kawauso24/gemma-3-12b-it-GPTQ-W4 | 12,19 B | no disponible | GPTQ-W4 | gemma | Hugging Face |
| google/gemma-3-12b-it | 12,19 B | no disponible en esta ficha | BF16 | gemma | Hugging Face |
| Otras cuantizaciones de Gemma 3 12B (AWQ, GGUF) | 12,19 B | no disponible | AWQ, GGUF, etc. | gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización GPTQ-W4 puede introducir degradación de calidad frente al modelo BF16; el autor no publica evaluaciones que la cuantifiquen.
- La calibración se hizo solo con muestras en inglés de allenai/c4, lo que puede afectar de forma desigual a otros idiomas.
- No se declaran idiomas soportados; el comportamiento multilingüe no está verificado para esta versión.
- Riesgo de alucinación inherente al modelo base; no hay evaluación específica para esta cuantización.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a dichos términos y a la Gemma Prohibited Use Policy.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan requisitos de hardware, latencia ni benchmarks; cualquier estimación de despliegue debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kawauso24/gemma-3-12b-it-GPTQ-W4
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Dataset de calibración: https://huggingface.co/datasets/allenai/c4
