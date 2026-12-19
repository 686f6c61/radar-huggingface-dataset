# CMU-POPE/Qwen3-VL-2B-SFT-DescribeSolve-step390

## Resumen

Qwen3-VL-2B-SFT-DescribeSolve-step390 es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3-VL-2B-Instruct, publicado por el grupo CMU-POPE. El modelo está especializado en razonamiento geométrico multimodal: dado un diagrama y una pregunta, primero describe la figura y a continuación resuelve el problema. Se entrenó con el split de entrenamiento del dataset Geometry3K mediante ajuste completo de parámetros con LLaMA-Factory.

El modelo tiene 2.127.532.032 parámetros (aproximadamente 2,13 mil millones) y un tamaño de repositorio de 4,3 GB en formato safetensors. Es un baseline de investigación orientado a evaluar la estrategia "describe, then solve" en tareas de razonamiento geométrico con imágenes, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que sirve como referencia reproducible para comparar métodos de razonamiento multimodal en geometría, y por su tamaño reducido puede ejecutarse en GPUs de consumo para experimentación e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (modelo multimodal image-text-to-text basado en transformer) |
| Parametros totales | 2.127.532.032 (~2,13 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-2B-Instruct, un modelo multimodal de la familia Qwen3-VL que procesa entradas de imagen y texto y genera texto. Sobre esa base se realizó un ajuste fino supervisado de parámetros completos (full-parameter fine-tuning) con LLaMA-Factory, durante 390 pasos de entrenamiento, usando el split de entrenamiento del dataset hiyouga/geometry3k.

La particularidad del método es la construcción de los objetivos de entrenamiento: las respuestas objetivo consisten en una reescritura propia del modelo de una descripción de figura de referencia, seguida de una solución correcta. En inferencia, el modelo recibe únicamente la imagen y la pregunta, y debe producir primero la descripción y después la solución. No se dispone de información sobre número de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto multimodal a partir de imagen y texto (pipeline image-text-to-text).
- Razonamiento geométrico: descripción de diagramas y resolución de problemas de geometría.
- Estrategia "describe, then solve": genera una descripción de la figura antes de la solución.
- Formato de respuesta con respuesta final en `\boxed{}` según el ejemplo de uso de la model card.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades de la base Qwen3-VL-2B-Instruct (tool calling, agentes, multilingüismo): no verificadas específicamente tras el ajuste; no disponible en la información proporcionada.

## Casos de uso

- Investigación en razonamiento multimodal: el modelo actúa como baseline SFT para comparar la estrategia "describe, then solve" frente a otros métodos de entrenamiento en Geometry3K.
- Evaluación de pipelines de geometría: permite medir la precisión de resolución de problemas geométricos con diagramas en un entorno controlado y reproducible.
- Generación de descripciones de figuras: el modelo produce descripciones textuales de diagramas geométricos que pueden usarse como paso intermedio en sistemas de tutoría.
- Tutoría educativa experimental: dado un diagrama y una pregunta, el modelo puede generar una explicación paso a paso con la solución final, útil para prototipos de asistencia en matemáticas.
- Prototipado en GPUs de consumo: con ~2,13 B de parámetros y pesos safetensors de 4,3 GB, es viable para experimentación local en tarjetas consumer.
- Integración en pipelines de transformers: el ejemplo de la model card muestra carga directa con `AutoModelForImageTextToText` y `AutoProcessor`, facilitando su uso en scripts de evaluación.
- Análisis comparativo de modelos pequeños multimodales: sirve para estudiar el efecto del ajuste fino específico de dominio sobre una base de 2 B en tareas de visión y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 4,3 GB; en fp16 se estima un uso de VRAM de aproximadamente 5-6 GB incluyendo overhead de activaciones y caché, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) en precisión reducida.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas de 8 GB o más; no confirmado por el autor.
- Opciones de despliegue: transformers (método documentado en la model card con `AutoModelForImageTextToText`); vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-SFT-DescribeSolve-step390 | ~2,13 B | no disponible | no disponible | Apache 2.0 | Hugging Face (CMU-POPE) |
| Qwen/Qwen3-VL-2B-Instruct (base) | ~2 B | no disponible | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Otros modelos multimodales de ~2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con su modelo base Qwen/Qwen3-VL-2B-Instruct: el modelo aquí descrito añade un ajuste fino SFT específico para geometría con la estrategia "describe, then solve". No hay datos de rendimiento publicados que permitan cuantificar la mejora frente a la base.

## Limitaciones y advertencias

- Es un baseline de investigación: no se han publicado métricas que validen su rendimiento en producción.
- Riesgo de alucinación en descripciones de figuras y soluciones geométricas, inherente a modelos de 2 B ajustados con SFT.
- Dominio restringido: entrenado con Geometry3K, por lo que su generalización fuera de geometría no está garantizada.
- Contexto máximo e idiomas soportados no documentados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-VL-2B-Instruct debe cumplir su propia licencia (también Apache 2.0 según los metadatos).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria.
- No se documentan cuantizaciones oficiales ni integración con motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMU-POPE/Qwen3-VL-2B-SFT-DescribeSolve-step390
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset: hiyouga/geometry3k (referenciado en la model card)
