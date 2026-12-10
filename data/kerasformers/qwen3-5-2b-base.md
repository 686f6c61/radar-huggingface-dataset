# kerasformers/qwen3.5-2b-base

## Resumen

`kerasformers/qwen3.5-2b-base` es una conversión a Keras 3 del modelo `Qwen/Qwen3.5-2B-Base` de Alibaba, publicada por el usuario kerasformers dentro del proyecto ZeroModels. No se trata de un modelo entrenado desde cero, sino de una reimplementación de los pesos originales en un formato que permite ejecutar la misma arquitectura sin modificaciones sobre TensorFlow, PyTorch o JAX gracias a la abstracción de backends de Keras 3.

El modelo subyacente es un VLM nativo (vision-language model) de 2 mil millones de parámetros que combina una torre de visión heredada de Qwen3-VL con un decodificador de texto denso que alterna capas Gated-DeltaNet (atención lineal con estado recurrente) y capas de atención completa con compuertas. Esta hibridación busca reducir el coste computacional en contextos largos manteniendo la calidad de la atención completa en los puntos críticos de la secuencia.

La relevancia de esta ficha es doble: por un lado documenta una vía poco habitual de despliegue (Keras 3 multi-backend en lugar de transformers/vLLM), y por otro sirve de referencia para evaluar el Qwen3.5-2B-Base original, del que hereda arquitectura, tokenizador y licencia Apache 2.0. Los pesos se almacenan en bfloat16 y el repositorio ocupa 4,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: torre de visión Qwen3-VL + decodificador de texto denso con capas Gated-DeltaNet y atención completa con compuertas |
| Parametros totales | 2 mil millones (aproximado, según nombre del modelo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Inglés (según etiqueta `language: en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos Keras 3 en bfloat16 (carga vía `zeromodels`); no se publican GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen3.5-2B-Base es un transformer híbrido para texto acoplado a una torre visual. El decodificador alterna bloques Gated-DeltaNet, un mecanismo de atención lineal con estado recurrente que escala de forma lineal con la longitud de secuencia, con bloques de atención completa dotados de compuertas. La torre de visión procede de Qwen3-VL y proyecta representaciones de imagen al espacio del decodificador de texto, lo que convierte al modelo en un VLM nativo capaz de procesar entradas image-text-to-text. Esta conversión concreta no aporta información sobre el proceso de entrenamiento del modelo original.

No se dispone en la información proporcionada de datos sobre volumen de tokens de entrenamiento, composición del dataset, fases de RLHF/DPO ni innovaciones de decodificación específicas. La model card de esta conversión se limita a describir el proceso de portado a Keras 3 y remite a la model card upstream de Qwen para los detalles de entrenamiento. La innovación técnica destacable de esta publicación es la portabilidad: una única implementación en Keras 3 ejecutable sin cambios sobre TensorFlow, PyTorch y JAX, con dos puntos de entrada (`Qwen3_5ConditionalGenerate` para imagen+texto y `Qwen3_5TextGenerate` para solo texto, que descarta la torre visual al estilo de `Qwen3_5ForCausalLM` de transformers).

## Capacidades

- Generación de texto autoregresiva en inglés.
- Comprensión de imágenes y respuesta en formato image-text-to-text (descripción, respuesta a preguntas visuales).
- Procesamiento multimodal conjunto mediante `Qwen3_5Processor`, que acepta conversaciones con contenido de tipo imagen y texto.
- Carga en modo solo texto descartando la torre de visión, lo que reduce requisitos de memoria.
- Ejecución sobre tres backends de Keras 3 (TensorFlow, PyTorch, JAX) seleccionables mediante la variable de entorno `KERAS_BACKEND`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma de la model card.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes en pipelines de accesibilidad: el modelo puede recibir una imagen y generar una descripción en una frase, adecuado para etiquetado de contenido y generación de texto alternativo en inglés.
- Respuesta a preguntas visuales (VQA) en entornos de investigación: al cargarse con `Qwen3_5ConditionalGenerate`, permite experimentar con preguntas sobre imágenes sin depender del stack de transformers.
- Evaluación comparativa de backends: útil para medir diferencias de rendimiento entre TensorFlow, PyTorch y JAX sobre el mismo modelo, ya que la implementación es idéntica en los tres casos.
- Prototipado educativo de arquitecturas híbridas: la combinación de Gated-DeltaNet y atención completa con compuertas sirve como material didáctico para estudiar atención lineal en Keras.
- Generación de texto ligera en inglés: mediante `Qwen3_5TextGenerate` se puede usar como modelo de 2B parámetros para completado de texto y tareas básicas de generación en un entorno Keras.
- Integración en flujos de trabajo con JAX/TensorFlow existentes: equipos que ya operan infraestructura en estos frameworks pueden desplegar el modelo sin introducir PyTorch ni vLLM en su stack.
- Experimentación con modelos multimodales pequeños: con 2B parámetros y pesos en bfloat16, es viable para pruebas en una sola GPU consumer, lo que facilita la iteración rápida en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 4 GB (el repositorio completo son 4,4 GB), por lo que la inferencia en precisión nativa requiere del orden de 5 a 6 GB de VRAM contando activaciones y caché KV, aunque esta cifra no está confirmada en la documentación.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) o A100/H100 son holgadas; una RTX 3090 o 4080 también deberían ser suficientes.
- Cabe en GPU consumer: previsiblemente sí, en tarjetas con 8 GB o más de VRAM en bfloat16; no se documentan cuantizaciones que reduzcan aún más el requisito.
- Opciones de despliegue: la vía documentada es la librería `zeromodels` sobre Keras 3 con backend TensorFlow, PyTorch o JAX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no publicarse GGUF su uso en esas herramientas no está soportado de forma directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato de despliegue |
|---|---|---|---|---|---|
| kerasformers/qwen3.5-2b-base | ~2B | No disponible | Imagen + texto | Apache 2.0 | Keras 3 (TF/Torch/JAX) |
| Qwen/Qwen3.5-2B-Base | ~2B | No disponible | Imagen + texto | Apache 2.0 | transformers, ecosistema estándar |
| Qwen2.5-VL-3B | ~3B | No disponible en esta ficha | Imagen + texto | Apache 2.0 | transformers, vLLM |
| SmolVLM-2B | ~2B | No disponible en esta ficha | Imagen + texto | Apache 2.0 | transformers, llama.cpp |

La comparación con Qwen2.5-VL-3B y SmolVLM-2B se ofrece como referencia de categoría (VLM pequeños de licencia permisiva); no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: al ser la variante `-Base`, no está alineado para seguir instrucciones ni para diálogo; su uso directo en producción conversacional dará resultados pobres.
- Idioma: la model card solo declara inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no documentados en la información disponible; al heredar los datos de entrenamiento de Qwen3.5, es previsible que arrastre sesgos del corpus original.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluaciones publicadas para esta conversión.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos de la model card upstream de Qwen por si añaden condiciones adicionales.
- Madurez del ecosistema: la librería `zeromodels` es un proyecto de conversión con muy poca tracción (7 descargas, 0 likes) y no se integra con vLLM, TGI ni llama.cpp; el soporte y mantenimiento no están garantizados.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones de 4/8 bits, lo que limita el despliegue en hardware muy restringido.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificar el valor real en la implementación.
- Fecha de creación futura en los metadatos (2026): conviene verificar la procedencia y autenticidad del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kerasformers/qwen3.5-2b-base
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio GitHub de ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentación de Qwen3.5 en ZeroModels: https://imvision12.github.io/ZeroModels/qwen3_5/
- Colección de Hugging Face de Qwen3.5 en ZeroModels: https://huggingface.co/collections/zeromodels/qwen35-6a8eae1cbe71158a012768e2
