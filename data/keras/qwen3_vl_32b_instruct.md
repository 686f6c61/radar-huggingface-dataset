# keras/qwen3_vl_32b_instruct

## Resumen

Qwen3-VL 32B Instruct es un modelo denso de visión-lenguaje de la familia Qwen3-VL, desarrollada por el equipo Qwen de Alibaba Cloud, en su variante de 32 mil millones de parámetros orientada a respuesta directa (Instruct). Combina un codificador visual de resolución nativa con un decodificador de texto Qwen3, de forma que un único modelo procesa texto, imágenes de cualquier resolución y vídeo. Esta ficha concreta corresponde a la publicación del equipo de Keras en Hugging Face (`keras/qwen3_vl_32b_instruct`), que empaqueta los pesos originales con código de modelo listo para KerasHub.

El interés de esta publicación es la integración en el ecosistema Keras 3 multi-backend: el mismo código de modelo puede ejecutarse sobre JAX, PyTorch o TensorFlow, lo que facilita la experimentación y el ajuste fino con LoRA sin salir de Keras. El preset declara 33,36B parámetros, un decodificador de 64 capas y un codificador visual de 27 capas, y se carga en bfloat16.

La relevancia actual radica en la combinación de comprensión multimodal (imagen y vídeo) con un decodificador de gran tamaño y una licencia Apache 2.0 sobre los pesos, lo que permite uso comercial. No obstante, esta publicación concreta no aporta por sí misma datos de benchmarks, contexto máximo ni composición del dataset de entrenamiento; esos datos deben consultarse en la model card original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal: codificador visual de resolución nativa + decodificador de texto Qwen3 |
| Parametros totales | 33,36B (preset `qwen3_vl_32b_instruct`) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los presets se cargan en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | pesos Apache 2.0; codigo Keras Apache 2.0 (el campo de licencia del repo figura como no disponible) |
| Formato de pesos | pesos para KerasHub (carga via `from_preset` y `hf://`); tamano del repo 66,7 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso multimodal. El preset de 32B emplea un decodificador de texto de 64 capas y un codificador visual de 27 capas, con un codificador de visión de resolución nativa que acepta imágenes de cualquier tamaño y secuencias de vídeo (frames decodificados con `video_fps` configurable). El modelo se distribuye en dos variantes por tamaño: Instruct (respuesta directa) y Thinking (razonamiento paso a paso antes de responder); esta ficha cubre la variante Instruct.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. La aportación técnica de esta publicación es la implementación en KerasHub: soporte de `Qwen3VLCausalLM`, preprocesador con tokens especiales (`im_start_token`, `vision_start_token`, `image_token`, `video_token`) y ajuste fino con LoRA mediante `enable_lora(rank=...)`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes de resolución nativa (sin reescalado fijo).
- Comprensión de vídeo a partir de frames decodificados y FPS especificado.
- Respuesta directa (variante Instruct); la variante Thinking añade razonamiento paso a paso con etiquetas think.
- Generación por lotes (batched prompts).
- Ajuste fino con LoRA integrado en KerasHub.
- Ejecución multi-backend (JAX, PyTorch, TensorFlow) gracias a Keras 3.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada (la variante Thinking está pensada para razonamiento, pero no se detalla soporte de agentes).

## Casos de uso

- Descripción y análisis de imágenes en pipelines de Keras: cargar el preset con `from_preset` y pasar `{"prompts": ..., "images": [...]}` permite integrar comprensión visual en aplicaciones Python sin salir del ecosistema Keras.
- Análisis de vídeo: decodificar frames a un array `(T, H, W, 3)` y pasar `video_fps` permite resumir o describir secuencias, útil en moderación de contenido o análisis de grabaciones.
- Asistente conversacional multimodal: el decodificador de 64 capas y el soporte de prompts multi-turno con tokens `im_start`/`end` permiten construir chatbots que alternan texto e imágenes.
- Prototipado e investigación en Keras 3: al ejecutarse sobre JAX, PyTorch o TensorFlow, sirve para comparar backends y experimentar con el mismo código de modelo.
- Ajuste fino con LoRA sobre datos propios: `enable_lora(rank=4)` y `fit()` permiten adaptar el modelo a dominios concretos (por ejemplo, documentación técnica con imágenes) con requisitos de memoria reducidos frente al ajuste completo.
- Extracción de información de documentos escaneados: la resolución nativa del codificador visual evita pérdida de detalle en tablas y texto pequeño, adecuado para digitalización de facturas o informes.
- Evaluación comparativa de variantes: la familia ofrece presets de 2B, 4B, 8B y 32B, lo que permite escalar el mismo pipeline desde prototipo hasta producción según recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, 33,36B parámetros en bfloat16 requieren aproximadamente 67 GB solo para pesos, más memoria para activaciones y caché KV; en cuantización de 8 bits bajaría a unos 33 GB y en 4 bits a unos 17 GB, aunque estas cifras no están confirmadas en la información proporcionada.
- GPU recomendadas: para bfloat16 se necesitan GPUs de 80 GB (A100, H100) o múltiples GPUs; para cuantización de 8/4 bits podrían considerarse A100 40 GB o RTX 6000 Ada, sin datos oficiales.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en bfloat16; en cuantizaciones agresivas podría ser viable en RTX 4090 (24 GB) o RTX 3090, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: KerasHub (`Qwen3VLCausalLM.from_preset`), con backends JAX, PyTorch o TensorFlow. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL 32B Instruct (esta ficha) | 33,36B | no disponible | Apache 2.0 (pesos) | Hugging Face via KerasHub |
| Qwen3-VL 8B Instruct | 8,77B | no disponible | Apache 2.0 (pesos) | Hugging Face via KerasHub |
| Qwen3-VL 4B Instruct | 4,44B | no disponible | Apache 2.0 (pesos) | Hugging Face via KerasHub |
| Qwen3-VL 2B Instruct | 2,13B | no disponible | Apache 2.0 (pesos) | Hugging Face via KerasHub |

La comparación más directa es con las otras tallas de la misma familia, que comparten arquitectura y licencia. No se dispone de datos de rendimiento comparado con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información proporcionada; deben consultarse en la model card original de Qwen.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación específica publicada en esta ficha.
- Longitud de contexto e idiomas soportados: no disponibles; conviene verificar en la model card de Qwen antes de usarlo en producción multilingüe o con contextos largos.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0, lo que permite uso comercial; el campo de licencia del repositorio de Hugging Face figura como no disponible, por lo que se recomienda verificar la procedencia exacta de los pesos empaquetados.
- Requisitos de memoria: 33,36B en bfloat16 exigen hardware de gama alta (80 GB o múltiples GPUs); no es desplegable en GPUs de consumo sin cuantización.
- Madurez del ecosistema: la publicación tiene 0 descargas y 1 like en el momento de la consulta, y la documentación de KerasHub para este modelo (notebook de inicio rápido y documentación de API) figura como "coming soon".
- Variante Instruct frente a Thinking: la variante Instruct no razona paso a paso; para tareas de razonamiento complejo puede ser preferible el preset `qwen3_vl_32b_thinking`.
- Procesamiento de vídeo: requiere decodificar frames manualmente y fijar `video_fps`; un valor inadecuado puede degradar la comprensión temporal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/qwen3_vl_32b_instruct
- Model card original de Qwen3-VL (2B Instruct): https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Licencia de los pesos Qwen3-VL: https://github.com/QwenLM/Qwen3-VL/blob/main/LICENSE
- Licencia de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Keras: https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
- Documentación de inicio de Keras: https://keras.io/getting_started/
