# kerasformers/internvl3.5-2b

## Resumen

InternVL3.5-2B es un modelo multimodal de tipo image-text-to-text desarrollado originalmente por OpenGVLab (grupo de investigación de la Universidad de Shanghái Jiao Tong y el Shanghai AI Laboratory). Esta ficha concreta, publicada por el usuario kerasformers bajo el identificador `kerasformers/internvl3.5-2b`, es una conversión pura a Keras 3 del checkpoint upstream `OpenGVLab/InternVL3_5-2B-HF`, empaquetada para la librería ZeroModels. El modelo resuelve tareas de comprensión conjunta de imagen y texto: descripción de imágenes, respuesta a preguntas visuales (VQA), razonamiento multimodal y generación de texto condicionada por una o varias imágenes.

La relevancia de esta conversión es de índole práctica: permite ejecutar el mismo checkpoint sin modificar sobre tres backends de Keras 3 (TensorFlow, PyTorch y JAX), lo que facilita la portabilidad entre ecosistemas y la integración en pipelines existentes de cualquiera de los tres frameworks. El checkpoint se sirve mediante `InternVLProcessor` y `InternVLConditionalGenerate`, con pesos almacenados en bfloat16.

El modelo pertenece a la familia InternVL3.5, presentada en el paper arXiv:2508.18265, que incide en versatilidad, razonamiento y eficiencia. Con 2B parámetros se sitúa en el segmento de modelos multimodales ligeros, apto para despliegue en hardware de gama media. La licencia es Apache 2.0 según la model card upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder visual + modelo de lenguaje); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 2B (aproximadamente 2.000 millones, según el nombre del checkpoint) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos Keras 3 nativos (conversión de safetensors); repo de 4,7 GB; no se indica GGUF |
| Pipeline | image-text-to-text |
| Backends soportados | TensorFlow, PyTorch, JAX (vía Keras 3) |
| Librería | zeromodels |
| Modelo base | OpenGVLab/InternVL3_5-2B-HF |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna más allá de su naturaleza multimodal image-text-to-text. Por la familia a la que pertenece (InternVL3.5, arXiv:2508.18265) y por los papers citados en la model card, se trata de un modelo que combina un encoder de visión con un modelo de lenguaje, procesando la imagen y el texto de forma conjunta mediante un procesador dedicado (`InternVLProcessor`). La conversión de kerasformers no modifica los pesos: los almacena en bfloat16 y los expone mediante una implementación única en Keras 3 que funciona sin cambios en TensorFlow, PyTorch y JAX.

Respecto al entrenamiento, la model card de esta conversión no aporta datos sobre número de tokens, composición del dataset ni si hubo RLHF o DPO; esa información correspondería a la model card upstream de OpenGVLab, que no se incluye en la información disponible. Los papers referenciados (InternVL3.5, Qwen3 Technical Report y YaRN) sugieren que la familia emplea componentes y técnicas de esas líneas de trabajo, incluyendo extensión de contexto tipo YaRN, pero no se confirma en esta ficha qué partes aplican específicamente al checkpoint de 2B.

## Capacidades

