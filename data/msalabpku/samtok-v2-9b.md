# MSALabPKU/SAMTok-v2-9B

## Resumen

SAMTok-v2-9B es un modelo multimodal de lenguaje y visión (MLLM) desarrollado por MSALabPKU (Multimedia-Semantic Analytics Lab, Universidad de Pekín) que representa objetos de imagen como tokens discretos del vocabulario en lugar de emplear cabezas de segmentación externas. Construido sobre Qwen/Qwen3.5-9B mediante fine-tuning, el modelo unifica segmentación por referencia, captioning denso con grounding, comprensión de regiones con prompts flexibles y VQA general bajo un único paradigma de predicción del siguiente token.

La innovación central es el tokenizador de objetos SAMTok-v2-Tokenizer, basado en SAM 2.1 Hiera-Large, que codifica prompts de punto, caja o máscara (o combinaciones) en un código de dos tokens mediante RVQ de 2 × 2.048 entradas y decodifica esos tokens de vuelta a máscaras a nivel de píxel. El entrenamiento combina un mid-training denso sobre 11,2 millones de imágenes de SA-1B con captions grounded frase-a-máscara (DenseWorld-v2), seguido de RL multi-experto y destilación (MOPD) para consolidar expertos especializados en un único checkpoint sin degradar el VQA general.

El modelo tiene 9.441.393.904 parámetros y se distribuye con licencia Apache 2.0, lo que lo hace relevante para pipelines de producción que necesitan segmentación y comprensión visual unificadas sin depender de arquitecturas multi-componente. Forma parte de una familia que cubre 0,8B, 2B, 4B, 9B y 27B, permitiendo elegir el equilibrio entre coste y capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B) con tokenizador de objetos SAMTok-v2 basado en SAM 2.1 Hiera-Large |
| Parametros totales | 9.441.393.904 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SAMTok-v2-9B parte del modelo de lenguaje Qwen3.5-9B y le añade un tokenizador de objetos independiente (SAMTok-v2-Tokenizer) que transforma cualquier objeto de imagen en dos tokens discretos del vocabulario con la forma `<|mt_start|><|mt_XXXX|><|mt_YYYY|><|mt_end|>`. El tokenizador emplea RVQ con 2 × 2.048 entradas para codificar prompts de punto, caja o máscara, y un decodificador que reconstruye máscaras a nivel de píxel. De este modo, tareas como la segmentación por referencia se resuelven mediante predicción estándar del siguiente token, sin cabezas de segmentación acopladas.

El entrenamiento se estructura en tres fases: (1) mid-training denso sobre DenseWorld-v2, con 11,2 millones de imágenes de SA-1B y captions grounded frase-a-máscara; (2) ajuste supervisado sobre datos de instrucciones multimodales (incluye Open-Bee/Honey-Data-1M); y (3) RL multi-experto con destilación (MOPD), que consolida expertos especializados por tarea en un único checkpoint preservando el rendimiento en VQA general. La model card no detalla el número total de tokens de entrenamiento ni la composición exacta del dataset de instrucciones.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes.
- Segmentación por referencia (RES): devuelve máscaras a nivel de píxel a partir de una expresión en lenguaje natural.
- Segmentación multi-objetivo y con detección de ausencia (GRES): maneja múltiples instancias y responde explícitamente cuando el objeto no existe.
- Captioning denso con grounding (dense grounded captioning): genera descripciones con frases ancladas a máscaras.
- Captioning de regiones (region-captioning) a partir de prompts de región.
- Comprensión con prompts visuales flexibles (punto, caja, máscara o combinaciones).
- VQA general (image-text-to-text) mediante `AutoModelForImageTextToText`.
- Soporte multilingüe: inglés, chino y otros idiomas (multilingual).
- Integración con `transformers>=5.6` y pipeline `image-text-to-text`.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Segmentación por referencia en producción: dado un texto como "el gato de la izquierda", el modelo devuelve una máscara binaria decodificable con `decode_masks`, útil en edición de imágenes y anotación automática.
- Anotación automática de datasets de visión: el captioning denso con grounding permite generar pares frase-máscara sobre grandes volúmenes de imágenes, acelerando la creación de datasets de segmentación.
- Búsqueda visual por atributos: combinando VQA y segmentación, se pueden localizar y aislar objetos descritos en lenguaje natural dentro de un catálogo de imágenes.
- Moderación y análisis de contenido visual: la detección de ausencia de objeto (GRES con respuesta "no existe tal objeto") permite verificar presencia o ausencia de elementos en imágenes de forma controlada.
- Asistentes multimodales conversacionales: al soportar chat multi-turno con imágenes, se puede integrar en asistentes que respondan preguntas sobre imágenes y señalen regiones concretas.
- Robótica y percepción: los prompts flexibles (punto, caja, máscara) permiten usar el modelo como módulo de percepción guiada por instrucciones en pipelines de manipulación.
- Análisis de documentos y capturas: el captioning de regiones facilita extraer descripciones de zonas delimitadas de una imagen, útil en pipelines de accesibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19 GB solo para los pesos del modelo de 9,4B; el repo ocupa 18,9 GB en safetensors.
- Se requiere además cargar el SAMTok-v2-Tokenizer (basado en SAM 2.1 Hiera-Large) en GPU, lo que añade VRAM no cuantificada en la información disponible.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer con 24 GB o más (RTX 3090, RTX 4090) para bfloat16; para GPUs con menos VRAM sería necesaria cuantización, cuyos formatos no se documentan.
- Cabe en GPU consumer de 24 GB en bfloat16 con margen ajustado, considerando el tokenizador adicional.
- Opciones de despliegue: `transformers>=5.6` con `AutoModelForImageTextToText` y `AutoProcessor`; se mencionan kernels opcionales `flash-linear-attention` y `causal-conv1d`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAMTok-v2-9B | 9,44B | no disponible | MLLM con tokens de objeto discretos (Qwen3.5-9B) | apache-2.0 | Hugging Face |
| SAMTok-v2-4B | no disponible | no disponible | Misma familia, base Qwen3.5-4B | apache-2.0 | Hugging Face |
| SAMTok-v2-27B | no disponible | no disponible | Misma familia, base Qwen3.8-27B | apache-2.0 | Hugging Face |
| SAMTok-v2-0.8B | no disponible | no disponible | Misma familia, base Qwen3.5-0.8B | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar de Qwen3.5-9B y de datasets web a gran escala, es probable que arrastre sesgos de esos corpus, pero no se cuantifican.
- Riesgo de alucinación: el modelo genera texto libre y puede producir descripciones o respuestas incorrectas; en segmentación, la verificación de máscaras decodificadas es recomendable antes de usarlas en producción.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; los idiomas declarados son inglés, chino y multilingüe, sin garantías de calidad en todos ellos.
- Dependencia de un tokenizador externo: el uso completo requiere cargar SAMTok-v2-Tokenizer por separado, lo que complica el despliegue y añade requisitos de memoria.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base (Qwen3.5-9B) y del tokenizador (SAM 2.1) por si imponen condiciones adicionales.
- Madurez: el modelo tiene 42 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.
- Compatibilidad: requiere `transformers>=5.6` y dependencias opcionales específicas (`flash-linear-attention`, `causal-conv1d`), lo que puede limitar entornos con versiones antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-9B
- Página del proyecto: https://samtok-v2.harboryuan.workers.dev/
- GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper: https://arxiv.org/abs/2612.14240
- Colección Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Notebook de demo: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Demo en Colab: https://colab.research.google.com/github/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
