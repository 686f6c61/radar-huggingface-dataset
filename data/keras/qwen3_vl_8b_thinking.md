# keras/qwen3_vl_8b_thinking

## Resumen

Qwen3-VL 8B Thinking es un modelo denso de visión-lenguaje de la familia Qwen3-VL, desarrollado por el equipo Qwen de Alibaba Cloud y publicado en el Hub de Keras por el equipo de Keras. Combina un codificador visual de resolución nativa con un decodificador de texto Qwen3, de modo que un único modelo procesa texto, imágenes de cualquier resolución y vídeo. Esta variante "Thinking" razona paso a paso antes de emitir la respuesta final, a diferencia de la variante Instruct, que responde directamente.

El checkpoint aquí descrito (`keras/qwen3_vl_8b_thinking`) es la conversión oficial a KerasHub del preset de 8B, con 8,77 mil millones de parámetros, un decodificador de 36 capas y un codificador visual de 27 capas, cargado en bfloat16. La familia completa abarca presets de 2B, 4B, 8B y 32B, cada uno en variante Instruct y Thinking.

Su relevancia radica en que ofrece comprensión multimodal (imagen y vídeo) con razonamiento explícito en un tamaño que cabe en una sola GPU de 80 GB en bf16 y que puede cuantizarse para GPUs de consumo. La integración con KerasHub permite cargarlo, inferir y ajustar con LoRA desde el mismo código en backends JAX, TensorFlow o PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal: codificador visual de resolución nativa + decodificador de texto Qwen3 |
| Parámetros totales | 8,77B |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada (los presets se cargan en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y código Keras) |
| Formato de pesos | KerasHub (preset cargable con `from_preset`), bfloat16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos torres: un codificador visual de 27 capas que procesa imágenes a resolución nativa (sin reescalado fijo) y un decodificador de texto de 36 capas basado en Qwen3. Los tokens visuales se inyectan en la secuencia de texto mediante marcadores especiales (`vision_start_token`, `image_token`/`video_token`, `vision_end_token`), lo que permite intercalar imágenes, fotogramas de vídeo y texto en un mismo prompt. Para vídeo, el modelo acepta una secuencia de fotogramas decodificados junto con la tasa de fotogramas (`video_fps`).

La variante Thinking incorpora razonamiento paso a paso antes de la respuesta, con etiquetas think en la generación. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El ajuste fino con LoRA está soportado directamente desde KerasHub (`backbone.enable_lora(rank=...)`).

## Capacidades

- Generación de texto y razonamiento paso a paso (variante Thinking).
- Comprensión de imágenes a resolución nativa, incluidas imágenes de alta resolución.
- Comprensión de vídeo a partir de fotogramas decodificados y tasa de fotogramas.
- Procesamiento conjunto de texto, imagen y vídeo en un mismo prompt.
- Generación por lotes (batched prompts).
- Ajuste fino con LoRA desde KerasHub.
- Ejecución multi-backend (JAX, TensorFlow, PyTorch) gracias a Keras 3.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Descripción y análisis de imágenes en pipelines de accesibilidad: el modelo recibe una imagen a resolución nativa y genera descripciones detalladas, útil para alt-text automático en plataformas de contenido.
- Inspección visual de documentos y capturas: al procesar imágenes sin reescalado fijo, puede leer texto en capturas de pantalla, diagramas y documentos escaneados dentro de un flujo de extracción de información.
- Análisis de vídeo para moderación o resumen: con soporte de secuencias de fotogramas y `video_fps`, se puede resumir o clasificar contenido audiovisual en lotes.
- Asistente técnico con razonamiento explícito: la variante Thinking muestra el razonamiento antes de responder, lo que facilita la auditoría de respuestas en entornos educativos o de soporte técnico.
- Prototipado e investigación en Keras: cargar el preset con `from_preset` y ajustar con LoRA permite experimentar con visión-lenguaje sin salir del ecosistema Keras y con backend intercambiable.
- Evaluación comparativa de variantes Instruct frente a Thinking: al compartir arquitectura y tamaño con `qwen3_vl_8b_instruct`, sirve para medir la ganancia de razonamiento explícito en tareas visuales.
- Despliegue en una sola GPU de 80 GB: los 8,77B parámetros en bf16 (unos 17,5 GB de pesos) dejan margen para caché KV y lotes moderados en A100/H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 17,5 GB solo para pesos (tamaño del repo: 17,5 GB), más caché KV y activaciones; en la práctica se recomienda al menos 24-32 GB para inferencia cómoda.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para bf16 sin cuantizar; RTX 4090 (24 GB) puede ser ajustada en bf16 y más holgada con cuantización.
- GPU de consumo: cabe en RTX 4090 y, con cuantización, potencialmente en GPUs de 16 GB; no se dispone de datos de cuantización publicados en esta ficha.
- Despliegue: KerasHub con backend JAX, TensorFlow o PyTorch; no se documentan en la información proporcionada integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL 8B Thinking (este) | 8,77B | no disponible | Texto, imagen, vídeo | Apache 2.0 | KerasHub / HF |
| Qwen3-VL 8B Instruct | 8,77B | no disponible | Texto, imagen, vídeo | Apache 2.0 | KerasHub / HF |
| Qwen3-VL 4B Thinking | 4,44B | no disponible | Texto, imagen, vídeo | Apache 2.0 | KerasHub / HF |
| Qwen3-VL 32B Thinking | 33,36B | no disponible | Texto, imagen, vídeo | Apache 2.0 | KerasHub / HF |

No se dispone de datos de benchmarks ni de modelos de otros fabricantes en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo en la documentación proporcionada.
- Riesgo de alucinación inherente a los modelos generativos; la variante Thinking puede producir cadenas de razonamiento plausibles pero incorrectas.
- Longitud de contexto e idiomas soportados no documentados en la información disponible; conviene verificarlos antes de usos con prompts largos o idiomas distintos del inglés.
- Aunque la licencia de pesos y código es Apache 2.0, deben revisarse los términos del repositorio original de Qwen para usos comerciales concretos.
- El modelo requiere gestión explícita de tokens especiales de visión (`vision_start_token`, `image_token`, `video_token`) en el prompt; un formateo incorrecto degrada la salida.
- El soporte de tool calling y de agentes no está confirmado en la información disponible.
- La conversión a KerasHub puede no reproducir exactamente el comportamiento del checkpoint original de Qwen; validar antes de producción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/keras/qwen3_vl_8b_thinking)
- [Model card de Qwen3-VL (2B Instruct)](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct)
- [Repositorio Qwen3-VL en GitHub](https://github.com/QwenLM/Qwen3-VL)
- [Licencia Apache 2.0 de Qwen3-VL](https://github.com/QwenLM/Qwen3-VL/blob/main/LICENSE)
- [Licencia Apache 2.0 de KerasHub](https://github.com/keras-team/keras-hub/blob/master/LICENSE)
- [Guía de inicio de KerasHub](https://keras.io/guides/keras_hub/getting_started/)
- [Guía de publicación de modelos en KerasHub](https://keras.io/guides/keras_hub/upload/)
- [Keras](https://keras.io/)
- [Keras 3: multi-backend](https://keras.io/keras_3/)
