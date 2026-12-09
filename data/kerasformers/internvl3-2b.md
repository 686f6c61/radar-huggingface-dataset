# kerasformers/internvl3-2b

## Resumen

InternVL3-2B es un modelo multimodal de tipo image-text-to-text desarrollado originalmente por OpenGVLab (grupo de investigación de Shanghai AI Laboratory). La versión aquí descrita, `kerasformers/internvl3-2b`, es una conversión pura a Keras 3 realizada por el proyecto ZeroModels, que permite ejecutar el mismo checkpoint sin modificaciones sobre TensorFlow, PyTorch o JAX. El modelo resuelve tareas de comprensión conjunta de imagen y texto: descripción de imágenes, respuesta a preguntas visuales y razonamiento multimodal con entrada de texto.

La relevancia de esta conversión radica en la portabilidad: una única implementación Keras 3 con pesos en bfloat16 que se puede desplegar en tres backends distintos, lo que simplifica la integración en pipelines existentes de TensorFlow o JAX sin depender exclusivamente de PyTorch. El modelo base InternVL3-2B combina un codificador visual con un modelo de lenguaje de la familia Qwen2.5, según se desprende de las referencias al informe técnico de Qwen2.5 (arXiv:2412.15115) incluidas en la model card.

Se trata de un checkpoint de 2 000 millones de parámetros aproximadamente, orientado a entornos con recursos limitados y a prototipado rápido de aplicaciones multimodales. El repositorio ocupa 4,2 GB y la licencia declarada es Apache 2.0, aunque la model card enlaza a la licencia de Qwen2.5-72B-Instruct y etiqueta la licencia como "qwen", lo que introduce ambigüedad que conviene verificar antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + LLM Qwen2.5), conversión Keras 3 |
| Parámetros totales | 2B (aproximado, según denominación del checkpoint) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos almacenados en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 declarada; la model card referencia la licencia de Qwen2.5-72B-Instruct y etiqueta "qwen" |
| Formato de pesos | Keras 3 (compatible con backends TensorFlow, PyTorch y JAX), bfloat16 |

## Arquitectura y entrenamiento

InternVL3-2B sigue el diseño de la familia InternVL3, que empareja un codificador visual con un modelo de lenguaje de gran tamaño. En esta versión de 2B, el componente lingüístico corresponde a la familia Qwen2.5, tal como indica la referencia al informe técnico arXiv:2412.15115 en la model card. La conversión de ZeroModels reimplementa la arquitectura en Keras 3 de forma que el mismo código funciona sobre TensorFlow, PyTorch y JAX, con los pesos en bfloat16 y un procesador (`InternVLProcessor`) que gestiona la tokenización de texto e imagen de forma conjunta.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el checkpoint base. El paper de InternVL3 (arXiv:2504.10479) aborda "recetas avanzadas de entrenamiento y test-time" para modelos multimodales open source, pero los detalles concretos de la receta de la variante 2B no se han facilitado en esta ficha. La innovación destacable de esta conversión es la portabilidad multi-backend, no una modificación arquitectónica respecto al modelo original.

## Capacidades

