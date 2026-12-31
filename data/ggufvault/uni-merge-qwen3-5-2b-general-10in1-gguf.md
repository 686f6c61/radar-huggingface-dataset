# ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-2B-General-10in1-GGUF es la versión cuantizada en formato GGUF del modelo inclusiónAI/Uni-Merge-Qwen3.5-2B-General-10in1, generada por el usuario ggufvault con llama.cpp. Se trata de un modelo multimodal de tipo image-text-to-text, fruto de una fusión (model merge) de diez variantes del modelo base Qwen3.5-2B, orientado a tareas generales de texto, visión, OCR y razonamiento en modo thinking. La arquitectura es Qwen3_5ForConditionalGeneration, con aproximadamente 2.270 millones de parámetros y aproximadamente 1.943 millones en los pesos del repositorio base, según los metadatos del Hub.

La relevancia de esta publicación radica en que ofrece una conversión lista para ejecución local (Ollama, llama.cpp, LM Studio, Jan, Open WebUI) en cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), con una plantilla de chat ChatML compatible con razonamiento y tool calling. El modelo base reporta mejoras sustanciales frente a su versión original en benchmarks de razonamiento y matemáticas, lo que lo convierte en una opción ligera para prototipado en equipos de consumo.

El repositorio tiene un tamaño de 5,1 GB y cuenta con 1.001 descargas y 1 "like" en el momento de la consulta. Está licenciado bajo Apache 2.0 y soporta los idiomas inglés y chino (no se declara soporte explícito de español).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de visión, tipo mmproj) |
| Parámetros totales | 2,27 B (según la model card); 1.942.653.248 según metadatos del Hub |
| Parámetros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible (no se especifica en la información proporcionada) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat Jinja2 embebida; proyector multimodal mmproj |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, una arquitectura transformer multimodal que combina un modelo de lenguaje con un codificador de visión y un proyector (mmproj) para tareas de image-text-to-text. El pipeline declarado en el Hub es image-text-to-text, y la plantilla de chat incrustada incluye tokens especiales de visión como `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`.

El modelo base se obtiene mediante fusión de modelos (model merging) a partir de diez variantes derivadas de Qwen/Qwen3.5-2B, una técnica conocida como Uni-Merge. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La cuantización es de tipo estático K-Quant mediante llama.cpp, calibrada con el corpus bartowski_v6 (mezcla híbrida de chat, tool calling, código y cadena de razonamiento, compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca).

## Capacidades

- Generación de texto conversacional con plantilla ChatML (Qwen), lista para razonamiento (thinking).
- Comprensión de imagen y texto (image-text-to-text) mediante proyector mmproj.
- Razonamiento matemático y de sentido común: el modelo base reporta mejoras notables en GSM8K, MATH-500 y GPQA-Diamond.
- OCR y reconocimiento de texto en imagen: benchmarks ThaiOCRBench, TurkishOCR-Bench y olmOCR-Bench.
- Tool calling / function calling: la plantilla de chat incluye bloque `<tools>` y formato `<tool_call>` con argumentos JSON.
- Soporte multilingüe en inglés y chino.
- Modo thinking: la plantilla de chat está declarada como "Thinking-Ready" y cuenta con etiquetas think.
- Integración con agentes y razonamiento multi-paso mediante tool calling y cadena de pensamiento.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés o chino con un tamaño de 2,27 B que permite desplegarlo en local; la ausencia de datos de contexto impide concretar el número de tokens disponibles.
- Procesamiento de documentos con OCR: entrenado y evaluado con benchmarks de OCR como olmOCR-Bench y ThaiOCRBench, puede extraer texto de imágenes o capturas en flujos de digitalización documental.
- Asistente de visión para aplicaciones móviles o de escritorio: al ser un modelo multimodal pequeño, puede ejecutarse en portátiles con GPU de consumo para descripción de imágenes, respuesta visual a preguntas (VQA) o accesibilidad.
- Automatización de razonamiento matemático en flujos internos: el modo thinking y las mejoras del modelo base en GSM8K/MATH-500 permiten resolver problemas aritméticos y de lógica de forma local.
- Integración en pipelines con function calling: la plantilla ChatML incluye bloques `<tools>` y `<tool_call>`, lo que facilita conectarlo a APIs externas mediante llama.cpp u Ollama en prototipos de agentes.
- Prototipado y experimentación con modelos fusionados: desarrolladores e investigadores pueden comparar el comportamiento de esta fusión de diez modelos Qwen3.5-2B frente al modelo base sin necesidad de infraestructura cloud.
- Inferencia offline en entornos sin conexión: la disponibilidad de cuantizaciones Q4_K_M y Q5_K_M permite ejecutar el modelo en equipos sin GPU o con GPU integrada usando llama.cpp.

