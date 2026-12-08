# keras/qwen3_vl_32b_thinking

## Resumen

Qwen3-VL 32B Thinking es la variante de razonamiento de la familia Qwen3-VL de modelos densos vision-language desarrollada por el equipo Qwen de Alibaba Cloud. Combina un codificador visual de resolución nativa con un decodificador de texto Qwen3, de modo que un único modelo procesa texto, imágenes de cualquier resolución y vídeo. Esta variante "Thinking" razona paso a paso antes de emitir la respuesta final, a diferencia de la variante Instruct que responde directamente.

El checkpoint publicado con ID `keras/qwen3_vl_32b_thinking` es una conversión de los pesos originales de Qwen al formato de KerasHub, mantenida por el equipo de Keras. El modelo cuenta con 33,36 mil millones de parámetros en total, un decodificador de 64 capas y un codificador visual de 27 capas, y se distribuye en bfloat16. Forma parte de una familia de cuatro tamaños (2B, 4B, 8B y 32B), cada uno con variante Instruct y Thinking.

Su relevancia radica en que ofrece comprensión multimodal (imagen y vídeo) con razonamiento explícito en un modelo denso de 32B, integrable en el ecosistema Keras 3 con backends JAX, PyTorch y TensorFlow, y con soporte de fine-tuning mediante LoRA. Los pesos originales se publican bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-language: codificador visual de resolución nativa + decodificador de texto Qwen3 |
| Parametros totales | 33,36B (preset `qwen3_vl_32b_thinking`) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; los presets se cargan en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha de Hugging Face; la model card indica Apache 2.0 para los pesos originales de Qwen3-VL y Apache 2.0 para el codigo de Keras |
| Formato de pesos | pesos de KerasHub (preset `keras_hub.models.Qwen3VLCausalLM`), cargables via `from_preset` o `hf://`; bfloat16 |
| Capas del decodificador | 64 |
| Capas del codificador visual | 27 |
| Libreria | keras-hub |
| Tamano del repo | 66,7 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso multimodal. El codificador visual procesa imágenes a resolución nativa (sin reescalado fijo) y también fotogramas de vídeo, cuyos tokens se insertan en la secuencia del decodificador de texto mediante tokens especiales de visión (`vision_start_token`, `image_token`, `video_token`, `vision_end_token`). El decodificador de texto, de 64 capas, es de tipo Qwen3 y genera la respuesta de forma autorregresiva. La variante Thinking emplea razonamiento paso a paso antes de la respuesta final, mediante etiquetas think.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original. La model card de Keras solo documenta los presets, la carga en bfloat16 y ejemplos de uso; no incluye información sobre el proceso de entrenamiento. El checkpoint de Keras es una conversión de pesos, no un reentrenamiento.

## Capacidades

- Generación de texto: respuestas de texto autoregresivas con prompts de chat.
- Comprensión de imágenes: descripción y razonamiento sobre imágenes de resolución arbitraria.
- Comprensión de vídeo: procesamiento de secuencias de fotogramas decodificados con control de FPS (`video_fps`).
- Razonamiento paso a paso: variante Thinking con etiquetas think antes de la respuesta.
- Generación por lotes: soporte de prompts en batch.
- Fine-tuning con LoRA: `backbone.enable_lora(rank=...)` para adaptación a dominios concretos.
- Multilingüismo: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada (más allá del modo Thinking).

## Casos de uso

- Descripción y análisis de imágenes en pipelines de accesibilidad: el modelo acepta imágenes de resolución nativa y genera descripciones textuales, útil para alt-text automático en plataformas de contenido.
- Análisis de vídeo para moderación o etiquetado: con entrada de fotogramas decodificados y FPS configurable, se puede extraer descripciones de escenas para clasificación o indexación.
- Asistencia documental con capturas y diagramas: interpretación de capturas de pantalla o diagramas técnicos junto con preguntas en lenguaje natural, gracias a la combinación de codificador visual y decodificador de texto.
- Razonamiento visual en entornos educativos: la variante Thinking permite explicar paso a paso el razonamiento sobre un problema planteado en una imagen (por ejemplo, un ejercicio en pizarra).
- Prototipado e investigación en Keras: al cargarse con `keras_hub.models.Qwen3VLCausalLM.from_preset`, se integra en flujos de experimentación con backends JAX, PyTorch o TensorFlow sin cambiar el código.
- Adaptación con LoRA a dominios verticales: fine-tuning ligero sobre datasets propios (por ejemplo, inspección industrial o imágenes médicas) usando `enable_lora` para reducir requisitos de memoria.
- Generación de texto multimodal en batch: procesamiento de lotes de preguntas con o sin imagen para tareas de anotación o generación de contenido a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 33,36B parámetros en bfloat16, los pesos ocupan aproximadamente 66,7 GB, por lo que se requiere al menos esa cantidad de memoria más el overhead de activaciones y caché KV. La cuantización a 8 bits o 4 bits reduciría el requisito, pero no se documentan formatos cuantizados en la información disponible.
- GPU recomendadas: para bfloat16 completo, GPU con 80 GB o más (A100 80 GB, H100 80 GB). Para configuraciones con cuantización, GPU de 48 GB o 24 GB podrían ser viables, aunque no se confirma en la información proporcionada.
- GPU de consumo: no cabe en GPU de consumo típicas (RTX 4090 de 24 GB) en bfloat16; requeriría cuantización agresiva, no documentada.
- Opciones de despliegue: KerasHub con backends JAX, PyTorch o TensorFlow. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL 32B Thinking (este) | 33,36B | no disponible | texto, imagen, vídeo | Apache 2.0 (pesos originales) | KerasHub / Hugging Face |
| Qwen3-VL 8B Thinking | 8,77B | no disponible | texto, imagen, vídeo | Apache 2.0 (pesos originales) | KerasHub / Hugging Face |
| Qwen3-VL 32B Instruct | 33,36B | no disponible | texto, imagen, vídeo | Apache 2.0 (pesos originales) | KerasHub / Hugging Face |
| Qwen3-VL 2B Thinking | 2,13B | no disponible | texto, imagen, vídeo | Apache 2.0 (pesos originales) | KerasHub / Hugging Face |

La comparación se limita a la propia familia Qwen3-VL, ya que la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos competidores de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; los modelos de lenguaje y visión suelen heredar sesgos de sus datos de entrenamiento, pero no se documentan aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo Thinking puede producir cadenas de razonamiento plausibles pero incorrectas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se detallan en la información proporcionada.
- Restricciones de licencia: la ficha de Hugging Face no indica licencia; la model card remite a Apache 2.0 para los pesos originales de Qwen3-VL y para el código de KerasHub. Conviene verificar la licencia aplicable antes de uso comercial.
- El checkpoint es una conversión de pesos de Keras, no un modelo entrenado por Keras; el rendimiento depende de la fidelidad de la conversión respecto a los pesos originales.
- El tamaño del repo (66,7 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.
- No se documentan formatos cuantizados ni soporte de motores de inferencia de alto rendimiento (vLLM, TGI), lo que limita opciones de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/qwen3_vl_32b_thinking
- Model card de referencia Qwen3-VL: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio Qwen3-VL (licencia): https://github.com/QwenLM/Qwen3-VL/blob/main/LICENSE
- Repositorio KerasHub (licencia): https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Keras: https://keras.io/
- Keras 3: https://keras.io/keras_3/
