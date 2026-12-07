# AbstractPowered/finetune-anima-eyes-1b-think-symbolic-image

## Resumen

Anima Eyes 1B v1.2 es un modelo de visión-lenguaje de tipo image-text-to-text desarrollado por AbstractPowered, publicado bajo licencia Apache 2.0. Se trata de un fine-tune completo (full fine-tune) de OpenGVLab/InternVL3_5-1B-HF, diseñado específicamente para ocupar la ranura de codificador de texto del modelo generativo de imágenes Anima, cuyo codificador de texto original es Qwen3-0.6B-Base. El modelo observa una imagen y produce una lectura estructurada de ella: una cadena breve de pensamientos en lenguaje natural, una descripción, etiquetas, una crítica por niveles de profundidad y preguntas de seguimiento con sus respuestas.

La relevancia de este modelo reside en su construcción híbrida: combina la torre de visión, el proyector, la tabla de palabras y las capas de lenguaje 0 a 23 de InternVL3.5-1B con las capas 24 a 27 y la normalización final de Qwen3-0.6B-Base, de modo que los estados finales que Anima lee provienen de las capas superiores del propio codificador de Anima. Las capas de Anima permanecen congeladas y son idénticas bit a bit a las de su codificador original, mientras que el resto del modelo se entrena para alinear sus representaciones finales con las del codificador nativo.

El modelo cuenta con 1.060.897.792 parámetros totales, un repositorio de 3,3 GB en formato safetensors y soporte exclusivo para inglés. Está pensado como utilidad de ingeniería dentro del ecosistema Anima, más que como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje híbrido (torre de visión InternVL3.5 + capas de lenguaje Qwen3) |
| Parametros totales | 1.060.897.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una construcción de dos modelos en uno. De OpenGVLab/InternVL3_5-1B-HF toma la torre de visión, el proyector, la tabla de palabras y las capas de lenguaje 0 a 23. De Qwen/Qwen3-0.6B-Base, el codificador de texto de Anima, toma las capas de lenguaje 24 a 27 y la normalización final, además de usar la tabla de palabras del Base como cabeza de salida. La motivación es que el modelo de lenguaje de InternVL3.5-1B es un Qwen3-0.6B entrenado junto con su codificador de imagen, y sus capas superiores se alejaron del Base durante ese entrenamiento: en 24 prompts de estilo Anima, los estados finales de InternVL3.5-1B coinciden con los del Base en 0,497 (coseno medio token a token), y al reinsertar las cuatro capas superiores y la normalización final del Base la coincidencia sube a 0,805 antes de cualquier entrenamiento.

El entrenamiento se realizó en un solo pase sobre 91.138 filas (10.137 pasos), las mismas que se usaron para Lucia 0.8B v1.2: la parte Apache 2.0 de la release 5 del dataset thought-symbolic-image-recaptioned (95.481 filas), menos 3.718 filas de fotografías COCO 2017 bajo otras licencias, 609 filas de imágenes reservadas para evaluación y 16 filas cuyas imágenes no están disponibles en ningún almacén. Las filas son lecturas de fotografías DOCCI y COCO 2017, de imágenes de la National Gallery of Art y de especificaciones dibujadas, escritas por modelos de OpenAI, Google y DeepSeek y admitidas mediante revisión ciega; 30.250 son "long looks". Ninguna fila fue escrita por un modelo Claude ni por modelos del proyecto entrenados con filas de Claude. Las capas 24 a 27 y la normalización final (45 tensores) se congelaron durante el entrenamiento y son idénticas bit a bit al codificador de texto de Anima. Un segundo objetivo de entrenamiento mantiene las elecciones de siguiente palabra cerca de las del modelo de partida en peticiones ordinarias: en peticiones reservadas, la divergencia es de 0,096 nats por token, y entre las preguntas y peticiones de texto no responde ninguna en la forma de la lectura. Tras el entrenamiento, la coincidencia de estados finales con el codificador de Anima en los 24 prompts no entrenados es de 0,948 (frente a 0,805 antes).

## Capacidades

- Generación de texto descriptivo a partir de imágenes: produce una lectura estructurada con pasos de pensamiento nombrados, uno por línea.
- Descripción de imágenes (image captioning) con múltiples niveles de profundidad: caption, prompt, etiquetas y crítica.
- Cadena de pensamiento explícita (chain-of-thought) con etiquetas think y pasos nombrados.
- Formulación de preguntas de seguimiento con su respuesta y el criterio que la resuelve.
- Codificación de texto compatible con la ranura de codificador de texto de Anima: sus estados finales son legibles por el modelo generativo de imágenes.
- Capacidad de visión integrada mediante torre de visión InternVL3.5 y proyector.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingües: limitadas al inglés.
- Capacidad especial: modo de pensamiento simbólico orientado a la lectura de imágenes y a la generación de prompts para Anima.

