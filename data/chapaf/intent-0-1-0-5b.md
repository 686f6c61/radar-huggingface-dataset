# ChapAF/intent-0.1-0.5b

## Resumen

ChapAF/intent-0.1-0.5b es un modelo decoder-only de 455.933.952 parámetros entrenado por ChapAF mediante el pipeline `first-order-dictionary-learning`. Se distribuye como artefacto de inferencia para la implementación propia `pretraining.model.GPT` del proyecto, y no como un checkpoint nativo de `transformers.AutoModel`. El modelo emplea un tokenizador derivado de `meta-llama/Llama-2-7b-chat-hf` con un vocabulario de 32.000 tokens y una longitud de contexto de 2.048 tokens.

Con 24 capas y un tamaño oculto de 1.152, el modelo está orientado a tareas conversacionales y de razonamiento explícito: el modo de pensamiento está desactivado por defecto y se activa solicitando etiquetas think en el prompt. El repositorio incluye pesos en `safetensors`, una exportación GGUF para llama.cpp y LM Studio, así como el código mínimo de inferencia (`chat.py`) y la configuración exacta de entrenamiento.

Su relevancia radica en que documenta un flujo completo de entrenamiento e inferencia con un modelo pequeño (sub-500M) y código propio, lo que facilita la reproducibilidad y el estudio de técnicas de diccionario de primer orden. No obstante, el propio autor advierte de que la exportación GGUF es una aproximación de compatibilidad con herramientas, ya que el grafo Arcee ReLU-squared de llama.cpp no expone el Q/K RMSNorm que sí aplica el modelo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (implementación `pretraining.model.GPT`); grafo GGUF Arcee ReLU-squared |
| Parametros totales | 455.933.952 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (se distribuye `safetensors` y `model-f16.gguf` en F16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (model.safetensors) y GGUF (model-f16.gguf) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con dimensión oculta de 1.152 y 455.933.952 parámetros. Aplica Q/K RMSNorm, una característica que el autor señala como no expuesta en el grafo Arcee ReLU-squared de llama.cpp, motivo por el cual la exportación GGUF se describe como una aproximación de compatibilidad con herramientas y no como una reproducción numéricamente fiel. Para inferencia exacta debe usarse `model.safetensors` junto con el `chat.py` incluido.

El entrenamiento se realizó mediante el pipeline `first-order-dictionary-learning`, y el checkpoint utiliza el formato de prompt SFT serializado con marcadores de rol `<|system|>`, `<|user|>` y `<|assistant|>`. El tokenizador proviene de `meta-llama/Llama-2-7b-chat-hf` (vocabulario de 32.000 tokens). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El repositorio excluye intencionadamente el estado del optimizador, el estado de rango distribuido, los datos brutos de entrenamiento y los ficheros de W&B.

## Capacidades

- Generación de texto conversacional en modo chat con formato de roles SFT (`<|system|>`, `<|user|>`, `<|assistant|>`).
- Razonamiento explícito mediante modo thinking: desactivado por defecto, se activa solicitando etiquetas think en el prompt.
- Razonamiento multi-turno dentro de una ventana de 2.048 tokens.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso autónomo.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades de visión, audio ni multimodalidad.
- Inferencia con código propio (`chat.py`) y exportación GGUF para llama.cpp/LM Studio.

## Casos de uso

- Asistente conversacional ligero en local: el modelo puede gestionar diálogos multi-turno con el formato de roles SFT y una ventana de 2.048 tokens, adecuado para despliegues en entornos con recursos limitados.
- Estudio de técnicas de diccionario de primer orden: al incluirse el código de entrenamiento y la configuración exacta, sirve como referencia reproducible para investigar este tipo de pipeline.
- Evaluación de razonamiento explícito: el modo thinking permite comparar respuestas con y sin etiquetas think en tareas de razonamiento acotadas.
- Prototipado de pipelines de inferencia propios: el repositorio incluye `pretraining/model.py` y `chat.py`, lo que facilita integrar el modelo en flujos personalizados sin depender de `transformers.AutoModel`.
- Pruebas de compatibilidad con llama.cpp y LM Studio: la exportación GGUF permite validar el comportamiento en herramientas estándar, teniendo en cuenta que es una aproximación al grafo de entrenamiento.
- Experimentos educativos de tokenización: al usar el tokenizador de Llama-2 con 32.000 tokens, resulta útil para estudiar el impacto del vocabulario en modelos pequeños.
- Benchmarking de modelos sub-500M: con 455,9 M de parámetros y contexto de 2.048, puede emplearse como línea base en comparativas de modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 455,9 M de parámetros en F16 ocupa aproximadamente 0,9 GB solo en pesos; no se debe inferir el tamaño de pesos ni la VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del checkpoint es plausible en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: `chat.py` con PyTorch, `transformers`, `safetensors` y `flash-attn`/`liger` si están disponibles; GGUF para llama.cpp y LM Studio (aproximación de compatibilidad).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables suficientes para establecer una comparativa rigurosa. Como referencia estructural, el modelo comparte tokenizador (32.000 tokens) con la familia Llama-2, pero no se han publicado métricas que permitan compararlo con alternativas de tamaño similar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChapAF/intent-0.1-0.5b | 455.933.952 | 2.048 | No disponible | Hugging Face (safetensors + GGUF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La exportación GGUF es una aproximación: el grafo Arcee ReLU-squared de llama.cpp no expone el Q/K RMSNorm del modelo de entrenamiento, por lo que la inferencia con GGUF no es numéricamente fiel. Para resultados fieles debe usarse `model.safetensors` con `chat.py`.
- No es un checkpoint nativo de `transformers.AutoModel`; requiere el código propio incluido en el repositorio.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe.
- Ventana de contexto limitada a 2.048 tokens, lo que restringe tareas que requieran contexto largo.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones publicadas.
- Sesgos conocidos: no disponibles.
- El modo thinking está desactivado por defecto; sin solicitar etiquetas think, el modelo no aplica razonamiento explícito.
- El repositorio excluye datos de entrenamiento, estado del optimizador y ficheros de W&B, lo que limita la auditoría del proceso.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/ChapAF/intent-0.1-0.5b
- Tokenizador de referencia: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