- Generación de texto condicionada por imagen: descripción, subtitulado y respuesta a preguntas visuales (VQA).
- Comprensión de imagen y texto combinados en una sola conversación multimodal.
- Conversación multi-turno con contenido visual intercalado, gestionada por `InternVLProcessor`.
- Ejecución sobre tres backends de Keras 3 (TensorFlow, PyTorch, JAX) sin cambios en el código.
- Generación autoregresiva con control de `max_new_tokens`.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Descripción automática de imágenes en catálogos de producto: el modelo recibe una imagen y genera una frase descriptiva en inglés, adecuado para generar metadatos de inventario a pequeña escala con un checkpoint de 2B.
- Respuesta a preguntas visuales en asistentes de accesibilidad: dado un documento escaneado o una foto, el modelo responde preguntas concretas sobre su contenido, aprovechando la entrada image-text-to-text.
- Moderación de contenido visual asistida: clasificación y descripción de imágenes subidas por usuarios para revisión posterior, con el modelo como primera capa de filtrado.
- Prototipado rápido en entornos Keras: equipos que ya trabajan con TensorFlow o JAX pueden integrar el modelo sin añadir una dependencia de PyTorch, gracias a la implementación única de Keras 3.
- Extracción de información de capturas y documentos: el modelo puede leer una imagen de un formulario o recibo y responder preguntas sobre los campos visibles, útil en pipelines de digitalización.
- Experimentación académica en multimodalidad: al ser un checkpoint de 2B con licencia Apache 2.0 declarada y pesos en bfloat16, es adecuado para fine-tuning y ablaciones en laboratorios con GPUs de gama media.
- Generación de descripciones para datasets de imagen: etiquetado automático de imágenes en inglés para construir corpus de entrenamiento de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 4-5 GB solo para pesos, más el overhead del codificador visual y las activaciones; el repositorio completo ocupa 4,2 GB.
- GPU recomendadas: A100 o H100 para despliegue con concurrencia; RTX 4090 o A6000 para inferencia individual cómoda.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y GPUs con 8 GB o más de VRAM en bfloat16; en GPUs de 6-8 GB puede requerir cuantización, no documentada en esta conversión.
- Opciones de despliegue: la vía nativa es Keras 3 con `zeromodels` (`InternVLConditionalGenerate.from_weights`), seleccionando backend con `KERAS_BACKEND` (`torch`, `jax` o `tensorflow`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| kerasformers/internvl3-2b | ~2B | no disponible | Apache 2.0 declarada (referencia a licencia Qwen) | Keras 3 (TF/PyTorch/JAX), bfloat16 |
| OpenGVLab/InternVL3-2B-hf | ~2B | no disponible | no disponible en esta ficha | safetensors / transformers |
| Qwen2.5-VL (variantes pequeñas) | no disponible | no disponible | no disponible | transformers |
| Otros VLM de ~2B (p. ej. familia PaliGemma) | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría no puede completarse con los datos disponibles; se recomienda consultar las model cards de los modelos citados para contrastar contexto, licencia y benchmarks.

## Limitaciones y advertencias

- Idiomas: el campo `language` solo declara inglés; el rendimiento en castellano no está garantizado.
- Ambigüedad de licencia: la model card declara Apache 2.0 pero enlaza a la licencia de Qwen2.5-72B-Instruct y etiqueta `license: qwen`; es imprescindible verificar los términos upstream antes de uso comercial.
- Riesgo de alucinación: como todo VLM, puede describir elementos ausentes en la imagen o inventar texto en documentos; requiere validación en producción.
- Contexto: no se documenta la longitud máxima de contexto, lo que impide planificar conversaciones largas o documentos extensos con garantías.
- Cuantización: no se documentan formatos GGUF ni recetas de cuantización para esta conversión, lo que limita el despliegue en hardware muy ajustado.
- Madurez del ecosistema: `zeromodels` es una librería con pocas descargas (150 en el momento de la consulta) y sin likes, lo que sugiere menor validación comunitaria frente a implementaciones de referencia.
- Sesgos: no se documentan evaluaciones de sesgo en la información proporcionada.
- Soporte de herramientas y agentes: no confirmado, por lo que no debe asumirse en diseños de sistemas agénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kerasformers/internvl3-2b
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-2B-hf
- Repositorio ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentación de InternVL en ZeroModels: https://imvision12.github.io/ZeroModels/internvl/
- Colección InternVL en Hugging Face: https://huggingface.co/collections/zeromodels/internvl-6a8eae0aeee279da77e075c7
- Paper InternVL3: https://arxiv.org/abs/2504.10479
- Paper InternVL3 en HF Papers: https://huggingface.co/papers/2504.10479
- Paper Qwen2.5: https://arxiv.org/abs/2412.15115
- Paper Qwen2.5 en HF Papers: https://huggingface.co/papers/2412.15115
- Licencia referenciada: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct/blob/main/LICENSE
