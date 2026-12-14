# MSALabPKU/SAMTok-v2-27B

## Resumen

SAMTok-v2-27B es un modelo multimodal de lenguaje y visión (MLLM) de nivel de píxel desarrollado por el MSALabPKU (Multimedia Semantic Analytics Lab de la Universidad de Pekín). Se construye mediante ajuste fino sobre Qwen/Qwen3.8-27B y representa cualquier objeto de una imagen como dos tokens discretos del vocabulario, en lugar de emplear cabezas de segmentación externas. Esto unifica en un único modelo de predicción de siguiente token tareas como segmentación por referencia, captioning denso con grounding, comprensión de regiones con prompts flexibles y VQA general.

El modelo forma parte de una familia que abarca variantes de 0,8B, 2B, 4B, 9B y 27B, todas basadas en la serie Qwen3.5/Qwen3.8, junto con un tokenizador independiente (SAMTok-v2-Tokenizer) derivado de SAM 2.1 Hiera-Large. La propuesta resulta relevante porque elimina la necesidad de arquitecturas con cabezas especializadas: la segmentación se resuelve como generación de tokens, lo que simplifica el despliegue y permite integrar percepción de píxel y razonamiento lingüístico en un mismo pipeline autoregresivo.

Con 27.396 millones de parámetros y un repositorio de 54,8 GB en safetensors, se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Los idiomas declarados son inglés, chino y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B) con tokenizador de regiones RVQ de 2 tokens |
| Parametros totales | 27.396.203.760 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se apoya en Qwen3.8-27B como base y le añade un esquema de tokenización de objetos: cada objeto se codifica como la secuencia `<|mt_start|><|mt_XXXX|><|mt_YYYY|><|mt_end|>`, es decir, dos tokens discretos de un codebook RVQ de 2 × 2.048 entradas. El tokenizador flexible (SAMTok-v2-Tokenizer), basado en SAM 2.1 Hiera-Large, acepta prompts de punto, caja o máscara (o combinaciones) y los codifica en ese par de tokens, con decodificación inversa a máscaras de píxel. Así, la segmentación se resuelve mediante predicción de siguiente token estándar dentro del modelo de lenguaje.

El entrenamiento combina tres fases descritas en la model card: un mid-training con DenseWorld-v2, compuesto por 11,2 millones de imágenes de SA-1B con captions densos con grounding frase-a-máscara; un proceso de RL multi-experto y destilación (MOPD) que consolida expertos especializados por tarea en un único checkpoint preservando el rendimiento en VQA general; y el uso del dataset Open-Bee/Honey-Data-1M. No se detallan en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de lo indicado.

## Capacidades

- Segmentación por referencia (RES): genera máscaras de píxel a partir de expresiones lingüísticas.
- Segmentación multi-objetivo y sin objetivo (GRES): devuelve varias máscaras o indica que no hay coincidencias.
- Captioning denso con grounding: descripciones con frases ancladas a máscaras de región.
- Captioning de región y comprensión de regiones con prompts flexibles (punto, caja, máscara o combinación).
- VQA general y conversación multimodal multi-turno.
- Generación de texto y razonamiento lingüístico heredados de la base Qwen3.8-27B.
- Soporte multilingüe (inglés, chino y otros).
- Integración con `transformers` mediante `AutoModelForImageTextToText` y `AutoProcessor`.

## Casos de uso

- Anotación automática de datasets de segmentación: el modelo genera máscaras y captions con grounding sobre imágenes SA-1B o COCO, reduciendo el coste de etiquetado manual en pipelines de visión por computador.
- Edición de imágenes asistida por lenguaje: dado un prompt como "la taza de la izquierda", el modelo produce la máscara exacta que un pipeline posterior puede usar para inpainting o sustitución de fondo.
- Análisis de imágenes médicas o industriales con regiones de interés: el prompt flexible (caja o punto) permite delimitar lesiones o defectos y describirlos en lenguaje natural.
- Robótica y manipulación: la segmentación por referencia y el grounding denso permiten que un agente identifique y localice objetos concretos en la escena a partir de instrucciones verbales.
- Moderación de contenido visual: detección y localización de regiones específicas (por ejemplo, marcas de agua o elementos prohibidos) mediante segmentación multi-objetivo.
- Asistentes de accesibilidad: descripción densa de imágenes con referencias espaciales a objetos concretos, útil para usuarios con discapacidad visual.
- Automatización de flujos de e-commerce: extracción de productos y sus regiones en fotos de catálogo para generar fichas y recortes automáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55 GB solo para pesos, más overhead de activaciones y del tokenizador; se recomienda al menos 80 GB para ejecución cómoda.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU con `device_map="auto"`.
- En GPU de consumo (RTX 4090 24GB) no cabe en bfloat16; requeriría cuantización (no documentada oficialmente) o descarga por capas, con rendimiento degradado.
- Opciones de despliegue: `transformers` (versión ≥ 5.6) con `AutoModelForImageTextToText`; kernels opcionales `flash-linear-attention` y `causal-conv1d`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Segmentacion | Licencia |
|---|---|---|---|---|
| SAMTok-v2-27B | 27,4B | no disponible | Por tokens, sin cabeza externa | Apache 2.0 |
| SAMTok-v2-9B | ~9B | no disponible | Por tokens, sin cabeza externa | Apache 2.0 |
| Qwen3.8-27B (base) | 27B | no disponible | No nativa | no disponible |
| SAM 2.1 Hiera-Large | no disponible | no aplica | Segmentacion pura con prompts | Apache 2.0 |

La comparativa con modelos de la misma categoría (MLLM con segmentación) no está disponible en la información proporcionada; los datos de rendimiento de las alternativas tampoco se detallan.

## Limitaciones y advertencias

- No se han publicado métricas de benchmarks ni evaluaciones comparativas en la información disponible; la validación empírica queda pendiente.
- El codebook RVQ de 2 × 2.048 tokens impone un límite de resolución en la representación de objetos; objetos muy pequeños o con bordes complejos pueden perder precisión.
- El modelo depende de un tokenizador externo (SAMTok-v2-Tokenizer) para codificar y decodificar máscaras; su despliegue requiere cargar dos componentes.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en captions densos y VQA abierta.
- Sesgos potenciales heredados de los datos de entrenamiento (SA-1B, COCO, Honey-Data-1M) y de la base Qwen3.8-27B; no se documentan análisis de sesgo.
- Idiomas declarados limitados a inglés, chino y multilingüe genérico; el rendimiento en otras lenguas no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento y del modelo base.
- No se documentan requisitos de contexto largo ni límites de tokens de entrada; el rendimiento con imágenes de alta resolución o múltiples imágenes no está especificado.

## Enlaces

- Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-27B
- Página del proyecto: https://samtok-v2.harboryuan.workers.dev/
- GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper: https://arxiv.org/abs/2612.14240
- Colección Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Demo notebook: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- SAM 2.1 Hiera-Large: https://huggingface.co/facebook/sam2.1-hiera-large
