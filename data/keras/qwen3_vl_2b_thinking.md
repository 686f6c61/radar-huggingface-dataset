# keras/qwen3_vl_2b_thinking

## Resumen

Qwen3-VL 2B Thinking es la variante de razonamiento de la familia Qwen3-VL, un conjunto de modelos densos de vision-lenguaje desarrollados por el equipo Qwen de Alibaba Cloud. Esta ficha concreta corresponde al checkpoint `qwen3_vl_2b_thinking` publicado por el equipo de Keras en Hugging Face, que empaqueta los pesos originales en formato compatible con KerasHub para su uso con los backends JAX, PyTorch y TensorFlow.

El modelo combina un codificador visual de resolución nativa con un decodificador de texto Qwen3, lo que le permite procesar texto, imágenes de cualquier resolución y vídeo en una única arquitectura. La variante Thinking razona paso a paso antes de emitir la respuesta final, lo que la hace adecuada para tareas visuales que requieren inferencia multi-paso, como interpretación de gráficos, análisis de documentos o comprensión de escenas complejas.

Con 2,13 mil millones de parámetros (28 capas de decodificador y 24 capas de codificador visual), es el miembro más pequeño de la familia Qwen3-VL, que también incluye variantes de 4B, 8B y 32B. Su tamaño reducido permite desplegarlo en hardware de consumo, lo que resulta relevante para prototipado rápido, investigación académica y aplicaciones de borde con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-lenguaje (codificador visual + decodificador Qwen3) |
| Parametros totales | 2,13 mil millones |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los presets se cargan en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos y código Keras) |
| Formato de pesos | Pesos KerasHub (carga via `from_preset`); tamano del repo 4,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso que empareja un codificador visual de resolución nativa de 24 capas con un decodificador de texto Qwen3 de 28 capas. El codificador visual procesa imágenes a su resolución original sin reescalado forzado, lo que preserva detalles finos en documentos, capturas de pantalla y gráficos. El modelo acepta imágenes, secuencias de vídeo (con parámetro de FPS) y texto en el mismo prompt mediante tokens especiales de visión (`vision_start_token`, `image_token`, `video_token`, `vision_end_token`).

La variante Thinking está entrenada para generar cadenas de razonamiento antes de la respuesta final, siguiendo el patrón de los modelos de razonamiento de la familia Qwen3. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva con soporte de prompts por lotes.
- Comprensión de imágenes a resolución nativa, incluyendo documentos, gráficos y fotografías.
- Comprensión de vídeo mediante secuencias de fotogramas decodificados con FPS configurable.
- Razonamiento paso a paso en la variante Thinking antes de emitir la respuesta.
- Ajuste fino con LoRA integrado en la API de KerasHub (`enable_lora`).
- Ejecución multi-backend: JAX, PyTorch y TensorFlow a través de Keras 3.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: sí, es la característica diferenciadora de esta variante.

## Casos de uso

- Análisis de documentos escaneados: el codificador de resolución nativa permite extraer texto y estructura de facturas, contratos o formularios sin reescalado previo, y el modo thinking ayuda a resolver ambigüedades en campos mal digitalizados.
- Accesibilidad visual: descripción detallada de imágenes y vídeos para personas con discapacidad visual, aprovechando el razonamiento paso a paso para generar descripciones coherentes y contextualizadas.
- Moderación de contenido visual: clasificación de imágenes y fotogramas de vídeo con justificación razonada, útil en plataformas que necesitan explicar por qué se rechaza un contenido.
- Asistencia en investigación: interpretación de gráficos científicos y figuras de papers, donde el modelo razona sobre ejes, leyendas y tendencias antes de responder.
- Prototipado en hardware de consumo: con 2,13B parámetros en bfloat16 (aproximadamente 4,3 GB de pesos), cabe en GPUs consumer para desarrollo local y pruebas de concepto sin infraestructura cloud.
- Educación interactiva: tutor visual que analiza la foto de un problema de matemáticas o un diagrama y explica la solución paso a paso gracias al modo thinking.
- Ajuste fino domain-specific: la API de LoRA de KerasHub permite adaptar el modelo a dominios concretos (medicina, industria, retail) con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,3 GB solo para pesos, más overhead de activaciones y caché KV (estimación orientativa de 6-8 GB en total para contextos moderados).
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A10G, L4 o superiores para inferencia cómoda en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante), siempre que se use bfloat16 o cuantización adicional.
- Opciones de despliegue: KerasHub con backends JAX, PyTorch o TensorFlow. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL 2B Thinking (este) | 2,13B | No disponible | Si (imagen y video) | Apache 2.0 | Hugging Face (keras) |
| Qwen3-VL 2B Instruct | 2,13B | No disponible | Si (imagen y video) | Apache 2.0 | Hugging Face (keras) |
| Qwen3-VL 4B Thinking | 4,44B | No disponible | Si (imagen y video) | Apache 2.0 | Hugging Face (keras) |
| Qwen3-VL 8B Thinking | 8,77B | No disponible | Si (imagen y video) | Apache 2.0 | Hugging Face (keras) |

La comparación con modelos de otros fabricantes (Llama 3.2 Vision, Gemma 3, Phi-3.5 Vision) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; se recomienda evaluar sesgos visuales y culturales antes de desplegar en producción.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el modo thinking puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en imágenes ambiguas o de baja calidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la ficha; verificar con pruebas empíricas antes de asumir cobertura multilingüe.
- Restricciones de licencia: pesos bajo Apache 2.0, lo que permite uso comercial; el código Keras también es Apache 2.0. Verificar términos de la familia Qwen3-VL original en el repositorio de QwenLM.
- Caveat de producción: el modelo se distribuye como preset de KerasHub, no como safetensors o GGUF estándar; la integración con servidores de inferencia convencionales (vLLM, TGI) requiere conversión o adaptación no documentada.
- El modo thinking incrementa la latencia y el consumo de tokens frente a la variante Instruct; para aplicaciones de baja latencia, considerar `qwen3_vl_2b_instruct`.

## Enlaces

- Hugging Face: https://huggingface.co/keras/qwen3_vl_2b_thinking
- Model card de referencia Qwen3-VL 2B Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio Qwen3-VL (licencia y código): https://github.com/QwenLM/Qwen3-VL
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Documentación de Keras: https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
