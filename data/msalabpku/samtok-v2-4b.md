# MSALabPKU/SAMTok-v2-4B

## Resumen

SAMTok-v2-4B es un modelo multimodal de lenguaje y visión (MLLM) de nivel de píxel desarrollado por el MSALabPKU (Multimedia Semantic Analytics Lab, Universidad de Pekín). Se construye mediante un ajuste fino supervisado y RL sobre Qwen/Qwen3.5-4B y resuelve un problema clásico de los sistemas de segmentación visual: en lugar de acoplar cabezas de segmentación externas al LLM, representa cualquier objeto de la imagen como dos tokens discretos del vocabulario (`<|mt_XXXX|><|mt_YYYY|>`), de modo que la segmentación, la captioning densa con grounding y el VQA general se unifican bajo predicción de siguiente token estándar.

La familia completa incluye variantes de 0.8B, 2B, 4B, 9B y 27B, además de un tokenizador independiente (`SAMTok-v2-Tokenizer`, basado en SAM 2.1 Hiera-Large) que codifica indicaciones de punto, caja o máscara en un código de dos tokens mediante RVQ con 2 × 2048 entradas y las decodifica de vuelta a máscaras de píxeles. El modelo de 4B que nos ocupa tiene 5.194.702.336 parámetros almacenados y un repositorio de 10,4 GB en safetensors.

Su relevancia actual radica en que demuestra que la segmentación referida y la captioning densa con grounding pueden integrarse en el flujo autoregresivo del propio LLM sin arquitecturas auxiliares, lo que simplifica el despliegue y permite prompts visuales flexibles (punto, caja, máscara o combinaciones) dentro de una conversación multimodal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MLLM) sobre Qwen3.5; tokenización de objetos con RVQ 2 × 2048 |
| Parámetros totales | 5.194.702.336 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

SAMTok-v2 se apoya en Qwen3.5-4B como columna vertebral lingüística y añade un tokenizador de regiones independiente, `SAMTok-v2-Tokenizer`, construido sobre SAM 2.1 Hiera-Large. Este tokenizador acepta indicaciones de punto, caja o máscara (o combinaciones) y las comprime en un código de dos tokens discretos mediante cuantización vectorial residual (RVQ) con 2048 entradas por nivel; el decodificador invierte el proceso para producir máscaras de píxeles. El LLM emite esos dos tokens como parte de su secuencia generada, de forma que la salida de segmentación es simplemente texto con tokens especiales.

El entrenamiento combina tres fases descritas en la model card: un mid-training con DenseWorld-v2, que contiene 11,2 millones de imágenes de SA-1B anotadas con captions densas frase-a-máscara (grounded captions); ajuste con datos de Open-Bee/Honey-Data-1M; y una etapa de RL multi-experto con destilación (MOPD) que consolida varios expertos especializados por tarea en un único checkpoint, preservando el rendimiento en VQA general. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de las fuentes citadas.

## Capacidades

- Segmentación de expresiones referidas (RES): genera máscaras de píxeles a partir de una descripción en lenguaje natural.
- Segmentación multi-objetivo y con opción de no-objetivo (GRES): devuelve varias máscaras o indica explícitamente que no hay coincidencias.
- Captioning densa con grounding (dense grounded captioning): produce descripciones con frases ancladas a regiones de la imagen.
- Captioning de región: describe áreas concretas indicadas mediante punto, caja o máscara.
- Prompts visuales flexibles: acepta punto, caja, máscara o combinaciones como entrada para condicionar la respuesta.
- VQA general: mantiene capacidad de respuesta a preguntas visuales tras el proceso de consolidación multi-experto.
- Conversación multimodal multi-turno con plantilla de chat (`apply_chat_template`).
- Soporte multilingüe en inglés y chino, con cobertura multilingüe adicional declarada.
- Integración con `transformers>=5.6` mediante `AutoModelForImageTextToText` y `AutoProcessor`.

## Casos de uso

- Anotación automática de datasets de segmentación: el modelo genera máscaras y captions densas con grounding sobre imágenes de SA-1B o COCO, reduciendo el coste de etiquetado manual en pipelines de investigación.
- Edición de imágenes asistida por regiones: dado un prompt como "la taza de la izquierda", el modelo devuelve la máscara exacta que puede alimentar un pipeline de inpainting o sustitución de fondo.
- Análisis de imágenes médicas o industriales con regiones de interés: el captioning de región permite describir hallazgos en áreas delimitadas por cajas o puntos sin reentrenar el modelo.
- Asistentes conversacionales con referencia visual: en atención al cliente o soporte técnico, el usuario puede señalar una zona de una captura y preguntar por ella, y el modelo responde con descripciones ancladas a esa región.
- Control de calidad en visión por computador: comparar máscaras predichas por otros modelos con las generadas por SAMTok-v2 para detectar discrepancias en producción.
- Robótica y manipulación guiada por lenguaje: el robot recibe una instrucción del tipo "coge la pieza roja junto a la caja" y el modelo devuelve la máscara del objeto para el módulo de agarre.
- Indexación y búsqueda visual a nivel de objeto: extraer máscaras y captions densas para construir índices consultables por región en catálogos de producto o archivos audiovisuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 10-11 GB solo para los pesos del modelo de 4B; hay que sumar el tokenizador SAMTok-v2-Tokenizer (SAM 2.1 Hiera-Large) y el procesador de visión.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con margen suficiente.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB); en GPUs de 16 GB requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: `transformers` (recomendado por el autor), con soporte declarado de endpoints compatibles; se citan `flash-linear-attention` y `causal-conv1d` como kernels opcionales de aceleración. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAMTok-v2-4B | 5,19B | no disponible | MLLM con tokens de objeto (RVQ) | Apache 2.0 | Hugging Face |
| SAMTok-v2-2B | no disponible | no disponible | Misma familia, menor tamaño | Apache 2.0 | Hugging Face |
| SAMTok-v2-9B | no disponible | no disponible | Misma familia, mayor tamaño | Apache 2.0 | Hugging Face |
| SAMTok-v2-27B | no disponible | no disponible | Misma familia, tope de escala | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos competidores (por ejemplo, enfoques con cabezas de segmentación acopladas) que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks en la información disponible, por lo que el rendimiento real frente a alternativas no puede evaluarse con datos.
- La longitud de contexto no está documentada; conviene validarla empíricamente antes de usarla en conversaciones largas o imágenes de alta resolución.
- El modelo depende de un tokenizador externo (`SAMTok-v2-Tokenizer`) para decodificar máscaras; un fallo o desalineación entre ambos componentes rompe el pipeline de segmentación.
- La cobertura lingüística declarada se limita a inglés, chino y multilingüe genérico; no hay garantías sobre calidad en otros idiomas.
- Riesgo de alucinación inherente a los MLLM: puede generar descripciones o máscaras plausibles pero incorrectas, especialmente en escenas densas u objetos ambiguos.
- Sesgos de los datos de entrenamiento (SA-1B, Honey-Data-1M) no caracterizados en la información disponible.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.5 puede tener condiciones adicionales que conviene revisar antes de uso comercial.
- Requiere `transformers>=5.6` y Python ≥ 3.10, lo que puede complicar la integración en stacks antiguos.

## Enlaces

- Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-4B
- Página del proyecto: https://samtok-v2.harboryuan.workers.dev/
- GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper: https://arxiv.org/abs/2612.14240
- Colección en Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Notebook de demostración: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- SAM 2.1 Hiera-Large: https://huggingface.co/facebook/sam2.1-hiera-large
