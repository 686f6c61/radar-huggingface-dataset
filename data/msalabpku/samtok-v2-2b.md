# MSALabPKU/SAMTok-v2-2B

## Resumen

SAMTok-v2-2B es un modelo multimodal de lenguaje y visión (MLLM) desarrollado por MSALabPKU (Multimedia Semantic Analytics Lab, Universidad de Pekín) que representa objetos de imagen mediante tokens discretos del vocabulario en lugar de cabezas de segmentación externas. Construido como un fine-tuning de Qwen/Qwen3.5-2B, el modelo unifica segmentación por referencia (RES), segmentación con múltiples objetivos, captioning denso con grounding, comprensión de regiones con prompts flexibles y VQA general dentro de un único esquema de predicción del siguiente token.

La innovación central es el tokenizador de prompts flexibles SAMTok-v2-Tokenizer, basado en SAM 2.1 Hiera-Large, que codifica puntos, cajas o máscaras (o combinaciones) en un código de dos tokens discretos (RVQ de 2 × 2.048) y los decodifica de vuelta a máscaras a nivel de píxel. Así, cualquier objeto se expresa como la secuencia `<|mt_start|><|mt_XXXX|><|mt_YYYY|><|mt_end|>`, eliminando la necesidad de módulos de segmentación acoplados y permitiendo que la segmentación se genere con el mismo decodificador autorregresivo que el texto.

