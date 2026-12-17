# ExclusiveMovies/bert-base-arabic-camelbert-da

## Resumen

CAMeLBERT-DA (`bert-base-arabic-camelbert-da`) es un modelo BERT base preentrenado específicamente sobre árabe dialectal (DA) por el laboratorio CAMeL-Lab (Universidad de Nueva York en Abu Dabi). Forma parte de la familia CAMeLBERT, que cubre árabe estándar moderno (MSA), árabe clásico (CA), dialectal (DA) y una mezcla de los tres, además de variantes reducidas de MSA. El modelo está pensado para ser ajustado (fine-tuned) en tareas de procesamiento del lenguaje natural en árabe, como reconocimiento de entidades nombradas, etiquetado morfosintáctico o identificación de dialecto.

Con 109 millones de parámetros y una arquitectura transformer encoder de tipo BERT base, se entrenó sobre 54 GB de texto dialectal (aproximadamente 5.800 millones de palabras) durante un millón de pasos en una TPU v3-8. Su relevancia radica en que el árabe dialectal está infrarepresentado en los modelos multilingües genéricos, y CAMeLBERT-DA ofrece una alternativa especializada y con licencia Apache 2.0 para investigación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder) |
| Parametros totales | 109.081.344 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrenado con 128 en el 90 % de los pasos y 512 en el 10 %) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe (dialectal, DA) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BERT base estándar (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, vocabulario WordPiece de 30.000 tokens). Se entrenó con la implementación original de BERT de Google usando objetivos de masked language modeling (MLM) y next sentence prediction (NSP). El preprocesado incluyó eliminación de caracteres inválidos, normalización de espacios, eliminación de líneas sin caracteres árabes, eliminación de diacríticos y kashida mediante CAMeL Tools, y segmentación heurística de frases. No se aplicó minúsculas ni eliminación de acentos.

El preentrenamiento se realizó durante un millón de pasos en una TPU v3-8, con batch size de 1.024 en los primeros 90.000 pasos y 256 en el resto. Se empleó whole word masking con factor de duplicado 10, probabilidad de máscara de 0,15, Adam con learning rate 1e-4, weight decay 0,01 y warmup de 10.000 pasos con decaimiento lineal posterior. El corpus de entrenamiento es un conjunto de datos de árabe dialectal descrito en el paper asociado, con 54 GB de texto y unos 5.800 millones de palabras.

## Capacidades

- Masked language modeling (relleno de máscaras) y next sentence prediction.
- Extracción de representaciones contextuales para clasificación, NER, POS tagging, análisis de sentimiento, identificación de dialecto y clasificación de poesía tras fine-tuning.
- No es un modelo generativo de texto libre ni un modelo de chat.
- No soporta tool calling, function calling ni razonamiento multi-paso nativo.
- Capacidades multilingües limitadas al árabe dialectal; no está entrenado para otros idiomas.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Identificación de dialecto árabe: el modelo puede fine-tunearse para clasificar textos según la variante dialectal, aprovechando que se entrenó exclusivamente sobre 54 GB de árabe dialectal.
- Reconocimiento de entidades nombradas (NER) en textos dialectales: útil para extraer personas, lugares y organizaciones de redes sociales o transcripciones informales.
- Análisis de sentimiento en árabe dialectal: permite clasificar opiniones de usuarios en plataformas donde el árabe estándar no es la norma.
- Etiquetado morfosintáctico (POS tagging): como encoder base para tareas lingüísticas finas en corpus dialectales.
- Clasificación de poesía árabe: el modelo se evaluó específicamente en esta tarea en el paper original.
- Extracción de características para sistemas de búsqueda o clustering de documentos en árabe dialectal, usando los embeddings contextuales del encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 450 MB para los pesos (109 M de parámetros × 4 bytes), más overhead de activaciones.
- En fp16: aproximadamente 220 MB de pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; para fine-tuning se recomienda RTX 3090/4090 o superior.
- Opciones de despliegue: Hugging Face Transformers (PyTorch, TensorFlow, JAX), ONNX Runtime, y servidores de inferencia compatibles con modelos encoder como TGI o vLLM (aunque vLLM está más orientado a modelos generativos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT-DA | 109 M | 512 | Árabe dialectal | Apache 2.0 | Hugging Face |
| CAMeLBERT-MSA | 109 M | 512 | Árabe estándar moderno | Apache 2.0 | Hugging Face |
| CAMeLBERT-Mix | 109 M | 512 | Árabe (CA+DA+MSA) | Apache 2.0 | Hugging Face |
| AraBERT | ~110 M | 512 | Árabe estándar moderno | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente con árabe dialectal; su rendimiento en árabe estándar moderno o clásico puede ser inferior al de variantes específicas como CAMeLBERT-MSA o CAMeLBERT-CA.
- No es un modelo generativo: no puede usarse para chat, generación de texto libre ni tareas de razonamiento sin fine-tuning específico.
- Riesgo de sesgos presentes en el corpus de entrenamiento (54 GB de texto dialectal de origen no especificado en detalle).
- La longitud de contexto efectiva es de 512 tokens, aunque el 90 % del entrenamiento se hizo con 128 tokens, lo que puede afectar al rendimiento en secuencias largas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del corpus de entrenamiento original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el autor del repositorio en Hugging Face es `ExclusiveMovies`, no CAMeL-Lab, por lo que conviene verificar la procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/bert-base-arabic-camelbert-da
- Repositorio original en Hugging Face: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-da
- Paper: https://arxiv.org/abs/2103.06678
- Código de fine-tuning: https://github.com/CAMeL-Lab/CAMeLBERT
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- Implementación original de BERT: https://github.com/google-research/bert
