# MSALabPKU/SAMTok-v2-27B

## Resumen

SAMTok-v2-27B es un modelo de lenguaje e imagen (MLLM) de nivel de píxel desarrollado por MSALabPKU (Multimedia Semantic Analytics Lab, Universidad de Pekín) y publicado bajo licencia Apache 2.0. Se construye mediante fine-tuning del modelo base Qwen/Qwen3.8-27B y forma parte de una familia que abarca desde 0,8B hasta 27B parámetros. Su innovación principal es representar cualquier objeto de una imagen mediante dos tokens discretos de vocabulario en lugar de recurrir a cabezas de segmentación externas, unificando la segmentación por referencia, el captioning denso con grounding y el VQA general bajo un único esquema de predicción del siguiente token.

El modelo resuelve el problema de integrar comprensión visual y segmentación de píxel en un solo transformer autoregresivo. Para ello emplea un tokenizador de prompts flexible (SAMTok-v2-Tokenizer, basado en SAM 2.1 Hiera-Large) que codifica indicaciones de punto, caja o máscara en un código de dos tokens (RVQ de 2 × 2.048) y los decodifica de vuelta a máscaras de píxel. El entrenamiento combina un mid-training denso sobre 11,2 millones de imágenes de SA-1B con captions grounded frase-a-máscara (DenseWorld-v2) y una fase de RL multi-experto con destilación (MOPD) que consolida expertos especializados por tarea en un único checkpoint.

Con 27.396.203.760 parámetros reales en safetensors y un repositorio de 54,8 GB, el modelo está pensado para escenarios donde se requiere localización precisa de objetos junto con razonamiento visual conversacional, sin necesidad de pipelines separados de detección o segmentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.8, con tokenizador de objetos SAMTok-v2 (RVQ 2 × 2.048) |
| Parametros totales | 27.396.203.760 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume bfloat16 por el ejemplo de carga) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SAMTok-v2 se apoya en el modelo de lenguaje Qwen3.8-27B y le añade una vía de representación de objetos basada en tokens discretos. En lugar de acoplar una cabeza de segmentación externa, el modelo emite secuencias del tipo `<|mt_start|><|mt_XXXX|><|mt_YYYY|><|mt_end|>`, donde los dos tokens intermedios provienen de un codebook RVQ de 2 × 2.048 entradas generado por el tokenizador SAMTok-v2-Tokenizer (SAM 2.1 Hiera-Large). Este tokenizador acepta prompts de punto, caja o máscara, o combinaciones de ellos, y permite tanto codificar regiones como decodificar los tokens generados a máscaras de píxel. La integración con el LLM hace que segmentación, captioning grounded y VQA compartan el mismo mecanismo de predicción del siguiente token.

El entrenamiento se estructura en varias fases. Primero, un mid-training sobre DenseWorld-v2, compuesto por 11,2 millones de imágenes de SA-1B con captions densos que enlazan frases con máscaras. Después, una fase de RL multi-experto con destilación (MOPD) que fusiona expertos especializados en cada tarea en un único checkpoint, preservando el rendimiento en VQA general. El modelo también referencia el dataset Open-Bee/Honey-Data-1M. La model card menciona kernels opcionales de flash-linear-attention y causal-conv1d, lo que sugiere el uso de capas de atención lineal o híbridas en el tokenizador o en el modelo, aunque no se detalla su configuración exacta.

## Capacidades

- Segmentación por referencia (RES): genera máscaras de píxel a partir de una expresión en lenguaje natural.
- Segmentación multiobjetivo y sin objetivo (GRES): devuelve varias máscaras o indica explícitamente que el objeto no está en la imagen.
- Captioning denso con grounding: produce descripciones frase a máscara sobre imágenes complejas.
- Captioning de región: describe una región concreta indicada mediante prompt visual.
- Prompts visuales flexibles: acepta puntos, cajas, máscaras o combinaciones como entrada.
- VQA general y conversación multimodal multi-turno.
- Generación de texto y razonamiento sobre imágenes.
- Soporte multilingüe en inglés, chino y otros idiomas.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Anotación automática de datasets de segmentación: el modelo genera máscaras y captions grounded que pueden revisarse y corregirse, reduciendo el coste de etiquetado manual en pipelines de visión por computador.
- Edición de imágenes asistida por lenguaje: dada una instrucción como "segmenta el gato de la izquierda", el modelo devuelve la máscara lista para aplicar sobre la imagen en herramientas de retoque o composición.
- Robótica e interacción física: la localización precisa de objetos mediante prompts de punto o caja permite a un agente identificar y manipular elementos concretos del entorno.
- Análisis de imágenes médicas o industriales: la segmentación por referencia con posibilidad de indicar "ninguno" ayuda a filtrar falsos positivos en inspección visual automatizada.
- Accesibilidad: descripción densa de escenas con localización de objetos para sistemas de asistencia a personas con discapacidad visual.
- Moderación y análisis de contenido: detección y localización de elementos concretos en imágenes (por ejemplo, marcas o personas) con captions que justifican la decisión.
- Asistentes conversacionales multimodales: VQA multi-turno con capacidad de referirse a regiones concretas de la imagen durante la conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27.396 millones de parámetros en bfloat16 se requieren aproximadamente 55 GB solo para los pesos, más overhead de activaciones y del tokenizador; el repositorio ocupa 54,8 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bfloat16 sin cuantizar. Una RTX 4090 (24 GB) no permite cargar el modelo completo en bfloat16.
- Cabe en GPU de consumo: no en su tamaño completo; requeriría cuantización agresiva (no documentada en la información disponible) o descarga parcial a CPU.
- Opciones de despliegue: transformers (>=5.6) con `AutoModelForImageTextToText` y `AutoProcessor`; el ejemplo oficial usa `device_map="auto"` y `dtype=torch.bfloat16`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de segmentación | Licencia |
|---|---|---|---|---|
| SAMTok-v2-27B | 27,4B | no disponible | Tokens discretos en el LLM (RVQ 2 × 2.048) | Apache 2.0 |
| SAMTok-v2-9B | no disponible | no disponible | Tokens discretos en el LLM | Apache 2.0 |
| SAM 2.1 Hiera-Large | no disponible | no disponible | Segmentación dedicada con prompts | Apache 2.0 (según el modelo referenciado) |
| Qwen3.8-27B (base) | 27B (aproximado) | no disponible | Sin segmentación | no disponible |

La familia SAMTok-v2 ofrece variantes de 0,8B, 2B, 4B, 9B y 27B sobre Qwen3.5/Qwen3.8, lo que permite elegir el tamaño según los recursos disponibles. Frente a SAM 2.1, la diferencia clave es que SAMTok-v2 integra la segmentación dentro del modelo de lenguaje, habilitando tareas combinadas de VQA y grounding en un solo paso.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base Qwen3.8, es probable que arrastre sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: el modelo puede generar descripciones o máscaras para objetos inexistentes, aunque incluye la capacidad explícita de responder "There is no such object in the image" en tareas sin objetivo.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; los idiomas principales son inglés y chino, con soporte multilingüe no detallado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias del modelo base Qwen3.8 y del tokenizador SAM 2.1.
- Caveats para producción: requiere `transformers>=5.6` y dependencias específicas (flash-linear-attention, causal-conv1d opcionales); el tokenizador debe cargarse por separado, lo que añade complejidad al despliegue. El modelo tiene solo 47 descargas y 0 likes en el momento de la consulta, por lo que su validación comunitaria es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-27B
- Página del proyecto: https://samtok-v2.harboryuan.workers.dev/
- GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper: https://arxiv.org/abs/2612.14240
- Colección en Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Notebook de demostración: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
