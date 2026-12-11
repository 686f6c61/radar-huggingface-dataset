# MSALabPKU/SAMTok-v2-0.8B

## Resumen

SAMTok-v2-0.8B es la variante más pequeña de la familia SAMTok-v2, un conjunto de modelos multimodales (MLLM) de nivel de píxel desarrollados por el MSALabPKU (Multimedia Semantic Analytics Lab de la Universidad de Pekín). Se construye mediante fine-tuning sobre Qwen3.5-0.8B y resuelve un problema clásico de los modelos visión-lenguaje: la segmentación de objetos a nivel de píxel sin necesidad de cabezas de segmentación externas. En lugar de ello, representa cualquier objeto de la imagen como dos tokens discretos del vocabulario, de modo que la segmentación, el captioning con grounding denso y el VQA general se unifican bajo predicción de siguiente token estándar.

La innovación central es el tokenizador de prompts flexible SAMTok-v2-Tokenizer, que codifica indicaciones de punto, caja o máscara (o combinaciones) en un código de dos tokens mediante RVQ de 2 × 2.048 entradas, y decodifica esos tokens de vuelta a máscaras de píxeles. El modelo se entrena con DenseWorld-v2 (11,2 millones de imágenes SA-1B con captions densos frase-a-máscara) y con una fase de RL multi-experto más destilación (MOPD) que consolida expertos especializados por tarea en un único checkpoint sin degradar el VQA general.

