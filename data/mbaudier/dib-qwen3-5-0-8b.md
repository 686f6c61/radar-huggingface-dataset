# mbaudier/dib-qwen3.5-0.8b

## Resumen

dib-qwen3.5-0.8b es una adaptación multimodal del modelo base Qwen3.5-0.8B-Base, publicada por el usuario mbaudier en Hugging Face. Se distribuye con pipeline image-text-to-text, lo que indica que incorpora un codificador visual sobre el modelo de lenguaje de Qwen, y está pensada para tareas de conversación que combinan texto e imagen. El modelo base lo desarrolla el equipo Qwen de Alibaba, y esta variante concreta lo republica un tercero bajo licencia Apache 2.0.

El modelo base Qwen3.5-0.8B pertenece a la familia Qwen3.5, que introduce una arquitectura híbrida con Gated Delta Networks (atención lineal) combinada con atención clásica por puertas, junto con entrenamiento multimodal de fusión temprana y cobertura de 201 idiomas y dialectos. Con 873 millones de parámetros reales según safetensors y 24 capas, es un modelo de escala reducida orientado a prototipado, ajuste fino específico de tarea e investigación.

Su relevancia actual radica en que ofrece capacidades multimodales y de razonamiento en un tamaño que cabe en hardware de consumo, con una ventana de contexto nativa de 262.144 tokens. La ficha se centra en los datos verificables del modelo base y de la variante publicada; varios detalles de la adaptación concreta (composición del dataset de ajuste, idiomas efectivos) no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador visual; híbrida de atención lineal (Gated DeltaNet) y atención clásica con puertas (Gated Attention) |
| Parametros totales | 873.438.784 (según safetensors) |
| Parametros activos | no disponible (la model card menciona MoE disperso en la familia, pero no se confirma para esta variante) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (el repo incluye pesos safetensors y GGUF) |
| Idiomas soportados | 201 idiomas y dialectos según la familia Qwen3.5; idiomas efectivos de esta variante no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una disposición híbrida de 24 capas organizada como 6 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). La Gated DeltaNet usa 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 8 cabezas para Q y 2 para KV con dimensión 256 y RoPE de 64 dimensiones. La dimensión oculta es 1024, la dimensión intermedia de la FFN es 3584, y el embedding de tokens es de 248.320 entradas (con padding), atado a la salida del LM. El modelo se entrenó con multi-token prediction (MTP) en varios pasos.

Según la model card de la familia, Qwen3.5 se entrena con fusión temprana sobre tokens multimodales, alcanzando paridad con Qwen3 en razonamiento, código, agentes y comprensión visual, y superando a los modelos Qwen3-VL en esos benchmarks. El entrenamiento incluye preentrenamiento y postentrenamiento, con escalado de aprendizaje por refuerzo en entornos multiagente y una infraestructura que reporta cerca del 100 por cien de eficiencia de entrenamiento multimodal frente a texto solo. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset de la variante dib.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking y, presumiblemente, modo thinking con etiquetas think (la model card distingue modos Non-Thinking y Thinking en los benchmarks).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con codificador visual integrado.
- Razonamiento matemático y de código, con benchmarks de MMLU-Pro y C-Eval reportados para el modelo base.
- Capacidades multilingües amplias: 201 idiomas y dialectos declarados para la familia.
- Soporte de tool calling y function calling: no confirmado explícitamente para esta variante en la información disponible.
- Soporte de agentes y razonamiento multi-paso: la familia declara entrenamiento con RL en entornos multiagente, aunque no se detalla para la variante de 0,8B.
- Prototipado y ajuste fino específico de tarea, uso previsto declarado por el autor del modelo base.

## Casos de uso

- Prototipado de asistentes multimodales: el modelo acepta imagen y texto en una sola conversación, lo que permite construir demos de atención al cliente que reciben capturas o fotos y responden con contexto, con un coste de inferencia bajo gracias a sus 873 millones de parámetros.
- Ajuste fino específico de dominio: al ser un modelo pequeño con licencia Apache 2.0, es adecuado para fine-tuning sobre datasets propios (soporte técnico, clasificación documental) sin grandes requisitos de GPU.
- Extracción de información de documentos escaneados: combinando el codificador visual con la ventana de 262.144 tokens, puede procesar lotes de páginas y generar resúmenes o campos estructurados en una sola pasada.
- Investigación en arquitecturas híbridas: su mezcla de Gated DeltaNet y Gated Attention lo convierte en un banco de pruebas para estudiar eficiencia de atención lineal frente a atención clásica en modelos pequeños.
- Generación de código asistida en local: con pesos GGUF y despliegue en llama.cpp u Ollama, puede integrarse en entornos de desarrollo sin conexión para autocompletado y explicación de fragmentos.
- Evaluación comparativa de modelos multimodales pequeños: sirve como referencia de línea base en experimentos que midan latencia y calidad frente a modelos de mayor tamaño.
- Despliegue en dispositivos con recursos limitados: su tamaño permite ejecución en GPU de consumo y en CPU con cuantización, útil para aplicaciones de borde con procesamiento de imágenes.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3.5-0.8B en modo Non-Thinking, según la model card:

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado en la información disponible resultados de benchmarks específicos de la variante dib-qwen3.5-0.8b ni de sus capacidades visuales.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 1,8 GB solo para pesos (873 M de parámetros), más overhead de activaciones y del codificador visual; en cuantización de 8 bits, alrededor de 0,9 GB, y en 4 bits, alrededor de 0,5 GB, sin contar el contexto.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090 y A100/H100 son válidas, siendo estas últimas sobredimensionadas para el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6 GB o más; también es viable en CPU con cuantización GGUF.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers según la model card; además, el repo incluye GGUF, lo que habilita llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro (Non-Thinking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dib-qwen3.5-0.8b | 873 M | 262.144 | 29,7 (base) | Apache 2.0 | Hugging Face |
| Qwen3.5-2B | no disponible | no disponible | 55,3 | Apache 2.0 (familia) | Hugging Face |
| Qwen3-1.7B | 1,7 B | no disponible | 40,2 | Apache 2.0 (familia) | Hugging Face |
| Qwen3-4B-2507 | 4 B | no disponible | 69,6 | Apache 2.0 (familia) | Hugging Face |

La comparativa se limita a la familia Qwen por falta de datos de modelos externos en la información disponible; no se dispone de cifras de contexto ni de benchmarks visuales de los modelos alternativos.

## Limitaciones y advertencias

- El modelo base declara explícitamente que, por su escala, está pensado para prototipado, ajuste fino específico y research, no para producción de alta exigencia.
- Riesgo elevado de alucinación y de errores en razonamiento complejo: con 873 M de parámetros y un MMLU-Pro de 29,7, su precisión en conocimiento factual es limitada.
- La variante dib la publica un tercero (mbaudier), no el equipo Qwen; no hay garantías sobre la calidad del ajuste multimodal ni sobre la integridad de los pesos respecto al base.
- No se dispone de información sobre sesgos específicos de esta variante ni sobre la composición de su dataset de ajuste.
- Idiomas efectivos no confirmados: aunque la familia declara 201 idiomas, el rendimiento real de esta variante en castellano u otros idiomas no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y de los componentes visuales incluidos.
- El contexto nativo de 262.144 tokens puede degradar la calidad en los extremos de la ventana y aumentar el consumo de memoria; no hay datos de rendimiento a esa longitud para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mbaudier/dib-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
