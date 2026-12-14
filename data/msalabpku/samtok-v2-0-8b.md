# MSALabPKU/SAMTok-v2-0.8B

## Resumen

SAMTok-v2-0.8B es un modelo multimodal de lenguaje y visión (MLLM) desarrollado por MSALabPKU (Multimedia Semantic Analytics Lab, Universidad de Pekín). Se trata de un fine-tune del modelo base Qwen/Qwen3.5-0.8B que aborda la segmentación de objetos a nivel de píxel sin necesidad de cabezas de segmentación externas: representa cualquier objeto de una imagen como dos tokens discretos del vocabulario (`<|mt_start|><|mt_XXXX|><|mt_YYYY|><|mt_end|>`), de modo que la segmentación, el captioning denso con grounding y el VQA general se resuelven mediante predicción de siguiente token estándar.

La familia SAMTok-v2 se publica en cinco tamaños (0.8B, 2B, 4B, 9B y 27B) más un tokenizador independiente (`SAMTok-v2-Tokenizer`, basado en SAM 2.1 Hiera-Large). Esta ficha cubre la variante de 0.8B, con 1.115.160.640 parámetros según los metadatos del Hub y un repositorio de 2,3 GB en safetensors. El modelo está pensado para entornos con recursos limitados que necesiten segmentación guiada por lenguaje, captioning con regiones y comprensión visual conversacional en un único checkpoint.

La relevancia actual del modelo radica en su enfoque de "tokenizar objetos": en lugar de añadir módulos de segmentación específicos, unifica tareas de visión densa y VQA en un solo espacio de tokens, lo que simplifica el despliegue y el entrenamiento conjunto. El modelo se distribuye con licencia Apache 2.0 y soporta inglés, chino y otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; tokenizador de regiones con RVQ de 2 x 2.048 tokens |
| Parametros totales | 1.115.160.640 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de carga usa bfloat16) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SAMTok-v2 se construye sobre Qwen3.5 como modelo de lenguaje y visión, y sustituye las cabezas de segmentación tradicionales por un esquema de tokenización discreta de objetos. El tokenizador de regiones (`SAMTok-v2-Tokenizer`, basado en SAM 2.1 Hiera-Large) codifica indicaciones de punto, caja o máscara (o combinaciones) en un código de dos tokens mediante RVQ de 2 x 2.048 entradas, y decodifica esos tokens de vuelta a máscaras a nivel de píxel. Así, la segmentación por referencia, el captioning denso con grounding, la comprensión de regiones con prompts flexibles y el VQA general se resuelven con predicción de siguiente token convencional.

El entrenamiento incluye una fase de mid-training denominada DenseWorld-v2, con 11,2 millones de imágenes de SA-1B y captioning denso frase-a-máscara, además del dataset Open-Bee/Honey-Data-1M. Posteriormente se aplica un proceso de RL multi-experto y destilación (MOPD) que consolida expertos especializados por tarea en un único checkpoint, preservando el rendimiento en VQA general. La model card menciona kernels opcionales de aceleración (`flash-linear-attention`, `causal-conv1d`) y requiere `transformers>=5.6`.

## Capacidades

- Segmentación por referencia (RES): genera máscaras de píxel a partir de una expresión de lenguaje sobre la imagen.
- Segmentación multiobjetivo y sin objetivo (GRES): puede devolver varias máscaras o indicar que no hay coincidencias.
- Captioning denso con grounding: descripciones con frases ancladas a regiones de la imagen.
- Captioning de regiones y comprensión de regiones con prompts flexibles (punto, caja, máscara o combinación).
- VQA general y conversación multimodal multi-turno.
- Salida estructurada mediante tokens especiales de región (`<|mt_start|>`, `<|mt_end|>`), compatible con decodificación a máscaras.
- Capacidades multilingües en inglés, chino y otros idiomas.
- Integración con el ecosistema transformers (`AutoModelForImageTextToText`, `AutoProcessor`).

