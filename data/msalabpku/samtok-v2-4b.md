# MSALabPKU/SAMTok-v2-4B

## Resumen

SAMTok-v2-4B es un modelo multimodal de lenguaje y visión (MLLM) de nivel de píxel desarrollado por el MSALab de la Universidad de Pekín (MSALabPKU). Se construye mediante ajuste fino del modelo base Qwen/Qwen3.5-4B y pertenece a la familia SAMTok-v2, que incluye variantes de 0,8B, 2B, 4B, 9B y 27B, además de un tokenizador independiente. Su innovación principal consiste en representar cualquier objeto de una imagen mediante dos tokens discretos del vocabulario, en lugar de emplear cabezas de segmentación externas, unificando así la segmentación referida, el captioning denso con grounding, la comprensión de regiones con prompts flexibles y el VQA general bajo un esquema estándar de predicción del siguiente token.

El modelo resuelve el problema de integrar segmentación a nivel de píxel dentro de un MLLM conversacional sin añadir módulos externos, lo que simplifica el despliegue y permite que la segmentación se exprese como texto generado. Con 5.194.702.336 parámetros reales en safetensors y un repositorio de 10,4 GB, se posiciona como una opción de tamaño medio dentro de la familia, adecuada para entornos con recursos moderados.

Es relevante ahora porque combina un tokenizador de prompts flexible (punto, caja o máscara, o cualquier combinación) con un corpus de preentrenamiento denso a gran escala (DenseWorld-v2, con 11,2 millones de imágenes de SA-1B y captions con grounding) y una etapa de RL multi-experto con destilación (MOPD) que consolida expertos especializados en una única checkpoint preservando el VQA general. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MLLM) basado en Qwen3.5, con tokenizador de regiones RVQ de 2 tokens |
| Parametros totales | 5.194.702.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SAMTok-v2-4B es un MLLM construido sobre Qwen3.5-4B mediante ajuste fino. Su componente distintivo es el tokenizador de regiones SAMTok-v2-Tokenizer (basado en SAM 2.1 Hiera-Large), que codifica prompts de punto, caja o máscara, o cualquier combinación de ellos, en un código de dos tokens mediante RVQ de 2 × 2.048, y decodifica esos tokens de vuelta a máscaras de píxel. De este modo, el modelo representa cualquier objeto de la imagen como la secuencia `<|mt_start|><|mt_XXXX|><|mt_YYYY|><|mt_end|>`, y la segmentación se produce como generación de texto estándar, sin cabezas de segmentación externas.

El entrenamiento incluye una fase de mid-training con DenseWorld-v2, compuesta por 11,2 millones de imágenes de SA-1B con captions densos con grounding de frase a máscara, y una etapa de RL multi-experto con destilación (MOPD) que consolida expertos especializados por tarea en una única checkpoint preservando el rendimiento en VQA general. El modelo se distribuye para transformers ≥ 5.6 y admite kernels rápidos opcionales (flash-linear-attention, causal-conv1d). No se dispone de datos sobre el número total de tokens de entrenamiento ni sobre la composición detallada del dataset más allá de los dos conjuntos citados.

## Capacidades

- Generación de texto y razonamiento visual (VQA) sobre imágenes.
- Segmentación referida (RES): genera la máscara de un objeto descrito en lenguaje natural.
- Segmentación multi-objetivo y con detección de ausencia (GRES): segmenta todas las instancias que coinciden o responde que no existe el objeto.
- Captioning denso con grounding (dense grounded captioning): frases asociadas a máscaras.
- Captioning de regiones (region-captioning).
- Comprensión de regiones con prompts visuales flexibles: punto, caja, máscara o combinaciones.
- Conversación multi-turno multimodal.
- Soporte multilingüe (inglés, chino y otros idiomas).
- No se ha documentado soporte explícito de tool calling, function calling, agentes o modo thinking en la información disponible.

## Casos de uso

- Anotación automática de datasets de segmentación: el modelo genera máscaras y captions con grounding a partir de imágenes y descripciones, reduciendo el coste de etiquetado manual en pipelines de visión por computador.
- Edición de imágenes asistida por lenguaje: dado un prompt como "la taza de la izquierda", el modelo produce la máscara correspondiente que un pipeline posterior puede usar para recortar, recolorear o eliminar el objeto.
- Búsqueda visual por descripción: integrado en un sistema de recuperación, permite localizar y segmentar objetos descritos en lenguaje natural dentro de catálogos o archivos de imágenes.
- Análisis de imágenes médicas o satelitales: la segmentación referida y multi-objetivo permite aislar regiones de interés descritas por el usuario sin entrenar cabezas específicas.
- Asistentes conversacionales con capacidad visual: el modelo mantiene diálogos multi-turno sobre una imagen y puede responder preguntas generales (VQA) además de segmentar cuando se le pide.
- Moderación y control de calidad de contenido visual: la detección de ausencia de objeto (respuesta "no existe tal objeto") resulta útil para verificar la presencia de elementos en imágenes de forma automatizada.
- Generación de descripciones densas para accesibilidad: captioning de regiones que describe cada objeto y su ubicación para sistemas de descripción de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.194.702.336 parámetros en bfloat16, se requieren aproximadamente 10,4 GB solo para los pesos, más memoria para el tokenizador de regiones y las activaciones; en cuantización de 8 bits bajaría a unos 5,2 GB y en 4 bits a unos 2,6 GB, aunque no se confirman formatos de cuantización soportados.
- GPU recomendadas: A100 o H100 para despliegue en producción con bfloat16 y lotes grandes; RTX 4090 (24 GB) para inferencia en bfloat16 con una sola imagen.
- Cabe en GPU de consumo: sí, en RTX 4090 y posiblemente en GPUs de 16 GB con cuantización, aunque no se confirma soporte de cuantización.
- Opciones de despliegue: transformers (AutoModelForImageTextToText y AutoProcessor), con kernels opcionales flash-linear-attention y causal-conv1d; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de segmentacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAMTok-v2-4B | 5.194.702.336 | no disponible | Tokens discretos en el vocabulario (2 tokens por objeto) | apache-2.0 | Hugging Face |
| SAMTok-v2-2B | no disponible | no disponible | Tokens discretos en el vocabulario | apache-2.0 | Hugging Face |
| SAMTok-v2-9B | no disponible | no disponible | Tokens discretos en el vocabulario | apache-2.0 | Hugging Face |
| SAMTok-v2-27B | no disponible | no disponible | Tokens discretos en el vocabulario | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las variantes de la familia para una comparación cuantitativa con alternativas externas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5 y de datasets de imágenes (SA-1B, COCO), puede heredar sesgos de representación de esos corpus.
- Riesgo de alucinación: como todo MLLM, puede generar descripciones o máscaras incorrectas; la decodificación de tokens de región a máscara depende del tokenizador externo, por lo que errores en la secuencia de tokens producen segmentaciones inválidas.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; los idiomas principales son inglés y chino, con soporte multilingüe no cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias del modelo base Qwen3.5 y del tokenizador SAM 2.1 subyacente.
- Caveats para producción: requiere transformers ≥ 5.6, Python ≥ 3.10 y el tokenizador de regiones cargado por separado; no se documentan formatos de cuantización ni soporte de servidores de inferencia de alto rendimiento, lo que puede limitar el despliegue a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-4B
- Página del proyecto: https://samtok-v2.harboryuan.workers.dev/
- GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper: https://arxiv.org/abs/2612.14240
- Colección en Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Notebook de demostración: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
