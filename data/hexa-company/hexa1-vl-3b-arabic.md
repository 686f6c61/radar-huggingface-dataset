# Hexa-Company/Hexa1-VL-3B-Arabic

## Resumen

Hexa1-VL-3B-Arabic es un ajuste fino experimental (fine-tune) del modelo visión-lenguaje Qwen2.5-VL-3B-Instruct, desarrollado por Hexa-Company (con créditos a i0nlyaziz y HexaAiCompany), orientado a tareas de visión por computador con salida en árabe: descripción de imágenes, respuesta a preguntas visuales y lectura de texto árabe (OCR). El problema que aborda es la baja calidad del árabe en el modelo base, que produce mezclas de idiomas, erratas y texto corrupto en tareas de OCR y descripción.

Se trata de un modelo de 3B parámetros (según el nombre y el modelo base) con arquitectura Qwen2.5-VL y entrenamiento mediante LoRA sobre el modelo instruct. El repositorio ocupa 7,5 GB e incluye pesos en safetensors. Es relevante porque demuestra mejoras sustanciales en métricas específicas de árabe (reducción del error de caracteres en OCR del 137,2 % al 27,7 % y aumento del chrF de 19,1 a 25,6) con un coste computacional bajo, aunque con caveats importantes sobre la procedencia de los datos de evaluación.

El modelo está pensado para desarrolladores que necesiten capacidades de visión-lenguaje en árabe en entornos con recursos limitados, y su licencia (qwen-research) limita su uso a fines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer visión-lenguaje, derivado de Qwen/Qwen2.5-VL-3B-Instruct) |
| Parametros totales | 3B (según nombre del modelo y modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | árabe (ar) |
| Licencia | qwen-research (etiquetada como "other", con enlace LICENSE en el repo) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, una arquitectura transformer multimodal de visión-lenguaje con pipeline image-text-to-text. El ajuste se realizó mediante LoRA (tag `lora` y dataset de entrenamiento), lo que implica que el entrenamiento es ligero y conserva las capacidades del modelo base fuera del dominio árabe. No se detallan en la información disponible datos sobre número de tokens de entrenamiento, composición exacta del dataset ni si hubo RLHF o DPO posterior.

Los datasets utilizados para el ajuste son toloka/JEEM y gagan3012/NewArOCRDatasetv3, ambos orientados a árabe y OCR. La model card advierte explícitamente que las imágenes de test provienen de los mismos datasets que las de entrenamiento, por lo que parte de la mejora reportada es esperable por solapamiento de dominio. No se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá del ajuste LoRA.

## Capacidades

- Descripción de imágenes en árabe (image captioning).
- Respuesta a preguntas visuales (VQA) en árabe, incluidas preguntas de detalle sobre escenas.
- OCR de texto árabe: lectura de líneas de texto en imágenes y transcripción literal.
- Conversación multimodal en árabe (tag `conversational`).
- Capacidad multilingüe limitada: el idioma declarado es únicamente árabe; no se garantiza buen rendimiento en otros idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Otras capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Digitalización de documentos árabes: el modelo transcribe líneas de texto árabe a partir de imágenes escaneadas o fotografías, con un error de caracteres del 27,7 % en líneas de test. Adecuado para pipelines de OCR en entornos con recursos limitados, siempre que se supervise la salida.
- Atención al cliente con imágenes en árabe: el usuario envía una captura o foto y el modelo responde en árabe sobre su contenido. El tamaño de 3B permite desplegarlo en una única GPU consumer.
- Descripción accesible de imágenes en árabe: generación de texto alternativo en árabe para plataformas de contenido, aprovechando la mejora de chrF (de 19,1 a 25,6) sobre el modelo base.
- Análisis de escenas en árabe para aplicaciones móviles o de bajo presupuesto: VQA sobre imágenes cotidianas (tiendas, calles, documentos) con respuestas en árabe dialectal y estándar, como se ve en los ejemplos de la model card.
- Procesamiento de documentos de archivo: transcripción y extracción de texto de fotografías de libros o carteles árabes, con revisión humana dado el riesgo de errores en OCR.
- Prototipado de investigación en visión-lenguaje árabe: base para experimentos de fine-tuning adicional con LoRA, dado el bajo coste computacional y la licencia de investigación.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos sobre imágenes no usadas en entrenamiento pero procedentes de los mismos datasets:

| Metrica | Qwen2.5-VL-3B-Instruct | Hexa1-VL-3B-Arabic |
|---|---|---|
| OCR árabe, tasa de error de caracteres (CER), 100 líneas (menor es mejor) | 137,2 % | 27,7 % |
| Descripciones y respuestas, chrF, 80 ejemplos (mayor es mejor) | 19,1 | 25,6 |

Advertencias del propio autor: las imágenes de test provienen de los mismos datasets que las de entrenamiento, por lo que se espera cierta mejora; chrF compara redacción con una referencia humana y no mide si la respuesta es correcta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio pesa 7,5 GB; un modelo de 3B en fp16 ocupa aproximadamente 6 GB de pesos, aunque el dato exacto no figura en la información.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en consumer GPU?: no disponible en la información proporcionada; el tamaño de 3B sugiere que sí es viable en GPUs consumer, pero no se confirma en la información.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles (según tags del repositorio). vLLM, llama.cpp, Ollama y TGI específicas no se mencionan explícitamente más allá del tag `text-generation-inference`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hexa1-VL-3B-Arabic | 3B (no verificado) | no disponible | CER OCR árabe 27,7 %; chrF 25,6 | qwen-research | Hugging Face |
| Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible | CER OCR árabe 137,2 %; chrF 19,1 | Qwen (investigación/uso con condiciones) | Hugging Face |
| Otros modelos VL en árabe | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información proporcionada; al estar ajustado sobre datasets concretos de árabe, puede heredar sesgos de dominio (texto impreso, escenas de los datasets JEEM y NewArOCRDatasetv3).
- Riesgo de alucinación: los ejemplos de la model card muestran salidas con mezcla de idiomas (inglés y chino en una descripción) y errores de OCR sustanciales, por lo que la supervisión humana es recomendable en producción.
- Limitación de evaluación: las imágenes de test provienen de los mismos datasets de entrenamiento, lo que infla la mejora reportada; no hay benchmarks estándar publicados.
- Limitaciones de idioma: solo se declara árabe; el rendimiento en otros idiomas no está garantizado y los ejemplos muestran fugas a otros idiomas.
- Restricciones de licencia: licencia qwen-research (etiquetada como "other"), orientada a investigación; el uso comercial requiere revisar los términos del archivo LICENSE del repositorio y las condiciones de Qwen.
- Caveat de producción: modelo experimental, con 1 descarga y 0 likes en el momento de la información, y con aviso del autor de que los datos de evaluación tienen solapamiento con entrenamiento.
- No se proporcionan datos de contexto máximo, cuantización ni latencia, lo que dificulta dimensionar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hexa-Company/Hexa1-VL-3B-Arabic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Dataset toloka/JEEM: https://huggingface.co/datasets/toloka/JEEM
- Dataset gagan3012/NewArOCRDatasetv3: https://huggingface.co/datasets/gagan3012/NewArOCRDatasetv3
- Autor: https://huggingface.co/i0nlyaziz
- Organización: https://huggingface.co/HexaAiCompany