## Benchmarks y rendimiento

El modelo base (inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1) publica los siguientes resultados en la model card, comparando frente a su versión de partida (Base):

| Benchmark | Base | UniMerge | Delta |
|---|---:|---:|---:|
| MMMU | 36,00 | 48,56 | +12,56 |
| BBH | 37,78 | 42,96 | +5,18 |
| MMBench-EN | 82,30 | 85,80 | +3,50 |
| C-Eval | 54,09 | 57,21 | +3,12 |
| HallusionBench | 68,03 | 69,72 | +1,69 |
| ARC-Challenge | 80,46 | 81,57 | +1,11 |
| Media Common-8 (6 benchmarks) | 59,78 | 64,30 | +4,53 |
| GSM8K | 20,70 | 79,76 | +59,06 |
| MMLU | 33,47 | 69,82 | +36,35 |
| ThaiOCRBench | 28,33 | 49,73 | +21,40 |
| TurkishOCR-Bench | 79,37 | 93,37 | +14,00 |
| olmOCR-Bench | 46,96 | 49,15 | +2,19 |
| MATH-500 | 12,00 | 65,80 | +53,80 |
| GPQA-Diamond | 4,55 | 38,89 | +34,34 |
| LiveCodeBench | 1,71 | 15,43 | +13,72 |
| Media Specialist (8 benchmarks) | 28,39 | 57,74 | +29,36 |

No se han publicado resultados de benchmarks específicos para la versión GGUF cuantizada en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, sin contar mmproj): Q4_K_M aproximadamente 1,3-1,5 GB; Q5_K_M aproximadamente 1,5-1,8 GB; Q6_K aproximadamente 1,8-2,2 GB; Q8_0 aproximadamente 2,4-2,8 GB.
- GPU recomendadas: RTX 3060 12 GB o superiores para todas las cuantizaciones con margen; RTX 4090 o A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4-6 GB de VRAM (GTX 1660, RTX 3050, RTX 4060, etc.), incluso en modo CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF y con soporte de mmproj para el componente de visión.
- Latencia y throughput: no disponible; no se han publicado mediciones específicas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-General-10in1-GGUF | 2,27 B | no disponible | Sí (image-text-to-text) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| inclusiónAI/Uni-Merge-Qwen3.5-2B-General-10in1 | 2,27 B (según la model card) | no disponible | Sí | Apache 2.0 | Pesos originales en Hugging Face |
| ggufvault i1-GGUF (variantes iQuant) | 2,27 B | no disponible | Sí | Apache 2.0 | Repositorio separado |

No se dispone en la información proporcionada de otros modelos comparables concretos con métricas en benchmarks.

## Limitaciones y advertencias

- Idiomas limitados: la model card declara únicamente inglés (en) y chino (zh); el rendimiento en español no está verificado.
- Riesgo de alucinación: al ser un modelo de 2,27 B fusionado, los resultados en benchmarks como LiveCodeBench (15,43) o GPQA-Diamond (38,89) indican capacidad limitada en tareas complejas de código y razonamiento avanzado.
- La cuantización introduce pérdida de precisión frente a los pesos originales en safetensors; no se han publicado comparativas cuantizadas.
- No se especifica la longitud de contexto soportada por este modelo, por lo que no se recomienda asumir ventanas largas sin validación.
- El componente de visión requiere el proyector mmproj y su carga correcta; algunos runtimes pueden no soportar todos los modos multimodales.
- La versión cuantizada está publicada por un usuario tercero (ggufvault), no por el equipo de inclusiónAI; la reproducibilidad técnica exacta de la conversión depende de su configuración de llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo upstream Qwen3.5-2B y del proyecto inclusiónAI.

## Enlaces

- https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF
- https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- https://huggingface.co/Qwen/Qwen3.5-2B
- https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-i1-GGUF
- https://huggingface.co/ggufvault
- https://github.com/ggml-org/llama.cpp
