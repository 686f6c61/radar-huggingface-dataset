# ismielabir/finetuned-qwen25vl-3b-image-caption-model

## Resumen

El modelo `ismielabir/finetuned-qwen25vl-3b-image-caption-model` es un adaptador LoRA para generación de descripciones de imágenes (image captioning) construido sobre Qwen2.5-VL-3B-Instruct. Lo publica el usuario ismielabir en Hugging Face y su propósito es especializar un modelo vision-language generalista de 3.000 millones de parámetros en la tarea concreta de producir descripciones detalladas de imágenes en inglés, con un caso de uso explícito orientado a usuarios con discapacidad visual.

El modelo base, Qwen2.5-VL-3B-Instruct, pertenece a la familia Qwen2.5-VL de Alibaba, una arquitectura transformer multimodal que combina un codificador visual con un decoder de lenguaje. El ajuste se realizó con QLoRA en 4 bits mediante Unsloth, congelando el codificador visual y entrenando únicamente las capas de lenguaje con un rango LoRA de 16 y 29,9 millones de parámetros entrenables.

Es relevante porque demuestra el patrón habitual de especialización de modelos multimodales pequeños mediante adaptadores de bajo rango: el resultado ocupa apenas 0,1 GB en el repositorio y puede cargarse junto al modelo base en GPUs de consumo. Su utilidad práctica está acotada por la licencia Qwen Research, que restringe el uso comercial, y por un idioma de entrenamiento limitado al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) heredada de Qwen2.5-VL-3B-Instruct; adaptador LoRA sobre las capas de lenguaje |
| Parametros totales | No disponible para el adaptador; 3.000 millones en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Parametros entrenables | 29,9 millones (LoRA r=16, alpha=16) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; el adaptador se distribuye en safetensors y requiere el modelo base (posible carga en 4-bit con bitsandbytes) |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (licencia "other", no comercial) |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base Qwen/Qwen2.5-VL-3B-Instruct |
| Tamano del repositorio | 0,1 GB |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct, un modelo vision-language con un codificador visual y un decoder de lenguaje basado en transformer. El entrenamiento se realizó con QLoRA en 4 bits usando Unsloth, partiendo de la copia cuantizada `unsloth/Qwen2.5-VL-3B-Instruct-unsloth-bnb-4bit`. Solo se entrenaron las capas de lenguaje; el codificador visual permaneció congelado durante todo el proceso, de modo que las capacidades de percepción visual son las del modelo base y la especialización se concentra en la generación textual de descripciones.

La configuración LoRA emplea r=16, alpha=16 y dropout=0, con 29,9 millones de parámetros entrenables. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del uso de QLoRA y Unsloth para reducir los requisitos de memoria del ajuste fino.

## Capacidades

- Generación de descripciones detalladas de imágenes en inglés (image captioning), que es la tarea para la que fue ajustado.
- Comprensión visual básica heredada del modelo base Qwen2.5-VL-3B-Instruct: reconocimiento de objetos, escenas y texto en imágenes.
- Generación de texto condicionada por imagen mediante plantillas de chat conversacionales.
- Soporte de prompt de sistema y formato de chat multi-turno heredado del modelo base (no validado específicamente tras el ajuste).
- Capacidad de razonamiento y descripción de imágenes orientada a accesibilidad (el ejemplo de la model card pide una descripción para usuarios con discapacidad visual).
- No se documenta soporte específico de tool calling, function calling, agentes o modo thinking en la información proporcionada.
- Capacidades multilingües limitadas al inglés según la model card, aunque el modelo base soporta más idiomas.

## Casos de uso