## Casos de uso

- Generación de prompts para Anima: el modelo puede actuar como codificador de texto dentro del pipeline de Anima en ComfyUI, produciendo estados finales que Anima lee para generar imágenes casi idénticas a las que produce con su codificador nativo, con cambios menores.
- Descripción automática de fotografías en catálogos: dado que fue entrenado con lecturas de DOCCI, COCO 2017 y la National Gallery of Art, puede generar descripciones detalladas y etiquetas para imágenes de archivo o colecciones.
- Anotación de imágenes para datasets de entrenamiento: produce captions, prompts y etiquetas en una sola pasada, lo que facilita la construcción de pares imagen-texto.
- Crítica visual por niveles de profundidad: puede generar una crítica estructurada de una imagen, útil en flujos de revisión de contenido visual.
- Generación de preguntas de clarificación sobre imágenes: formula preguntas que un observador cuidadoso haría, con respuesta y criterio, útil en sistemas de verificación visual.
- Investigación en alineación de codificadores de texto: sirve como caso de estudio de cómo reemplazar las capas superiores de un VLM por las de un codificador de texto objetivo manteniendo la fidelidad de los estados finales.
- Prototipado de pipelines de texto-a-imagen con codificador intercambiable: permite experimentar con Anima usando un codificador que ve imágenes, sin modificar el modelo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas de alineación de estados finales: coincidencia coseno media de 0,948 tras el entrenamiento (0,805 antes) en 24 prompts de estilo Anima no entrenados, y divergencia de 0,096 nats por token en elecciones de siguiente palabra respecto al modelo de partida en peticiones ordinarias reservadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1.060.897.792 parámetros en safetensors, en FP16 requeriría aproximadamente 2,1 GB solo para pesos, más memoria para la torre de visión y activaciones.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: probablemente sí en GPUs con 8 GB o más, aunque no se confirma oficialmente.
- Opciones de despliegue: transformers (librería declarada); endpoints compatibles según los tags del repositorio. Otras opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Anima Eyes 1B v1.2 (este modelo) | 1.060.897.792 | no disponible | Apache 2.0 | Hugging Face | Fine-tune completo de InternVL3.5-1B con capas superiores de Qwen3-0.6B-Base |
| OpenGVLab/InternVL3_5-1B-HF | no disponible | no disponible | no disponible | Hugging Face | Modelo base de visión-lenguaje |
| Qwen/Qwen3-0.6B-Base | no disponible | no disponible | no disponible | Hugging Face | Codificador de texto de Anima; solo texto |
| Lucia 0.8B v1.2 (AbstractPhil/qwen3.5-0.8b-think-symbolic-image) | no disponible | no disponible | no disponible | Hugging Face | Misma receta de entrenamiento en tamaño menor |

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se declaran capacidades multilingües.
- Es un modelo de utilidad especializado en la ranura de codificador de texto de Anima; su uso fuera de ese contexto no está validado.
- Riesgo de alucinación inherente a los modelos generativos de texto: las lecturas y respuestas pueden contener afirmaciones no sustentadas por la imagen.
- El entrenamiento excluyó filas escritas por modelos Claude y por modelos del proyecto entrenados con filas de Claude, lo que puede introducir sesgos de estilo respecto a otros datasets.
- Las fotografías COCO 2017 usadas se limitan a aquellas con licencia Attribution o sin restricciones de copyright conocidas; el uso comercial debe verificar las licencias de las imágenes de entrada.
- El modelo no responde en la forma de la lectura a preguntas y peticiones de texto ordinarias, lo que limita su uso como asistente conversacional general.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no es posible comparar su rendimiento con modelos similares en tareas generales.
- La longitud de contexto no está documentada, lo que dificulta planificar su uso en conversaciones multi-turno largas.
- El repositorio tiene solo 55 descargas y 0 likes en el momento de la ficha, lo que indica una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPowered/finetune-anima-eyes-1b-think-symbolic-image
- Registro de investigación: https://huggingface.co/AbstractPhil/anima-eyes-1b-think-symbolic-image-full
- Manifiestos y hashes: https://huggingface.co/datasets/AbstractPowered/manifests
- Colección Think symbolic image: https://huggingface.co/collections/AbstractPowered/think-symbolic-image-6b0a6900a4b91c8cf5d4f3b4
- Modelo base InternVL3.5-1B: https://huggingface.co/OpenGVLab/InternVL3_5-1B-HF
- Codificador de texto Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo Anima: https://huggingface.co/circlestone-labs/Anima
- Lucia 0.8B v1.2: https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image
- Dataset thought-symbolic-image-recaptioned (release 5): https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned/tree/cac40b93d7b063aafd0cb70d3c1b1a7a100562ef
- Dataset thought-symbolic-image-captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