- Generación de texto condicionada por imagen (image + text -> text) mediante el pipeline image-text-to-text.
- Descripción de imágenes y respuesta a preguntas visuales (VQA) en una sola pasada.
- Conversación multimodal multi-turno a través de la API de `conversation` del procesador.
- Ejecución portable en tres backends de Keras 3 (TensorFlow, PyTorch, JAX) sin cambios de código.
- Soporte de razonamiento multimodal según la línea InternVL3.5 (el alcance exacto en el checkpoint de 2B no está detallado en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking, visión adicional, audio: no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes en catálogos de producto: el modelo recibe una imagen y genera una descripción textual en una sola llamada, adecuado para generar metadatos de e-commerce de forma masiva con un modelo de 2B que cabe en hardware modesto.
- Accesibilidad: generación de texto alternativo para imágenes en aplicaciones web, integrando el modelo en el backend para producir descripciones breves a partir de la API de conversación del procesador.
- Moderación de contenido visual asistida: clasificación y descripción de imágenes subidas por usuarios, usando la salida textual del modelo como señal para revisión humana posterior.
- Extracción de información de documentos escaneados: preguntas directas sobre capturas o fotos de documentos, aprovechando la capacidad VQA para responder consultas concretas sobre el contenido visible.
- Prototipado rápido multiplataforma: equipos que necesitan validar un pipeline multimodal en TensorFlow, PyTorch y JAX con el mismo código, gracias a la implementación única de Keras 3 que ofrece esta conversión.
- Asistencia en investigación educativa: análisis de imágenes científicas o didácticas con preguntas en inglés, en entornos donde se prefiere un modelo pequeño y con licencia Apache 2.0 frente a alternativas de mayor tamaño.
- Integración en aplicaciones de escritorio o edge: al ser un modelo de 2B en bfloat16, es candidato para despliegues con recursos limitados, siempre que se valide el rendimiento real en el hardware objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un checkpoint de 2B en bfloat16 ocupa aproximadamente 4-5 GB de pesos, por lo que se necesita margen adicional para activaciones y el encoder visual; el repo completo ocupa 4,7 GB.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría esperar funcionamiento en GPUs de consumo con suficiente VRAM, pero no se confirma.
- ¿Cabe en GPU de consumo? Probable en GPUs con 8 GB o más de VRAM, aunque no está verificado en la información proporcionada.
- Opciones de despliegue: la vía documentada es la librería ZeroModels con Keras 3 (`InternVLConditionalGenerate.from_weights`), seleccionando backend mediante la variable `KERAS_BACKEND` (torch, jax o tensorflow). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| kerasformers/internvl3.5-2b | ~2B | No disponible | Apache 2.0 | Pesos Keras 3 (TF/PyTorch/JAX) | Conversión de OpenGVLab/InternVL3_5-2B-HF |
| OpenGVLab/InternVL3_5-2B-HF | ~2B | No disponible | Apache 2.0 | Safetensors (HF Transformers) | Checkpoint upstream original |
| Otros modelos multimodales de ~2B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Idiomas: la etiqueta de idioma es únicamente inglés; el rendimiento en castellano no está garantizado ni documentado.
- Contexto: no se especifica la longitud máxima de contexto, lo que impide planificar aplicaciones con documentos o conversaciones largas.
- Alucinación: como todo modelo generativo multimodal, puede producir descripciones o respuestas no fundamentadas en la imagen; requiere validación en producción.
- Sesgos: no se documentan sesgos conocidos en la información disponible; deben evaluarse empíricamente antes de un uso sensible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos de la model card upstream de OpenGVLab, que es la fuente autoritativa.
- Madurez de la conversión: se trata de una conversión de terceros (kerasformers) con 170 descargas y 0 likes en el momento de la consulta; no es el checkpoint oficial y su soporte depende del proyecto ZeroModels.
- Ecosistema: el despliegue documentado pasa por la librería ZeroModels; no hay constancia de soporte en vLLM, llama.cpp u otros servidores de inferencia habituales.
- Precisión: los pesos están en bfloat16; no se documentan variantes cuantizadas (GGUF, AWQ, GPTQ) para reducir requisitos de memoria.
- Fecha de creación del repositorio: la model card indica 2026-08-17, dato que conviene contrastar antes de tomar decisiones de adopción.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/kerasformers/internvl3.5-2b
- Modelo base upstream: https://huggingface.co/OpenGVLab/InternVL3_5-2B-HF
- Repositorio ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentación de InternVL en ZeroModels: https://imvision12.github.io/ZeroModels/internvl/
- Colección InternVL en Hugging Face: https://huggingface.co/collections/zeromodels/internvl-6a8eae0aeee279da77e075c7
- Paper InternVL3.5 (arXiv:2508.18265): https://arxiv.org/abs/2508.18265
- Paper InternVL3.5 en HF Papers: https://huggingface.co/papers/2508.18265
- Paper Qwen3 Technical Report (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen3 en HF Papers: https://huggingface.co/papers/2505.09388
- Paper YaRN (arXiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper YaRN en HF Papers: https://huggingface.co/papers/2309.00071
