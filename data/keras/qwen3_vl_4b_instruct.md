# keras/qwen3_vl_4b_instruct

## Resumen

Qwen3-VL 4B Instruct es la variante de instrucciones del modelo denso de visión-lenguaje de 4.440 millones de parámetros de la familia Qwen3-VL, desarrollada por el equipo Qwen de Alibaba Cloud. Empareja un codificador visual de resolución nativa de 24 capas con un decodificador de texto Qwen3 de 36 capas, lo que permite procesar texto, imágenes de cualquier resolución y vídeo con un único modelo. La versión publicada aquí es un port a KerasHub realizada por el equipo de Keras, que permite cargar los pesos originales mediante la API de Keras 3 con backend JAX, PyTorch o TensorFlow.

El modelo resulta relevante porque ofrece capacidades multimodales (imagen y vídeo) en un tamaño de 4B que cabe en GPUs de consumo con cuantización, y porque KerasHub facilita su integración en flujos de trabajo de Keras, incluyendo ajuste fino con LoRA. La variante Instruct responde directamente, sin cadena de razonamiento explícita, lo que reduce la latencia frente a la variante Thinking del mismo tamaño.

Los pesos originales se publican bajo licencia Apache 2.0, y el código de modelo de Keras también bajo Apache 2.0. No obstante, la model card de este repositorio concreto no declara licencia ni idiomas soportados en sus metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal: codificador visual de resolución nativa (24 capas) + decodificador de texto Qwen3 (36 capas) |
| Parametros totales | 4,44 mil millones (4.44B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los presets se cargan en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos originales Qwen3-VL y código Keras); no declarada en los metadatos del repo |
| Formato de pesos | pesos KerasHub (carga vía `from_preset`); tamaño del repo 8,9 GB |

## Arquitectura y entrenamiento

La arquitectura combina un codificador visual de resolución nativa de 24 capas con un decodificador de lenguaje Qwen3 de 36 capas. El codificador visual procesa imágenes a su resolución original (sin reescalado forzado a una resolución fija) y también secuencias de fotogramas de vídeo, que se inyectan en el decodificador mediante tokens especiales de visión (`vision_start_token`, `image_token`, `video_token`, `vision_end_token`). El decodificador es un transformer causal estándar de Qwen3 con atención completa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card indica únicamente que la variante Instruct está ajustada para responder directamente (sin modo de razonamiento paso a paso) y que todos los presets se cargan en bfloat16.

## Capacidades

- Generación de texto y conversación multi-turno con formato de chat (tokens `im_start_token` / `end_token`).
- Comprensión de imágenes a resolución nativa, incluyendo descripción, respuesta a preguntas visuales y lectura de texto en imágenes.
- Comprensión de vídeo: procesa secuencias de fotogramas decodificados con control de FPS (`video_fps`).
- Generación por lotes (batched prompts) para múltiples consultas simultáneas.
- Ajuste fino con LoRA integrado en la API de KerasHub (`enable_lora(rank=...)`).
- Compatibilidad con múltiples backends de Keras 3: JAX, PyTorch y TensorFlow.
- Carga de pesos vía preset local o URI de Hugging Face (`hf://keras/qwen3_vl_4b_instruct`).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo de razonamiento (la variante Thinking es un preset separado).

## Casos de uso

- Descripción y etiquetado automático de imágenes: el modelo acepta imágenes a resolución nativa y puede generar descripciones o metadatos para pipelines de catalogación de contenido visual.
- Respuesta a preguntas sobre documentos escaneados: al procesar texto dentro de imágenes sin reescalado, es adecuado para extraer información de capturas, formularios o páginas escaneadas.
- Análisis de vídeo para moderación o resumen: la entrada de secuencias de fotogramas con FPS configurable permite resumir o clasificar clips cortos en flujos de revisión de contenido.
- Asistente multimodal en aplicaciones Keras: al integrarse con Keras 3 y sus backends, puede incorporarse en aplicaciones Python existentes que ya usan Keras para otras tareas de ML.
- Prototipado e investigación con ajuste fino: el soporte de LoRA en KerasHub permite adaptar el modelo a dominios específicos (por ejemplo, imágenes médicas o industriales) con recursos moderados.
- Despliegue en GPU de consumo: con 4,44B parámetros y carga en bfloat16, es viable en GPUs de 16-24 GB, lo que facilita entornos de desarrollo locales y demos.
- Generación de texto multilingüe en contexto de chat: útil como componente de texto en asistentes conversacionales, aunque los idiomas soportados no están declarados en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 9 GB solo para pesos (4,44B × 2 bytes), más memoria para activaciones y caché KV; en la práctica se recomienda un mínimo de 12-16 GB.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) o RTX 3090 para desarrollo.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con bfloat16 o fp16; en GPUs de 16 GB puede requerir cuantización o reducción de longitud de contexto.
- Opciones de despliegue: KerasHub con backend JAX, PyTorch o TensorFlow; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL 4B Instruct (este) | 4,44B | no disponible | Imagen y vídeo | Apache 2.0 (pesos originales) | KerasHub / Hugging Face |
| Qwen3-VL 2B Instruct | 2,13B | no disponible | Imagen y vídeo | Apache 2.0 | KerasHub / Hugging Face |
| Qwen3-VL 8B Instruct | 8,77B | no disponible | Imagen y vídeo | Apache 2.0 | KerasHub / Hugging Face |
| Qwen3-VL 4B Thinking | 4,44B | no disponible | Imagen y vídeo | Apache 2.0 | KerasHub / Hugging Face |

Las alternativas de otros fabricantes (por ejemplo, modelos de visión-lenguaje de tamaño similar) no se detallan porque la información proporcionada no incluye datos comparativos de rendimiento.

## Limitaciones y advertencias

- La model card no declara licencia ni idiomas en los metadatos del repositorio; verificar la licencia Apache 2.0 de los pesos originales antes de uso comercial.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación de alucinación.
- La longitud de contexto no está documentada; planificar las aplicaciones sin asumir ventanas largas.
- Al ser una variante Instruct, no incluye cadena de razonamiento explícita; para tareas que requieran razonamiento paso a paso, considerar el preset Thinking.
- El tamaño del repositorio (8,9 GB) implica descargas considerables y almacenamiento local significativo.
- No se documenta soporte de tool calling ni de agentes multi-paso en esta información.
- El formato de pesos es específico de KerasHub; la interoperabilidad con otros runtimes (vLLM, llama.cpp) no está confirmada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keras/qwen3_vl_4b_instruct
- Model card original Qwen3-VL 2B Instruct (referencia de la familia): https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio Qwen3-VL en GitHub: https://github.com/QwenLM/Qwen3-VL
- Licencia Apache 2.0 de Qwen3-VL: https://github.com/QwenLM/Qwen3-VL/blob/main/LICENSE
- Licencia Apache 2.0 de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Documentación de Keras: https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
