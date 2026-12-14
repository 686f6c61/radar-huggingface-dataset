# MSALabPKU/SAMTok-v2-2B

## Resumen

SAMTok-v2-2B es un modelo de lenguaje e imagen (MLLM) de 2.737.591.104 parámetros desarrollado por MSALabPKU (Multimedia Semantic Analytics Lab, Universidad de Pekín) y publicado como un ajuste fino del modelo base Qwen/Qwen3.5-2B. Su rasgo diferencial es que representa cualquier objeto de una imagen mediante dos tokens discretos del vocabulario (`<|mt_start|><|mt_XXXX|><|mt_YYYY|><|mt_end|>`), de modo que la segmentación de imágenes se resuelve como una predicción estándar de siguiente token en lugar de requerir cabeceras de segmentación externas. Esto unifica en un único checkpoint la segmentación por referencia, el captioning denso con grounding, la comprensión de regiones con prompts flexibles y el VQA general.

El modelo forma parte de una familia completa (0.8B, 2B, 4B, 9B y 27B) construida sobre Qwen3.5 y Qwen3.8, junto con un tokenizador independiente, SAMTok-v2-Tokenizer, basado en SAM 2.1 Hiera-Large. La variante de 2B se sitúa en el rango bajo de la familia, lo que la hace apta para despliegues con recursos limitados manteniendo las capacidades multimodales del sistema.

Es relevante ahora porque propone una alternativa a la arquitectura habitual de los MLLM de segmentación (un LLM más una cabecera de segmentación acoplada), sustituyéndola por un esquema de tokens discretos que se integra directamente en el pipeline de transformers y en el vocabulario del modelo. La licencia Apache 2.0 y la compatibilidad con endpoints del Hub facilitan su evaluación y su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM basado en Qwen3.5 (transformer multimodal con representación de objetos por tokens discretos) |
| Parametros totales | 2.737.591.104 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 5,5 GB) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SAMTok-v2 sigue un diseño de MLLM unificado sobre Qwen3.5-2B. En lugar de añadir una cabecera de segmentación externa, el modelo codifica cada objeto como una secuencia de dos tokens discretos del vocabulario (`<|mt_start|><|mt_XXXX|><|mt_YYYY|><|mt_end|>`), generados mediante predicción de siguiente token. El tokenizador asociado, SAMTok-v2-Tokenizer, parte de SAM 2.1 Hiera-Large y convierte prompts de punto, caja o máscara (o combinaciones de ellos) en un código de dos tokens con cuantización residual vectorial (RVQ) de 2 × 2.048 entradas, y decodifica esos tokens de vuelta a máscaras a nivel de píxel.

El entrenamiento combina tres fases descritas en la model card: un mid-training con DenseWorld-v2, que comprende 11,2 millones de imágenes de SA-1B con captions densos con grounding de frase a máscara; un proceso de RL multi-experto y destilación (MOPD) que consolida varios expertos especializados por tarea en un único checkpoint preservando el VQA general; y el uso del dataset Open-Bee/Honey-Data-1M. La model card no detalla el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de estas referencias.

## Capacidades

