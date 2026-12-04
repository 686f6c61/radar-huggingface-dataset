# expedient-ai/CTRL-35B-A3B-MLX

## Resumen

CTRL-35B-A3B-MLX es la cuantización en 4 bits mixtos del modelo CTRL-35B-A3B, un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) desarrollado por expedient-ai sobre la arquitectura Qwen4-35B-A3B de Qwen. El modelo base ha sido post-entrenado para responder preguntas sobre historia documentada a partir del registro fechado, y esta versión MLX está pensada para ejecutarse en Apple Silicon mediante la librería MLX de Apple.

El modelo combina 35B de parámetros totales con 3B activos por token y una ventana de contexto de 1M tokens, lo que lo sitúa en la categoría de MoE de contexto largo con capacidades multimodales (image-text-to-text). Esta variante concreta aplica cuantización afín de 4 bits a los expertos enrutados y a la tabla de n-gramas de 20B parámetros (el "engram"), y de 8 bits a la atención, atención lineal, experto compartido, router, embeddings y cabeza de salida, con un tamaño de grupo de 64.

La relevancia de esta ficha radica en que es una conversión reciente (diciembre de 2026) orientada específicamente al ecosistema MLX, con un peso total de 33,6 GB y una media de 4,79 bits por peso. La arquitectura MoE de Qwen4 aún no está integrada en una versión publicada de mlx-lm, por lo que requiere una pull request abierta para su ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (mezcla de expertos, transformer con atención y atención lineal) |
| Parametros totales | 55.964.571.376 (55,96B según safetensors); 35B nominales según model card |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4-bit afín (expertos enrutados y engram), 8-bit afín (atención, atención lineal, experto compartido, router, embeddings, cabeza de salida), grupo de 64; torre de visión en BF16; media de 4,79 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 33,6 GB en repo |

## Arquitectura y entrenamiento

CTRL-35B-A3B se basa en la arquitectura Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. Incorpora atención estándar y atención lineal, un experto compartido, router y una tabla de n-gramas de 20B parámetros denominada "engram". El modelo es multimodal (image-text-to-text) e incluye una torre de visión que en esta conversión permanece en BF16.

El post-entrenamiento del modelo base se orientó a responder preguntas sobre historia documentada a partir del registro fechado, según indica la model card. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona el uso de datos Arete y Propaganda_Eval de Nous Research como parte del proceso. Esta variante MLX es una cuantización del modelo base, no un reentrenamiento: aplica cuantización afín de 4 y 8 bits según el componente, con tamaño de grupo 64.

## Capacidades

- Generación de texto y razonamiento sobre historia documentada a partir de fuentes fechadas.
- Capacidades de visión: pipeline image-text-to-text, con torre de visión en BF16.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Modo de razonamiento configurable (thinking on/off) con parámetros de muestreo distintos: thinking off temperatura 0.7, top-p 0.8, top-k 20; thinking on 1.0 / 0.95 / 20.
- Razonamiento matemático básico verificado en la validación (por ejemplo, desarrollo de la propiedad distributiva para 17 × 23).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Consulta sobre historia documentada: el modelo se usó para responder preguntas sobre el registro histórico fechado, aprovechando su post-entrenamiento específico y su contexto de 1M tokens para abarcar corpus extensos.
- Análisis de documentos históricos extensos: con 1M tokens de contexto puede procesar archivos, transcripciones o colecciones documentales completas en una sola pasada.
- Asistencia en investigación con fuentes fechadas: útil para investigadores que necesitan contrastar afirmaciones con registros datados, dado el enfoque del post-entrenamiento.
- Procesamiento multimodal de imágenes y texto: el pipeline image-text-to-text permite extraer y razonar sobre información de imágenes junto con texto, por ejemplo en digitalización de archivos.
- Ejecución local en Apple Silicon: esta variante MLX de 33,6 GB está pensada para desplegarse en equipos Mac con memoria unificada suficiente, sin depender de GPUs dedicadas.
- Razonamiento matemático y resolución de problemas: la validación muestra capacidad para desarrollar operaciones paso a paso, útil en entornos educativos o de cálculo asistido.
- Prototipado y experimentación con MoE de contexto largo: investigadores pueden evaluar el comportamiento de un MoE de 35B/3B activos en hardware Apple mediante MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta una validación cualitativa: los pesos cargaron y generaron texto en Linux con el backend CPU de MLX (MLX 0.32.5, mlx-lm desde la pull request #2141); ante la pregunta "What is 17 times 23?", el modelo inició un desarrollo correcto de la propiedad distributiva antes del límite de 48 tokens de la prueba, con un pico de memoria de 33,7 GB. La velocidad en Apple Silicon y la precisión en contexto largo aún no se han medido para esta build.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 33,6 GB y la validación reportó un pico de 33,7 GB en CPU; se requiere al menos esa cantidad de memoria unificada para cargar los pesos.
- GPU recomendadas: no disponible para GPUs dedicadas; esta build está orientada a Apple Silicon (MLX).
- ¿Cabe en GPU de consumo? No disponible; el tamaño de 33,6 GB supera la VRAM de la mayoría de GPUs de consumo, salvo configuraciones de gama alta con suficiente memoria.
- Opciones de despliegue: MLX con mlx-lm (requiere la pull request ml-explore/mlx-lm#2141 mientras no se publique la arquitectura qwen4_moe); para otros formatos existen BF16, GGUF, MLX 8-bit y NPU Q4_0.
- Latencia y throughput: no disponibles; la model card indica que la velocidad en Apple Silicon aún no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| CTRL-35B-A3B-MLX (esta ficha) | 55,96B (35B nominales) | 3B | 1M | Apache-2.0 | MLX safetensors 4-bit mixto |
| CTRL-35B-A3B (BF16) | 35B | 3B | 1M | Apache-2.0 | safetensors BF16 |
| CTRL-35B-A3B-GGUF | 35B | 3B | 1M | Apache-2.0 | GGUF (BF16 a 1-bit) |
| CTRL-35B-A3B-MLX-8bit | 35B | 3B | 1M | Apache-2.0 | MLX safetensors 8-bit |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La arquitectura qwen4_moe no está en una versión publicada de mlx-lm; se requiere la pull request ml-explore/mlx-lm#2141, lo que añade fragilidad al despliegue en producción.
- La velocidad en Apple Silicon y la precisión en contexto largo no se han medido para esta build, por lo que el rendimiento real es incierto.
- El post-entrenamiento está orientado a historia documentada; puede tener un rendimiento inferior en dominios alejados de ese propósito.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en dominios históricos donde la precisión factual es crítica.
- No hay información sobre sesgos conocidos ni sobre cobertura idiomática.
- La cuantización a 4 bits mixtos puede degradar la calidad frente a los pesos BF16, especialmente en tareas sensibles a la precisión numérica.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B del que deriva.
- El pico de memoria de 33,7 GB limita el despliegue a equipos con memoria unificada amplia.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX
- Modelo base: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Pesos BF16 completos: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- GGUF (BF16 a 1-bit): https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit
- NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request mlx-lm#2141: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
