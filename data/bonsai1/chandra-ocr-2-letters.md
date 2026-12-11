# Bonsai1/chandra-ocr-2-letters

## Resumen

Chandra OCR 2 Letters es un ajuste fino del modelo de reconocimiento óptico de caracteres `datalab-to/chandra-ocr-2`, desarrollado por el usuario Bonsai1. El modelo base es un transformer multimodal de tipo image-text-to-text construido sobre la arquitectura Qwen 3.5, con 4.539.265.536 parámetros totales, y este derivado incorpora un adaptador LoRA de rango 16 fusionado en los pesos, aplicado únicamente al modelo de lenguaje mientras la torre de visión permanece congelada.

El ajuste se ha realizado durante una única época sobre 3.138 fotografías de cartas manuscritas a Papá Noel en 18 idiomas, junto con sus transcripciones conocidas. El problema que resuelve es la transcripción fiel de escritura manual en contextos multilingües: el modelo base obtiene una tasa de error de caracteres de 0,071 sobre 300 cartas reservadas, mientras que este derivado baja hasta 0,044, con mejoras especialmente marcadas en tailandés, hebreo y coreano.

Es relevante ahora porque demuestra que un ajuste LoRA ligero y de bajo coste sobre un OCR multimodal ya capaz puede reducir de forma sustancial el error en dominios específicos de escritura manual, manteniendo el mismo prompt y flujo de uso que el modelo original. El repositorio ocupa 9,1 GB y los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen 3.5) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | 18 idiomas en el entrenamiento (no se enumeran; se citan mejoras en tailandes, hebreo y coreano) |
| Licencia | openrail (OpenRAIL-M modificada del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `datalab-to/chandra-ocr-2`, un transformer multimodal de tipo image-text-to-text etiquetado con la arquitectura `qwen3_5` en Hugging Face, que combina una torre de visión con un modelo de lenguaje para procesar imágenes y generar texto. Sobre esa base se entrenó un adaptador LoRA de rango 16 aplicado exclusivamente al modelo de lenguaje, dejando la torre de visión congelada, y posteriormente se fusionó en los pesos finales, de modo que el resultado es un checkpoint completo sin adaptador separado.

El conjunto de entrenamiento consiste en 3.138 fotografías de cartas manuscritas a Papá Noel en 18 idiomas, emparejadas con sus transcripciones conocidas, y se entrenó durante una sola época. El prompt empleado tanto en entrenamiento como en evaluación es: "Transcribe this handwritten letter exactly as written, line by line. Keep the writer's own spelling and punctuation, even when it is wrong. Leave out crossed-out words. Output only the text." No se documentan en la información disponible detalles sobre el volumen total de tokens, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Transcripción de texto manuscrito en imágenes, línea por línea, preservando la ortografía y puntuación original del autor.
- Omisión de palabras tachadas según la instrucción de entrenamiento.
- Reconocimiento multilingüe de escritura manual, con mejoras reportadas en tailandés, hebreo y coreano.
- Procesamiento de image-text-to-text conversacional mediante la librería transformers.
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión general más allá de OCR ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos manuscritos: el modelo puede transcribir cartas y documentos históricos escritos a mano, manteniendo la ortografía original, lo que resulta adecuado para proyectos de preservación documental que necesitan fidelidad literal.
- Procesamiento de correspondencia multilingüe: gracias a su entrenamiento en 18 idiomas, se puede emplear para transcribir cartas en tailandés, hebreo o coreano, donde el modelo base presenta mayor error y este derivado mejora de forma más notable.
- Extracción de texto en flujos de digitalización masiva: al seguir el mismo prompt y flujo que el modelo base, se integra en pipelines existentes basados en transformers sin cambios en la interfaz.
- Transcripción de formularios y notas manuscritas: la instrucción de preservar la puntuación y omitir tachados lo hace útil para digitalizar borradores y notas con correcciones manuales.
- Investigación en ajuste fino de OCR: sirve como referencia de cómo un LoRA de rango 16 sobre el modelo de lenguaje, con la torre de visión congelada, reduce la tasa de error de caracteres de 0,071 a 0,044 en un dominio concreto.
- Evaluación comparativa de OCR manuscrito: puede utilizarse como línea base afinada para medir la ganancia de adaptaciones específicas frente al modelo original en tareas de escritura manual.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son la tasa de error de caracteres (CER, menor es mejor) sobre 300 cartas reservadas:

| Modelo | CER en 300 cartas reservadas |
|---|---|
| datalab-to/chandra-ocr-2 (base) | 0,071 |
| Bonsai1/chandra-ocr-2-letters | 0,044 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.539 millones de parámetros, en precisión completa (fp16/bf16) los pesos ocupan aproximadamente 9 GB, por lo que se necesita algo más de esa cifra para activaciones y procesamiento de imagen.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabría esperar uso en GPUs de 16 GB o más en fp16, aunque no hay confirmación del autor.
- Cabe en GPU de consumo: no confirmado; en cuantizaciones de 8 o 4 bits podría ajustarse a GPUs de consumo, pero no se documentan variantes cuantizadas.
- Opciones de despliegue: transformers (librería indicada) y endpoints compatibles de Hugging Face; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (300 cartas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai1/chandra-ocr-2-letters | 4.539 M | no disponible | 0,044 | openrail (OpenRAIL-M modificada) | Hugging Face |
| datalab-to/chandra-ocr-2 | no disponible en la informacion | no disponible | 0,071 | openrail (OpenRAIL-M modificada) | Hugging Face |

No se dispone en la información proporcionada de otros modelos comparables de OCR manuscrito con datos de rendimiento verificables.

## Limitaciones y advertencias

- El ajuste se entrenó únicamente con cartas manuscritas a Papá Noel en 18 idiomas, por lo que el rendimiento fuera de ese dominio (otros tipos de documento, otras caligrafías) no está garantizado.
- Entrenamiento de una sola época sobre 3.138 imágenes: el riesgo de sobreajuste al estilo concreto del corpus es plausible, aunque no se documenta.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar texto no presente en la imagen o alterar caracteres ambiguos.
- La licencia es una OpenRAIL-M modificada del modelo base: gratuita para investigación, uso personal y startups bajo el límite de financiación e ingresos indicado, pero no puede usarse de forma competitiva con la API del licenciante. Es imprescindible leer la licencia del modelo base antes de cualquier uso comercial.
- No se enumeran los 18 idiomas exactos ni se detalla el comportamiento por idioma más allá de las mejoras en tailandés, hebreo y coreano.
- No se documentan la longitud de contexto, las cuantizaciones disponibles ni los requisitos de hardware, lo que dificulta planificar un despliegue en producción.
- El repositorio no incluye las cartas de entrenamiento, lo que limita la reproducibilidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bonsai1/chandra-ocr-2-letters
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Licencia del modelo base: https://huggingface.co/datalab-to/chandra-ocr-2/blob/main/LICENSE