El modelo forma parte de una familia que va de 0,8B a 27B parámetros y se distribuye con licencia Apache 2.0. Su relevancia actual radica en que demuestra que tareas de percepción densa (máscaras a nivel de píxel) pueden integrarse en el paradigma estándar de los MLLM sin arquitecturas auxiliares, manteniendo además capacidades generales de VQA gracias a una etapa de consolidación multi-experto (MOPD) con RL y destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5) con tokenizador de objetos RVQ basado en SAM 2.1 Hiera-Large |
| Parametros totales | 2.737.591.104 (2,74B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 5,5 GB |
| Modelo base | Qwen/Qwen3.5-2B (finetune) |
| Libreria | transformers (>= 5.6) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

SAMTok-v2 se apoya en el backbone Qwen3.5-2B, un transformer multimodal, y añade un tokenizador de objetos discreto independiente (SAMTok-v2-Tokenizer) derivado de SAM 2.1 Hiera-Large. Este tokenizador usa cuantización residual vectorial (RVQ) de dos niveles con 2.048 entradas por nivel, de modo que cada objeto o región se codifica en dos tokens del vocabulario del modelo. La decodificación inversa reconstruye máscaras binarias a nivel de píxel a partir de esos tokens, lo que permite que la segmentación se emita como texto generado sin cabezas específicas.

El entrenamiento incluye una fase de mid-training con DenseWorld-v2, compuesto por 11,2 millones de imágenes de SA-1B con captions densos que vinculan frases a máscaras (grounded captions). Posteriormente se aplica una etapa de consolidación multi-experto (MOPD: Multi-Expert RL & Distillation) que fusiona expertos especializados por tarea en un único checkpoint unificado, preservando el rendimiento en VQA general. El modelo también se apoya en el dataset Open-Bee/Honey-Data-1M. La model card menciona kernels opcionales flash-linear-attention y causal-conv1d, lo que sugiere componentes de atención lineal o convolucional en el backbone.

## Capacidades

- Generación de texto y respuesta visual a preguntas (VQA) sobre imágenes.
- Segmentación por referencia (RES): genera máscaras de píxel para un objeto descrito en lenguaje natural.
- Segmentación con múltiples objetivos y detección de ausencia de objetivo (GRES): devuelve varias máscaras o indica que el objeto no existe.
- Captioning denso con grounding: descripciones con frases vinculadas a máscaras de región.
- Captioning de región y comprensión de regiones con prompts visuales flexibles (punto, caja, máscara o combinación).
- Representación de objetos como tokens discretos integrados en el vocabulario del modelo.
- Conversación multi-turno con imágenes (etiqueta conversational).
- Capacidades multilingües limitadas a inglés, chino y otros idiomas no especificados.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Anotación automática de datasets de segmentación: el modelo genera máscaras a nivel de píxel a partir de descripciones textuales, lo que permite preetiquetar imágenes de gran volumen (por ejemplo, catálogos de productos o imágenes médicas) y reducir el coste de anotación manual.
- Edición de imágenes asistida por lenguaje: dado un prompt como "la camiseta del niño", el modelo devuelve la máscara correspondiente que un pipeline posterior puede usar para recolorear, borrar o sustituir la región.
- Búsqueda visual por atributos: integrado en un motor de búsqueda, el modelo localiza y segmenta objetos descritos en lenguaje natural dentro de imágenes de inventario o archivos fotográficos.
- Moderación y análisis de contenido visual: segmentación de regiones concretas (por ejemplo, marcas de agua, logotipos o elementos sensibles) para su revisión o censura automática.
- Generación de descripciones densas para accesibilidad: producir captions con grounding que asocien cada frase a la región de la imagen, útiles para lectores de pantalla avanzados o interfaces de realidad aumentada.
- Robótica y manipulación guiada por visión: usar las máscaras por referencia para que un brazo robótico identifique y agarre el objeto descrito ("la taza roja"), gracias a la salida a nivel de píxel y a la capacidad de indicar ausencia de objetivo.
- Análisis de imágenes satelitales o de teledetección: segmentación de edificios, vehículos o cultivos a partir de descripciones textuales, con la ventaja de un modelo único que también responde preguntas sobre la escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 2,74B parámetros ocupan aproximadamente 5,5 GB de pesos, por lo que se necesitan alrededor de 6-8 GB de VRAM sumando activaciones y el tokenizador SAMTok-v2-Tokenizer (basado en SAM 2.1 Hiera-Large, que añade carga adicional).
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), A100 (40/80 GB) o H100 para despliegues de mayor throughput; una RTX 3090 o 4080 (16-24 GB) también sería suficiente para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8-12 GB de VRAM en precisión bfloat16; con cuantización (no documentada) podría reducirse aún más.
- Opciones de despliegue: transformers (>= 5.6) con AutoModelForImageTextToText y AutoProcessor; el repositorio oficial ofrece un script `jobs/demo/run.py` y un notebook de demostración. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAMTok-v2-2B | 2,74B | no disponible | Segmentación y captioning con grounding vía tokens discretos | Apache 2.0 | Hugging Face |
| SAMTok-v2-0.8B | no disponible | no disponible | Variante ligera de la misma familia | Apache 2.0 | Hugging Face |
| SAMTok-v2-9B | no disponible | no disponible | Variante de mayor capacidad de la misma familia | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | ~2B | no disponible | MLLM general sin segmentación nativa | no disponible | Hugging Face |

La comparación con alternativas de otros laboratorios (por ejemplo, modelos de segmentación por referencia como LISA o GLaMM) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre SA-1B y otros datasets, puede heredar sesgos de representación de dichos corpus.
- Riesgo de alucinación: como modelo generativo, puede producir máscaras o descripciones plausibles pero incorrectas; la detección de ausencia de objetivo (GRES) mitiga parcialmente este riesgo, pero no lo elimina.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada; los idiomas documentados son inglés, chino y "multilingual" sin detalle, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (SA-1B, DenseWorld-v2, Honey-Data-1M) y del modelo base Qwen3.5-2B.
- Caveats para producción: requiere transformers >= 5.6 y dependencias opcionales (flash-linear-attention, causal-conv1d); el tokenizador SAMTok-v2-Tokenizer debe cargarse por separado y añade latencia y VRAM; no se documentan cuantizaciones oficiales ni soporte en motores de inferencia de alto rendimiento.
- El modelo tiene muy pocas descargas (43) y ningún "like" en el momento de la ficha, lo que indica una adopción todavía muy limitada y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-2B
- Página del proyecto: https://samtok-v2.harboryuan.workers.dev/
- GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper (arXiv): https://arxiv.org/abs/2612.14240
- Colección en Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Notebook de demostración: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
