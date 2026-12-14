# MSALabPKU/SAMTok-v2-9B

## Resumen

SAMTok-v2-9B es un modelo multimodal de lenguaje y vision (MLLM) desarrollado por MSALabPKU (Multimedia Semantic Analytics Lab, Universidad de Pekin) que representa cualquier objeto de una imagen mediante dos tokens discretos del vocabulario, en lugar de emplear cabezas de segmentacion externas. Se construye mediante fine-tuning sobre Qwen/Qwen3.5-9B y forma parte de una familia que abarca variantes de 0,8B, 2B, 4B, 9B y 27B, ademas de un tokenizador independiente (SAMTok-v2-Tokenizer) basado en SAM 2.1 Hiera-Large.

El modelo unifica en una sola arquitectura de prediccion de siguiente token tareas que habitualmente requieren modulos separados: segmentacion por referencia (RES), segmentacion multiobjetivo con deteccion de ausencia de objetivo (GRES), captioning denso con grounding a nivel de pixel, comprension de regiones con prompts visuales flexibles (punto, caja o mascara) y VQA general. Esto simplifica los pipelines de percepcion visual, ya que la salida de segmentacion se expresa como texto estructurado con etiquetas especiales de token de objeto.

Con 9.441.393.904 parametros, licencia Apache 2.0 y pesos en safetensors compatibles con transformers (requiere version >= 5.6), el modelo es relevante para desarrolladores que necesitan integrar segmentacion y comprension visual en aplicaciones de produccion sin depender de arquitecturas multi-etapa. Su entrenamiento combina mid-training sobre DenseWorld-v2 (11,2 millones de imagenes de SA-1B con captions densos) y tecnicas de RL multi-experto con destilacion (MOPD).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) sobre Qwen3.5; tokenizacion de objetos con RVQ de 2 x 2.048 tokens |
| Parametros totales | 9.441.393.904 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de carga usa bfloat16) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SAMTok-v2-9B es un MLLM construido sobre el modelo de lenguaje Qwen3.5-9B, al que se anade capacidad de procesamiento de imagen. La innovacion central es la representacion de objetos como dos tokens discretos del vocabulario (`<|mt_start|><|mt_XXXX|><|mt_YYYY|><|mt_end|>`), generados mediante prediccion de siguiente token estandar. El tokenizador asociado, SAMTok-v2-Tokenizer, esta basado en SAM 2.1 Hiera-Large y emplea un esquema RVQ (residual vector quantization) de 2 x 2.048 codigos: codifica prompts de punto, caja o mascara (o combinaciones) en un codigo de dos tokens y decodifica esos tokens de vuelta a mascaras a nivel de pixel. Al no requerir cabezas de segmentacion externas, toda la tarea se resuelve dentro del bucle autorregresivo del LLM.

El entrenamiento se articula en tres fases descritas en la model card. Primero, un mid-training con DenseWorld-v2, compuesto por 11,2 millones de imagenes de SA-1B con captions densos que enlazan frases con mascaras (grounded captions). Despues, un proceso de RL multi-experto con destilacion denominado MOPD (Multi-Expert RL & Distillation), que consolida varios expertos especializados por tarea en un unico checkpoint preservando el rendimiento en VQA general. Tambien se menciona el dataset Open-Bee/Honey-Data-1M entre los datos utilizados. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni los detalles del esquema de RLHF/DPO mas alla de la mencion a RL multi-experto.

## Capacidades

- Segmentacion por referencia (RES): genera la mascara de un objeto descrito mediante lenguaje natural, decodificable a pixeles con `decode_masks`.
- Segmentacion multiobjetivo y con deteccion de ausencia de objetivo (GRES): devuelve varias mascaras para una misma consulta o indica explicitamente que no hay objetivos coincidentes.
- Captioning denso con grounding (dense grounded captioning): produce descripciones con frases enlazadas a mascaras a nivel de pixel.
- Captioning de regiones (region captioning): describe regiones concretas indicadas mediante prompts visuales.
- Prompts visuales flexibles: acepta punto, caja o mascara, o cualquier combinacion, como entrada para el tokenizador de objetos.
- VQA general: mantiene capacidad de respuesta a preguntas visuales gracias al proceso de consolidacion MOPD.
- Generacion de texto y comprension de imagen en un unico modelo autorregresivo, sin cabezas auxiliares.
- Soporte multilingue: ingles, chino y otros idiomas (multilingual).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales: etiquetas especiales de token de objeto (`<|mt_start|>`, `<|mt_end|>`) y decodificacion de mascaras mediante el tokenizador externo.

## Casos de uso