- Segmentación por referencia (RES): genera la máscara de un objeto descrito en lenguaje natural.
- Segmentación multiobjetivo y con detección de ausencia de objetivo (GRES): devuelve varias máscaras o indica que no hay coincidencias.
- Captioning denso con grounding: produce descripciones con frases ancladas a máscaras de región.
- Captioning de regiones y comprensión de regiones con prompts flexibles (punto, caja o máscara).
- VQA general sobre imágenes, preservado mediante el proceso de destilación multi-experto.
- Representación de objetos como tokens discretos integrados en el vocabulario, lo que permite tratar la segmentación como generación de texto.
- Soporte multilingüe declarado para inglés, chino y otros idiomas.
- Compatibilidad con la librería transformers (versión ≥ 5.6) y con endpoints del Hub.
- No se documenta en la información disponible soporte explícito de tool calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Anotación automática de datasets de segmentación: el modelo genera máscaras a partir de descripciones textuales y el tokenizador las decodifica a píxel, lo que permite preetiquetar imágenes de SA-1B o COCO y reducir el trabajo manual de revisión.
- Etiquetado denso con grounding para entrenamiento de detectores: a partir de una imagen se obtienen captions con frases ancladas a máscaras, útiles para construir pares texto-región en pipelines de datos.
- Búsqueda visual por descripción: dado un catálogo de imágenes, el modelo localiza y segmenta el objeto descrito por el usuario, lo que sirve de base para sistemas de búsqueda o filtrado visual.
- Edición y recorte de imágenes asistido: la máscara devuelta por el modelo puede alimentar herramientas de recorte, borrado o sustitución de fondos en flujos de edición por lenguaje natural.
- Análisis de imágenes médicas o industriales con prompts flexibles: la entrada admite puntos, cajas o máscaras combinadas, lo que encaja con flujos donde el operador marca una región y pide una segmentación refinada.
- Asistente multimodal conversacional: al conservar el VQA general, el modelo puede responder preguntas sobre imágenes y, en la misma conversación, segmentar los objetos mencionados.
- Moderación y análisis de contenido visual: la segmentación multiobjetivo con detección de ausencia permite comprobar de forma programática si una imagen contiene un objeto concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5,5 GB solo para los pesos del modelo, más el coste del tokenizador SAMTok-v2-Tokenizer y de las activaciones; se recomienda prever al menos 8-10 GB en total.
- GPU recomendadas: A100 o H100 para despliegues de producción con mayor throughput; RTX 4090 o RTX 3090 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más en bfloat16; con cuantización a 8 bits o 4 bits cabría en GPUs de 8 GB, aunque la model card no documenta cuantizaciones oficiales.
- Opciones de despliegue: transformers ≥ 5.6 con `AutoModelForImageTextToText`; la model card no menciona soporte verificado de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- El repositorio incluye kernels opcionales (`flash-linear-attention`, `causal-conv1d`) que pueden reducir latencia y memoria.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de segmentación | Licencia |
|---|---|---|---|---|
| SAMTok-v2-2B | 2,74B | No disponible | Tokens discretos en vocabulario | Apache 2.0 |
| SAMTok-v2-0.8B | No disponible | No disponible | Tokens discretos en vocabulario | Apache 2.0 |
| SAMTok-v2-4B | No disponible | No disponible | Tokens discretos en vocabulario | Apache 2.0 |
| SAMTok-v2-9B | No disponible | No disponible | Tokens discretos en vocabulario | Apache 2.0 |
| SAMTok-v2-27B | No disponible | No disponible | Tokens discretos en vocabulario | Apache 2.0 |

Las alternativas de la misma categoría (otros MLLM de segmentación con cabecera acoplada) no se detallan en la información proporcionada; los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al derivar de Qwen3.5-2B, el modelo puede heredar sesgos presentes en los datos de entrenamiento del modelo base.
- Riesgo de alucinación en las descripciones y en la localización de objetos: el modelo puede generar tokens de máscara para objetos que no existen en la imagen, aunque dispone de un modo de respuesta "sin objetivo" para mitigarlo.
- La longitud de contexto no está publicada, lo que impide planificar con precisión conversaciones o imágenes de alta resolución.
- El soporte multilingüe se declara de forma genérica (en, zh, multilingual), sin lista cerrada de idiomas ni evaluación por idioma; el rendimiento fuera de inglés y chino no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B y del tokenizador SAM 2.1 Hiera-Large, que pueden tener términos propios.
- El modelo requiere transformers ≥ 5.6 y código auxiliar del repositorio GitHub (`modeling.tokenizer`) para decodificar máscaras; no es un pipeline estándar de un solo paso.
- El número de descargas (83) y de likes (0) es muy bajo, por lo que la validación por parte de la comunidad es todavía escasa.
- El tokenizador de objetos está limitado a un código de dos tokens con RVQ de 2.048 entradas; la fidelidad de la máscara depende de esa cuantización y puede degradarse en objetos muy finos o complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-2B
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Colección SAMTok-v2: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Página del proyecto: https://samtok-v2.harboryuan.workers.dev/
- Repositorio GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper (arXiv): https://arxiv.org/abs/2612.14240
- Notebook de demostración: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
- SAM 2.1 Hiera-Large: https://huggingface.co/facebook/sam2.1-hiera-large
