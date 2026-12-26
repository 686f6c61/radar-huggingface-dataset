# Ash-Eriga/Qwen4-35B-A3B-Thinkingless

## Resumen

Qwen4-35B-A3B-Thinkingless es una variante de razonamiento acelerado del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos y 40 capas. La desarrolla el usuario Ash-Eriga mediante Weight-Space Programming (WSP) en espacio de pesos, un método sin entrenamiento que aplica una actualización rank-1 de forma cerrada sobre siete matrices `shared_expert.down_proj` (capas 22, 23, 24, 26, 27, 29 y 30). No hay SFT, DPO ni RL.

El objetivo es mejorar la eficiencia en el eje tokens-calidad: con `reasoning_effort = high`, el modelo alcanza un 84,85 % en GPQA-Diamond (n = 198, BF16, límite de 64k) con una media de 4.423 tokens totales, frente al 82,32 % y 5.670 tokens de la variante base en esfuerzo `low`, y con un 36,1 % menos de tokens que la base en esfuerzo `high` (87,37 % con 6.921 tokens, p = 0,359). Es relevante porque la edición se integra directamente en los pesos BF16 para servir el modelo sin cambios adicionales, y se distribuyen también adaptadores PEFT y GGUF independientes en el directorio `adapters/`.

El pipeline declarado es image-text-to-text y el repositorio ocupa 113,7 GB, con 971 descargas y 20 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas), con expertos compartidos (`shared_expert`) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | No disponible en la informacion proporcionada (las evaluaciones usan un limite de 64k) |
| Tipos de cuantizacion | BF16 nativo; adaptadores GGUF incluidos en `adapters/` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), GGUF y adaptadores PEFT/LoRA |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 35B parámetros totales y 3B activos por token. Sobre él, la variante Thinkingless aplica Weight-Space Programming: una actualización rank-1 de forma cerrada, escalonada por etapas, sobre siete matrices `shared_expert.down_proj` en las capas 22, 23, 24, 26, 27, 29 y 30. No se ejecutó ningún paso de gradiente, ni SFT, ni DPO, ni RL; la edición queda fusionada en los pesos BF16 para servir directamente, y se ofrecen adaptadores PEFT y GGUF como alternativa para cargar sobre el modelo base.

No se proporciona información sobre el dataset de entrenamiento del modelo base ni sobre el proceso de alineación. La configuración recomendada de inferencia es `reasoning_effort = "high"` con `temperature=1.0`, `top_p=0.95` y `top_k=20`. Las evaluaciones se realizaron en BF16 completo con semillas emparejadas en los esfuerzos `low`, `high` y `xhigh`, y el modelo usa etiquetas think para el modo de razonamiento.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (`low`, `high`, `xhigh`) y etiquetas think.
- Procesamiento multimodal image-text-to-text, según el pipeline declarado.
- Modo Thinkingless: razonamiento con menos tokens para un nivel de esfuerzo dado.
- Compatible con despliegue directo en vLLM, SGLang y transformers.
- Adaptadores PEFT/LoRA y GGUF incluidos para cargar sobre el modelo base.
- Uso de `llama.cpp` facilitado por los artefactos GGUF.
- Capacidades de tool calling, agentes o multilingüismo: no documentadas en la información proporcionada.

## Casos de uso

- Razonamiento científico con presupuesto de tokens ajustado: en GPQA-Diamond con esfuerzo `high` obtiene 84,85 % con una media de 4.423 tokens totales, lo que reduce coste de inferencia en tareas de QA experto.
- Servicio en producción con vLLM o SGLang: al estar la edición fusionada en BF16, se sirve con `vllm serve Ash-Eriga/Qwen4-35B-A3B-Thinkingless --dtype bfloat16` sin pasos extra.
- Despliegue en entornos con recursos limitados: los 3B parámetros activos reducen el coste compute por token, y los adaptadores GGUF permiten usar `llama.cpp`.
- Aplicaciones multimodales: el pipeline image-text-to-text permite tareas de pregunta-respuesta sobre imágenes.
- Evaluación comparativa de métodos WSP: útil como referencia para investigar ediciones en espacio de pesos sin entrenamiento, con adaptadores PEFT separados en `adapters/`.
- Razonamiento con esfuerzo ajustable: la API de `reasoning_effort` permite elegir entre calidad y latencia según el caso.

## Benchmarks y rendimiento

Evaluaciones en BF16 con semillas emparejadas, límite de 64k tokens:

| Benchmark | Variante | Resultado | Tokens medios |
|---|---|---|---|
| GPQA-Diamond (n = 198) | Thinkingless, esfuerzo high | 84,85 % | 4.423 |
| GPQA-Diamond (n = 198) | Base, esfuerzo low | 82,32 % | 5.670 |
| GPQA-Diamond (n = 198) | Base, esfuerzo high | 87,37 % | 6.921 |

Thinkingless con esfuerzo `high` supera a la base en esfuerzo `low` en +2,53 pp con un 22,0 % menos de tokens, y reduce un 36,1 % los tokens frente a la base en esfuerzo `high`, con p = 0,359. La model card menciona gráficas adicionales de LiveCodeBench v6 y benchmarks de presupuesto fijo, pero no incluye sus valores numéricos en el texto disponible.

## Requisitos de hardware

- No se proporcionan estimaciones de VRAM en la información disponible. El repositorio ocupa 113,7 GB, coherente con pesos BF16 de 35B parámetros más adaptadores.
- GPU recomendadas: no disponibles en la información proporcionada.
- No se confirma si cabe en GPU de consumo; con 3B parámetros activos el coste compute es menor, pero los pesos totales exigen memoria.
- Opciones de despliegue documentadas: vLLM, SGLang, transformers y `llama.cpp` (mediante GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA-Diamond (high) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Thinkingless | 35B totales / 3B activos | No disponible (evaluado a 64k) | 84,85 % (4.423 tokens) | Apache 2.0 | Hugging Face, vLLM, SGLang, transformers, GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | 87,37 % (6.921 tokens) | No disponible | Hugging Face |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- En GPQA-Diamond la base en esfuerzo `high` obtiene mayor precisión (87,37 % frente a 84,85 %); la ganancia de Thinkingless es de eficiencia en tokens, no de precisión máxima.
- La diferencia de tokens frente a la base en `high` tiene p = 0,359, por lo que no es estadísticamente significativa con n = 198.
- La edición solo afecta a 7 de las 40 capas, en `shared_expert.down_proj`; el impacto en dominios distintos de los evaluados no está documentado.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados.
- Licencia Apache 2.0 en el repositorio de la variante; no consta la licencia del modelo base en la información disponible, conviene verificarla.
- El recuento de parámetros no está verificado y el tamaño del repo (113,7 GB) no debe usarse para inferir VRAM.
- Los adaptadores en `adapters/` son opcionales; la ruta recomendada es servir el modelo fusionado.

## Enlaces

- Hugging Face: https://huggingface.co/Ash-Eriga/Qwen4-35B-A3B-Thinkingless
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