- Segmentacion interactiva en herramientas de edicion de imagen: el usuario dibuja un punto o una caja sobre un objeto y el modelo devuelve la mascara correspondiente, que se decodifica con SAMTok-v2-Tokenizer. Adecuado porque acepta prompts visuales flexibles y unifica la codificacion en dos tokens.
- Anotacion automatica de datasets de vision: generar captions densos con mascaras a nivel de pixel para nuevas imagenes, reduciendo el coste de etiquetado manual. El mid-training sobre DenseWorld-v2 (11,2 millones de imagenes con grounded captions) lo orienta especificamente a esta tarea.
- Analisis de imagenes medicas o de satelite con regiones de interes: describir y segmentar regiones indicadas por caja o mascara, combinando region captioning con segmentacion por referencia en una sola llamada.
- Moderacion de contenido visual: localizar y segmentar objetos o regiones descritas textualmente (por ejemplo, "el cartel con texto") para su posterior revision, aprovechando la capacidad de devolver multiples mascaras o indicar ausencia de objetivo.
- Busqueda visual y recuperacion: indexar imagenes por descripciones enlazadas a mascaras, de modo que una consulta textual recupere la region exacta del objeto, no solo la imagen completa.
- Asistentes multimodales de escritorio: responder preguntas sobre capturas de pantalla e identificar elementos de interfaz mediante segmentacion por referencia, integrando el modelo en un pipeline de transformers con `AutoModelForImageTextToText`.
- Control de calidad en inspeccion industrial: segmentar piezas o defectos descritos por el operario y verificar su presencia o ausencia (GRES) en cada imagen de la linea de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.441.393.904 parametros en bfloat16 (2 bytes por parametro) se requieren aproximadamente 18,9 GB solo para los pesos, a los que hay que sumar memoria para activaciones, cache KV y el tokenizador SAMTok-v2-Tokenizer.
- El tamano del repositorio en el Hub es de 18,9 GB, coherente con pesos en bfloat16.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el perfil de memoria, se necesitan GPUs con al menos 24 GB de VRAM para bfloat16 sin cuantizar (por ejemplo, RTX 4090, A100 40/80 GB, H100).
- Cabe en GPU consumer: previsiblemente en RTX 4090 (24 GB) en bfloat16 con margen ajustado; en GPUs de 16 GB requeriria cuantizacion, cuyos formatos no se detallan en la informacion disponible.
- Opciones de despliegue: transformers >= 5.6 con `AutoModelForImageTextToText` y `AutoProcessor`; el repositorio oficial incluye un extra de inferencia (`pip install -e ".[inference]"`) y kernels opcionales `flash-linear-attention` y `causal-conv1d`. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de segmentacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAMTok-v2-9B | 9,44B | no disponible | Tokens discretos de objeto (2 x 2.048 RVQ) sobre Qwen3.5-9B | Apache 2.0 | Hugging Face, transformers |
| SAMTok-v2-4B | no disponible | no disponible | Mismo enfoque, base Qwen3.5-4B | Apache 2.0 | Hugging Face |
| SAMTok-v2-27B | no disponible | no disponible | Mismo enfoque, base Qwen3.8-27B | Apache 2.0 | Hugging Face |
| SAMTok-v2-Tokenizer | no disponible | no disponible | Tokenizador independiente basado en SAM 2.1 Hiera-Large | no disponible | Hugging Face |

La model card no incluye comparaciones con modelos de terceros (por ejemplo, otros MLLM de segmentacion); no hay datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al derivar de Qwen3.5-9B y de SA-1B, puede heredar sesgos del corpus de preentrenamiento y de la distribucion de imagenes de ese dataset.
- Riesgo de alucinacion: como modelo generativo autorregresivo, puede producir descripciones o mascaras incorrectas; el esquema GRES permite declarar ausencia de objetivo, pero no garantiza correccion en todos los casos.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; los idiomas declarados son ingles, chino y multilingue, sin garantia de calidad en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y del tokenizador SAMTok-v2-Tokenizer, cuya licencia no se detalla.
- Dependencia de un tokenizador externo: la decodificacion de mascaras requiere cargar SAMTok-v2-Tokenizer por separado, lo que anade complejidad y memoria al despliegue.
- Requiere transformers >= 5.6 y, opcionalmente, kernels especificos; la compatibilidad con servidores de inferencia habituales (vLLM, TGI) no esta confirmada.
- El modelo se publico en diciembre de 2026 y cuenta con 81 descargas y 0 likes en el momento de la consulta: el ecosistema y la validacion por terceros son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-9B
- Pagina del proyecto: https://samtok-v2.harboryuan.workers.dev/
- Repositorio GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper (arXiv): https://arxiv.org/abs/2612.14240
- Coleccion en Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Notebook de demo: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Demo en Colab: https://colab.research.google.com/github/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- SAM 2.1 Hiera-Large: https://huggingface.co/facebook/sam2.1-hiera-large
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