Con 1.115 millones de parámetros reales (el nombre comercial "0.8B" hace referencia al modelo base), licencia Apache 2.0 y soporte para inglés, chino y multilingüe, es relevante ahora porque ofrece segmentación promptable y captioning con grounding en un modelo por debajo de los 2 GB de pesos, desplegable en GPUs de consumo y con una API compatible con el ecosistema transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-0.8B, con tokenizador de regiones discreto |
| Parametros totales | 1.115.160.640 (1,12 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SAMTok-v2-0.8B es un modelo visión-lenguaje construido sobre el transformer Qwen3.5-0.8B, adaptado para representar objetos de imagen como dos tokens discretos del vocabulario con la sintaxis `<|mt_start|><|mt_XXXX|><|mt_YYYY|><|mt_end|>`. El tokenizador asociado (SAMTok-v2-Tokenizer, basado en SAM 2.1 Hiera-Large) codifica prompts visuales de punto, caja o máscara en un código de dos tokens mediante RVQ con 2 × 2.048 entradas, y decodifica esos tokens de vuelta a máscaras de píxeles. Esto elimina la necesidad de cabezas de segmentación externas y permite que la segmentación referring, el captioning con grounding denso y la comprensión de regiones con prompts flexibles se resuelvan mediante predicción de siguiente token convencional.

El entrenamiento combina tres fases: un mid-training con DenseWorld-v2, compuesto por 11,2 millones de imágenes SA-1B con captions densos que enlazan frases con máscaras; una fase de RL multi-experto y destilación (MOPD) que consolida expertos especializados por tarea en un único checkpoint preservando el VQA general; y presumiblemente datos de instrucción adicionales (Open-Bee/Honey-Data-1M figura entre los datasets declarados). La model card no detalla el número total de tokens de entrenamiento ni la composición exacta del dataset de instrucción.

## Capacidades

- Segmentación referring (RES): genera máscaras de píxel a partir de una expresión en lenguaje natural.
- Segmentación multi-objetivo y sin objetivo (GRES): segmenta todas las instancias que coinciden con la descripción o responde explícitamente que no existe tal objeto.
- Captioning con grounding denso: produce captions que enlazan frases con regiones y máscaras concretas.
- Captioning de región: describe regiones delimitadas por prompts visuales.
- Comprensión de región con prompts flexibles: acepta puntos, cajas o máscaras (o combinaciones) como indicación visual.
- VQA general: mantiene capacidades de pregunta-respuesta sobre imagen gracias a la consolidación MOPD.
- Conversación multimodal multi-turno mediante plantilla de chat del processor.
- Capacidades multilingües en inglés, chino y otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Anotación automática de datasets de segmentación: el modelo genera máscaras a partir de expresiones de texto, lo que permite pre-anotar imágenes SA-1B o COCO y reducir el trabajo manual de etiquetado a nivel de píxel.
- Segmentación referring en producción de edición de imagen: dada una instrucción como "la persona del sombrero rojo", el modelo devuelve la máscara lista para aplicar recortes o reemplazos de fondo en pipelines de edición.
- Captioning denso para accesibilidad: generar descripciones que enlazan cada frase con la región correspondiente de la imagen, útiles para lectores de pantalla enriquecidos o interfaces de descripción interactiva.
- Búsqueda visual por descripción: indexar regiones de imágenes mediante los tokens de máscara y permitir consultas en lenguaje natural que devuelvan las instancias coincidentes.
- Control de calidad en inspección visual: usar prompts de caja o punto para delimitar zonas de interés (por ejemplo, piezas en una línea de montaje) y obtener máscaras que alimenten comprobaciones automáticas de presencia o ausencia de defectos.
- Asistente de anotación interactivo: en una herramienta de etiquetado, el usuario da un clic o dibuja una caja y el modelo propone la máscara completa, agilizando flujos de trabajo de segmentación semántica.
- Análisis de documentos y figuras científicas: segmentar y describir regiones concretas de figuras o diagramas para extraer información estructurada con grounding espacial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB en bfloat16 para los pesos del modelo, más la memoria del tokenizador SAMTok-v2-Tokenizer y las activaciones; en la práctica, entre 4 y 6 GB para inferencia con imágenes de resolución estándar.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Para el tokenizador SAM 2.1 Hiera-Large se recomienda una GPU dedicada adicional o compartir la misma si hay margen.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: transformers (>=5.6) con `AutoModelForImageTextToText` y `AutoProcessor`; el repositorio oficial ofrece instalación con `pip install -e ".[inference]"` y kernels opcionales `flash-linear-attention` y `causal-conv1d`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Segmentacion promptable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAMTok-v2-0.8B | 1,12 B | No disponible | Si (punto, caja, mascara) | Apache 2.0 | Hugging Face |
| SAMTok-v2-2B | No disponible | No disponible | Si | Apache 2.0 | Hugging Face |
| SAMTok-v2-4B | No disponible | No disponible | Si | Apache 2.0 | Hugging Face |
| SAM 2.1 Hiera-Large (tokenizador base) | No disponible | No aplica | Si (solo segmentacion) | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo tiene 1,12 B de parámetros, por lo que su capacidad de razonamiento general y de VQA complejo es inferior a la de las variantes mayores de la familia (2B, 4B, 9B, 27B).
- Riesgo de alucinación en la generación de captions y en la identificación de objetos: puede describir regiones o instancias que no existen, especialmente en escenas densas o con objetos pequeños.
- La segmentación depende de la calidad del tokenizador SAMTok-v2-Tokenizer; errores en la codificación de prompts visuales se propagan a la máscara final.
- No se documentan resultados de benchmarks, por lo que el rendimiento real en tareas estándar (RefCOCO, COCO, etc.) no está verificado de forma independiente.
- La longitud de contexto no está especificada, lo que limita la planificación de conversaciones multi-turno largas o el procesamiento de muchas imágenes en una sola llamada.
- Los idiomas principales son inglés y chino; el soporte multilingüe adicional no está cuantificado y puede degradarse en idiomas distintos de esos dos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B y el tokenizador SAM 2.1 Hiera-Large tienen sus propias licencias que deben revisarse por separado.
- La librería requiere transformers >= 5.6 y kernels opcionales específicos, lo que puede complicar el despliegue en entornos con versiones antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-0.8B
- Página del proyecto: https://samtok-v2.harboryuan.workers.dev/
- Repositorio GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper: https://arxiv.org/abs/2612.14240
- Colección en Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Notebook de demostración: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Multimedia-Semantic-Analytics-Lab/SAMTok-v2/blob/main/notebooks/demo.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
- SAM 2.1 Hiera-Large: https://huggingface.co/facebook/sam2.1-hiera-large
