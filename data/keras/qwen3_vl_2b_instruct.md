# keras/qwen3_vl_2b_instruct

## Resumen

Qwen3-VL 2B Instruct es la variante de instrucciones del modelo denso de visión-lenguaje de 2.130 millones de parámetros de la familia Qwen3-VL, desarrollada por el equipo Qwen de Alibaba Cloud. Este repositorio concreto (`keras/qwen3_vl_2b_instruct`) es una conversión del checkpoint original a KerasHub, mantenida por el equipo de Keras, que permite cargar y ejecutar el modelo con el ecosistema Keras 3 sobre cualquiera de sus backends (JAX, PyTorch o TensorFlow). Combina un codificador visual de resolución nativa de 24 capas con un decodificador de texto Qwen3 de 28 capas, y procesa texto, imágenes de cualquier resolución y vídeo en un único modelo.

La relevancia de esta ficha radica en que ofrece una vía de entrada de bajo coste a la comprensión multimodal: con 2.130 millones de parámetros y pesos en bfloat16 (unos 4,3 GB de repositorio), el modelo cabe en GPUs de consumo y se puede afinar con LoRA desde el propio código de Keras. La variante Instruct responde de forma directa, sin cadena de razonamiento explícita, lo que reduce la latencia frente a la variante Thinking del mismo tamaño.

El modelo original se distribuye bajo licencia Apache 2.0, y el código de KerasHub también. La model card del repositorio de Keras no especifica la longitud de contexto, los idiomas soportados ni los formatos de cuantización, por lo que esos datos se marcan como no disponibles en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal: codificador visual de resolución nativa (24 capas) + decodificador de texto Qwen3 (28 capas) |
| Parámetros totales | 2,13 mil millones (2.13B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los presets se cargan en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos originales y código Keras); la model card del repo de Keras no la declara explícitamente |
| Formato de pesos | Pesos KerasHub (carga vía `from_preset` o `hf://keras/qwen3_vl_2b_instruct`); no se indica GGUF ni safetensors en la información disponible |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso con dos torres acopladas: un codificador visual de 24 capas que procesa imágenes a resolución nativa (sin reescalado fijo) y un decodificador de texto Qwen3 de 28 capas que consume los tokens visuales intercalados con tokens de texto mediante marcadores especiales (`vision_start_token`, `image_token`, `video_token`, `vision_end_token`). El modelo acepta también secuencias de vídeo como fotogramas decodificados con una tasa de refresco (`video_fps`) configurable, lo que permite razonar sobre contenido temporal.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La variante Instruct está ajustada para responder directamente, en contraste con la variante Thinking, que genera una cadena de razonamiento antes de la respuesta. KerasHub expone el modelo como `Qwen3VLCausalLM` con soporte nativo de LoRA (`enable_lora(rank=...)`) para ajuste fino eficiente en memoria.

## Capacidades

- Generación de texto autoregresiva con prompts individuales o por lotes.
- Comprensión de imágenes a resolución nativa, incluidas preguntas abiertas sobre el contenido visual.
- Comprensión de vídeo a partir de fotogramas decodificados, con control de la tasa de muestreo.
- Respuesta directa de instrucciones (variante Instruct), sin cadena de razonamiento explícita.
- Ajuste fino con LoRA desde la API de KerasHub.
- Ejecución multiplataforma sobre backends JAX, PyTorch y TensorFlow gracias a Keras 3.
- Soporte de tool calling, agentes, modo thinking, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Descripción y etiquetado automático de imágenes: el codificador de resolución nativa permite procesar capturas de pantalla, fotografías o documentos escaneados sin reescalado previo, generando descripciones o metadatos en un pipeline de gestión de activos digitales.
- Moderación de contenido visual: clasificación y descripción de imágenes subidas por usuarios en una plataforma, con un modelo de 2B que cabe en una GPU de consumo y se puede desplegar en el mismo nodo que el servicio web.
- Análisis de vídeo de vigilancia o de procesos industriales: muestreo de fotogramas a una tasa configurable y generación de resúmenes en lenguaje natural de lo ocurrido en la secuencia.
- Extracción de información de documentos: lectura de facturas, formularios o tickets con texto e imágenes combinados, devolviendo campos estructurados para un sistema de contabilidad o ERP.
- Asistente de accesibilidad: descripción bajo demanda de imágenes y vídeos para usuarios con discapacidad visual, integrado en una aplicación móvil o web.
- Prototipado e investigación en entornos Keras: al cargarse con `from_preset` y admitir LoRA, sirve para experimentar con ajuste fino multimodal en JAX o PyTorch sin salir del ecosistema Keras, por ejemplo para adaptar el modelo a un dominio visual concreto con pocos datos.
- Generación de texto puro en tareas de chat: el decodificador Qwen3 de 28 capas funciona también sin entrada visual, lo que permite usar el mismo checkpoint para conversación textual y multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,3 GB solo para los pesos (tamaño del repositorio), más memoria para el caché KV y las activaciones; el consumo real no está documentado.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, una GPU con 8 GB o más de VRAM debería alojar los pesos en bf16.
- GPU de consumo: el modelo de 2,13B es candidato a caber en tarjetas de consumo de gama media-alta, aunque no se confirma en la documentación.
- Opciones de despliegue: KerasHub con backend JAX, PyTorch o TensorFlow; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL 2B Instruct (este repo, KerasHub) | 2,13B | no disponible | Apache 2.0 | Hugging Face (keras/qwen3_vl_2b_instruct) |
| Qwen3-VL 4B Instruct (KerasHub) | 4,44B | no disponible | Apache 2.0 | Hugging Face (keras/qwen3_vl_4b_instruct) |
| Qwen3-VL 2B Thinking (KerasHub) | 2,13B | no disponible | Apache 2.0 | Hugging Face (keras/qwen3_vl_2b_thinking) |

La comparación con modelos de otros fabricantes (por ejemplo, familias de visión-lenguaje de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card de este repositorio no declara la licencia de forma explícita; la licencia Apache 2.0 se deduce de la model card del modelo original de Qwen, por lo que conviene verificarla antes de un uso comercial.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de robustez para esta conversión.
- Se desconoce la longitud de contexto soportada, lo que impide planificar con precisión el truncado de documentos largos o vídeos extensos.
- No se especifican los idiomas soportados; el rendimiento en castellano no está verificado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la documentación asociada (notebook de inicio rápido y documentación de API) figura como "coming soon", lo que reduce la madurez del soporte.
- El modelo de 2B tiene capacidad de razonamiento limitada frente a las variantes de 8B y 32B de la misma familia; para tareas complejas conviene evaluar el escalado.
- No se documentan formatos de cuantización ni despliegue en motores de inferencia de alto rendimiento, lo que puede limitar el throughput en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/qwen3_vl_2b_instruct
- Model card del modelo original: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Licencia de los pesos: https://github.com/QwenLM/Qwen3-VL/blob/main/LICENSE
- Licencia de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Documentación de Keras: https://keras.io/
- Keras 3 (multibackend): https://keras.io/keras_3/