## Casos de uso

- Segmentación por lenguaje en pipelines de anotación: dado un dataset de imágenes, el modelo genera máscaras a partir de descripciones textuales, lo que permite preetiquetar objetos y reducir el trabajo manual de anotadores en tareas de visión por computador.
- Generación de datos de entrenamiento con grounding: el captioning denso con frases ancladas a regiones sirve para construir datasets de imagen-texto-región de alta calidad a partir de imágenes no anotadas.
- Asistentes de edición de imagen: un editor puede seleccionar objetos mediante instrucciones en lenguaje natural ("la taza de la izquierda") y el modelo devuelve la máscara correspondiente para recortes, retoques o sustitución de fondos.
- Análisis de documentos y escenas: combinación de VQA general con segmentación para localizar y describir regiones concretas en capturas, diagramas o imágenes de producto.
- Robótica y percepción asistida de bajo coste: la variante de 0,8B cabe en GPUs de consumo y puede ejecutarse en el borde para tareas de referenciación visual en tiempo casi real.
- Moderación y análisis de contenido visual: detección y localización de objetos o regiones descritas por políticas textuales, con salida de máscaras para auditoría.
- Investigación en MLLM: base ligera para experimentar con tokenización de regiones, RL multi-experto y destilación sin requerir clústeres de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,2-2,5 GB solo para los pesos del modelo (1,115 mil millones de parámetros), más memoria para el tokenizador de regiones y las activaciones.
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100 para despliegues de producción; el modelo es pequeño y no requiere GPUs de centro de datos.
- Cabe en GPUs de consumo: sí, en tarjetas con 8 GB o más de VRAM en bfloat16; con cuantización a 8 bits o 4 bits podría caber en GPUs de 4-6 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (recomendado en la model card), con soporte de `device_map="auto"`; no se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAMTok-v2-0.8B | 1,115B | no disponible | Segmentacion y VQA unificados | Apache 2.0 | Hugging Face |
| SAMTok-v2-2B | no disponible | no disponible | Segmentacion y VQA unificados | Apache 2.0 | Hugging Face |
| SAMTok-v2-4B | no disponible | no disponible | Segmentacion y VQA unificados | Apache 2.0 | Hugging Face |
| SAM 2.1 Hiera-Large | no disponible | no aplica | Segmentacion de imagenes y video | no disponible | Hugging Face |

La comparación con modelos de la misma categoría (segmentación guiada por lenguaje) no está disponible en la información proporcionada; las alternativas más cercanas serían los propios tamaños superiores de la familia SAMTok-v2.

## Limitaciones y advertencias

- No se han publicado datos de sesgos en la información disponible; al derivar de Qwen3.5, puede heredar sesgos del corpus de entrenamiento del modelo base.
- Riesgo de alucinación en VQA y en captioning denso: las descripciones pueden incluir objetos o relaciones no presentes en la imagen.
- La segmentación depende del tokenizador de regiones externo (`SAMTok-v2-Tokenizer`); sin él no es posible decodificar máscaras.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones muy largas o imágenes de resolución extrema.
- Idiomas: la model card declara en, zh y multilingual, pero no se especifica la cobertura real por idioma ni la calidad en castellano.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5 y del tokenizador SAM 2.1, que pueden tener términos propios.
- Requiere `transformers>=5.6` y, opcionalmente, kernels específicos (`flash-linear-attention`, `causal-conv1d`); la compatibilidad con versiones anteriores no está garantizada.
- El modelo tiene solo 117 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-0.8B
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Colección SAMTok-v2: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Página del proyecto: https://samtok-v2.harboryuan.workers.dev/
- Repositorio GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper (arXiv): https://arxiv.org/abs/2612.14240
- Notebook de demo: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Demo en Colab: https://colab.research.google.com/github/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
- SAM 2.1 Hiera-Large: https://huggingface.co/facebook/sam2.1-hiera-large