- Descripción de imágenes para accesibilidad: el modelo genera texto descriptivo a partir de una imagen, tal como muestra el ejemplo de la model card, que pide una descripción detallada para un usuario con discapacidad visual. Es el caso de uso explícito del autor.
- Etiquetado automático de imágenes en catálogos: generación de pies de foto para bibliotecas de imágenes, productos o archivos fotográficos, aprovechando la especialización en captioning y el bajo coste de despliegue del adaptador de 0,1 GB.
- Generación de texto alternativo en pipelines de publicación web: integración en un CMS o pipeline de CI que procese imágenes subidas y genere atributos `alt` en inglés antes de la revisión humana.
- Preprocesado de datasets multimodales: creación de descripciones iniciales para conjuntos de datos de imagen-texto que luego se revisan o se usan como base para otros entrenamientos.
- Prototipado de asistentes visuales en investigación: al ser un adaptador pequeño sobre un modelo de 3B, permite experimentar con asistentes que describen imágenes en entornos de laboratorio con GPUs de consumo.
- Moderación y catalogación de contenido visual: generación de descripciones textuales de imágenes para sistemas de búsqueda o clasificación que operan sobre texto en lugar de píxeles.
- Educación y herramientas de apoyo: descripción de material gráfico para estudiantes con baja visión en entornos controlados y no comerciales, dado el carácter de investigación de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB, pero requiere cargar el modelo base Qwen2.5-VL-3B-Instruct (3.000 millones de parámetros) para funcionar.
- Con carga en 4 bits (como en el ejemplo de la model card con `load_in_4bit=True`), el modelo base ocupa aproximadamente 2 GB de VRAM, más el overhead del codificador visual y del runtime; en la práctica se recomienda al menos 6-8 GB de VRAM para trabajar con comodidad.
- En precisión completa (bf16/fp16) el modelo base requiere en torno a 6-7 GB de VRAM solo para los pesos, más memoria para activaciones y caché KV.
- Cabe en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente con cuantización de 4 bits.
- GPUs de centro de datos como A100 o H100 no son necesarias para inferencia básica, aunque aceleran el throughput en despliegues por lotes.
- Opciones de despliegue: el ejemplo oficial usa Unsloth (`FastVisionModel`) con Transformers; también puede cargarse con Transformers y bitsandbytes. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (adaptador LoRA sobre Qwen2.5-VL-3B-Instruct) | 3B base + 29,9M adaptador | No disponible | Image captioning en ingles | Qwen Research (no comercial) | Hugging Face |
| Qwen2.5-VL-3B-Instruct (modelo base) | 3B | No disponible en esta ficha | Vision-language generalista | Qwen Research / Apache 2.0 segun variante | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7B | No disponible en esta ficha | Vision-language generalista | Qwen Research | Hugging Face |
| Modelos de captioning especializados (p. ej. BLIP-2, LLaVA) | Variable | Variable | Image captioning | Variable | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible porque el autor no publica benchmarks. Frente al modelo base, la diferencia principal es la especialización en captioning a costa de posibles regresiones en otras tareas de razonamiento visual; frente a modelos más grandes como Qwen2.5-VL-7B, la ventaja es el menor coste de despliegue.

## Limitaciones y advertencias

- Licencia Qwen Research: uso no comercial únicamente; cualquier despliegue en producción comercial requiere revisar y negociar la licencia con el titular de los derechos.
- Idioma limitado al inglés según la model card; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje: puede describir objetos, texto o detalles que no están presentes en la imagen.
- El codificador visual está congelado, por lo que la calidad de percepción depende enteramente del modelo base y no se ha especializado en dominios visuales concretos (médico, satelital, industrial, etc.).
- No se documentan datos de entrenamiento, composición del dataset ni evaluación, lo que impide valorar sesgos y calidad de forma rigurosa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no publica benchmarks ni métricas de evaluación.
- Es un adaptador, no un modelo autónomo: requiere descargar y cargar el modelo base, lo que añade dependencias y consumo de memoria.
- No se documenta soporte de tool calling, agentes ni modo thinking; no debe asumirse su disponibilidad en producción.
- El ejemplo de la model card usa una ruta de imagen local (`/content/fghfgh.PNG`) y código de visualización con matplotlib, lo que sugiere un contexto de cuaderno de investigación más que de despliegue productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ismielabir/finetuned-qwen25vl-3b-image-caption-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Copia cuantizada usada en el entrenamiento: https://huggingface.co/unsloth/Qwen2.5-VL-3B-Instruct-unsloth-bnb-4bit
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- Repositorio oficial de Qwen2.5-VL: https://github.com/QwenLM/Qwen2.5-VL
